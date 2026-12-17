// OTLO · Kankaria 575 · the 3D lake (Three.js r149, deterministic: every frame is drawn from timeline time in hf-seek).
// A stepped 34-sided tank with Nagina Wadi island and its causeway. Two shots share one scene:
//   day  (zone B, line s2): top-down, the 34 rim sides light up one by one, then the camera dives to a 3/4 view.
//   night (zone F, line s6): low glide along the shore while the 34 lamps come on and the water catches them.
// window.LAKE3D = {day:{a,b,count:[c0,c1]}, night:{a,b,lamps:[l0,l1]}} is set by BUILD before the first seek.
(function () {
  const N = 34, RW = 2.0, STEPS = 6, STEP = .085, RISE = .05;
  const vtx = (r, y = 0) => { const p = []; for (let i = 0; i < N; i++) { const a = Math.PI / 2 + (i + .5) * 2 * Math.PI / N; p.push(new THREE.Vector3(Math.cos(a) * r, y, Math.sin(a) * r)); } return p; };
  const shape2 = (r) => { const s = new THREE.Shape(); vtx(r).forEach((v, i) => i ? s.lineTo(v.x, -v.z) : s.moveTo(v.x, -v.z)); s.closePath(); return s; };
  const ring = (rIn, rOut, h, color) => {
    const s = shape2(rOut); s.holes.push(new THREE.Path(shape2(rIn).getPoints()));
    const g = new THREE.ExtrudeGeometry(s, {depth: h, bevelEnabled: false}); g.rotateX(-Math.PI / 2);
    return new THREE.Mesh(g, new THREE.MeshStandardMaterial({color, roughness: .85, metalness: 0}));
  };
  // seeded PRNG
  let seed = 575; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  const scene = new THREE.Scene();
  const ground = ring(RW + STEPS * STEP, 5.2, RISE * (STEPS + 1), 0x2B3326); scene.add(ground);
  const prom = ring(RW + STEPS * STEP, RW + STEPS * STEP + .22, RISE * (STEPS + 1) + .005, 0x9A7C55); scene.add(prom);
  for (let k = 0; k < STEPS; k++) scene.add(ring(RW + k * STEP, RW + (k + 1) * STEP + .001, RISE * (k + 1), k % 2 ? 0x8C6B45 : 0x6E5236));
  const wg = new THREE.ShapeGeometry(shape2(RW + .01)); wg.rotateX(-Math.PI / 2);
  const waterMat = new THREE.MeshStandardMaterial({color: 0x1D5A68, roughness: .18, metalness: .25, emissive: 0x0A2A33});
  const water = new THREE.Mesh(wg, waterMat); water.position.y = .03; scene.add(water);
  // ripples: thin concentric 34-gon rings on the water, drifting outward with time
  const ripples = []; for (let i = 0; i < 4; i++) {
    const s = shape2(1); s.holes.push(new THREE.Path(shape2(.985).getPoints())); const g = new THREE.ShapeGeometry(s); g.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({color: 0xBFE6E8, transparent: true, opacity: 0})); m.position.y = .04; scene.add(m); ripples.push(m); }
  // Nagina Wadi: island garden, pavilion, trees; causeway to the south shore
  const isl = new THREE.Mesh(new THREE.CylinderGeometry(.44, .5, .16, 48), new THREE.MeshStandardMaterial({color: 0x46683A, roughness: .9})); isl.position.y = .08; scene.add(isl);
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(.51, .53, .06, 48), new THREE.MeshStandardMaterial({color: 0xC9A97A, roughness: .8})); rim.position.y = .04; scene.add(rim);
  const pav = new THREE.Group(); pav.position.set(0, .16, 0); scene.add(pav);
  const pb = new THREE.Mesh(new THREE.BoxGeometry(.22, .1, .22), new THREE.MeshStandardMaterial({color: 0xEFE3CC, roughness: .6})); pb.position.y = .05; pav.add(pb);
  const pd = new THREE.Mesh(new THREE.SphereGeometry(.075, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({color: 0xF4EAD7, roughness: .5})); pd.position.y = .1; pav.add(pd);
  for (let i = 0; i < 16; i++) { const a = rnd() * Math.PI * 2, r = .2 + rnd() * .2; if (Math.abs(Math.sin(a)) > .85 && Math.sin(a) > 0 && r < .3) continue;
    const t = new THREE.Mesh(new THREE.ConeGeometry(.045 + rnd() * .02, .14 + rnd() * .08, 7), new THREE.MeshStandardMaterial({color: rnd() > .5 ? 0x2F5A2A : 0x3D6E30, roughness: .9}));
    t.position.set(Math.cos(a) * r, .2 + .05, Math.sin(a) * r); scene.add(t); }
  const cw = new THREE.Mesh(new THREE.BoxGeometry(.11, .06, RW - .5 + .05), new THREE.MeshStandardMaterial({color: 0xD8C29A, roughness: .7}));
  cw.position.set(0, .07, .5 + (RW - .5) / 2); scene.add(cw);
  for (let i = 0; i < 9; i++) { const p = new THREE.Mesh(new THREE.BoxGeometry(.13, .02, .02), new THREE.MeshStandardMaterial({color: 0x8A6E48})); p.position.set(0, .105, .55 + i * (RW - .55) / 8); scene.add(p); }
  // the 34 rim sides (light up one by one) + a glint that runs ahead of them
  const top = RISE * (STEPS + 1) + .01, rr = RW + STEPS * STEP + .02, V = vtx(rr, top), sides = [];
  const sideMat = () => new THREE.MeshBasicMaterial({color: 0xE8A317, transparent: true, opacity: 0});
  for (let i = 0; i < N; i++) { const a = V[i], b = V[(i + 1) % N], len = a.distanceTo(b);
    const m = new THREE.Mesh(new THREE.BoxGeometry(len - .012, .04, .09), sideMat()); m.position.copy(a.clone().add(b).multiplyScalar(.5)); m.position.y += .02;
    m.rotation.y = -Math.atan2(b.z - a.z, b.x - a.x); scene.add(m); sides.push(m); }
  const dots = V.map(v => { const d = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, .05, 12), new THREE.MeshBasicMaterial({color: 0xFFF3D6, transparent: true, opacity: 0})); d.position.set(v.x, v.y + .03, v.z); scene.add(d); return d; });
  // glow texture (canvas, generated once)
  const gc = document.createElement('canvas'); gc.width = gc.height = 128; const gx = gc.getContext('2d');
  const grd = gx.createRadialGradient(64, 64, 0, 64, 64, 64); grd.addColorStop(0, 'rgba(255,240,200,1)'); grd.addColorStop(.25, 'rgba(255,200,110,.75)'); grd.addColorStop(1, 'rgba(232,163,23,0)');
  gx.fillStyle = grd; gx.fillRect(0, 0, 128, 128); const glowTex = new THREE.CanvasTexture(gc);
  const glow = (s) => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: glowTex, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending})); sp.scale.set(s, s, 1); scene.add(sp); return sp; };
  const head = glow(.5);
  // 34 lamps on the promenade (night) + their reflections on the water
  const LV = vtx(rr + .12, top), lamps = [], refl = [], posts = [];
  for (let i = 0; i < N; i++) { const v = LV[i];
    const p = new THREE.Mesh(new THREE.CylinderGeometry(.012, .016, .2, 6), new THREE.MeshStandardMaterial({color: 0x3A3530})); p.position.set(v.x, top + .1, v.z); scene.add(p); posts.push(p);
    const g = glow(.34); g.position.set(v.x, top + .22, v.z); lamps.push(g);
    const w = vtx(RW - .08, .05)[i]; const r = glow(.42); r.position.set(w.x, .06, w.z); r.scale.set(.18, .5, 1); refl.push(r); }
  // lights
  const hemi = new THREE.HemisphereLight(0xFFF1DA, 0x6B5A48, .75); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xFFE2B0, .9); sun.position.set(-3, 6, 4); scene.add(sun);
  const amb = new THREE.AmbientLight(0x2B3C66, 0); scene.add(amb);

  const ease = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, cl = (x) => Math.max(0, Math.min(1, x));
  const mk = (id) => { const c = document.getElementById(id); if (!c) return null;
    const r = new THREE.WebGLRenderer({canvas: c, antialias: true, alpha: true, preserveDrawingBuffer: true}); r.setPixelRatio(1);
    r.setSize(c.width, c.height, false); r.setClearColor(0x000000, 0);
    const cam = new THREE.PerspectiveCamera(36, c.width / c.height, .05, 60); return {c, r, cam}; };
  const A = mk('lakeDay'), B = mk('lakeNight');
  const ripple = (t) => ripples.forEach((m, i) => { const ph = ((t * .18 + i / 4) % 1); m.scale.set(.5 + ph * 1.4, 1, .5 + ph * 1.4); m.material.opacity = .22 * Math.sin(ph * Math.PI); });

  function day(t) { const D = window.LAKE3D.day; if (!A || t < D.a - .05 || t > D.b + .05) return;
    const [c0, c1] = D.count, n = Math.round(cl((t - c0) / (c1 - c0)) * N);
    sides.forEach((m, i) => m.material.opacity = i < n ? 1 : 0); dots.forEach((d, i) => d.material.opacity = i < n ? 1 : 0);
    const hv = V[Math.max(0, Math.min(N - 1, n - 1))]; head.position.set(hv.x, top + .05, hv.z); head.material.opacity = n > 0 && n < N ? .95 : (n === N ? .0 : 0);
    lamps.concat(refl).forEach(s => s.material.opacity = 0); posts.forEach(p => p.visible = false);
    hemi.intensity = 1.0; sun.intensity = 1.1; amb.intensity = 0; waterMat.color.setHex(0x1D5A68); waterMat.emissive.setHex(0x0A2A33);
    // camera: straight down over the lake, then a purposeful dive to the 3/4 view as the count completes
    const k = ease(cl((t - (c0 + .55)) / 1.75)), k0 = cl((t - D.a) / (D.b - D.a));
    const cam = A.cam; cam.position.set(0, 12.6 - 7.4 * k - .3 * k0, .001 + 7.2 * k); cam.lookAt(0, 0, .35 * k);
    sun.position.set(-3 + t * .2, 6, 4); ripple(t); A.r.render(scene, cam); }
  function night(t) { const D = window.LAKE3D.night; if (!B || t < D.a - .05 || t > D.b + .05) return;
    sides.forEach(m => m.material.opacity = 0); dots.forEach(d => d.material.opacity = 0); head.material.opacity = 0; posts.forEach(p => p.visible = true);
    const [l0, l1] = D.lamps, n = cl((t - l0) / (l1 - l0)) * N;
    lamps.forEach((s, i) => { const o = cl(n - i); s.material.opacity = o * .95; refl[i].material.opacity = o * .45; });
    hemi.intensity = .16; sun.intensity = .05; amb.intensity = .35; waterMat.color.setHex(0x0E2530); waterMat.emissive.setHex(0x05121A);
    // camera: low over the south shore, gliding along the causeway towards Nagina Wadi
    const u = ease(cl((t - D.a) / (D.b - D.a))), cam = B.cam;
    cam.position.set(2.6 - 2.0 * u, 2.5 - .7 * u, 6.6 - 1.4 * u); cam.lookAt(0, .1, -.2);
    ripple(t); B.r.render(scene, cam); }
  const draw = (t) => { day(t); night(t); };
  window.addEventListener('hf-seek', e => draw(e.detail.time));
  window.LAKE3D_DRAW = draw;
})();
