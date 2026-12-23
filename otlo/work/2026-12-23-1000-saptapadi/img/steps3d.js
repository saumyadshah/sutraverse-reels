// OTLO · Saptapadi · seven steps around the sacred fire (Three.js r149, deterministic: drawn from timeline time on hf-seek).
// A dark floor with a small brass fire-altar in the middle; seven kumkum footprints appear one by one along a half-circle path
// (a footprint softly presses down and a ring spreads under it). After the seventh, the last footprint turns gold and a warm
// glow spreads: the marriage is complete at the seventh step. Slow camera: one easing glide from a high view to a lower 3/4 view.
// No text in 3D (numbers are HTML). window.STEPS3D = {a, b, steps:[t1..t7], glow} is set by BUILD before the first seek.
(function () {
  const C = document.getElementById('steps'); if (!C) return;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  let ready; window.__hf.buildReady.steps3d = new Promise(r => ready = r);
  const R = new THREE.WebGLRenderer({canvas: C, antialias: true, alpha: true, preserveDrawingBuffer: true}); R.setPixelRatio(1);
  R.setSize(C.width, C.height, false); R.setClearColor(0x000000, 0); R.outputEncoding = THREE.sRGBEncoding;
  const cam = new THREE.PerspectiveCamera(32, C.width / C.height, .05, 60);
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xFFE9C8, 0x1A1018, .55));
  const fireLight = new THREE.PointLight(0xFFA040, 1.1, 7, 1.8); fireLight.position.set(0, .7, 0); scene.add(fireLight);
  const key = new THREE.DirectionalLight(0xFFE6C0, .35); key.position.set(-3, 5, 4); scene.add(key);
  // floor: a soft round rug of deep red with a gold border ring
  const floor = new THREE.Mesh(new THREE.CircleGeometry(4.2, 96), new THREE.MeshStandardMaterial({color: 0x22070E, roughness: .95}));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const border = new THREE.Mesh(new THREE.RingGeometry(3.6, 3.7, 128), new THREE.MeshBasicMaterial({color: 0xB8862B}));
  border.rotation.x = -Math.PI / 2; border.position.y = .002; scene.add(border);
  // the fire altar (vedi): stepped brass square with flames made of a few soft cones
  const brass = new THREE.MeshStandardMaterial({color: 0xC9973B, metalness: .7, roughness: .35});
  [[.9, .12, 0], [.7, .12, .12], [.5, .12, .24]].forEach(([w, h, y]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), brass); m.position.y = y + h / 2; scene.add(m); });
  const flames = []; for (let i = 0; i < 5; i++) {
    const m = new THREE.Mesh(new THREE.ConeGeometry(.09 + .03 * (i % 2), .45 + .1 * (i % 3), 16), new THREE.MeshBasicMaterial({color: i % 2 ? 0xFFB347 : 0xFF7A1A, transparent: true, opacity: .9, depthWrite: false}));
    const a = i / 5 * Math.PI * 2; m.position.set(Math.cos(a) * .1, .6, Math.sin(a) * .1); scene.add(m); flames.push(m); }
  // footprint shape: sole + five toes
  const foot = () => { const g = new THREE.Group(); const mat = new THREE.MeshStandardMaterial({color: 0xC7362B, roughness: .6, emissive: 0x000000, transparent: true, opacity: 0});
    const sole = new THREE.Mesh(new THREE.CylinderGeometry(.11, .1, .02, 32), mat); sole.scale.set(1, 1, 1.9); g.add(sole);
    [[-.07, .25, .045], [-.02, .29, .038], [.03, .28, .034], [.07, .25, .03], [.1, .21, .026]].forEach(([x, z, r]) => {
      const t = new THREE.Mesh(new THREE.CylinderGeometry(r, r, .02, 20), mat); t.position.set(x, 0, -z); g.add(t); });
    g.userData.mat = mat; return g; };
  const ringMat = () => new THREE.MeshBasicMaterial({color: 0xFFC75A, transparent: true, opacity: 0, depthWrite: false});
  const N = 7, RAD = 1.9, feet = [], rings = [];
  for (let i = 0; i < N; i++) {
    const a = Math.PI * (1.05 + .9 * i / (N - 1));                 // a half circle in front of the fire, left to right
    const f = foot(); const x = Math.cos(a) * RAD, z = -Math.sin(a) * RAD; f.position.set(x, .012, z);
    f.rotation.y = -a + Math.PI; f.scale.setScalar(1.7); scene.add(f); feet.push(f);
    const r = new THREE.Mesh(new THREE.RingGeometry(.2, .23, 48), ringMat()); r.rotation.x = -Math.PI / 2; r.position.set(x, .006, z); scene.add(r); rings.push(r); }
  const glow = new THREE.Mesh(new THREE.CircleGeometry(3.5, 96), new THREE.MeshBasicMaterial({color: 0xFFB347, transparent: true, opacity: 0, depthWrite: false}));
  glow.rotation.x = -Math.PI / 2; glow.position.y = .004; scene.add(glow);
  const ease = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, cl = (x) => Math.max(0, Math.min(1, x));
  function draw(t) {
    const V = window.STEPS3D; if (!V || t < V.a - .05 || t > V.b + .05) return;
    flames.forEach((m, i) => { const s = 1 + .12 * Math.sin(t * 7 + i * 1.7); m.scale.set(1, s, 1); m.position.y = .6 + .03 * Math.sin(t * 5 + i); });
    fireLight.intensity = 1.0 + .15 * Math.sin(t * 9);
    feet.forEach((f, i) => { const k = cl((t - V.steps[i]) / .8), e = ease(k);         // slow press-in: 0.8 s per footprint
      f.userData.mat.opacity = e; f.position.y = .012 + (1 - e) * .25;
      const rk = cl((t - V.steps[i]) / 1.6); rings[i].material.opacity = (1 - rk) * .8 * (k > 0 ? 1 : 0); rings[i].scale.setScalar(1 + rk * 1.6); });
    const g = ease(cl((t - V.glow) / 1.4));
    feet[N - 1].userData.mat.color.setHex(g > .02 ? 0xE8A317 : 0xC7362B); feet[N - 1].userData.mat.emissive.setHex(0x000000).lerp(new THREE.Color(0x7A4A00), g);
    glow.material.opacity = .12 * g; fireLight.intensity += .5 * g;
    const u = ease(cl((t - V.a) / Math.max(2, (V.b - V.a) * .7)));
    cam.position.set(0, 8.4 - 2.0 * u, 6.2 + .8 * u); cam.lookAt(0, 0, .55);
    R.render(scene, cam);
  }
  window.addEventListener('hf-seek', e => draw(e.detail.time)); window.STEPS3D_DRAW = draw; ready();
})();
