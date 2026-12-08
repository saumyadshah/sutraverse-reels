// OTLO hand-drawn annotations (Studio v3), rough.js + DrawSVG: an editor's marker circling, underlining or boxing what matters.
// <div class="st-mark" data-shape="circle|ellipse|underline|box|arrow" data-at="1.2" data-col="#E8A317" style="left;top;width;height"></div>
(function(){
  if (window.gsap && window.DrawSVGPlugin) gsap.registerPlugin(DrawSVGPlugin);
  if (!window.rough) return;
  const NS = 'http://www.w3.org/2000/svg';
  document.querySelectorAll('.st-mark').forEach((m, i) => {
    const W = m.offsetWidth, H = m.offsetHeight, s = m.dataset.shape || 'ellipse', col = m.dataset.col || '#E8A317';
    const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.style.overflow = 'visible'; m.appendChild(svg);
    const rc = rough.svg(svg), o = {stroke: col, strokeWidth: +(m.dataset.w || 7), roughness: 1.6, bowing: 1.2, seed: 7 + i, disableMultiStroke: false};
    let g;
    if (s === 'underline') g = rc.curve([[4, H*.6], [W*.35, H*.4], [W*.7, H*.55], [W-4, H*.35]], o);
    else if (s === 'box') g = rc.rectangle(6, 6, W-12, H-12, o);
    else if (s === 'arrow') { g = rc.curve([[4, H-4], [W*.45, H*.55], [W-10, 10]], o); const h = rc.linearPath([[W-46, 8], [W-8, 8], [W-16, 46]], o); svg.appendChild(h); }
    else g = rc.ellipse(W/2, H/2, W, H, o);
    svg.appendChild(g);
    const paths = svg.querySelectorAll('path'); paths.forEach(p => { p.setAttribute('stroke-linecap', 'round'); });
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => tl.fromTo(paths, {drawSVG: '0%'}, {drawSVG: '100%', duration: .55, ease: 'power2.inOut', stagger: .12}, +m.dataset.at || 0));
  });
})();
