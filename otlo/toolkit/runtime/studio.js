// OTLO STUDIO v2 runtime (6 Dec 2026). Load AFTER otlo.js. Adds the house atmosphere to every scene, the masked type
// reveals, the OTLA STEP, Ken Burns/parallax on photos, card/cutout/chip entrances, the end ident and the signature
// step-wipe transition. Every animation is a pure function of time (GSAP timeline seeked by OTLOFX), so frames are exact.
// Timing attributes use the reel's design clock (data-s/data-e): data-at="<sec>" on an element = when it enters.
(function(){
  const scenes = [...document.querySelectorAll('.scene')];
  const sOf = el => { const s = el.closest('.scene'); return s ? [+s.dataset.s, +s.dataset.e] : [0, 1]; };
  const atOf = el => el.dataset.at !== undefined ? +el.dataset.at : sOf(el)[0] + 0.12;

  // 1. atmosphere + structure
  scenes.forEach((sc, i) => {
    if (!sc.querySelector('.st-grain')) sc.insertAdjacentHTML('beforeend', '<div class="st-vig"></div><div class="st-grain"></div>');
    if (sc.classList.contains('st-end') && !sc.querySelector('.st-ident')) {
      sc.insertAdjacentHTML('beforeend', `<div class="st-ident" data-at="${sc.dataset.identAt || (+sc.dataset.e - 2.2)}">
        <div class="mark">ઓટ<span>લો</span></div><div class="st-step" style="position:relative;width:300px"><b></b><i></i></div>
        <div class="tl">GUJARAT'S STORIES · @OTLO.GUJARAT</div></div>
        <div class="st-cue" data-at="${sc.dataset.cueAt || (+sc.dataset.e - 1.9)}">📖 પૂરી વાત કેપ્શનમાં · Full story in the caption</div>`);
    }
  });
  document.querySelectorAll('.st-head').forEach(h => h.querySelectorAll('.ln').forEach(l => {
    if (!(l.children.length === 1 && l.firstElementChild.tagName === 'SPAN' && !l.firstElementChild.className)) l.innerHTML = `<span>${l.innerHTML}</span>`; }));
  const stage = document.getElementById('stage');
  if (stage && !document.getElementById('st-wipe')) stage.insertAdjacentHTML('beforeend', '<div id="st-wipe"><div class="a2"></div><div class="a1"></div><div class="wm">ઓટલો</div></div>');

  // 2. tweens
  // v4.1 sticker tags: <div class="st-tag" data-at>  pop with a slap
document.querySelectorAll('.st-tag').forEach(t => (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => tl.fromTo(t, {scale: 1.8, opacity: 0}, {scale: 1, opacity: 1, duration: .22, ease: 'back.out(2.4)'}, +t.dataset.at || 0)));
(window.OTLO_TWEENS = window.OTLO_TWEENS || []).push((tl) => {
    const first = el => { const [s] = sOf(el); return s === +scenes[0].dataset.s; };
    document.querySelectorAll('.st-head').forEach(h => {
      const at = atOf(h), sp = h.querySelectorAll('.ln>span');
      const hook = first(h) && h.dataset.at === undefined;   // the hook headline is readable within ~0.3 s of frame one
      tl.fromTo(sp, {yPercent: 165, opacity: 0}, {yPercent: 0, opacity: 1, duration: hook ? .3 : .55, ease: 'power4.out', stagger: hook ? .05 : .09}, hook ? 0 : at);
    });
    document.querySelectorAll('.st-step').forEach(st => {
      const at = st.closest('.st-ident') ? atOf(st.closest('.st-ident')) + .25 : atOf(st);
      tl.fromTo(st.querySelector('i'), {scaleX: 0}, {scaleX: 1, duration: .5, ease: 'power3.out'}, at);
      tl.fromTo(st.querySelector('b'), {scaleX: 0}, {scaleX: 1, duration: .45, ease: 'power3.out'}, at + .12);
    });
    document.querySelectorAll('.st-photo[data-kb]').forEach(p => {
      const [s, e] = sOf(p), img = p.querySelector('img'), k = p.dataset.kb, d = e - s + .9;
      const from = {in: {scale: 1.0}, out: {scale: 1.14}, left: {scale: 1.12, xPercent: 3}, right: {scale: 1.12, xPercent: -3}, up: {scale: 1.12, yPercent: 3}}[k] || {scale: 1};
      const to = {in: {scale: 1.13}, out: {scale: 1.0}, left: {scale: 1.12, xPercent: -3}, right: {scale: 1.12, xPercent: 3}, up: {scale: 1.12, yPercent: -3}}[k] || {scale: 1.08};
      tl.fromTo(img, from, Object.assign({duration: d, ease: 'none'}, to), s - .1);
    });
    document.querySelectorAll('[data-par]').forEach(el => { const [s, e] = sOf(el);
      tl.fromTo(el, {y: 0}, {y: -(+el.dataset.par), duration: e - s + .5, ease: 'none'}, s); });
    document.querySelectorAll('.st-frame').forEach(f => { const r = +(f.dataset.rot || 0);
      tl.fromTo(f, {y: 140, rotation: r - 7, opacity: 0}, {y: 0, rotation: r, opacity: 1, duration: .7, ease: 'power4.out'}, atOf(f)); });
    document.querySelectorAll('.st-cut').forEach(c => tl.fromTo(c, {y: 90, scale: .94, opacity: 0}, {y: 0, scale: 1, opacity: 1, duration: .65, ease: 'power3.out'}, atOf(c)));
    document.querySelectorAll('.st-chips').forEach(c => tl.fromTo(c.querySelectorAll('.st-chip'), {scale: .6, opacity: 0}, {scale: 1, opacity: 1, duration: .38, ease: 'back.out(2.2)', stagger: +(c.dataset.stagger || .35)}, atOf(c)));
    document.querySelectorAll('.st-num').forEach(n => tl.fromTo(n, {scale: 1.25, opacity: 0}, {scale: 1, opacity: 1, duration: .5, ease: 'power4.out', transformOrigin: '0% 60%'}, atOf(n)));
    document.querySelectorAll('.st-logo,.st-date').forEach(n => tl.fromTo(n, {y: 40, opacity: 0, scale: .92}, {y: 0, opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.6)'}, atOf(n)));
    document.querySelectorAll('.st-serif,.st-en,.st-lower,.st-credit,.st-kick,.st-ident,.st-cue,.st-fade').forEach(n => {
      if (first(n) && n.dataset.at === undefined) return;   // the hook frame: on screen from frame one
      tl.fromTo(n, {y: 26, opacity: 0}, {y: 0, opacity: 1, duration: .5, ease: 'power3.out'}, atOf(n)); });
  });

  // 3. scene behaviour + the step wipe (wraps otlo.js render; uses the real voiced clock when renderTimed set it)
  const base = window.render;
  window.render = function(t){
    base(t);
    scenes.forEach(sc => { if (sc.style.display !== 'none') { sc.style.transform = 'none'; sc.style.opacity = 1; } });
    const W = document.getElementById('st-wipe'); if (!W) return;
    const R = window.ST_REAL, tt = R ? R.t : t, bs = R ? R.starts.slice(1) : scenes.slice(1).map(s => +s.dataset.s);
    const skip = new Set(scenes.map((s, i) => s.dataset.trans === 'cut' ? i : -1).filter(i => i > 0).map(i => i - 1));
    const H = .22; let shown = false;
    bs.forEach((b, i) => { if (skip.has(i)) return; const d = tt - b;
      if (d > -H && d < H) { shown = true; const p = d < 0 ? 1 - (-d / H) : d / H;   // 0 → 1 → 0 coverage
        const e = x => 1 - Math.pow(1 - x, 3);
        W.style.top = (d < 0 ? 1920 * (1 - e(1 - (-d / H))) : -2300 * e(d / H)) + 'px'; } });
    W.style.display = shown ? 'block' : 'none';
  };
})();
