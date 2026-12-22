// OTLO · Solstice vs Uttarayan · the top that becomes the Earth (Three.js r149, deterministic: drawn from timeline time on hf-seek).
// One shot (line s4): a wooden bhamardo spins on its tip and its axis leans and circles (precession); it match-cuts into the Earth,
// tilted 23.4 degrees, spinning, whose axis draws the same slow circle among the stars (haldi trail = the precession circle).
// window.EARTH3D = {a, b, morph, slow} is set by BUILD before the first seek. Texture img/earth.jpg (NASA, public domain) if present.
(function () {
  const C = document.getElementById('topEarth'); if (!C) return;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  let ready; window.__hf.buildReady.earth3d = new Promise(r => ready = r);
  const R = new THREE.WebGLRenderer({canvas: C, antialias: true, alpha: true, preserveDrawingBuffer: true}); R.setPixelRatio(1);
  R.setSize(C.width, C.height, false); R.setClearColor(0x000000, 0);
  const cam = new THREE.PerspectiveCamera(34, C.width / C.height, .05, 80);
  const scene = new THREE.Scene();
  let seed = 2026; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  // stars
  const sp = []; for (let i = 0; i < 900; i++) { const u = rnd() * 2 - 1, th = rnd() * Math.PI * 2, r = 22 + rnd() * 8, s = Math.sqrt(1 - u * u); sp.push(Math.cos(th) * s * r, u * r, Math.sin(th) * s * r); }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
  const stars = new THREE.Points(sg, new THREE.PointsMaterial({color: 0xF4EAD7, size: .07, transparent: true, opacity: 0, depthWrite: false})); scene.add(stars);
  // lights
  scene.add(new THREE.HemisphereLight(0xFFF1DA, 0x2A2030, .55));
  const key = new THREE.DirectionalLight(0xFFE2B0, 1.25); key.position.set(-4, 3, 5); scene.add(key);
  const rim = new THREE.DirectionalLight(0xE8A317, .6); rim.position.set(4, 2, -4); scene.add(rim);

  // ---- the top (bhamardo): lathe body with painted bands, a steel tip, a short stem
  const prof = [[0, 0], [.06, .05], [.28, .32], [.62, .62], [.84, .86], [.9, .98], [.86, 1.1], [.66, 1.22], [.3, 1.3], [.16, 1.32], [.14, 1.62], [.1, 1.68], [0, 1.69]].map(p => new THREE.Vector2(p[0], p[1]));
  const tc = document.createElement('canvas'); tc.width = 64; tc.height = 512; const tx = tc.getContext('2d');
  const bands = [['#5A3A22', 0], ['#B8862B', .18], ['#C7362B', .40], ['#F4EAD7', .50], ['#1B2A4A', .55], ['#E8A317', .63], ['#C7362B', .72], ['#8C5A30', .80], ['#5A3A22', 1]];
  for (let i = 0; i < bands.length - 1; i++) { tx.fillStyle = bands[i][0]; tx.fillRect(0, (1 - bands[i + 1][1]) * 512, 64, (bands[i + 1][1] - bands[i][1]) * 512); }
  for (let y = 0; y < 512; y += 3) { tx.fillStyle = `rgba(40,20,10,${.05 + .05 * Math.sin(y * .7)})`; tx.fillRect(0, y, 64, 1); }   // wood grain
  const ttex = new THREE.CanvasTexture(tc);
  const topMat = new THREE.MeshStandardMaterial({map: ttex, roughness: .5, metalness: .05, transparent: true});
  const top = new THREE.Group(); const body = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), topMat); body.position.y = .08; top.add(body);
  const tip = new THREE.Mesh(new THREE.ConeGeometry(.05, .12, 16), new THREE.MeshStandardMaterial({color: 0xB9B4AA, metalness: .8, roughness: .3, transparent: true}));
  tip.rotation.x = Math.PI; tip.position.y = .06; top.add(tip);
  const pivotTop = new THREE.Group(); pivotTop.add(top); scene.add(pivotTop);
  // floor shadow for the top
  const shc = document.createElement('canvas'); shc.width = shc.height = 128; const shx = shc.getContext('2d');
  const sgr = shx.createRadialGradient(64, 64, 0, 64, 64, 64); sgr.addColorStop(0, 'rgba(0,0,0,.6)'); sgr.addColorStop(1, 'rgba(0,0,0,0)'); shx.fillStyle = sgr; shx.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.2), new THREE.MeshBasicMaterial({map: new THREE.CanvasTexture(shc), transparent: true, depthWrite: false}));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = .001; scene.add(shadow);

  // ---- the Earth: textured sphere (or a drawn ocean + graticule fallback), atmosphere glow, axis rod, pole star
  const eMat = new THREE.MeshStandardMaterial({color: 0xffffff, roughness: .85, metalness: 0, transparent: true});
  const fallback = () => { const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 0, 512); g.addColorStop(0, '#DDE6EA'); g.addColorStop(.12, '#1D5A78'); g.addColorStop(.88, '#1D5A78'); g.addColorStop(1, '#DDE6EA'); x.fillStyle = g; x.fillRect(0, 0, 1024, 512);
    x.strokeStyle = 'rgba(244,234,215,.25)'; for (let i = 0; i <= 24; i++) { x.beginPath(); x.moveTo(i * 1024 / 24, 0); x.lineTo(i * 1024 / 24, 512); x.stroke(); }
    for (let j = 1; j < 12; j++) { x.beginPath(); x.moveTo(0, j * 512 / 12); x.lineTo(1024, j * 512 / 12); x.stroke(); }
    return new THREE.CanvasTexture(c); };
  const earth = new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64), eMat);
  const ag = document.createElement('canvas'); ag.width = ag.height = 256; const ax = ag.getContext('2d');
  const agr = ax.createRadialGradient(128, 128, 80, 128, 128, 128); agr.addColorStop(0, 'rgba(120,190,255,0)'); agr.addColorStop(.12, 'rgba(120,190,255,.55)'); agr.addColorStop(1, 'rgba(120,190,255,0)');
  ax.fillStyle = agr; ax.fillRect(0, 0, 256, 256);
  const atm = new THREE.Sprite(new THREE.SpriteMaterial({map: new THREE.CanvasTexture(ag), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0})); atm.scale.set(3.05, 3.05, 1);
  const axisMat = new THREE.MeshBasicMaterial({color: 0xE8A317, transparent: true, opacity: 0});
  const rod = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, 3.4, 12), axisMat);
  const gc = document.createElement('canvas'); gc.width = gc.height = 128; const gx = gc.getContext('2d');
  const grd = gx.createRadialGradient(64, 64, 0, 64, 64, 64); grd.addColorStop(0, 'rgba(255,245,210,1)'); grd.addColorStop(.25, 'rgba(255,200,110,.8)'); grd.addColorStop(1, 'rgba(232,163,23,0)');
  gx.fillStyle = grd; gx.fillRect(0, 0, 128, 128); const glowTex = new THREE.CanvasTexture(gc);
  const star = new THREE.Sprite(new THREE.SpriteMaterial({map: glowTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0})); star.scale.set(.42, .42, 1);
  const spinE = new THREE.Group(); spinE.add(earth);                     // spins about its own axis
  const tiltE = new THREE.Group(); tiltE.add(spinE); tiltE.add(rod);     // carries the tilt
  const pivotE = new THREE.Group(); pivotE.add(tiltE); scene.add(pivotE); scene.add(atm); scene.add(star);
  // precession trail: the circle the axis tip draws (drawn up to the current angle)
  const TR = 180, trPos = new Float32Array((TR + 1) * 3), trG = new THREE.BufferGeometry(); trG.setAttribute('position', new THREE.BufferAttribute(trPos, 3));
  const trail = new THREE.Line(trG, new THREE.LineBasicMaterial({color: 0xE8A317, transparent: true, opacity: 0})); scene.add(trail);
  const trailTop = new THREE.Line(trG.clone(), new THREE.LineBasicMaterial({color: 0xE8A317, transparent: true, opacity: 0})); scene.add(trailTop);

  const cl = x => Math.max(0, Math.min(1, x)), ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const axisDir = (tilt, az) => new THREE.Vector3(Math.sin(tilt) * Math.cos(az), Math.cos(tilt), Math.sin(tilt) * Math.sin(az));
  const setTrail = (geo, tilt, az0, az1, len, y0) => { const p = geo.attributes.position.array; for (let i = 0; i <= TR; i++) { const a = az0 + (az1 - az0) * i / TR, v = axisDir(tilt, a).multiplyScalar(len);
      p[i * 3] = v.x; p[i * 3 + 1] = v.y + y0; p[i * 3 + 2] = v.z; } geo.attributes.position.needsUpdate = true; };
  // orient a group so its local +Y points along dir
  const up = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion();
  const point = (g, dir) => { q.setFromUnitVectors(up, dir.clone().normalize()); g.quaternion.copy(q); };

  function draw(t) {
    const E = window.EARTH3D; if (!E || t < E.a - .05 || t > E.b + .05) return;
    const k = cl((t - E.a) / (E.b - E.a)), m = cl((t - E.morph) / .55);          // m: top -> Earth
    // the top: spins fast, leans 22 degrees, the lean circles (precession), then shrinks into a point of light
    const tAz = 1.1 + (t - E.a) * 2.2, tTilt = .38;
    const dT = axisDir(tTilt, tAz); point(pivotTop, dT); top.rotation.y = (t - E.a) * 26;
    pivotTop.position.y = 0; const ts = 1 - ease(m) * .85; pivotTop.scale.setScalar(ts);
    topMat.opacity = 1 - cl(m * 1.6); tip.material.opacity = topMat.opacity; shadow.material.opacity = (1 - m) * .9; pivotTop.visible = m < .99;
    setTrail(trailTop.geometry, tTilt, 1.1, tAz, 1.62 * ts, 0); trailTop.material.opacity = (1 - cl(m * 2)) * cl((t - E.a - .4) / .5) * .9;
    // the Earth: 23.4 degree tilt, daily spin, slow precession of the axis; trail = the precession circle
    const eTilt = 23.44 * Math.PI / 180, ez = ease(m), eAz = 1.1 + Math.max(0, t - E.morph) * (E.slow || 1.15);
    pivotE.position.y = .9; tiltE.position.set(0, 0, 0); const es = .25 + .75 * ez; pivotE.scale.setScalar(es);
    point(tiltE, axisDir(eTilt, eAz)); spinE.rotation.y = (t - E.a) * 1.6;
    eMat.opacity = cl(m * 1.4); axisMat.opacity = cl((m - .3) / .4); atm.material.opacity = cl(m) * .85; atm.position.copy(pivotE.position); atm.scale.setScalar(3.05 * es);
    const tipV = axisDir(eTilt, eAz).multiplyScalar(1.7 * es); star.position.set(tipV.x, tipV.y + .9, tipV.z); star.material.opacity = cl((m - .5) / .3);
    setTrail(trail.geometry, eTilt, 1.1, eAz, 1.7 * es, .9); trail.material.opacity = cl((m - .55) / .3);
    stars.material.opacity = .25 + .55 * cl(m);
    // camera: low over the floor looking at the top, rising and pulling back to frame the Earth among the stars (one move, with a reason)
    const u = ease(k), cr = 4.6 + 1.6 * ez, ca = -.35 + .5 * u;
    cam.position.set(Math.sin(ca) * cr, 1.5 + 1.3 * ez, Math.cos(ca) * cr); cam.lookAt(0, .75 + .25 * ez, 0);
    R.render(scene, cam);
  }
  const go = () => { window.addEventListener('hf-seek', e => draw(e.detail.time)); window.EARTH3D_DRAW = draw; ready(); };
  const img = new Image(); img.onload = () => { const t = new THREE.Texture(img); t.needsUpdate = true; if ('colorSpace' in t) t.colorSpace = 'srgb'; else t.encoding = THREE.sRGBEncoding; eMat.map = t; eMat.needsUpdate = true; go(); };
  img.onerror = () => { eMat.map = fallback(); eMat.needsUpdate = true; go(); };
  img.src = 'img/earth.jpg';
})();
