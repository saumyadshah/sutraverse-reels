// OTLO time ribbon (Studio v9, 17 Dec 2026, Saumya: "timelines, historical reconstructions"). Needs gsap.
// <div class="st-time" id="t1" data-from="1400" data-to="2030" data-at="2" data-span="260" style="left:0;top:700px;width:1080px;height:520px">
//   <i class="ev" data-y="1451" data-at="3.1" data-label="તળાવ બન્યું" data-sub="Lake built" data-img="img/old.jpg"></i>
//   <i class="ev" data-y="1872" data-at="6.0" data-label="નામ પડ્યું" data-sub="Renamed"></i>
// </div>
// A horizontal ribbon of years; the playhead (a haldi diamond with a running year in Gujarati numerals) travels to each event on its
// spoken word while the ribbon slides so the playhead stays centred. data-span = years visible across the frame (default 40% of range).
// Events pop above/below in turn, with an optional small photo. Deterministic: tweens only.
(function () {
  const gu = n => new Intl.NumberFormat('gu-IN-u-nu-gujr', {useGrouping: false}).format(Math.round(n));
  document.querySelectorAll('.st-time').forEach(box => {
    const W = box.offsetWidth || 1080, H = box.offsetHeight || 520, y0 = +box.dataset.from, y1 = +box.dataset.to;
    const span = +box.dataset.span || (y1 - y0) * .4, ppy = W / span, RW = (y1 - y0) * ppy, mid = H * .5;
    const X = y => (y - y0) * ppy;
    const rib = document.createElement('div'); rib.className = 'tm-rib';
    Object.assign(rib.style, {position: 'absolute', left: 0, top: 0, width: RW + 'px', height: H + 'px'});
    // axis + ticks (decades small, centuries big with a label)
    let html = `<div class="tm-axis" style="left:0;top:${mid}px;width:${RW}px"></div>`;
    const step = span > 300 ? 50 : span > 120 ? 10 : 5;
    for (let y = Math.ceil(y0 / step) * step; y <= y1; y += step) {
      const big = y % (step * (span > 300 ? 2 : 10)) === 0;
      html += `<div class="tm-tick${big ? ' big' : ''}" style="left:${X(y)}px;top:${mid - (big ? 22 : 11)}px"></div>`;
      if (big) html += `<div class="tm-yr" style="left:${X(y)}px;top:${mid + 30}px">${gu(y)}</div>`;
    }
    rib.innerHTML = html;
    const evs = [...box.querySelectorAll('.ev')].map((e, i) => {
      const up = i % 2 === 0, d = document.createElement('div');
      d.className = 'tm-ev ' + (up ? 'up' : 'dn'); d.style.left = X(+e.dataset.y) + 'px'; d.style.top = mid + 'px';
      d.innerHTML = `<i class="tm-dot"></i><i class="tm-stem"></i><div class="tm-card">${e.dataset.img ? `<img src="${e.dataset.img}">` : ''}
        <b>${gu(+e.dataset.y)}</b><span>${e.dataset.label || ''}</span>${e.dataset.sub ? `<small>${e.dataset.sub}</small>` : ''}</div>`;
      rib.appendChild(d); return {d, y: +e.dataset.y, at: +e.dataset.at};
    });
    const head = document.createElement('div'); head.className = 'tm-head';
    head.innerHTML = `<i></i>`; head.style.top = mid + 'px'; rib.appendChild(head);
    box.appendChild(rib);
    // the running year sits fixed at the top of the box (never over a card); the diamond travels on the ribbon
    const now = document.createElement('div'); now.className = 'tm-now'; box.appendChild(now);
    const at = +box.dataset.at || 0, num = now, st = {y: evs.length ? Math.max(y0, evs[0].y - span * .35) : y0};
    const place = () => { const x = X(st.y); head.style.left = x + 'px'; num.textContent = gu(st.y);
      rib.style.transform = `translateX(${Math.min(0, Math.max(W - RW, W / 2 - x))}px)`; };
    place();
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => {
      tl.fromTo(box, {opacity: 0}, {opacity: 1, duration: .35}, at);
      tl.fromTo(rib.querySelector('.tm-axis'), {scaleX: 0}, {scaleX: 1, duration: 1.0, ease: 'power3.inOut'}, at);
      tl.fromTo(rib.querySelectorAll('.tm-tick,.tm-yr'), {opacity: 0}, {opacity: 1, duration: .5, stagger: .01}, at + .3);
      tl.set(st, {y: st.y, onUpdate: place}, 0);
      let prev = at;
      evs.forEach(e => {
        const dur = Math.min(1.4, Math.max(.6, e.at - prev - .1));
        tl.to(st, {y: e.y, duration: dur, ease: 'power3.inOut', onUpdate: place}, e.at - dur);
        if (window.SFX) window.SFX.push(['whoosh', +(e.at - dur * .8).toFixed(3)], ['tick', +e.at.toFixed(3)]);
        tl.fromTo(e.d.querySelector('.tm-dot'), {scale: 0}, {scale: 1, duration: .4, ease: 'back.out(3)'}, e.at);
        tl.fromTo(e.d.querySelector('.tm-stem'), {scaleY: 0}, {scaleY: 1, duration: .3, ease: 'power3.out'}, e.at + .05);
        tl.fromTo(e.d.querySelector('.tm-card'), {opacity: 0, y: e.d.classList.contains('up') ? 30 : -30}, {opacity: 1, y: 0, duration: .45, ease: 'power3.out'}, e.at + .15);
        prev = e.at;
      });
    });
  });
})();
