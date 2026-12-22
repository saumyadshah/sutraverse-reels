// OTLO · Patan Patola · double ikat, explained in threads (Three.js r149, deterministic: drawn from timeline time on hf-seek).
// A 21 x 21 grid of silk threads. Every thread is already dyed in segments (the colour of each cell is decided before weaving).
// Shot 1 (s3): the lengthwise (warp) threads rise into place, then the crosswise (weft) threads slide in row by row and a
// patola diamond appears; one warp thread slips two cells and the diamond breaks (red), then it snaps back.
// Shot 2 (s4): the finished cloth turns over: the back carries the same pattern, because both thread sets carry the colour.
// No text, faces or logos in 3D. window.IKAT3D = {a, b, weft:[w0,w1], shift:[s0,s1], flip} is set by BUILD before the first seek.
(function () {
  const C = document.getElementById('ikat'); if (!C) return;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  let ready; window.__hf.buildReady.ikat3d = new Promise(r => ready = r);
  const R = new THREE.WebGLRenderer({canvas: C, antialias: true, alpha: true, preserveDrawingBuffer: true}); R.setPixelRatio(1);
  R.setSize(C.width, C.height, false); R.setClearColor(0x000000, 0); R.outputEncoding = THREE.sRGBEncoding;
  const cam = new THREE.PerspectiveCamera(30, C.width / C.height, .05, 60);
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xFFF3E0, 0x2A1420, .75));
  const key = new THREE.DirectionalLight(0xFFE6C0, 1.0); key.position.set(-3, 4, 6); scene.add(key);
  const back = new THREE.DirectionalLight(0xFFE6C0, .9); back.position.set(3, 2, -6); scene.add(back);
  const rim = new THREE.DirectionalLight(0xE8A317, .5); rim.position.set(5, -2, 2); scene.add(rim);

  const N = 21, S = .16, c = (N - 1) / 2;
  const PAL = {saf: 0xE8A317, ivo: 0xF4E6C8, grn: 0x2F6B3A, red: 0xB3122E, blk: 0x1E1014, wine: 0x7E0C22};
  const motif = (i, j) => { const d = Math.abs(i - c) + Math.abs(j - c);
    if (d <= 1) return PAL.saf; if (d === 2) return PAL.ivo; if (d === 3) return PAL.grn; if (d === 4) return PAL.ivo;
    if (d <= 6) return PAL.red; if (d === 7) return PAL.ivo; if (d === 8) return PAL.blk;
    const a = ((i + j) % 4 + 4) % 4, b = ((i - j) % 4 + 4) % 4; if (a === 0 && b === 0) return PAL.saf;
    if (a === 2 && b === 2) return PAL.ivo; return d % 2 ? PAL.red : PAL.wine; };
  const cloth = new THREE.Group(); scene.add(cloth);
  const mat = new THREE.MeshStandardMaterial({roughness: .5, metalness: .08});
  const warpG = new THREE.BoxGeometry(S * .6, S * 1.02, .05), weftG = new THREE.BoxGeometry(S * 1.02, S * .6, .05);
  const warp = new THREE.InstancedMesh(warpG, mat, N * N), weft = new THREE.InstancedMesh(weftG, mat.clone(), N * N);
  cloth.add(warp); cloth.add(weft);
  const col = new THREE.Color(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), SC = new THREE.Vector3();
  const over = (i, j) => ((i + j) % 2 === 0);              // plain weave: warp over on even cells, weft over on odd
  const zW = (i, j) => over(i, j) ? .028 : -.028;
  const SHIFT_J = 10;
  // colours never change except the slipped column (tinted toward red while broken)
  function paint(broken) {
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const k = i * N + j;
      let ci = i; if (j === SHIFT_J && broken > 0) ci = Math.min(N - 1, i + 3);   // the slipped thread shows the colours of two cells up
      col.setHex(motif(ci, j)); if (j === SHIFT_J && broken > 0) col.lerp(new THREE.Color(0xFF3030), .45 * broken);
      col.convertSRGBToLinear(); warp.setColorAt(k, col); col.setHex(motif(i, j)).convertSRGBToLinear(); weft.setColorAt(k, col); }
    warp.instanceColor.needsUpdate = true; weft.instanceColor.needsUpdate = true; }
  const ease = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, cl = (x) => Math.max(0, Math.min(1, x));
  let lastBroken = -1;
  function draw(t) {
    const V = window.IKAT3D; if (!V || t < V.a - .05 || t > V.b + .05) return;
    const kw = ease(cl((t - V.a) / .9));                                     // warp rises
    const [w0, w1] = V.weft, [s0, s1] = V.shift;
    const sh = ease(cl((t - s0) / .3)) * (1 - ease(cl((t - s1) / .3)));     // slip and snap back
    const broken = Math.round(sh * 10) / 10; if (broken !== lastBroken) { paint(broken > .5 ? 1 : 0); lastBroken = broken; }
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const k = i * N + j, x = (j - c) * S, y = (i - c) * S;
      // warp: each column rises from the bottom edge in a quick stagger
      const kr = cl(kw * 1.6 - j / N * .6), yy = y * kr + (-c * S) * (1 - kr) - (j === SHIFT_J ? sh * 3 * S : 0);
      P.set(x, yy, zW(i, j)); SC.set(1, Math.max(.001, kr), 1); M.compose(P, Q, SC); warp.setMatrixAt(k, M);
      // weft: row i slides in from the left during [w0, w1]
      const ti = w0 + (w1 - w0) * (i / N), kf = ease(cl((t - ti) / .45));
      P.set(x - (1 - kf) * 4.2, y, -zW(i, j)); SC.set(1, kf > .001 ? 1 : .001, 1); M.compose(P, Q, SC); weft.setMatrixAt(k, M);
    }
    warp.instanceMatrix.needsUpdate = true; weft.instanceMatrix.needsUpdate = true;
    // the cloth: a slight drape-tilt toward us, then one full turn over to show the back (same pattern)
    const kf = ease(cl((t - V.flip) / 1.2));
    cloth.rotation.set(-.32 + .14 * kw, kf * Math.PI + .18 * (1 - kw), 0);
    const u = ease(cl((t - V.a) / (V.b - V.a)));
    cam.position.set(0, -.2, 9.2 - 1.6 * u); cam.lookAt(0, 0, 0);
    R.render(scene, cam);
  }
  paint(0);
  window.addEventListener('hf-seek', e => draw(e.detail.time)); window.IKAT3D_DRAW = draw; ready();
})();
