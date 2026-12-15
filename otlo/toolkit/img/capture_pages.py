"""OTLO proof pages: capture REAL public web pages as clean stills + the exact boxes of the phrases the voice says.
Adapted from the Square Explainer kit's page_record.mjs (idea, not code) for Otlo's HyperFrames pipeline.

usage: python3 otlo/toolkit/img/capture_pages.py <work dir>
reads  <wd>/pages.json : {"pages": [ {
          "name": "sacnilk",                      # file stem
          "url": "https://...",                   # a public page: no paywall, no login (never bypass either)
          "phrases": ["exact text", "..."],       # up to 2 phrases to highlight (matched case-insensitively)
          "scroll_to": "exact text",              # optional: put this phrase near the top of the view (default: first phrase)
          "offset": 140,                          # px above the scroll_to phrase (CSS px)
          "viewport": [900, 1000], "scale": 2,    # default 900x1000 CSS px at 2x -> 1800x2000 still
          "hide": ["css selector", ...],          # extra elements to hide (ads, sticky bars)
          "dark": false, "wait_ms": 2500 } ]}
writes <wd>/img/page_<name>.png  (1800x2000)
       <wd>/img/page_<name>.json {url, title, captured_at, size:[w,h], rects:{phrase:[x,y,w,h]} (still px), blocked, notes}
A page that shows a bot check, a login wall or a paywall is marked "blocked": true and must not be used.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

BLOCK_WORDS = ["verify you are human", "are you a robot", "captcha", "access denied", "subscribe to continue",
               "sign in to continue", "log in to continue", "please enable javascript", "unusual traffic"]

CLEAN_JS = r"""
(args) => {
  const [sels, killIframes] = args;
  document.documentElement.style.scrollBehavior = 'auto';
  if (killIframes) for (const f of document.querySelectorAll('iframe')) f.style.visibility = 'hidden';
  for (const sel of sels || []) for (const el of document.querySelectorAll(sel)) el.style.setProperty('display', 'none', 'important');
  const kill = () => {
    for (const el of document.querySelectorAll('body *')) {
      const s = getComputedStyle(el);
      if (s.position !== 'fixed' && s.position !== 'sticky') continue;
      const r = el.getBoundingClientRect();
      const t = (el.textContent || '').toLowerCase();
      const thinHeader = r.top <= 2 && r.height < 120 && r.width > innerWidth * 0.8 && !/cookie|consent|privacy|accept|subscribe|notification/.test(t);
      if (thinHeader) continue;
      el.style.setProperty('display', 'none', 'important');
    }
    for (const el of document.querySelectorAll('[class*="cookie" i],[id*="cookie" i],[class*="consent" i],[id*="consent" i],[class*="gdpr" i]'))
      el.style.setProperty('display', 'none', 'important');
    document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';
  };
  kill();
  let pending = false;
  new MutationObserver(() => { if (pending) return; pending = true; setTimeout(() => { pending = false; kill(); }, 200); })
    .observe(document.body, {childList: true, subtree: true});
}
"""

FREEZE_JS = r"""
() => {
  const last = setTimeout(() => {}, 0); for (let i = 0; i <= last; i++) { clearTimeout(i); clearInterval(i); }
  for (const a of document.getAnimations()) a.pause();
}
"""

FIND_JS = r"""
(args) => {
  const [phrases, inView] = args;
  const ok = (r) => r.width > 0 && r.height > 0 && (!inView || (r.top >= 0 && r.bottom <= innerHeight));
  const roots = [document.body];
  for (let i = 0; i < roots.length; i++) for (const e of roots[i].querySelectorAll('*')) if (e.shadowRoot) roots.push(e.shadowRoot);
  const res = {};
  for (const p of phrases) {
    const want = p.toLowerCase().replace(/\s+/g, ' ');
    let best = null;
    for (const root of roots) {                       // an element whose whole text IS the phrase wins
      for (const e of root.querySelectorAll('*')) {
        if ((e.textContent || '').replace(/\s+/g, ' ').trim().toLowerCase() !== want) continue;
        const r = e.getBoundingClientRect(); if (ok(r)) { best = r; break; }
      }
      if (best) break;
    }
    for (const root of roots) {                       // then the phrase inside one text node (tight range rect)
      if (best) break;
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
      while ((n = w.nextNode()) && !best) {
        const t = n.textContent.replace(/\s+/g, ' '); const i = t.toLowerCase().indexOf(want); if (i < 0) continue;
        if (t.length !== n.textContent.length) continue;
        const range = document.createRange(); range.setStart(n, i); range.setEnd(n, i + want.length);
        const rs = [...range.getClientRects()].filter(ok);
        if (rs.length) { // phrase on one line: its rect; wrapped: the first line only (a clean single marker)
          best = rs[0];
        }
      }
    }
    if (!best) {                                      // across nodes: the deepest element containing it
      let el = null;
      for (const root of roots) for (const e of root.querySelectorAll('*'))
        if ((e.textContent || '').replace(/\s+/g, ' ').toLowerCase().includes(want)) { const r = e.getBoundingClientRect(); if (ok(r)) el = e; }
      if (el) best = el.getBoundingClientRect();
    }
    if (best) res[p] = {x: best.left, y: best.top + scrollY, w: best.width, h: best.height};
  }
  return res;
}
"""


def capture(page, spec, out_dir):
    name = spec["name"]
    vw, vh = spec.get("viewport", [900, 1000])
    k = spec.get("scale", 2)
    phrases = spec.get("phrases", [])[:2]
    meta = {"name": name, "url": spec["url"], "captured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "size": [vw * k, vh * k], "rects": {}, "blocked": False, "notes": []}
    page.set_viewport_size({"width": vw, "height": vh})
    try:
        page.goto(spec["url"], wait_until=spec.get("wait_until", "domcontentloaded"), timeout=60000)
    except Exception as e:  # noqa: BLE001
        meta["blocked"] = True; meta["notes"].append(f"load failed: {e}")
        return meta
    time.sleep(spec.get("wait_ms", 2500) / 1000)
    meta["title"] = page.title()
    body = (page.inner_text("body") or "")[:6000].lower()
    hits = [w for w in BLOCK_WORDS if w in body]
    if hits:
        meta["blocked"] = True; meta["notes"].append("blocked words: " + ", ".join(hits))
    page.evaluate(CLEAN_JS, [spec.get("hide", []), spec.get("hide_iframes", True)])
    h = page.evaluate("document.documentElement.scrollHeight")
    for y in range(0, min(h, 12000), int(vh * 0.7)):          # warm lazy images
        page.evaluate("y => window.scrollTo(0, y)", y); time.sleep(0.15)
    page.evaluate("window.scrollTo(0, 0)"); time.sleep(1.0)
    target = spec.get("scroll_to") or (phrases[0] if phrases else None)
    y = 0
    if target:
        r = page.evaluate(FIND_JS, [[target], False]).get(target)
        if r:
            y = max(0, r["y"] - spec.get("offset", 140))
        else:
            meta["notes"].append(f"scroll_to phrase not found: {target}")
    page.evaluate("y => window.scrollTo(0, y)", y); time.sleep(0.6)
    if spec.get("freeze", True):
        page.evaluate(FREEZE_JS)
    y = page.evaluate("scrollY")
    found = page.evaluate(FIND_JS, [phrases, True]) if phrases else {}
    for p in phrases:
        if p in found:
            r = found[p]
            meta["rects"][p] = [round(r["x"] * k), round((r["y"] - y) * k), round(r["w"] * k), round(r["h"] * k)]
        else:
            meta["notes"].append(f"phrase not in view: {p}")
    page.screenshot(path=str(out_dir / f"page_{name}.png"), type="png")
    return meta


def main(wd):
    wd = Path(wd)
    specs = json.loads((wd / "pages.json").read_text())["pages"]
    out = wd / "img"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--hide-scrollbars"])
        for spec in specs:
            ctx = b.new_context(device_scale_factor=spec.get("scale", 2), locale="en-IN",
                                color_scheme="dark" if spec.get("dark") else "light",
                                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
            page = ctx.new_page()
            try:
                meta = capture(page, spec, out)
            except Exception as e:  # noqa: BLE001
                meta = {"name": spec["name"], "url": spec["url"], "blocked": True, "notes": [f"error: {e}"], "rects": {}}
            (out / f"page_{spec['name']}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
            print("PAGE", spec["name"], "BLOCKED" if meta.get("blocked") else "ok", meta.get("rects"), "; ".join(meta.get("notes", [])))
            ctx.close()
        b.close()


if __name__ == "__main__":
    main(sys.argv[1])
