// OTLO · "One day vs a whole run" · three custom Three.js shots (r186, deterministic: drawn from timeline time in hf-seek)
//   duel : two official posters ride up on towers of blocks (1 block = 5 crore): Laalo's whole run, then Avengers' one day
//   hall : a cinema. Three people. Each one tells another (light arcs) and the seats fill; later one seat is yours; the screen changes film
//   climb: Laalo's first 45 days, real daily India net (Sacnilk), the camera runs along them to day 31
// window.BO is set by BUILD.
import * as THREE from '../vendor/three.module.js';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => cl((t - a) / (b - a));
const o3 = x => 1 - Math.pow(1 - x, 3), io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, L = (a, b, k) => a + (b - a) * k;
const back = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const ld = new THREE.TextureLoader(), tex = async u => { const t = await ld.loadAsync(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
let seed = 11; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
function stage(sel, fov) { const host = document.querySelector(sel), w = host.clientWidth, h = host.clientHeight;
  const r = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true}); r.setPixelRatio(1); r.setSize(w, h, false); r.setClearColor(0, 0);
  r.outputColorSpace = THREE.SRGBColorSpace; Object.assign(r.domElement.style, {position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px'}); host.appendChild(r.domElement);
  return {r, scene: new THREE.Scene(), cam: new THREE.PerspectiveCamera(fov, w / h, .1, 120)}; }
function envTex(r, a = '#eaf6ff', b = '#4d6a78', c0 = '#0b0f14') { const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, a); gr.addColorStop(.45, b); gr.addColorStop(.58, c0); gr.addColorStop(1, '#050608'); g.fillStyle = gr; g.fillRect(0, 0, 512, 256);
  g.fillStyle = '#fff'; g.fillRect(60, 20, 70, 80); g.fillRect(330, 30, 90, 50); const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace;
  const p = new THREE.PMREMGenerator(r), e = p.fromEquirectangular(t).texture; p.dispose(); return e; }
const glowTex = (rgb) => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 4, 128, 128, 128);
  gr.addColorStop(0, `rgba(${rgb},.9)`); gr.addColorStop(.4, `rgba(${rgb},.3)`); gr.addColorStop(1, `rgba(${rgb},0)`); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); };
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), SC = new THREE.Vector3();
const rbox = (w, h, d, r, b = .03) => { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  const g = new THREE.ExtrudeGeometry(s, {depth: d, bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelSegments: 3, curveSegments: 8}); g.translate(0, 0, -d / 2); return g; };

