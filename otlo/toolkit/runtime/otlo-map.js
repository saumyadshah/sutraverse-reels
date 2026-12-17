// OTLO animated map (Studio v3). Needs vendor/d3-array.min.js, vendor/d3-geo.min.js, geo/gujarat.js, gsap + DrawSVGPlugin.
// <div class="st-map" data-at="1" style="left:..;top:..;width:..;height:..">
//   <i class="zoom" data-ll="21.72,71.97" data-k="3.2" data-at="3" data-dur="1.6"></i>   camera move (design clock)
//   <i class="pin" data-ll="21.72,71.97" data-at="3.4" data-out="6" data-label="સિહોર" data-sub="Sihor" data-side="r"></i>  (data-out optional)
//   <i class="route" data-from="23.03,72.58" data-to="21.72,71.97" data-at="4"></i>
// The state outline draws itself on, districts are a faint texture (2011 boundaries: never label them), neighbours dimmer.
(function(){
  if (window.gsap && window.DrawSVGPlugin) gsap.registerPlugin(DrawSVGPlugin);
  const G = window.OTLO_GEO; if (!G || !window.d3) return;
  const NS = 'http://www.w3.org/2000/svg';
  const ll = s => s.split(',').map(Number);           // "lat,lon" -> [lat,lon]
  document.querySelectorAll('.st-map').forEach(box => {
    const W = box.offsetWidth || 900, H = box.offsetHeight || 900;
    const guj = G.features.find(f => f.properties.name === 'Gujarat');
    const proj = d3.geoMercator().fitExtent([[W*.06, H*.06], [W*.94, H*.94]], guj);
    const path = d3.geoPath(proj);
    const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.setAttribute('width', W); svg.setAttribute('height', H); svg.classList.add('mp-svg');
    const cam = document.createElementNS(NS, 'g'); cam.classList.add('mp-cam'); svg.appendChild(cam);
    const add = (f, cls) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', path(f)); p.setAttribute('class', cls);
      p.setAttribute('vector-effect', 'non-scaling-stroke'); cam.appendChild(p); return p; };
    G.features.filter(f => f.properties.kind === 'state' && f !== guj).forEach(f => add(f, 'mp-nb'));
    const fill = add(guj, 'mp-fill');
    G.features.filter(f => f.properties.kind === 'district').forEach(f => add(f, 'mp-dist'));
    const line = add(guj, 'mp-line');
    box.prepend(svg);
    const layer = document.createElement('div'); layer.className = 'mp-layer'; box.appendChild(layer);
    const camState = {k: 1, cx: W/2, cy: H/2};
    const pins = [];
    box.querySelectorAll('.route').forEach(r => {
      const [a, b] = [r.dataset.from, r.dataset.to].map(s => { const [la, lo] = ll(s); return proj([lo, la]); });
      const mx = (a[0]+b[0])/2, my = (a[1]+b[1])/2 - Math.hypot(b[0]-a[0], b[1]-a[1])*.35;
      const p = document.createElementNS(NS, 'path'); p.setAttribute('d', `M${a}Q${mx},${my} ${b}`); p.setAttribute('class', 'mp-route');
      p.setAttribute('vector-effect', 'non-scaling-stroke'); cam.appendChild(p); r._p = p; });
    box.querySelectorAll('.pin').forEach(pn => {
      const [la, lo] = ll(pn.dataset.ll), xy = proj([lo, la]);
      const el = document.createElement('div'); el.className = 'mp-pin ' + (pn.dataset.side === 'l' ? 'l' : 'r');
      el.innerHTML = `<b></b><span>${pn.dataset.label || ''}${pn.dataset.sub ? `<small>${pn.dataset.sub}</small>` : ''}</span>`;
      layer.appendChild(el); pins.push({el, xy, at: +pn.dataset.at, out: pn.dataset.out !== undefined ? +pn.dataset.out : null}); });
    const apply = () => { const {k, cx, cy} = camState, tx = W/2 - cx*k, ty = H/2 - cy*k;
      cam.setAttribute('transform', `translate(${tx.toFixed(2)},${ty.toFixed(2)}) scale(${k.toFixed(4)})`);
      pins.forEach(p => { p.el.style.left = (tx + p.xy[0]*k) + 'px'; p.el.style.top = (ty + p.xy[1]*k) + 'px'; }); };
    apply();
    const at = +box.dataset.at || 0;
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => {
      tl.fromTo(box, {opacity: 0}, {opacity: 1, duration: .3}, at);
      tl.fromTo(line, {drawSVG: '0%'}, {drawSVG: '100%', duration: 1.4, ease: 'power2.inOut'}, at);
      tl.fromTo(fill, {opacity: 0}, {opacity: 1, duration: .8, ease: 'power1.out'}, at + .6);
      tl.fromTo(svg.querySelectorAll('.mp-dist,.mp-nb'), {opacity: 0}, {opacity: 1, duration: .8}, at + .5);
      tl.set(camState, {k: 1, cx: W/2, cy: H/2, onUpdate: apply}, 0);
      box.querySelectorAll('.zoom').forEach(z => { const [la, lo] = ll(z.dataset.ll), xy = proj([lo, la]);
        tl.to(camState, {k: +z.dataset.k || 2.5, cx: xy[0], cy: xy[1], duration: +z.dataset.dur || 1.5, ease: 'power3.inOut', onUpdate: apply}, +z.dataset.at); });
      pins.forEach(p => { tl.fromTo(p.el.querySelector('b'), {scale: 0}, {scale: 1, duration: .45, ease: 'back.out(3)'}, p.at);
        tl.fromTo(p.el.querySelector('span'), {opacity: 0, x: p.el.classList.contains('l') ? 20 : -20}, {opacity: 1, x: 0, duration: .45, ease: 'power3.out'}, p.at + .12);
        if (p.out !== null) tl.to(p.el, {opacity: 0, duration: .3}, p.out); });   // v9: data-out hides a pin before a closer one lands
      box.querySelectorAll('.route').forEach(r => tl.fromTo(r._p, {drawSVG: '0%'}, {drawSVG: '100%', duration: 1.1, ease: 'power2.inOut'}, +r.dataset.at));
    });
  });
})();
