// OTLO character kit (Studio v4; v9 17 Dec 2026: data-who auto-talk, whole-Reel idle, nod/laugh/shock/facepalm/lean/hop): rigged, flat-illustrated Gujarati characters, animated on the design clock.
// <div class="st-char" data-look="dada|ba|yuvak|yuvati|baal" data-at="2" data-flip="1"
//      data-talk="2.2-4.0,6.1-7.5" data-gesture="wave@2.4,point@5.2,think@7" style="left:..;top:..;width:400px;height:900px"></div>
// Parts are separate groups (head, eyes, mouth, arms with shoulder+elbow pivots, legs), so a scene can also
// animate them directly: #id .ch-armR, .ch-foreR, .ch-head, .ch-mouth. Idle breathing + blinking are automatic.
(function(){
  const NS = 'http://www.w3.org/2000/svg';
  const LOOKS = {
    dada:   {skin:'#C68A5E', hair:'#E9E4DA', top:'#F4EAD7', top2:'#D9CFBD', low:'#F4EAD7', foot:'#6B3A1E', hat:'pagdi', hatC:'#C7362B', glasses:1, mustache:1, h:1},
    ba:     {skin:'#C99068', hair:'#D8D2C8', top:'#7A2418', top2:'#E8A317', low:'#7A2418', foot:'#4A2A16', saree:1, bindi:1, bun:1, glasses:1, h:.96},
    yuvak:  {skin:'#B9794E', hair:'#1E1714', top:'#2F5D50', top2:'#1F3F36', low:'#2B2A33', foot:'#1A1A1A', h:1.02},
    yuvati: {skin:'#C1845A', hair:'#1E1714', top:'#E8A317', top2:'#C7362B', low:'#3B2A5C', foot:'#7A2418', dupatta:1, bindi:1, long:1, h:.97},
    baal:   {skin:'#C68A5E', hair:'#1E1714', top:'#3E7CB1', top2:'#2C5C86', low:'#E9E4DA', foot:'#7A2418', kid:1, h:.72},
  };
  const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
  function build(box) {
    const L = LOOKS[box.dataset.look] || LOOKS.yuvak;
    const svg = el('svg', {viewBox: '0 0 400 900', width: '100%', height: '100%'}); svg.style.overflow = 'visible';
    const root = el('g', {class: 'ch-root', transform: `translate(200 ${900 - 900 * L.h}) scale(${L.h}) translate(-200 0)`}, svg);
    if (box.dataset.flip) root.setAttribute('transform', root.getAttribute('transform') + ' translate(400 0) scale(-1 1)');
    el('ellipse', {cx: 200, cy: 885, rx: 120, ry: 14, fill: 'rgba(0,0,0,.35)'}, root);
    // legs
    const legs = el('g', {class: 'ch-legs'}, root);
    if (L.saree) el('path', {d: 'M120 520 L280 520 L300 860 L100 860Z', fill: L.low}, legs);
    else { el('rect', {x: 148, y: 520, width: 46, height: 330, rx: 18, fill: L.low}, legs); el('rect', {x: 206, y: 520, width: 46, height: 330, rx: 18, fill: L.low}, legs); }
    el('ellipse', {cx: 166, cy: 860, rx: 34, ry: 14, fill: L.foot}, legs); el('ellipse', {cx: 236, cy: 860, rx: 34, ry: 14, fill: L.foot}, legs);
    // torso
    const torso = el('g', {class: 'ch-torso'}, root); torso.style.transformOrigin = '200px 540px';
    el('path', {d: L.saree ? 'M130 290 Q200 262 270 290 L292 560 Q200 585 108 560Z' : 'M132 290 Q200 262 268 290 L284 600 Q200 620 116 600Z', fill: L.top}, torso);
    el('path', {d: 'M188 290 L212 290 L206 380 L194 380Z', fill: L.top2}, torso);           // placket / blouse line
    if (L.saree || L.dupatta) el('path', {d: 'M250 285 Q230 420 140 560 L120 545 Q205 420 232 288Z', fill: L.top2, opacity: .95}, torso);
    // arms (shoulder pivot -> upper arm -> elbow pivot -> forearm -> hand)
    const arm = side => { const sx = side === 'L' ? 132 : 268, g = el('g', {class: 'ch-arm' + side}, torso); g.style.transformOrigin = `${sx}px 300px`;
      el('rect', {x: sx - 20, y: 292, width: 40, height: 140, rx: 20, fill: L.top}, g);
      const f = el('g', {class: 'ch-fore' + side}, g); f.style.transformOrigin = `${sx}px 420px`;
      el('rect', {x: sx - 17, y: 412, width: 34, height: 120, rx: 17, fill: L.top}, f);
      el('circle', {cx: sx, cy: 540, r: 21, fill: L.skin}, f); return g; };
    arm('L'); arm('R');
    // head
    const head = el('g', {class: 'ch-head'}, root); head.style.transformOrigin = '200px 260px';
    el('rect', {x: 184, y: 230, width: 32, height: 50, fill: L.skin}, head);
    if (L.long) el('path', {d: 'M118 150 Q120 60 200 58 Q280 60 282 150 L292 330 L108 330Z', fill: L.hair}, head);
    el('circle', {cx: 200, cy: 160, r: 78, fill: L.skin}, head);
    el('circle', {cx: 122, cy: 168, r: 12, fill: L.skin}, head); el('circle', {cx: 278, cy: 168, r: 12, fill: L.skin}, head);
    if (L.hat === 'pagdi') { el('path', {d: 'M116 128 Q200 40 284 128 Q290 100 270 82 Q200 30 130 82 Q110 100 116 128Z', fill: L.hatC}, head);
      el('path', {d: 'M122 118 Q200 70 278 118', stroke: '#E8A317', 'stroke-width': 6, fill: 'none'}, head); }
    else el('path', {d: L.kid ? 'M124 140 Q130 76 200 74 Q270 76 276 140 Q240 104 200 108 Q160 104 124 140Z' : 'M122 146 Q126 70 200 68 Q274 70 278 146 Q250 100 200 104 Q150 100 122 146Z', fill: L.hair}, head);
    if (L.bun) el('circle', {cx: 200, cy: 76, r: 26, fill: L.hair}, head);
    const eyes = el('g', {class: 'ch-eyes'}, head); eyes.style.transformOrigin = '200px 165px';
    el('ellipse', {cx: 172, cy: 165, rx: 8, ry: 10, fill: '#1A1414'}, eyes); el('ellipse', {cx: 228, cy: 165, rx: 8, ry: 10, fill: '#1A1414'}, eyes);
    el('path', {d: 'M158 144 Q172 136 186 144 M214 144 Q228 136 242 144', stroke: L.hair === '#E9E4DA' ? '#9A948A' : '#1E1714', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round'}, head);
    if (L.glasses) el('path', {d: 'M152 165 a20 18 0 1 0 40 0 a20 18 0 1 0 -40 0 M208 165 a20 18 0 1 0 40 0 a20 18 0 1 0 -40 0 M192 163 L208 163', stroke: '#2A2230', 'stroke-width': 4, fill: 'none'}, head);
    if (L.bindi) el('circle', {cx: 200, cy: 132, r: 6, fill: '#C7362B'}, head);
    el('path', {d: 'M200 172 Q194 192 200 196', stroke: 'rgba(0,0,0,.25)', 'stroke-width': 4, fill: 'none', 'stroke-linecap': 'round'}, head);
    if (L.mustache) el('path', {d: 'M176 206 Q200 194 224 206 Q200 214 176 206Z', fill: '#E9E4DA'}, head);
    const mouth = el('ellipse', {class: 'ch-mouth', cx: 200, cy: 214, rx: 14, ry: 3, fill: '#5A1E1A'}, head);
    box.appendChild(svg);
    const q = s => torso.querySelector(s);
    gsap.set(q('.ch-armL'), {svgOrigin: '132 300'}); gsap.set(q('.ch-armR'), {svgOrigin: '268 300'});
    gsap.set(q('.ch-foreL'), {svgOrigin: '132 420'}); gsap.set(q('.ch-foreR'), {svgOrigin: '268 420'});
    gsap.set(head, {svgOrigin: '200 260'}); gsap.set(torso, {svgOrigin: '200 560'}); gsap.set(eyes, {svgOrigin: '200 165'});
    return {svg, head, eyes, mouth, torso, armL: torso.querySelector('.ch-armL'), armR: torso.querySelector('.ch-armR'),
            foreL: torso.querySelector('.ch-foreL'), foreR: torso.querySelector('.ch-foreR')};
  }
  document.querySelectorAll('.st-char').forEach(box => {
    const P = build(box), at = +box.dataset.at || 0;
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => {
      tl.fromTo(box, {y: 80, opacity: 0}, {y: 0, opacity: 1, duration: .55, ease: 'back.out(1.6)'}, at);
      // v9 (17 Dec 2026): idle life for the whole Reel, not just 14 s; blinks at uneven gaps so it never looks mechanical
      const END = window.DUR || 60, life = END - at, seed = (box.id || 'c').length * 7;
      tl.to(P.torso, {scaleY: 1.012, duration: 1.4, ease: 'sine.inOut', repeat: Math.ceil(life / 1.4), yoyo: true}, at);
      tl.to(P.head, {rotation: 2, duration: 1.8, ease: 'sine.inOut', repeat: Math.ceil(life / 1.8), yoyo: true}, at + .3);
      for (let t = at + 1.2 + (seed % 5) * .2, k = 0; t < END; t += 2.1 + ((k++ * 37 + seed) % 13) / 10) tl.to(P.eyes, {scaleY: .1, duration: .07, yoyo: true, repeat: 1}, t);
      // v9: data-who="ba" talks on every voice line whose script.json "who" is "ba" (timings from hfbuild), no hand-typed ranges
      const ranges = (box.dataset.talk || '').split(',').filter(Boolean);
      if (box.dataset.who) (window.LINES || []).filter(l => l.who === box.dataset.who).forEach(l => ranges.push(`${l.s + .05}-${l.e - .1}`));
      ranges.forEach(r => { const [s, e] = r.split('-').map(Number), n = Math.max(1, Math.round((e - s) / .13));
        tl.to(P.mouth, {attr: {ry: 11}, duration: .065, ease: 'none', yoyo: true, repeat: n * 2 - 1}, s);
        tl.to(P.head, {y: -3, duration: .26, yoyo: true, repeat: Math.max(1, Math.round((e - s) / .26)) - 1, ease: 'sine.inOut'}, s); });
      (box.dataset.gesture || '').split(',').filter(Boolean).forEach(g => { const [kind, t0] = g.split('@'), t = +t0;
        if (kind === 'wave') { tl.to(P.armR, {rotation: -150, duration: .35, ease: 'power2.out'}, t); tl.to(P.foreR, {rotation: 25, duration: .18, yoyo: true, repeat: 5, ease: 'sine.inOut'}, t + .3); tl.to(P.armR, {rotation: 0, duration: .4}, t + 1.5); }
        if (kind === 'point') { tl.to(P.armR, {rotation: -95, duration: .35, ease: 'power3.out'}, t); tl.to(P.foreR, {rotation: -10, duration: .35}, t); tl.to([P.armR, P.foreR], {rotation: 0, duration: .45}, t + 1.8); }
        if (kind === 'think') { tl.to(P.armL, {rotation: 35, duration: .4}, t); tl.to(P.foreL, {rotation: 140, duration: .4}, t); tl.to(P.head, {rotation: -8, duration: .5}, t); tl.to([P.armL, P.foreL, P.head], {rotation: 0, duration: .5}, t + 2); }
        // v9 gestures: nod, laugh, shock, facepalm, lean, hop
        if (kind === 'nod') tl.to(P.head, {rotation: 6, y: 6, duration: .18, yoyo: true, repeat: 3, ease: 'sine.inOut'}, t);
        if (kind === 'laugh') { tl.to(P.mouth, {attr: {ry: 14, rx: 20}, duration: .12}, t); tl.to(P.torso, {scaleY: 1.04, duration: .11, yoyo: true, repeat: 7, ease: 'sine.inOut'}, t);
          tl.to(P.head, {rotation: -7, duration: .3, ease: 'power2.out'}, t); tl.to(P.mouth, {attr: {ry: 3, rx: 14}, duration: .2}, t + 1.1); tl.to(P.head, {rotation: 0, duration: .4}, t + 1.1); }
        if (kind === 'shock') { tl.to(P.eyes, {scale: 1.45, duration: .12, ease: 'back.out(3)'}, t); tl.to(P.mouth, {attr: {ry: 16, rx: 12}, duration: .12}, t);
          tl.to(P.torso, {y: -14, duration: .14, yoyo: true, repeat: 1, ease: 'power2.out'}, t); tl.to([P.armL, P.armR], {rotation: (i) => i ? -55 : 55, duration: .2}, t);
          tl.to(P.eyes, {scale: 1, duration: .3}, t + 1.1); tl.to(P.mouth, {attr: {ry: 3, rx: 14}, duration: .2}, t + 1.1); tl.to([P.armL, P.armR], {rotation: 0, duration: .4}, t + 1.1); }
        if (kind === 'facepalm') { tl.to(P.armR, {rotation: -150, duration: .3, ease: 'power3.out'}, t); tl.to(P.foreR, {rotation: -95, duration: .3}, t);
          tl.to(P.head, {rotation: 10, y: 8, duration: .35}, t + .15); tl.to([P.armR, P.foreR, P.head], {rotation: 0, y: 0, duration: .45}, t + 1.6); }
        if (kind === 'lean') { tl.to(P.torso, {rotation: -6, duration: .45, ease: 'power2.out'}, t); tl.to(P.head, {rotation: -6, duration: .45}, t); tl.to([P.torso, P.head], {rotation: 0, duration: .5}, t + 1.6); }
        if (kind === 'hop') tl.to(box, {y: -60, duration: .22, yoyo: true, repeat: 1, ease: 'power2.out'}, t);
        if (kind === 'shrug') { tl.to([P.armL, P.armR], {rotation: (i) => i ? -40 : 40, duration: .3}, t); tl.to([P.foreL, P.foreR], {rotation: (i) => i ? 70 : -70, duration: .3}, t); tl.to([P.armL, P.armR, P.foreL, P.foreR], {rotation: 0, duration: .4}, t + 1.2); }
      });
    });
  });
})();
// v9 IMAGE PUPPET (17 Dec 2026): a character from supplied art (cut-out poses, e.g. Sheru Bhai from Saumya's board).
// <div class="st-pup" id="sheru" data-who="sheru" data-at="1" data-poses="img/stand.png@1,img/shock.png@6.2,img/laugh.png@9"
//      style="left:..;top:..;width:520px;height:900px"></div>
// Each pose swaps with a quick squash-and-settle (never a dissolve); on his voice lines he bobs on the beat; idle breathing throughout.
(function(){
  document.querySelectorAll('.st-pup').forEach(box => {
    const poses = (box.dataset.poses || '').split(',').filter(Boolean).map(p => { const [src, t] = p.split('@'); return {src, t: +t}; });
    poses.forEach((p, i) => { const im = document.createElement('img'); im.src = p.src; im.className = 'pp';
      Object.assign(im.style, {position: 'absolute', left: 0, bottom: 0, width: '100%', height: '100%', objectFit: 'contain', objectPosition: '50% 100%', opacity: 0, transformOrigin: '50% 100%'});
      box.appendChild(im); p.el = im; });
    box.style.transformOrigin = '50% 100%';
    const at = +box.dataset.at || 0, END = window.DUR || 60;
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => {
      tl.fromTo(box, {y: 90, opacity: 0}, {y: 0, opacity: 1, duration: .5, ease: 'back.out(1.6)'}, at);
      tl.to(box, {scaleY: 1.012, scaleX: .996, duration: 1.5, ease: 'sine.inOut', yoyo: true, repeat: Math.ceil((END - at) / 1.5)}, at);
      poses.forEach((p, i) => {
        tl.set(p.el, {opacity: 1}, p.t); if (i) tl.set(poses[i - 1].el, {opacity: 0}, p.t);
        tl.fromTo(p.el, {scaleY: .9, scaleX: 1.06}, {scaleY: 1, scaleX: 1, duration: .32, ease: 'back.out(3)'}, p.t);
      });
      if (box.dataset.who) (window.LINES || []).filter(l => l.who === box.dataset.who).forEach(l => {
        const n = Math.max(1, Math.round((l.e - l.s) / .3));
        tl.to(poses.map(p => p.el), {y: -7, rotation: .8, duration: .15, yoyo: true, repeat: n * 2 - 1, ease: 'sine.inOut'}, l.s + .05); });
    });
  });
})();