async function duel() { const {scene, cam, r} = stage('#duel', 40); scene.environment = envTex(r); scene.environmentIntensity = .55;
  const T = await Promise.all(['img/avg_p.jpg', 'img/laalo_big.jpg'].map(tex));
  const W = 2, BH = .14, gap = .018;
  const mk = (t, x, n, col, ph) => { const g = new THREE.Group(); scene.add(g); const p = new THREE.Group(); g.add(p); g.position.x = x;
    const face = new THREE.Mesh(new THREE.PlaneGeometry(W, ph), new THREE.MeshBasicMaterial({map: t})); face.position.set(0, ph / 2 + .06, .1); p.add(face);
    const fr = new THREE.Mesh(new THREE.BoxGeometry(W + .12, ph + .12, .16), new THREE.MeshStandardMaterial({color: col, metalness: .8, roughness: .3})); fr.position.set(0, ph / 2 + .06, 0); p.add(fr);
    const full = Math.floor(n), m = new THREE.InstancedMesh(new THREE.BoxGeometry(W + .12, BH - gap, 1.1), new THREE.MeshStandardMaterial({color: col, metalness: .35, roughness: .32, emissive: col, emissiveIntensity: .05}), full + 1); for (let i = 0; i <= full; i++) m.setColorAt(i, new THREE.Color().setScalar(i % 2 ? .82 : 1));
    m.frustumCulled = false; const mir = new THREE.Group(); mir.scale.y = -1; const m2 = new THREE.InstancedMesh(m.geometry, m.material, full + 1); m2.instanceMatrix = m.instanceMatrix; m2.instanceColor = m.instanceColor; m2.frustumCulled = false; const p2 = new THREE.Group(); p2.add(face.clone(), fr.clone()); mir.add(m2, p2); g.add(mir);
    g.add(m); const glow = new THREE.Mesh(new THREE.PlaneGeometry(7, 7), new THREE.MeshBasicMaterial({map: glowTex(col === 0x35C46A ? '53,196,106' : '255,199,44'), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending})); glow.position.set(0, 1.8, -1.6); g.add(glow);
    return {g, p, p2, m, n, full, glow, mir}; };
  const A = mk(T[0], -1.17, 25, 0x35C46A, 2.967), B = mk(T[1], 1.17, 19.3, 0xF2B52A, 2.616);
  const fl = new THREE.Mesh(new THREE.CircleGeometry(14, 64), new THREE.MeshStandardMaterial({color: 0x0d0f13, roughness: .5, metalness: .2, transparent: true, opacity: .86})); fl.rotation.x = -Math.PI / 2; scene.add(fl);
  const k = new THREE.DirectionalLight(0xffffff, 2.2); k.position.set(2, 6, 9); scene.add(k);
  const build = (o, t, a, b) => { let top = 0; for (let i = 0; i <= o.full; i++) { const frac = i < o.full ? 1 : o.n - o.full, t0 = L(a, b, i / (o.full + 1)), u = seg(t, t0, t0 + .16), vis = u > 0 && frac > .02;
      V.set(0, i * BH + BH * frac / 2 + (1 - o3(u)) * .5, 0); SC.set(1, vis ? frac : 0, vis ? 1 : 0); if (!vis) SC.setScalar(0); o.m.setMatrixAt(i, M.compose(V, Q.identity(), SC)); if (vis) top = (i + frac * o3(u)) * BH; }
    o.m.instanceMatrix.needsUpdate = true; o.p.position.y = o.p2.position.y = top; return top; };
  const G0 = new THREE.Vector3(); const friday = (t, F) => { const keep = 13.66; for (let i = 0; i <= A.full; i++) { const frac = i < A.full ? 1 : 0, u = i + 1 > keep ? seg(t, F.drop + (A.full - i) * .03, F.drop + (A.full - i) * .03 + .6) : 0, part = i === 13 && t > F.drop + .42 ? .66 : 1; const q = rndK[i]; G0.set(u * (2.2 + q * 2.4), i * BH + BH * part / 2 + u * .9 - u * u * 4.6, u * (1.2 * q)); Q.setFromEuler(new THREE.Euler(u * q * 2, u * 2, -u * (2 + q * 2))); SC.set(1, part * frac, 1); if (!frac || u >= 1) SC.setScalar(0); A.m.setMatrixAt(i, M.compose(G0, Q, SC)); } A.m.instanceMatrix.needsUpdate = true; };
  const rndK = Array.from({length: 40}, rnd);
  return t => { const C = window.BO.duel, F = C.fri; if (t >= F.a - .05 && t <= F.b + .05) { B.g.visible = false; A.p.visible = A.mir.visible = fl.visible = false; friday(t, F); const u = seg(t, F.a, F.b); A.glow.material.opacity = .5;
      cam.position.set(L(2.6, 1.5, u), 2.5, 11.1); cam.lookAt(-.36, 1.72, 0); r.render(scene, cam); return; }
    B.g.visible = A.p.visible = A.mir.visible = fl.visible = true; if (t < C.a - .05 || t > C.b + .05) return; const hb = build(B, t, C.l0, C.l1), ha = build(A, t, C.a0, C.a1);
    const k1 = io(seg(t, C.l0 - .1, C.l0 + 1.1)), k2 = io(seg(t, C.a0, C.a1)), kk = k1 * .55 + k2 * .45;
    const d = L(12.2, 15.4, kk) - .5 * Math.sin(Math.min(1, t / 1.2) * Math.PI / 2) * (1 - kk), y = L(2.15, 2.82, kk), sw = L(-.9, .55, seg(t, C.a, C.b));
    cam.position.set(sw * 1.6, y + .35 * (1 - kk), d); cam.lookAt(0, y, 0); A.glow.material.opacity = .35 + .65 * k2; B.glow.material.opacity = .8 - .3 * k2;
    A.p.rotation.y = L(.22, .03, o3(seg(t, 0, 1.3))); B.p.rotation.y = L(-.22, -.03, o3(seg(t, 0, 1.3))); r.render(scene, cam); }; }

