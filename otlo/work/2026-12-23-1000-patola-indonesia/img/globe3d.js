// OTLO · Patola's sea route · Patan to Java on a 3D Earth (Three.js r149, deterministic: drawn from timeline time on hf-seek).
// One shot (line s2): the Earth (NASA Blue Marble texture, img/earth.jpg) faces Gujarat with a kumkum pin on Patan; a gold sea route
// draws from Gujarat's coast round India's tip to Java while the camera travels with the route's head; a small light (the ship)
// leads it. No text in 3D (place names are HTML). window.GLOBE3D = {a, b, route:[r0, r1]} is set by BUILD before the first seek.
(function () {
  const C = document.getElementById('globe'); if (!C) return;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  let ready; window.__hf.buildReady.globe3d = new Promise(r => ready = r);
  const R = new THREE.WebGLRenderer({canvas: C, antialias: true, alpha: true, preserveDrawingBuffer: true}); R.setPixelRatio(1);
  R.setSize(C.width, C.height, false); R.setClearColor(0x000000, 0); R.outputEncoding = THREE.sRGBEncoding;
  const cam = new THREE.PerspectiveCamera(30, C.width / C.height, .05, 80);
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xFFF1DA, 0x101830, .9));
  const key = new THREE.DirectionalLight(0xFFE6C0, .9); key.position.set(-2, 3, 5); scene.add(key);
  let seed = 23; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const sp = []; for (let i = 0; i < 700; i++) { const u = rnd() * 2 - 1, th = rnd() * Math.PI * 2, r = 25 + rnd() * 6, s = Math.sqrt(1 - u * u); sp.push(Math.cos(th) * s * r, u * r, Math.sin(th) * s * r); }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
  scene.add(new THREE.Points(sg, new THREE.PointsMaterial({color: 0xF4EAD7, size: .06, transparent: true, opacity: .55, depthWrite: false})));
  const RAD = 2;
  const eMat = new THREE.MeshStandardMaterial({color: 0xFFFFFF, roughness: .85, metalness: 0});
  const earth = new THREE.Mesh(new THREE.SphereGeometry(RAD, 96, 64), eMat); scene.add(earth);
  const atm = new THREE.Mesh(new THREE.SphereGeometry(RAD * 1.04, 64, 48), new THREE.MeshBasicMaterial({color: 0xE8A317, transparent: true, opacity: .10, side: THREE.BackSide})); scene.add(atm);
  const ll = (lat, lon, r = RAD) => { const p = (90 - lat) * Math.PI / 180, t = (lon + 180) * Math.PI / 180;
    return new THREE.Vector3(-r * Math.sin(p) * Math.cos(t), r * Math.cos(p), r * Math.sin(p) * Math.sin(t)); };
  // sea route waypoints (approximate, by sea): Gujarat coast -> off Kerala -> south of Sri Lanka -> across the Bay -> Strait of Malacca -> Java
  const WP = [[22.3, 69.0], [15, 72.5], [8.5, 76], [5.5, 80.5], [6, 88], [6, 95], [3, 100], [-1, 104.5], [-5.5, 107.5], [-6.6, 110.6]];
  const pts = []; for (let k = 0; k < WP.length - 1; k++) for (let s = 0; s < 24; s++) {
    const a = ll(WP[k][0], WP[k][1]).normalize(), b = ll(WP[k + 1][0], WP[k + 1][1]).normalize(), u = s / 24;
    pts.push(a.clone().lerp(b, u).normalize().multiplyScalar(RAD * 1.012)); }
  pts.push(ll(WP[WP.length - 1][0], WP[WP.length - 1][1], RAD * 1.012));
  const rg = new THREE.BufferGeometry().setFromPoints(pts);
  const route = new THREE.Line(rg, new THREE.LineBasicMaterial({color: 0xFFC75A, transparent: true, opacity: 1})); scene.add(route);
  const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 400, .012, 8, false), new THREE.MeshBasicMaterial({color: 0xFFC75A}));
  scene.add(tube);
  const ship = new THREE.Mesh(new THREE.SphereGeometry(.045, 16, 12), new THREE.MeshBasicMaterial({color: 0xFFF3D0})); scene.add(ship);
  const glow = new THREE.Mesh(new THREE.SphereGeometry(.1, 16, 12), new THREE.MeshBasicMaterial({color: 0xFFC75A, transparent: true, opacity: .35, depthWrite: false})); scene.add(glow);
  const pin = (lat, lon, col) => { const m = new THREE.Mesh(new THREE.SphereGeometry(.05, 16, 12), new THREE.MeshBasicMaterial({color: col})); m.position.copy(ll(lat, lon, RAD * 1.015)); scene.add(m); return m; };
  const pPatan = pin(23.85, 72.12, 0xC7362B), pJava = pin(-7.8, 110.36, 0xC7362B);
  const ease = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, cl = (x) => Math.max(0, Math.min(1, x));
  const N = pts.length, idx = tube.geometry.index ? tube.geometry.index.count : 0;
  function draw(t) {
    const V = window.GLOBE3D; if (!V || t < V.a - .05 || t > V.b + .05) return;
    const [r0, r1] = V.route, k = ease(cl((t - r0) / (r1 - r0)));
    const n = Math.max(2, Math.round(k * (N - 1)) + 1); route.geometry.setDrawRange(0, n);
    tube.geometry.setDrawRange(0, Math.floor(idx * k / 6) * 6);
    const head = pts[Math.min(N - 1, n - 1)]; ship.position.copy(head); glow.position.copy(head);
    ship.visible = glow.visible = k > .01; glow.scale.setScalar(1 + .25 * Math.sin(t * 6));
    pJava.visible = k > .97;
    // camera: starts over Gujarat, then follows the route's head (one move, with the voice), slightly pulled back at the end
    const start = ll(22, 73).normalize(), end = ll(-2, 100).normalize();
    const dir = start.clone().lerp(end, ease(cl((t - r0 + .2) / (r1 - r0 + .4)))).normalize();
    const zoom = 1 - ease(cl((t - V.a) / .9));
    cam.position.copy(dir.multiplyScalar(8.6 + 2.6 * zoom)); cam.up.set(0, 1, 0); cam.lookAt(0, 0, 0);
    earth.rotation.y = 0; R.render(scene, cam);
  }
  const go = () => { window.addEventListener('hf-seek', e => draw(e.detail.time)); window.GLOBE3D_DRAW = draw; ready(); };
  const img = new Image(); img.onload = () => { const t = new THREE.Texture(img); t.needsUpdate = true; t.encoding = THREE.sRGBEncoding; eMat.map = t; eMat.needsUpdate = true; go(); };
  img.onerror = () => { eMat.color.setHex(0x2B4C6F); go(); }; img.src = 'img/earth.jpg';
})();
