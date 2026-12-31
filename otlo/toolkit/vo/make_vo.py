"""Make one Gujarati Gemini TTS clip per line. Usage: python3 make_vo.py tulsi_vo.json outdir
Needs GEMINI_API_KEY or GOOGLE_API_KEY. Never prints the key."""
import pathlib, base64, io, json, os, sys, wave, time, pathlib, requests
MODELS = ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
cfg = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
if cfg.get("voice_hold"): print("VOICE HOLD: voice_hold is set in script.json; no voice made"); sys.exit(0)
# STUDIO 3.0 (23 Dec 2026): "cast": {"M": {"voice": "<Gemini voice>", "gender": "M"}, "F": {...}}; each line names its "speaker".
# One speaker used -> that voice for a single take; two -> per-host takes (dialogue_mode per_host), never a mixed multi-speaker take.
if cfg.get("cast"):
    _used = [k for k in cfg["cast"] if any(l.get("speaker") == k for l in cfg["lines"])] or [next(iter(cfg["cast"]))]
    if len(_used) == 1:
        cfg["voice"] = cfg["cast"][_used[0]]["voice"]; cfg.pop("speakers", None)
    else:
        cfg["speakers"] = {k: cfg["cast"][k]["voice"] for k in _used}
        for l in cfg["lines"]: l.setdefault("speaker", _used[0])
# 17 Dec 2026 (Saumya): every take is read in Gujarati words. lexicon.speak() turns digits/years/amounts and listed
# names into Gujarati for the voice only (subtitles keep the script's text). Latin words left over are warned about.
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from lexicon import speak as _speak
for _l in cfg["lines"]:
    _l["gu"] = _speak(_l["gu"])
    _latin = __import__("re").findall(r"[A-Za-z][A-Za-z'-]+", _l["gu"])
    if _latin: print("LEXICON WARN", _l.get("id"), "Latin words still in the voice text:", _latin, "-> add to vo/lexicon.json", flush=True)
key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not key: sys.exit("NO_KEY: GEMINI_API_KEY / GOOGLE_API_KEY not set")
log = []