async function hall() { const {scene, cam, r} = stage('#hall', 60); const ROWS = 15, COLS = 18, SP = .84, RZ = 1.32, Z0 = 3.56; r.setClearColor(0x07080b, 1);
  scene.fog = new THREE.Fog(0x08090c, 14, 34);
  const im = await Promise.all(['img/laalo_a.jpg', 'img/amba_dg.jpg'].map(tex)); const crop = (t, y, h) => { t.repeat.set(1, h); t.offset.set(0, 1 - y - h); return t; };
  crop(im[0], .1, .844); crop(im[1], .085, .854);
  const SW = 11.4, SH = 6.41, sy = 5.3, sz = -17.2;
  const scr = im.map((t, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshBasicMaterial({map: t, fog: false, transparent: true})); m.position.set(0, sy, sz + i * .02); scene.add(m); return m; });
  const bezel = new THREE.Mesh(new THREE.PlaneGeometry(SW + .5, SH + .5), new THREE.MeshBasicMaterial({color: 0x020203, fog: false})); bezel.position.set(0, sy, sz - .05); scene.add(bezel);
  const halo = new THREE.Mesh(new THREE.PlaneGeometry(30, 20), new THREE.MeshBasicMaterial({map: glowTex('110,200,225'), transparent: true, opacity: .5, depthWrite: false, fog: false, blending: THREE.AdditiveBlending})); halo.position.set(0, sy, sz - .2); scene.add(halo);
  const y0 = z => (z + 16) * .27;                                         // raked floor
  const seatC = new THREE.MeshStandardMaterial({color: 0xB2231F, roughness: .62}), dark = new THREE.MeshStandardMaterial({color: 0x16171b, roughness: .8});
  const N = ROWS * COLS, backs = new THREE.InstancedMesh(rbox(.64, .84, .12, .16, .04), seatC, N), cush = new THREE.InstancedMesh(rbox(.62, .14, .5, .05, .03), seatC, N), arms = new THREE.InstancedMesh(new THREE.BoxGeometry(.09, .07, .5), dark, N);
  const seats = []; for (let i = 0; i < ROWS; i++) for (let j = 0; j < COLS; j++) { const z = Z0 - i * RZ, x = (j - (COLS - 1) / 2) * SP + (i % 2 ? .2 : -.2); seats.push({x, y: y0(z), z, i, j}); }
  seats.forEach((s, n) => { Q.setFromEuler(new THREE.Euler(.1, 0, 0)); backs.setMatrixAt(n, M.compose(V.set(s.x, s.y + .78, s.z), Q, SC.setScalar(1))); Q.identity(); cush.setMatrixAt(n, M.compose(V.set(s.x, s.y + .42, s.z - .34), Q, SC)); arms.setMatrixAt(n, M.compose(V.set(s.x + .42, s.y + .68, s.z - .22), Q, SC)); });
  scene.add(backs, cush, arms);
  for (let i = 0; i < ROWS + 1; i++) { const z = Z0 - i * RZ, st = new THREE.Mesh(new THREE.BoxGeometry(22, .36, RZ), new THREE.MeshStandardMaterial({color: 0x1d1a1e, roughness: .9})); st.position.set(0, y0(z) - .18, z - .1); scene.add(st); }
  // people: hair, neck, shoulders; word of mouth = a tree over the seats
  const ppl = new THREE.InstancedMesh(new THREE.SphereGeometry(.178, 22, 16).scale(.92, 1.14, 1), new THREE.MeshStandardMaterial({roughness: .95}), N), long = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.15, .26, 6, 14).translate(0, -.2, .07), new THREE.MeshStandardMaterial({roughness: .95}), N), ears = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.045, .29, 4, 8).rotateZ(Math.PI / 2), new THREE.MeshStandardMaterial({color: 0x9A6642, roughness: .7}), N), neck = new THREE.InstancedMesh(new THREE.CylinderGeometry(.075, .09, .2, 12), new THREE.MeshStandardMaterial({color: 0x9A6642, roughness: .7}), N), tor = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.2, .3, 6, 14), new THREE.MeshStandardMaterial({roughness: .75}), N);
  const shirt = [0xE8A317, 0x2BB3A6, 0xF4EAD7, 0xC2185B, 0x4C78C9, 0xD9674A, 0x7FB069, 0xF4EAD7], hair = [0x241a14, 0x35261c, 0x1a1411, 0x46301f, 0x241a14], col = new THREE.Color();
  const at = (i, j) => i * COLS + j, you = at(6, 9), seeds = [at(8, 7), at(10, 11), at(7, 10)], isL = [], ord = new Array(N).fill(Infinity), par = new Array(N).fill(-1); seeds.forEach(s => ord[s] = 0);
  const dist = (a, b) => Math.hypot((seats[a].x - seats[b].x) / SP, (seats[a].i - seats[b].i) * 1.1);
  const todo = [...Array(N).keys()].filter(n => ord[n] === Infinity && n !== you && !(seats[n].i === 5 && Math.abs(seats[n].j - 9) < 2) && !(seats[n].i === 4 && Math.abs(seats[n].j - 9) < 3) && !(seats[n].i < 4 && Math.abs(seats[n].j - 9) < 3) && rnd() < .93).sort((a, b) => Math.min(...seeds.map(s => dist(a, s))) + rnd() * 1.6 - Math.min(...seeds.map(s => dist(b, s))) - rnd() * 1.6);
  const inn = [...seeds]; todo.forEach((n, k) => { const near = inn.slice().sort((a, b) => dist(a, n) - dist(b, n)).slice(0, 4); par[n] = near[Math.floor(rnd() * near.length)]; ord[n] = Math.pow((k + 1) / todo.length, .5); inn.push(n); });
  seats.forEach((s, n) => { isL[n] = rnd() < .42; col.setHex(hair[Math.floor(rnd() * 5)]); ppl.setColorAt(n, col); long.setColorAt(n, col); tor.setColorAt(n, col.setHex(shirt[Math.floor(rnd() * 8)])); }); ppl.frustumCulled = neck.frustumCulled = tor.frustumCulled = false; long.frustumCulled = ears.frustumCulled = false; scene.add(ppl, neck, tor, long, ears);
  const M0 = new THREE.Matrix4().makeScale(0, 0, 0); const arcM = new THREE.MeshBasicMaterial({color: 0xFFD35A, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, fog: false}), arcs = [];
  todo.slice(0, 70).forEach(n => { const a = seats[par[n]], b = seats[n], A = new THREE.Vector3(a.x, a.y + 1.5, a.z), B = new THREE.Vector3(b.x, b.y + 1.5, b.z), mid = A.clone().lerp(B, .5); mid.y += .55 + A.distanceTo(B) * .28;
    const g = new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(A, mid, B), 24, .019, 6), m = new THREE.Mesh(g, arcM.clone()); m.userData = {n, c: g.index.count}; scene.add(m); arcs.push(m); });
  const yl = new THREE.Mesh(new THREE.ConeGeometry(.75, 9, 48, 1, true), new THREE.MeshBasicMaterial({color: 0xFFD35A, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false})); const Y = seats[you]; yl.position.set(Y.x, Y.y + 4.9, Y.z); scene.add(yl);
  const yb = new THREE.Mesh(rbox(.66, .86, .13, .16, .045), new THREE.MeshStandardMaterial({color: 0xFFC72C, emissive: 0xFFB000, emissiveIntensity: .32, roughness: .5, transparent: true})); yb.position.set(Y.x, Y.y + .78, Y.z + .01); yb.rotation.x = .1; scene.add(yb);
  const amb = new THREE.HemisphereLight(0xbfd8ea, 0x3a1c18, 1.35), back1 = new THREE.SpotLight(0xffd9b0, 60, 40, 1.0, .9, 1.4), sl = new THREE.PointLight(0x9fe6ff, 160, 40, 1.5); back1.position.set(0, 10, 7); back1.target.position.set(0, 1, -8); sl.position.set(0, 6, sz + 2.4); scene.add(amb, back1, back1.target, sl);
  const wm = new THREE.MeshStandardMaterial({color: 0x241a1f, roughness: .9}), sg = glowTex('255,190,110'); [-1, 1].forEach(k => { const w = new THREE.Mesh(new THREE.PlaneGeometry(34, 16), wm); w.position.set(k * 8.6, 6, -6); w.rotation.y = -k * Math.PI / 2; scene.add(w);
    for (let q = 0; q < 6; q++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 5), new THREE.MeshBasicMaterial({map: sg, transparent: true, opacity: .8, depthWrite: false, fog: false, blending: THREE.AdditiveBlending})); s.position.set(k * 8.5, 5.4 + (2 - q) * .5, -1 - q * 2.9); s.rotation.y = -k * Math.PI / 2; scene.add(s); } });
  const ce = new THREE.Mesh(new THREE.PlaneGeometry(18, 34), new THREE.MeshStandardMaterial({color: 0x14151b, roughness: 1})); ce.rotation.x = Math.PI / 2; ce.position.set(0, 12.6, -6); scene.add(ce);
  for (let q = 0; q < 5; q++) for (const x of [-4.5, 0, 4.5]) { const s = new THREE.Mesh(new THREE.CircleGeometry(.13, 20), new THREE.MeshBasicMaterial({color: 0xffe0b0, fog: false})); s.rotation.x = Math.PI / 2; s.position.set(x, 12.55, -4 - q * 2.7); scene.add(s); }
  const ys = new THREE.Mesh(new THREE.PlaneGeometry(3, 3), new THREE.MeshBasicMaterial({map: glowTex('255,200,60'), transparent: true, opacity: 0, depthWrite: false, fog: false, blending: THREE.AdditiveBlending})); ys.position.set(Y.x, Y.y + .9, Y.z - .1); scene.add(ys);
  return t => { const C = window.BO.hall; if (!C.win.some(([a, b]) => t >= a - .05 && t <= b + .05)) return;
    const tm = n => ord[n] === 0 ? C.seed : L(C.f0, C.f1, ord[n]), late = t > C.f1;
    seats.forEach((s, n) => { const u = ord[n] === Infinity ? 0 : seg(t, tm(n), tm(n) + .32), k = u <= 0 ? 0 : late ? 1 : back(u), bob = .012 * Math.sin(t * 2 + n); SC.setScalar(Math.max(k, 0)); Q.identity();
      ppl.setMatrixAt(n, M.compose(V.set(s.x, s.y + L(.9, 1.43, cl(k)) + bob, s.z - .2), Q, SC)); long.setMatrixAt(n, isL[n] ? M : M0); ears.setMatrixAt(n, isL[n] ? M0 : M); neck.setMatrixAt(n, M.compose(V.set(s.x, s.y + L(.8, 1.24, cl(k)), s.z - .2), Q, SC)); tor.setMatrixAt(n, M.compose(V.set(s.x, s.y + L(.6, .93, cl(k)), s.z - .22), Q, SC)); });
    [ppl, neck, tor, long, ears].forEach(m => m.instanceMatrix.needsUpdate = true);
    arcs.forEach(m => { const a = tm(m.userData.n) - .42, u = seg(t, a, a + .4), f = 1 - seg(t, a + .65, a + 1.15); m.visible = u > 0 && f > 0; m.geometry.setDrawRange(0, Math.floor(m.userData.c * o3(u) / 3) * 3); m.material.opacity = .95 * f; });
    const yk = o3(seg(t, C.you, C.you + .45)) * (1 - seg(t, C.youOut, C.youOut + .4)); yl.material.opacity = .03 * yk; ys.material.opacity = .9 * yk; yb.visible = yk > .01; yb.material.opacity = yk;
    const am = io(seg(t, C.film, C.film + .6)); scr[1].material.opacity = am; scr[1].visible = am > .01; sl.color.setRGB(L(.62, 1, am), L(.9, .78, am), L(1, .52, am)); halo.material.color.setRGB(1, L(1, .72, am), L(1, .4, am));
    // camera: [time, pos, look]
    const K = C.cam; let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = io(seg(t, a[0], b[0])); cam.position.set(...a[1].map((v, q) => L(v, b[1][q], u))); cam.lookAt(...a[2].map((v, q) => L(v, b[2][q], u))); r.render(scene, cam); }; }

