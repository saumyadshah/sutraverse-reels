// OTLO · "The guests and the flowers" · a 3D Ahmedabad-style divided road (Three.js r149, deterministic: drawn from timeline time in hf-seek).
// Illustration of the idea, not a survey of one real road. Two shots share one scene:
//   day:  the bare divider; pots land and flowers open in five waves as the camera drives on (one wave per named road).
//   dusk: lamps on; the guests' black cars leave for the horizon, then one scooter rides on through the same flowers.
// window.ROAD3D = {day:{a,b,waves:[5 secs]}, dusk:{a,b,leave:sec,ride:sec}} is set by BUILD.
(function () {
  THREE.ColorManagement.legacyMode = false; if ('enabled' in THREE.ColorManagement) THREE.ColorManagement.enabled = true;
  let seed = 795; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const cl = x => Math.max(0, Math.min(1, x)), io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const io2 = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2, o3 = x => 1 - Math.pow(1 - x, 3);
  const back = x => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const std = (color, o = {}) => new THREE.MeshStandardMaterial({color, roughness: .85, metalness: 0, ...o});
  const LEN = 190, scene = new THREE.Scene();
  const box = (w, h, d, m, x, y, z, p = scene, sh = true) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = sh; b.receiveShadow = true; p.add(b); return b; };
  // ground, two carriageways, divider, footpaths
  box(160, .1, LEN + 80, std(0x8A7A5E), 0, -.16, -LEN / 2, scene, false);
  const asphalt = std(0x3B3A40, {roughness: .95});
  box(7.2, .1, LEN + 60, asphalt, -4.7, -.05, -LEN / 2, scene, false); box(7.2, .1, LEN + 60, asphalt, 4.7, -.05, -LEN / 2, scene, false);
  box(2.2, .34, LEN + 60, std(0x9E8E72), 0, .1, -LEN / 2, scene, false);
  const soil = std(0x5B4330); box(1.7, .06, LEN + 60, soil, 0, .28, -LEN / 2, scene, false);
  [-1, 1].forEach(s => box(3.4, .26, LEN + 60, std(0xC9B48C), s * 10.1, .06, -LEN / 2, scene, false));
  // kerb stripes (black and yellow, as on Indian dividers) and lane dashes: instanced
  const inst = (geo, mat, n, sh = false) => { const m = new THREE.InstancedMesh(geo, mat, n); m.castShadow = sh; m.receiveShadow = true; m.frustumCulled = false; scene.add(m); return m; };
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S = new THREE.Vector3(), Eu = new THREE.Euler(), C = new THREE.Color();
  const put = (m, i, x, y, z, sx = 1, sy = sx, sz = sx, ry = 0, rx = 0) => { Eu.set(rx, ry, 0); Q.setFromEuler(Eu); m.setMatrixAt(i, M.compose(V.set(x, y, z), Q, S.set(sx, sy, sz))); };
  const nk = 2 * 220, kerb = inst(new THREE.BoxGeometry(.07, .3, 1), std(0xffffff), nk);
  for (let i = 0; i < nk; i++) { const s = i % 2 ? 1 : -1, k = i >> 1; put(kerb, i, s * 1.13, .12, 12 - k); kerb.setColorAt(i, C.setHex(k % 2 ? 0x1D1B20 : 0xE8B52A)); }
  const nd = 2 * 60, dash = inst(new THREE.BoxGeometry(.14, .012, 1.9), std(0xEDE6D6), nd);
  for (let i = 0; i < nd; i++) put(dash, i, (i % 2 ? 1 : -1) * 4.7, .008, 10 - (i >> 1) * 3.8);
  // buildings with lit windows (window colour is animated for dusk)
  const wins = [], pal = [0xD9C4A0, 0xB98B62, 0xCFB9A0, 0xA7A9B4, 0xE2D3B8, 0xB5705A, 0x8F9BAA];
  for (const s of [-1, 1]) { let z = 10; while (z > -LEN) { const w = 7 + rnd() * 6, h = 7 + rnd() * 15, d = 8 + rnd() * 5, x = s * (17.5 + w / 2 + rnd() * 2.5), zc = z - d / 2;
    box(w, h, d, std(pal[Math.floor(rnd() * pal.length)]), x, h / 2, zc); box(w + .4, .35, d + .4, std(0xEFE3CC), x, h + .15, zc);
    if (rnd() > .4) box(1.3, 1.5, 1.3, std(0x26252B), x + (rnd() - .5) * w * .5, h + 1, zc);
    const fl = Math.floor((h - 2) / 2.1), cols = Math.max(2, Math.floor(d / 2));
    for (let f = 0; f < fl; f++) for (let c = 0; c < cols; c++) wins.push([x - s * (w / 2 + .03), 2.5 + f * 2.1, zc - d / 2 + (c + .5) * d / cols, rnd()]);
    // shopfront awning
    box(1.5, .16, d * .9, std([0xC7362B, 0xE8A317, 0x2BB3A6, 0x1B2A4A][Math.floor(rnd() * 4)]), x - s * (w / 2 + .7), 2, zc);
    z -= d + 1 + rnd() * 2.5; } }
  const winM = [0, 1].map(() => new THREE.MeshStandardMaterial({color: 0x32404E, roughness: .25, metalness: .2, emissive: 0xFFC56B, emissiveIntensity: 0}));
  [0, 1].forEach(k => { const L = wins.filter(w => (w[3] > .45) === !!k), m = inst(new THREE.BoxGeometry(.06, 1.15, .95), winM[k], L.length); L.forEach((w, i) => put(m, i, w[0], w[1], w[2])); });
  // trees on the footpaths
  const nt = 44, trunk = inst(new THREE.CylinderGeometry(.12, .18, 2.6, 7), std(0x6A4C33), nt, true), crown = inst(new THREE.IcosahedronGeometry(1, 1), std(0x55803A, {flatShading: true}), nt * 3, true);
  for (let i = 0; i < nt; i++) { const s = i % 2 ? 1 : -1, z = 4 - (i >> 1) * 8.4 + rnd() * 2, x = s * (11.1 + rnd() * .4), k = .85 + rnd() * .4; put(trunk, i, x, 1.3, z);
    [[0, 3.2, 0, 1.5], [.8, 2.8, .5, 1.05], [-.7, 2.9, -.5, 1.1]].forEach((c, j) => { put(crown, i * 3 + j, x + c[0] * k, c[1] * k + .2, z + c[2] * k, c[3] * k, c[3] * k * .85, c[3] * k, rnd() * 6); crown.setColorAt(i * 3 + j, C.setHex([0x4F7A35, 0x6A9444, 0x3E6A31][j])); }); }
  // lamp posts on the divider, double arm
  const gc = document.createElement('canvas'); gc.width = gc.height = 128; const gx = gc.getContext('2d'), gr = gx.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,244,214,1)'); gr.addColorStop(.22, 'rgba(255,206,120,.7)'); gr.addColorStop(1, 'rgba(232,163,23,0)'); gx.fillStyle = gr; gx.fillRect(0, 0, 128, 128); const gt = new THREE.CanvasTexture(gc);
  const glow = (s, c = 0xffffff, p = scene) => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: gt, color: c, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending})); sp.scale.set(s, s, 1); p.add(sp); return sp; };
  const lamps = [], pools = [], metal = std(0x4A4A52, {metalness: .5, roughness: .45});
  const poolT = gt; for (let z = -6; z > -LEN; z -= 14) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.07, .11, 7, 8), metal); p.position.set(0, 3.7, z); p.castShadow = true; scene.add(p); box(3.6, .09, .12, metal, 0, 7.1, z);
    [-1, 1].forEach(s => { box(.7, .1, .28, std(0xF4EAD7), s * 1.8, 7.04, z); const g = glow(1.7, 0xFFD08A); g.position.set(s * 1.8, 6.95, z); lamps.push(g);
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(7.5, 9), new THREE.MeshBasicMaterial({map: poolT, color: 0xFFC67A, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending})); pl.rotation.x = -Math.PI / 2; pl.position.set(s * 4.2, .03, z); scene.add(pl); pools.push(pl); }); }
  // pots: terracotta + foliage + a dome of blossoms. Divider (dense) and both footpath edges.
  const pots = []; for (let z = 4; z > -LEN + 20; z -= 1.45) pots.push([0, .3, z + (rnd() - .5) * .1, 1.15]);
  for (let z = 4; z > -LEN + 20; z -= 2.9) [-1, 1].forEach(s => pots.push([s * 8.95, .19, z + (rnd() - .5) * .2, .92]));
  const np = pots.length, FL = 30, potM = inst(new THREE.CylinderGeometry(.42, .29, .62, 14), std(0xB4532F), np, true), rim = inst(new THREE.CylinderGeometry(.47, .47, .12, 14), std(0xC96A40), np),
    leaf = inst(new THREE.IcosahedronGeometry(.52, 1), std(0x3F7032, {flatShading: true}), np, true), flo = inst(new THREE.IcosahedronGeometry(.115, 1), std(0xffffff, {roughness: .65}), np * FL);
  const fc = [[0xC2185B, 0xE0407F, 0xF28AB2], [0xE8A317, 0xFFC53A, 0xF28A1E], [0xF7F0E4, 0xFFFFFF, 0xF3D9E6], [0xC7362B, 0xE5533D, 0xFF7A52], [0x7A3FA0, 0x9D62C4, 0xC79BE0]];
  const FP = []; for (let j = 0; j < FL; j++) { const u = j / FL, th = Math.acos(1 - u * .95), ph = j * 2.399963; FP.push([Math.sin(th) * Math.cos(ph) * .56, Math.cos(th) * .5, Math.sin(th) * Math.sin(ph) * .56]); }
  pots.forEach((p, i) => { p.f = fc[(Math.floor(-p[2] / 5.8) + (p[0] ? (p[0] > 0 ? 1 : 3) : 0) + 50) % 5]; p.r = rnd(); for (let j = 0; j < FL; j++) flo.setColorAt(i * FL + j, C.setHex(p.f[j % 3])); });
  function setPots(fn) { pots.forEach((p, i) => { const k = fn(p), d = cl(k / .5), b = cl((k - .45) / .55), s = p[3], y = p[1] + (d < 1 ? (1 - d * d) * 5 : 0), on = k > 0 ? 1 : 1e-4;
      const sq = d >= 1 ? 1 - .12 * Math.sin(cl((k - .5) / .25) * Math.PI) : 1;
      put(potM, i, p[0], y + .31 * s, p[2], s * on, s * on * sq, s * on); put(rim, i, p[0], y + .62 * s, p[2], s * on, s * on, s * on);
      const g = b > 0 ? back(b) : 1e-4, lf = Math.max(1e-4, (.35 + .65 * g) * on * (d >= 1 ? 1 : .6)); put(leaf, i, p[0], y + .82 * s, p[2], s * lf, s * lf * .8, s * lf, p.r * 6);
      for (let j = 0; j < FL; j++) { const q = FP[j], fb = Math.max(1e-4, back(cl(b * 1.7 - j / FL * .7))); put(flo, i * FL + j, p[0] + q[0] * s * g, y + (.86 + q[1] * g) * s, p[2] + q[2] * s * g, fb * s * (.85 + ((j * 7) % 5) * .09), undefined, undefined, j); } });
    [potM, rim, leaf, flo].forEach(m => m.instanceMatrix.needsUpdate = true); }
  // vehicles (generic shapes, no brands)
  const wheel = (p, x, y, z, r, w = .24) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, w, 16), std(0x17161A)); m.rotation.z = Math.PI / 2; m.position.set(x, y, z); m.castShadow = true; p.add(m); const h = new THREE.Mesh(new THREE.CylinderGeometry(r * .5, r * .5, w + .02, 12), std(0x9A9AA2, {metalness: .6, roughness: .4})); h.rotation.z = Math.PI / 2; h.position.copy(m.position); p.add(h); };
  function car(col) { const g = new THREE.Group(), body = std(col, {roughness: .28, metalness: .45}), glass = std(0x1A2630, {roughness: .12, metalness: .5});
    box(1.95, .62, 4.5, body, 0, .72, 0, g); box(1.7, .62, 2.4, glass, 0, 1.3, .15, g); box(1.62, .08, 2.1, body, 0, 1.64, .15, g); box(1.97, .12, 4.52, std(0x2A2A30), 0, .46, 0, g);
    [-1, 1].forEach(s => { wheel(g, s * .88, .36, 1.4, .36); wheel(g, s * .88, .36, -1.4, .36); box(.42, .16, .05, new THREE.MeshBasicMaterial({color: 0xFF3B2A}), s * .68, .82, 2.27, g, false); const t = glow(1.1, 0xFF5040, g); t.position.set(s * .68, .82, 2.4); (g.tl = g.tl || []).push(t); });
    scene.add(g); return g; }
  function rick() { const g = new THREE.Group(), gn = std(0x2E7D3B, {roughness: .5}), ye = std(0xF0B323, {roughness: .5}); // CNG auto-rickshaw: green body, yellow hood
    box(1.35, .75, 2.3, gn, 0, .72, .1, g); box(1.38, .16, 2.2, ye, 0, 1.92, .2, g); box(1.36, .75, .1, ye, 0, 1.5, 1.25, g); [-1, 1].forEach(s => { box(.08, .9, .08, ye, s * .62, 1.45, -.75, g); wheel(g, s * .62, .3, .85, .3, .16); });
    box(.9, .5, .08, std(0x9FC3CF, {roughness: .1}), 0, 1.5, -.82, g); wheel(g, 0, .3, -1.05, .3, .16); box(.6, .22, .05, std(0x22222A), 0, 1.55, 1.31, g); scene.add(g); return g; }
  function scooter() { const g = new THREE.Group(), rd = std(0xE8A317, {roughness: .35}), skin = std(0x9A6A48), sh = std(0xF4EAD7), jn = std(0x1B2A4A);
    wheel(g, 0, .3, .62, .3, .14); wheel(g, 0, .3, -.66, .3, .14); box(.36, .42, .85, rd, 0, .62, .45, g); box(.32, .12, .8, std(0x2A2228), 0, .9, .4, g); box(.34, .1, .55, rd, 0, .42, -.15, g); const fr = box(.42, .75, .1, rd, 0, .75, -.5, g); fr.rotation.x = .18; box(.72, .07, .07, std(0x222226), 0, 1.16, -.52, g);
    const tor = new THREE.Mesh(new THREE.CylinderGeometry(.2, .24, .68, 12), sh); tor.position.set(0, 1.3, .28); tor.rotation.x = -.08; tor.castShadow = true; g.add(tor);
    const hel = new THREE.Mesh(new THREE.SphereGeometry(.21, 18, 14), std(0xC7362B, {roughness: .3})); hel.position.set(0, 1.84, .24); hel.castShadow = true; g.add(hel); const nk2 = new THREE.Mesh(new THREE.CylinderGeometry(.07, .08, .14, 8), skin); nk2.position.set(0, 1.66, .26); g.add(nk2);
    [-1, 1].forEach(s => { const a = box(.1, .1, .72, sh, s * .27, 1.33, -.12, g); a.rotation.x = .42; a.rotation.y = s * -.08; const l = box(.15, .15, .55, jn, s * .16, .95, .08, g); l.rotation.x = 0; const k = box(.13, .5, .13, jn, s * .16, .68, -.18, g); });
    box(.22, .1, .05, new THREE.MeshBasicMaterial({color: 0xFF3B2A}), 0, .78, .9, g, false); const t = glow(.9, 0xFF5040, g); t.position.set(0, .78, 1); g.tl = [t]; const hl = glow(1.5, 0xFFF0C8, g); hl.position.set(0, .95, -1.3); g.hl = hl; scene.add(g); return g; }
  const cars = [car(0x14141A), car(0x14141A), car(0x1B2030)], ricks = [rick(), rick()], dcar = [car(0xD8D8DC), car(0x8C2F2A)], sc = scooter();
  // sky dome + light
  const skyC = document.createElement('canvas'); skyC.width = 16; skyC.height = 512; const sx = skyC.getContext('2d');
  const skyTex = stops => { const g = sx.createLinearGradient(0, 0, 0, 512); stops.forEach(([o, c]) => g.addColorStop(o, c)); sx.fillStyle = g; sx.fillRect(0, 0, 16, 512); const c2 = document.createElement('canvas'); c2.width = 16; c2.height = 512; c2.getContext('2d').drawImage(skyC, 0, 0); const t = new THREE.CanvasTexture(c2); t.encoding = THREE.sRGBEncoding; return t; };
  const daySky = skyTex([[0, '#4F93C2'], [.2, '#9CC8DA'], [.36, '#F6DFB4'], [1, '#F3CF98']]), duskSky = skyTex([[0, '#171E42'], [.16, '#4A3566'], [.28, '#B4506A'], [.38, '#F4924E'], [1, '#F8B768']]);
  const hemi = new THREE.HemisphereLight(0xFFF1DA, 0x7A6A50, .8); scene.add(hemi); const sun = new THREE.DirectionalLight(0xFFE0AC, 1.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, {left: -26, right: 26, top: 40, bottom: -40, near: 1, far: 120}); sun.shadow.bias = -.0006; scene.add(sun, sun.target);
  const mk = id => { const c = document.getElementById(id); if (!c) return null; const r = new THREE.WebGLRenderer({canvas: c, antialias: true, preserveDrawingBuffer: true}); r.setPixelRatio(1); r.setSize(c.width, c.height, false);
    r.outputEncoding = THREE.sRGBEncoding; r.toneMapping = THREE.ACESFilmicToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; return {r, cam: new THREE.PerspectiveCamera(46, c.width / c.height, .1, 400)}; };
  const A = mk('roadDay'), B = mk('roadDusk');
  const veh = (list, on) => list.forEach(v => v.visible = on);
  const setLamps = k => { lamps.forEach(l => l.material.opacity = k); pools.forEach(p => p.material.opacity = k * .34); winM[0].emissiveIntensity = k * .08; winM[1].emissiveIntensity = k * 1.1; };
  function follow(z) { sun.position.set(-20, 34, z + 4); sun.target.position.set(0, 0, z - 12); }
  function day(t) { const D = window.ROAD3D.day; if (!A || t < D.a - .05 || t > D.b + .05) return;
    scene.background = daySky; scene.fog = new THREE.Fog(0xF6DFB4, 50, 170); hemi.intensity = 1.15; hemi.color.setHex(0xFFF1DA); sun.intensity = 2.5; sun.color.setHex(0xFFE0AC); A.r.toneMappingExposure = 1.05; setLamps(0);
    const u = cl((t - D.a) / (D.b - D.a)), W = D.waves, dist = 92;                       // the camera drives at a steady pace; a wave opens ahead of it on each road's name
    const cz = 9 - dist * (u * .82 + .18 * io2(u)); const seg = dist / 5;
    setPots(p => { const i = Math.max(0, Math.min(4, Math.floor((4 - p[2] - 6) / seg))), far = cl(((4 - p[2] - 6) - i * seg) / seg), last = (4 - p[2] - 6) > dist; if (last) return cl((t - W[4] - .4 - ((4 - p[2] - 6) - dist) / 60) / .9);
      return cl((t - W[i] - far * .55 - p.r * .12) / .9); });
    veh(cars, false); sc.visible = false; veh(dcar, true); veh(ricks, true); const s = t - D.a;
    dcar[0].position.set(-6.6, 0, -14 - s * 12.4); dcar[1].position.set(5.9, 0, -150 + s * 15); dcar[1].rotation.y = Math.PI; ricks[0].position.set(-4.9, 0, -4 - s * 12.2); ricks[1].position.set(3.1, 0, -100 + s * 9); ricks[1].rotation.y = Math.PI;
    dcar.forEach(c => c.tl.forEach(g => g.material.opacity = 0)); follow(cz);
    A.cam.position.set(-3.3 + .7 * io2(u), 3.5 - .5 * Math.sin(u * Math.PI), cz); A.cam.lookAt(-.9, 1.25, cz - 13); A.r.render(scene, A.cam); }
  function dusk(t) { const D = window.ROAD3D.dusk; if (!B || t < D.a - .05 || t > D.b + .05) return;
    scene.background = duskSky; scene.fog = new THREE.Fog(0xE07E58, 45, 190); hemi.intensity = 1.0; hemi.color.setHex(0xE8A6B4); sun.intensity = 1.3; sun.color.setHex(0xFF9A5C); B.r.toneMappingExposure = 1.15; setLamps(.9);
    setPots(() => 1); veh(dcar, false); veh(ricks, true); veh(cars, true); sc.visible = true;
    ricks[0].position.set(5.9, 0, -70 + (t - D.a) * 5); ricks[0].rotation.y = Math.PI; ricks[1].position.set(5.6, 0, -105 + (t - D.a) * 5); ricks[1].rotation.y = Math.PI;
    const l = Math.max(0, t - D.leave); cars.forEach((c, i) => { c.position.set(-4.6 + (i === 1 ? -1.1 : 0), 0, -9.5 - i * 7.5 - 3.2 * l * l - 2 * l); c.visible = c.position.z > -165; c.tl.forEach(g => g.material.opacity = .8); });
    const r = t - D.ride, z = 12 - 9.0 * Math.max(0, r) + Math.max(0, r - 1.7) * 5.6; sc.position.set(-3.0 - .35 * Math.sin(Math.max(0, r) * .9), 0, z); sc.rotation.z = .05 * Math.sin(r * 1.4); sc.visible = r > -.1; sc.tl[0].material.opacity = .9; sc.hl.material.opacity = .55;
    const u = cl((t - D.a) / (D.b - D.a)), f = io2(cl((r + .2) / 2.6)), cz = 8 - 2.2 * u - 2.2 * f - Math.max(0, r - 1.7) * 2.6; follow(cz);
    B.cam.position.set(-4.4 + .5 * f, 3.6 - 1.2 * f, cz); B.cam.lookAt(-2.4 + .3 * f, 1.6, cz - 12); B.r.render(scene, B.cam); }
  const draw = t => { if (!window.ROAD3D) return; day(t); dusk(t); };
  window.addEventListener('hf-seek', e => draw(e.detail.time)); window.ROAD3D_DRAW = draw;
})();