def single_take(cfg, out, key):
    """Brand standard: the whole script as ONE take (one model, one voice, one performance), then cut into lines at
    the pauses nearest each line's expected position, so tone and timbre never jump between lines."""
    import numpy as np
    lines = cfg["lines"]
    # 6 Dec 2026: OTLO voice cast (Saumya). Hosts by tone; a dialogue Reel uses two hosts in ONE multi-speaker take.
    CAST = {"Sulafat": ("Jhanvi", "female host, warm and heartfelt: culture, heritage, festivals, emotional and nostalgic stories"),
            "Aoede": ("Riya", "female host, bright and breezy: city guides, food, entertainment buzz, playful and trending topics"),
            "Charon": ("Kavan", "male host, calm and authoritative: news explainers, numbers and box office, civic and serious topics")}
    spk = cfg.get("speakers")            # e.g. {"A": "Aoede", "B": "Charon"}; each line then has "speaker": "A" | "B"
    if spk:
        name = {k: CAST.get(v, (k, ""))[0] for k, v in spk.items()}
        text = "\n".join(f"{name[l['speaker']]}: {l['gu']}" for l in lines)
        hosts = "\n".join(f"- {CAST[v][0]} ({v}): {CAST[v][1]}" for v in spk.values() if v in CAST)
        scene = "Two hosts chat with each other in front of friends: quick, natural back-and-forth, they react to each other, tease a little, and finish each other's point."
    else:
        # 17 Dec 2026: optional gentle expression cue per line ("tag": "curious"), sent inline as [curious] (Gemini 3.1 Flash TTS
        # audio tags). Only warm cues; banned moods are dropped so the old 'horror' read can never come back.
        BAN = ("whisper", "dark", "low", "night", "myster", "suspense", "dramatic", "ominous", "sad", "serious", "scary", "deep")
        tg = lambda l: (f"[{l['tag']}] " if l.get("tag") and not any(b in l["tag"].lower() for b in BAN) else "")
        text = "\n\n".join(tg(l) + l["gu"] for l in lines)
        v = cfg["voice"]; hosts = f"This episode's host: {CAST[v][0]} ({v}), {CAST[v][1]}." if v in CAST else ""
        scene = "The host is telling friends something she or he just found out and can't wait to share."
    # performed from a director's brief (persona.md + this Reel's direction), in Google's recommended
    # audio-profile / scene / director's-notes / transcript structure. Before 6 Dec, single takes got no direction.
    if not cfg.get("persona", True) and cfg.get("direction"):   # v5 presenter: the plain brief, no persona file
        text = cfg["direction"].strip() + "\n\n" + text
    if cfg.get("persona", True):
        brief = (pathlib.Path(__file__).with_name("persona.md").read_text().replace("{HOSTS}", hosts).replace("{SCENE}", scene) + "\n" +
                 ("## THIS EPISODE\n" + cfg["direction"] + "\n" if cfg.get("direction") else ""))
        text = brief + "\n#### TRANSCRIPT (read only this, in Gujarati" + (", each speaker in their own voice" if spk else "") + ")\n" + text
    if spk:
        speech = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [{"speaker": name[k], "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}} for k, v in spk.items()]}}
    else:
        speech = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": cfg["voice"]}}}
    if any(l.get("tag") for l in lines) and not cfg.get("models"):   # cues are read aloud by older models: 3.1 Flash only
        cfg = dict(cfg, models=["gemini-3.1-flash-tts-preview"])
    models = cfg.get("models") or (["gemini-2.5-pro-preview-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]   # 3.8 flash reads the brief aloud (6 Dec)
                                   if cfg.get("persona", True) else ["gemini-2.5-pro-preview-tts", "gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"])
    for rnd in range(5):
        for m in models:
            body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                              headers={"x-goog-api-key": key, "Content-Type": "application/json"}, json=body, timeout=300)
            print("take", rnd, m, r.status_code, flush=True)
            if r.status_code != 200: continue
            c0 = (r.json().get("candidates") or [{}])[0]
            if "content" not in c0: print("take", rnd, m, "no audio:", c0.get("finishReason"), flush=True); continue   # 31 Dec: empty take -> retry
            part = c0["content"]["parts"][0]["inlineData"]; raw = base64.b64decode(part["data"])
            rate = 24000
            for tok in part.get("mimeType", "").split(";"):
                if tok.strip().startswith("rate="): rate = int(tok.split("=")[1])
            pcm = np.frombuffer(raw[44:] if raw[:4] == b"RIFF" else raw, dtype=np.int16).astype(np.float32)
            with wave.open(str(out / "take.wav"), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm.astype(np.int16).tobytes())
            # silence map (20 ms frames)
            fr = int(rate * 0.02); n = len(pcm) // fr; env = np.array([np.sqrt(np.mean(pcm[i*fr:(i+1)*fr]**2)) for i in range(n)])
            thr = max(120.0, np.percentile(env, 30) * 0.6); quiet = env < thr
            gaps = []; i = 0
            while i < n:
                if quiet[i]:
                    j = i
                    while j < n and quiet[j]: j += 1
                    if j - i >= 8: gaps.append(((i + j) / 2 * 0.02, (j - i) * 0.02))
                    i = j
                else: i += 1
            tot = len(pcm) / rate
            chars = sum(len(l["gu"]) for l in lines)
            if tot > chars / 7.0 + 3:   # far slower than any natural read (≈10-14 chars/s): the brief was read aloud, take again
                print("TAKE TOO LONG (instruction leak?)", m, round(tot, 1), "s for", chars, "chars", flush=True); continue
            sys.path.insert(0, str(pathlib.Path(__file__).parent)); import splitter
            cuts = splitter.cuts(pcm, rate, lines, gaps) or []
            if spk:   # dialogue: each line must sound like its host, otherwise the model mixed speakers: take again
                gender = {k: ('m' if v == 'Charon' else 'f') for k, v in spk.items()}
                if len(set(gender.values())) > 1 and len(cuts) == len(lines) - 1:
                    bad = splitter.verify(pcm, rate, lines, cuts, gender)
                    if bad: print("SPEAKER MISMATCH, retaking:", bad, flush=True); continue
            if len(cuts) != len(lines) - 1: print("SPLIT FAILED", len(cuts)); continue
            cuts = sorted(cuts); edges = [0.0] + cuts + [tot]
            for k, l in enumerate(lines):
                a, b = int(edges[k] * rate), int(edges[k + 1] * rate)
                with wave.open(str(out / f"{l['id']}.wav"), "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm[a:b].astype(np.int16).tobytes())
            print("SINGLE TAKE OK", m, round(tot, 1), "s, cuts", [round(c, 2) for c in cuts], flush=True); return True
        time.sleep(40)
    print("SINGLE TAKE FAILED"); return False

if cfg.get("single_take") and cfg.get("takes") != "per_line" and not all((out / f"{l['id']}.wav").exists() for l in cfg["lines"]):
    for l in cfg["lines"]:
        (out / f"{l['id']}.wav").unlink(missing_ok=True)
    if cfg.get("speakers") and cfg.get("dialogue_mode", "per_host") == "per_host":
        # 6 Dec 2026: multi-speaker takes mixed up the hosts in 3 of 4 tries. Default: one single take PER HOST (that host's
        # lines in order, same brief), split at its pauses; build.py then plays the lines in script order, so every line
        # is in the right voice by construction.
        for k, v in cfg["speakers"].items():
            sub = {kk: vv for kk, vv in cfg.items() if kk != "speakers"}
            sub["voice"] = v; sub["lines"] = [l for l in cfg["lines"] if l.get("speaker") == k]
            sub["direction"] = (cfg.get("direction") or "") + " These are this host's lines from a two-host chat; deliver each as a reply in that conversation."
            single_take(sub, out, key)
            (out / "take.wav").rename(out / f"take_{k}.wav") if (out / "take.wav").exists() else None
    else:
        single_take(cfg, out, key)

for ln in cfg["lines"]:
    if (out / f"{ln['id']}.wav").exists(): print(ln["id"], "kept (existing clip)", flush=True); continue
    ok = False
    for rnd in range(4):                     # rate limits (429) clear within a minute: retry patiently before giving up
      if ok: break
      if rnd: time.sleep(35)
      for m in (cfg.get("line_models") or (["gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"] if cfg.get("takes") == "per_line" else MODELS)):
          vname = ln.get("voice") or (cfg.get("speakers") or {}).get(ln.get("speaker")) or cfg["voice"]
          if ln.get("note"):              # 10 Dec 2026 (Saumya chose sample A): each line alone, with its own short performance note
              txt = ln["note"].strip() + "\n\n" + ln["gu"]
          elif cfg.get("persona_per_line"):   # long briefs leaked into a per-line take on 6 Dec; opt-in only
              CAST = {"Sulafat": "Jhanvi, female host, warm and heartfelt", "Aoede": "Riya, female host, bright and breezy",
                      "Charon": "Kavan, male host, calm and authoritative"}
              brief = pathlib.Path(__file__).with_name("persona.md").read_text().replace("{HOSTS}", f"This line's host: {CAST.get(vname, vname)}.").replace(
                  "{SCENE}", "The host is in a lively chat with the other OTLO host and says this one line in that conversation." if cfg.get("speakers") else "The host is telling friends something worth sharing.")
              txt = brief + ("\n## THIS EPISODE\n" + cfg["direction"] + "\n" if cfg.get("direction") else "") + "\n#### TRANSCRIPT (read only this line, in Gujarati)\n" + ln["gu"]
          else:
              # 23 Dec 2026: a per-line fallback never carries the direction (gemini-3.8-flash-tts read the whole brief aloud: 20 s clips for 4 s lines)
              txt = ln["gu"]
          body = {"contents": [{"parts": [{"text": txt}]}],
                  "generationConfig": {"responseModalities": ["AUDIO"],
                      "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": vname}}}}}
          r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                            headers={"x-goog-api-key": key, "Content-Type": "application/json"}, json=body, timeout=180)
          if r.status_code != 200:
              log.append(f"{ln['id']} {m} HTTP {r.status_code}"); continue
          try: part = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
          except Exception: log.append(f"{ln['id']} {m} no audio"); continue
          raw = base64.b64decode(part["data"]); p = out / f"{ln['id']}.wav"
          if raw[:4] == b"RIFF": p.write_bytes(raw)
          else:
              rate = 24000
              for tok in part.get("mimeType", "").split(";"):
                  if tok.strip().startswith("rate="): rate = int(tok.split("=")[1])
              with wave.open(str(p), "wb") as w:
                  w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(raw)
          # leak guard (23 Dec 2026): a clip far longer than its text means the model read instructions aloud: drop it and try the next model
          with wave.open(str(p)) as _w: _d = _w.getnframes() / _w.getframerate()
          if _d > len(ln["gu"]) / 7 + 2.5:
              log.append(f"{ln['id']} {m} REJECTED: {_d:.1f} s for {len(ln['gu'])} chars (instructions read aloud?)"); p.unlink(); continue
          log.append(f"{ln['id']} ok via {m}"); ok = True; break
    if not ok: log.append(f"{ln['id']} FAILED")
    time.sleep(2)
(out / "log.txt").write_text("\n".join(log) + "\n"); print("\n".join(log))
