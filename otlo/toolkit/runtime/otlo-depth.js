// OTLO depth layers (Studio v4): background photo, headline BETWEEN, subject cutout in front, moving at different speeds.
// <div class="st-depth" data-at="0" data-dur="4.5" data-move="in|left|right|up">
//    <img class="bg" src="img/lion.jpg">  <div class="mid"> ...headline, numbers... </div>  <img class="fg" src="img/lion_cut.png">
// </div>   (make the cutout with bin/cutout.py; bg + fg must be the same image size and the same object-position)
(function(){
  document.querySelectorAll('.st-depth').forEach(d => {
    const at = +d.dataset.at || 0, dur = +d.dataset.dur || 5, mv = d.dataset.move || 'in';
    const bg = d.querySelector('.bg'), fg = d.querySelector('.fg'), mid = d.querySelector('.mid');
    const m = {in: [0, 0], left: [-40, 0], right: [40, 0], up: [0, -50]}[mv] || [0, 0];
    (window.OTLO_TWEENS = window.OTLO_TWEENS || []).push(tl => {
      if (bg) { const f = d.dataset.blur === 'off' ? {} : {filter: 'blur(0px) brightness(.62)'}, t = d.dataset.blur === 'off' ? {} : {filter: 'blur(3px) brightness(.5)'};
        tl.fromTo(bg, Object.assign({scale: 1.04, x: 0, y: 0}, f), Object.assign({scale: 1.10, x: m[0] * .5, y: m[1] * .5, duration: dur, ease: 'none'}, t), at); }
      if (fg) tl.fromTo(fg, {scale: 1.04, x: 0, y: 0}, {scale: 1.20, x: m[0] * 1.6, y: m[1] * 1.6, duration: dur, ease: 'none'}, at);
      if (mid) tl.fromTo(mid, {y: 0}, {y: -18, duration: dur, ease: 'none'}, at);
    });
  });
})();