async function climb() { const {scene, cam, r} = stage('#climb', 46); r.setClearColor(0x0a0f14, 1); scene.environment = envTex(r, '#dff6ff', '#3f7f93', '#0a1418'); scene.environmentIntensity = .7; scene.fog = new THREE.Fog(0x0b1116, 16, 44);
  const D = [.02, .04, .08, .04, .05, .05, .05, .04, .04, .05, .05, .03, .03, .03, .01, .03, .05, .06, .10, .15, .22, .38, 1, 1.85, 1.75, 2.35, 2.75, 2, 2.25, 4.65, 7.1, 2.2, 3, 3.5, 3, 2.75, 4.5, 6.5, 2.5, 3, 2.65, 2.5, 1.9, 3.4, 4.65];
  const S = .82, H = .68, g = new THREE.BoxGeometry(.6, 1, .9); g.translate(0, .5, 0);
  const bars = D.map((v, i) => { const hot = i === 30, m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({color: hot ? 0xFFC233 : 0x2AA7BF, metalness: .45, roughness: .28, emissive: hot ? 0xFF9E00 : 0x0B5566, emissiveIntensity: hot ? .55 : .35})); m.position.x = i * S; scene.add(m); return m; });
  const gr = new THREE.GridHelper(120, 146, 0x2a4a55, 0x16262d); gr.position.set(18, .001, 0); scene.add(gr); const fl = new THREE.Mesh(new THREE.PlaneGeometry(140, 80), new THREE.MeshStandardMaterial({color: 0x0c1318, roughness: .4, metalness: .4})); fl.rotation.x = -Math.PI / 2; fl.position.set(18, -.01, 0); scene.add(fl);
  const k = new THREE.DirectionalLight(0xffffff, 2.4); k.position.set(12, 14, 14); scene.add(k);
  const hg = new THREE.Mesh(new THREE.PlaneGeometry(11, 13), new THREE.MeshBasicMaterial({map: glowTex('255,190,50'), transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending})); hg.position.set(30 * S, 3, -1.4); scene.add(hg);
  const pt = await tex('img/laalo_big.jpg'), po = new THREE.Mesh(new THREE.PlaneGeometry(5.6, 7.33), new THREE.MeshBasicMaterial({map: pt, fog: false, transparent: true, opacity: .0})); scene.add(po);
  return t => { const C = window.BO.climb; if (t < C.a - .05 || t > C.b + .05) return; const u = io(seg(t, C.a + .1, C.hit)), v = o3(seg(t, C.hit, C.b));
    const head = L(8, 46, seg(t, C.a, C.hit + .1)); bars.forEach((m, i) => { const x = i === 30 ? o3(seg(t, C.hit - .12, C.hit + .3)) : i > 30 ? o3(seg(t, C.hit + .1 + (i - 31) * .03, C.hit + .5 + (i - 31) * .03)) : o3(cl((head - i) / 5)); m.scale.y = Math.max(.012, D[i] * H * x); });
    hg.material.opacity = .85 * seg(t, C.hit, C.hit + .4);
    const px = L(5.5, 27.4, u) + 1.1 * v, py = L(1.15, 2.7, u) + .9 * v, pz = L(3.6, 8.6, u) + 2.0 * v; cam.position.set(px, py, pz); cam.lookAt(L(8.6, 23.6, u), L(.35, 2.05, u) + .15 * v, 0); r.render(scene, cam); }; }

const live = [], draw = T => live.forEach(f => f(T)); addEventListener('hf-seek', e => draw(e.detail.time)); window.__boDraw = draw;
(async () => { live.push(await duel()); live.push(await hall()); live.push(await climb()); draw(0); })().then(() => window.__boDone && window.__boDone(), e => { console.error(e); window.__boDone && window.__boDone(); throw e; });
