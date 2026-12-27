// "મહેંદી તે વાવી માળવે" (traditional lokgeet; lyrics public domain) · Otlo voxel trial Reel, 50.0 s clip (song 7.6–57.6 s).
// Every sung word appears as glowing voxel letters inside the scene (dim when waiting, gold when sung, shatter after).
import * as THREE from 'three';
import { Grid, build, textGrid } from './voxel.js';
import { person, DEVAR } from './people.js';
const { scene, camera, sun, hemi, skyU, world, hero, heroine, fill, herKey, heroKey, fadeU } = window.S;
const H = hero.userData, R = heroine.userData;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
const io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z), lv = (a, b, k) => a.clone().lerp(b, k);
let rs = 91; const rnd = () => (rs = (rs * 16807) % 2147483647) / 2147483647;
const M4 = new THREE.Matrix4(), Q0 = new THREE.Quaternion(), ONE = V(1, 1, 1), QE = new THREE.Quaternion(), EU = new THREE.Euler();
const HERO_POS = V(-9.4, 20.5, 1.2), HER_POS = V(19.6, 20.5, 0);

// ================================================================ lyrics (as sung in this recording; clip time = song time - 7.6)
const L = (words, times, end, anchor) => ({ words, times, end, anchor });
const LINES = [
  L(['મહેંદી', 'તે', 'વાવી', 'માળવે'], [0.88, 2.28, 2.66, 4.08], 5.4, { p: V(11.8, 12.2, 18.6), ry: 0.2, s: .027, rows: [[0, 1], [2, 3]] }),
  L(['ને એનો', 'રંગ', 'ગયો', 'ગુજરાત', 'રે'], [5.46, 5.98, 6.72, 7.6, 8.78], 9.3, { p: V(0, 1.4, 6.2), ry: 0, rx: -Math.PI / 2, s: .1, rows: [[0, 1, 2], [3, 4]] }),
  L(['મહેંદી', 'રંગ', 'લાગ્યો', 'રે'], [9.38, 10.5, 11.28, 12.36], 14.9, { p: V(14.6, 37.6, 0.0), ry: -Math.PI / 2, s: .05 }),
  L(['મહેંદી', 'તે', 'વાવી', 'માળવે'], [14.92, 15.84, 15.98, 18.18], 18.9, { p: V(-7.3, 37.0, 2.2), ry: 0.46, s: .026, rows: [[0, 1], [2, 3]] }),
  L(['ને એનો', 'રંગ', 'ગયો', 'ગુજરાત', 'રે'], [18.9, 19.6, 20.44, 21.3, 22.0], 22.3, { p: V(0, 38.5, 13.5), ry: 0, s: .068, rows: [[0, 1, 2], [3, 4]] }),
  L(['મહેંદી', 'રંગ', 'લાગ્યો', 'રે'], [22.32, 23.02, 24.94, 26.6], 27.9, { p: V(0, 38.5, 13.5), ry: 0, s: .085, rows: [[0, 1], [2, 3]] }),
  L(['નાનો', 'દિયરિયો', 'લાડકો', 'ને'], [30.0, 31.4, 32.8, 34.32], 35.6, { p: V(4.5, 13.6, -9), ry: 0.25, s: .06, rows: [[0, 1], [2, 3]] }),
  L(['કંઈ', 'લાવ્યો', 'મહેંદીનો', 'છોડ', 'રે'], [37.58, 42.18, 43.02, 44.48, 45.52], 45.9, { p: V(14.9, 16.5, -6.0), ry: -Math.PI / 2, s: .075, rows: [[0, 1], [2, 3, 4]] }),
  L(['મહેંદી', 'રંગ', 'લાગ્યો', 'રે'], [45.94, 46.8, 47.5, 48.6], 50.5, { p: V(3, 67, -18), ry: 0, s: .12, rows: [[0, 1], [2, 3]] }),
];
const NOWORDS = new URLSearchParams(location.search).get('nowords');
const DIM = new THREE.Color('#8A7466'), GOLD = new THREE.Color('#FFC35A'), WARM = new THREE.Color('#FFF2D6');
const WORDS = [];
LINES.forEach((ln, li) => {
  const grp = new THREE.Group(); grp.position.copy(ln.anchor.p); grp.rotation.set(ln.anchor.rx || 0, ln.anchor.ry, 0, 'YXZ'); scene.add(grp); ln.grp = grp;
  const rows = ln.anchor.rows || [ln.words.map((_, i) => i)], s = ln.anchor.s, gap = 14;
  const grids = ln.words.map(w => textGrid(w, { font: '800 30px MV', depth: 3, col: '#ffffff' }));
  rows.forEach((row, ri) => {
    const W = row.reduce((a, i) => a + grids[i].w, 0) + gap * (row.length - 1); let x = -W / 2;
    row.forEach(i => { const g = grids[i]; const keys = [...g.m.keys()];
      const mat = new THREE.MeshStandardMaterial({ color: '#E9D9C2', roughness: .5, emissive: '#000000' });
      const mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(.92, .92, .92), mat, keys.length); mesh.castShadow = false;
      const pos = keys.map(k => { const [a, b, c] = k.split(',').map(Number); return V((x + a) * s, (b - g.h / 2 - ri * (g.h + 6)) * s, (c - 1) * s); });
      const vel = pos.map(() => V((rnd() - .5) * 3, rnd() * 3, (rnd() - .2) * 3)), spin = pos.map(() => V(rnd() * 6, rnd() * 6, rnd() * 6));
      grp.add(mesh); WORDS.push({ li, i, mesh, mat, pos, vel, spin, s, t: ln.times[i], end: ln.end, start: ln.times[0] - 0.55, next: ln.times[i + 1] ?? ln.end });
      x += g.w + gap; });
  });
});
function lyrics(t) {
  if (NOWORDS) { for (const w of WORDS) w.mesh.visible = false; return; }
  for (const w of WORDS) {
    const vis = t >= w.start && t < w.end + 1.2; w.mesh.visible = vis; if (!vis) continue;
    const pop = io(seg(t, w.start + w.i * .06, w.start + w.i * .06 + .45));            // spring pop in
    const over = 1 + Math.sin(seg(t, w.start, w.start + .5) * Math.PI) * .12;
    const shat = t - w.end;                                                              // voxel shatter after the line
    for (let k = 0; k < w.pos.length; k++) { const p = w.pos[k].clone();
      if (shat > 0) { p.addScaledVector(w.vel[k], shat).add(V(0, -6 * shat * shat, 0)); EU.set(w.spin[k].x * shat, w.spin[k].y * shat, 0); QE.setFromEuler(EU); }
      else QE.copy(Q0);
      M4.compose(p, QE, ONE.clone().multiplyScalar(w.s * pop * over * (shat > 0 ? Math.max(0, 1 - shat * .8) : 1))); w.mesh.setMatrixAt(k, M4); }
    w.mesh.instanceMatrix.needsUpdate = true;
    // colour: waiting = dim taupe, being sung = gold glow, sung = warm white
    const a = seg(t, w.t - .08, w.t + .12), b = seg(t, w.next - .1, w.next + .4);
    const col = DIM.clone().lerp(GOLD, a).lerp(WARM, b * .7);
    w.mat.color.copy(col); w.mat.emissive.copy(GOLD).multiplyScalar(a * (1 - b * .65) * 1.25 + .06);
  }
}

// ================================================================ wedding decor: marigold garlands + string lights across the lane
const deco = new Grid(), lightsG = new Grid();
[[-30, 54], [-14, 50], [6, 52], [18, 48]].forEach(([z, y], j) => { for (let x = -15; x <= 15; x++) { const yy = Math.round(y - (1 - (x / 15) ** 2) * 4);
  deco.set(x, yy, z, (x + j) % 2 ? '#F29E1F' : '#F7C430'); if (x % 3 === 0) { deco.set(x, yy - 1, z, '#F29E1F'); deco.set(x, yy - 2, z, x % 6 ? '#E8502A' : '#F7C430'); } } });
[[-22, 57], [0, 56], [12, 54]].forEach(([z, y]) => { for (let x = -15; x <= 15; x++) { const yy = Math.round(y - (1 - (x / 15) ** 2) * 5); if (x % 2 === 0) lightsG.set(x, yy, z, '#FFE6A8', true); else deco.set(x, yy + 1, z, '#3A2A20'); } });
scene.add(build(deco, { scale: 1, castShadow: false }));
const strLights = build(lightsG, { scale: 1, emissiveBoost: 1.4, castShadow: false }); scene.add(strLights);

// ================================================================ the Gujarat map rangoli on the lane, coloured by a wave from the east (Malwa side)
const geo = await (await fetch('./gujarat_state.json')).json();
const MAP = { x0: -13, x1: 13, z0: 9, z1: 30, lon0: 68.1, lon1: 74.6, lat0: 20.1, lat1: 24.75 };
const mapCells = [];
{ const W = 52, Hh = 42, cv = document.createElement('canvas'); cv.width = W; cv.height = Hh; const g = cv.getContext('2d'); g.fillStyle = '#fff';
  const P = ([lon, lat]) => [(lon - MAP.lon0) / (MAP.lon1 - MAP.lon0) * W, (MAP.lat1 - lat) / (MAP.lat1 - MAP.lat0) * Hh];
  g.beginPath(); (geo.type === 'Polygon' ? [geo.coordinates] : geo.coordinates).forEach(poly => poly.forEach(ring => { if (ring.length < 8) return; ring.forEach((c, i) => { const [x, y] = P(c); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); })); g.fill('evenodd');
  const d = g.getImageData(0, 0, W, Hh).data, inside = (x, y) => x >= 0 && y >= 0 && x < W && y < Hh && d[(y * W + x) * 4 + 3] > 120;
  for (let y = 0; y < Hh; y++) for (let x = 0; x < W; x++) if (inside(x, y)) { const edge = !inside(x + 1, y) || !inside(x - 1, y) || !inside(x, y + 1) || !inside(x, y - 1);
    mapCells.push({ x: MAP.x0 + x / W * (MAP.x1 - MAP.x0), z: MAP.z0 + y / Hh * (MAP.z1 - MAP.z0), edge, u: x / W }); } }
const mapMesh = new THREE.InstancedMesh(new THREE.BoxGeometry(.5, .35, .5), new THREE.MeshStandardMaterial({ roughness: .7 }), mapCells.length);
mapCells.forEach((c, i) => { M4.compose(V(c.x, .62, c.z), Q0, ONE); mapMesh.setMatrixAt(i, M4); mapMesh.setColorAt(i, new THREE.Color(c.edge ? '#F4EEDF' : '#9CC27A')); });
mapMesh.receiveShadow = true; scene.add(mapMesh);
const HENNA = new THREE.Color('#B8461E'), HENNA2 = new THREE.Color('#E07A2A'), LEAF = new THREE.Color('#9CC27A'), CHALK = new THREE.Color('#F4EEDF');
function mapColor(t) {   // wave crosses east -> west during "રંગ ગયો ગુજરાત" (5.98 - 8.9); stays coloured after
  const front = lerp(1.15, -0.15, io(seg(t, 5.9, 9.0)));
  mapCells.forEach((c, i) => { const k = cl((c.u - front) * 6); const col = c.edge ? CHALK.clone().lerp(HENNA2, k * .5) : LEAF.clone().lerp((i % 3 ? HENNA : HENNA2), k);
    if (Math.abs(c.u - front) < .04) col.lerp(new THREE.Color('#FFE2A0'), .7); mapMesh.setColorAt(i, col); });
  mapMesh.instanceColor.needsUpdate = true;
}
// a small Malwa marker + the pot just east of the map
const POT = V(12.0, 0.5, 19.0);
const pot = new THREE.Group(); { const g = new Grid(); for (let y = 0; y <= 6; y++) { const r = y < 5 ? 3 + Math.round(Math.sin(y / 5 * Math.PI) * 1.2) : 3; for (let x = -r; x <= r; x++) for (let z = -r; z <= r; z++) if (x * x + z * z <= r * r && (x * x + z * z >= (r - 1) ** 2 || y === 0)) g.set(x, y, z, y === 3 ? '#E8B23A' : (y === 6 ? '#8E3E2A' : '#B4543A')); }
  for (let x = -2; x <= 2; x++) for (let z = -2; z <= 2; z++) if (x * x + z * z <= 5) g.set(x, 5, z, '#4A2E1E');
  pot.add(build(g, { scale: .5 })); }
pot.position.copy(POT); scene.add(pot);
// the mehndi plant: stem + paired leaves + tiny white flowers, revealed bottom-up as it grows
const plantVox = []; { const add = (x, y, z, c) => plantVox.push({ p: V(x * .34, 3.1 + y * .34, z * .34), c, h: y });
  for (let y = 0; y < 26; y++) { const bx = Math.round(Math.sin(y * .35) * .8); add(bx, y, 0, '#5A7A2E');
    if (y > 3 && y % 3 === 0) for (const sd of [-1, 1]) for (let k = 1; k <= 4; k++) { add(bx + sd * k, y + Math.round(k * .5), (y % 6 ? 1 : -1) * Math.round(k * .4), k > 2 ? '#3E8A3A' : '#4E9A42'); add(bx + sd * k, y + Math.round(k * .5) + 1, (y % 6 ? 1 : -1) * Math.round(k * .4), '#5AAA4A'); }
    if (y > 8 && y % 5 === 1) for (const sd of [-1, 1]) add(bx + sd * 5, y + 3, 0, '#FBF6EA'); }
  for (let k = 0; k < 20; k++) { const a = k / 20 * Math.PI * 2; add(Math.round(Math.cos(a) * 3), 26 + Math.round(Math.sin(a * 2)), Math.round(Math.sin(a) * 3), k % 4 ? '#3E8A3A' : '#FBF6EA'); } }
const plant = new THREE.InstancedMesh(new THREE.BoxGeometry(.34, .34, .34), new THREE.MeshStandardMaterial({ roughness: .75 }), plantVox.length);
plantVox.forEach((v, i) => plant.setColorAt(i, new THREE.Color(v.c))); plant.castShadow = true; plant.scale.setScalar(.72); plant.position.y = .9; pot.add(plant);
const plantMax = Math.max(...plantVox.map(v => v.h));
function growPlant(g, wob) { plantVox.forEach((v, i) => { const k = cl((g * (plantMax + 4) - v.h) / 3); const p = v.p.clone(); p.x += Math.sin(v.h * .3 + wob) * .02 * v.h; M4.compose(p, Q0, ONE.clone().multiplyScalar(io(k))); plant.setMatrixAt(i, M4); }); plant.instanceMatrix.needsUpdate = true; }

// ================================================================ her hennaed palms for the close-up (fine voxels, mandala revealed from the centre)
const palms = new THREE.Group(); const palmCells = [];
{ const S = .11; const mask = (x, y) => { // a palm 26 wide x 30 tall + 4 fingers + thumb
    if (y >= 0 && y < 26 && Math.abs(x) <= 12 - Math.max(0, (y - 18) * .2)) return true;
    for (const [fx, len] of [[-9, 14], [-3, 17], [3, 16], [9, 12]]) if (y >= 26 && y < 26 + len && Math.abs(x - fx) <= 2) return true;
    if (y >= 6 && y < 18 && x > 12 && x < 12 + (18 - y) * .55) return true; return false; };
  const henna = (x, y) => { const cx = 0, cy = 12, r = Math.hypot(x - cx, y - cy), a = Math.atan2(y - cy, x - cx);
    if (r < 2.2) return 2; if (Math.abs(r - 4.5) < .7) return 1; if (r > 5 && r < 8.5 && Math.abs(Math.sin(a * 8)) > .82) return 1; if (Math.abs(r - 9.6) < .6) return 1;
    if (y > 24 && y % 4 === 0) return 1; if (y > 26 && Math.abs((x + 30) % 6 - 3) < .6) return 1; if (y < 3 && (x + y) % 3 === 0) return 1; return 0; };
  [-1, 1].forEach(sd => { for (let y = 0; y < 44; y++) for (let x = -14; x <= 20; x++) if (mask(x, y)) for (let z = 0; z < 3; z++) { const h = z === 2 ? henna(x, y) : 0;
      palmCells.push({ p: V(-(z) * S, y * S, (sd < 0 ? -x : x) * S + sd * 1.55), h, r: Math.hypot(x, y - 12) }); } });
  const m = new THREE.InstancedMesh(new THREE.BoxGeometry(S, S, S), new THREE.MeshStandardMaterial({ roughness: .9 }), palmCells.length);
  palmCells.forEach((c, i) => { M4.compose(c.p, Q0, ONE); m.setMatrixAt(i, M4); m.setColorAt(i, new THREE.Color('#A8724E')); }); palms.add(m); palms.userData.m = m; }
palms.position.set(14.2, 29.4, 0.3); palms.rotation.y = 0; scene.add(palms);
const SKIN = new THREE.Color('#A8724E'), HDARK = new THREE.Color('#7A2410'), HMID = new THREE.Color('#B4441C');
function hennaPalms(t) { const rev = lerp(0, 18, io(seg(t, 10.3, 13.2))); const m = palms.userData.m;
  palmCells.forEach((c, i) => { if (!c.h) return; const k = cl((rev - c.r) / 2.5); m.setColorAt(i, SKIN.clone().lerp(c.h === 2 ? HDARK : HMID, k)); }); m.instanceColor.needsUpdate = true; }

// ================================================================ the little devar (younger brother-in-law) with his own mehndi plant, and a rope basket
const devar = person(DEVAR); devar.scale.setScalar(.72); scene.add(devar);
const dPot = pot.clone(true); dPot.scale.setScalar(.55); scene.add(dPot);
const dPlant = dPot.children.find(o => o.isInstancedMesh);
const basket = new THREE.Group(); { const g = new Grid(); for (let x = -3; x <= 3; x++) for (let z = -3; z <= 3; z++) for (let y = 0; y <= 2; y++) if (y === 0 || Math.abs(x) === 3 || Math.abs(z) === 3) g.set(x, y, z, (x + y + z) % 2 ? '#C9A060' : '#A97E44');
  basket.add(build(g, { scale: .32 })); }
scene.add(basket);
const rope = new THREE.Mesh(new THREE.BoxGeometry(.12, 1, .12), new THREE.MeshStandardMaterial({ color: '#D8C08A' })); scene.add(rope);

// ================================================================ petals
const NP = 260, petals = new THREE.InstancedMesh(new THREE.BoxGeometry(.32, .06, .26), new THREE.MeshStandardMaterial({ roughness: .6 }), NP);
const pSeed = Array.from({ length: NP }, (_, i) => ({ x: (rnd() - .5) * 30, z: -40 + rnd() * 70, y0: 30 + rnd() * 40, sp: .9 + rnd() * 1.2, ph: rnd() * 6, c: ['#F29E1F', '#E8502A', '#F7C430', '#D62F5A'][i % 4] }));
pSeed.forEach((s, i) => petals.setColorAt(i, new THREE.Color(s.c))); scene.add(petals);
function petalFx(t) { const on = t > 14.6; petals.visible = on; if (!on) return; const d = t - 14.6;
  pSeed.forEach((s, i) => { const y = ((s.y0 - d * s.sp * 2.4) % 46 + 46) % 46 + 4; EU.set(d * 2 + s.ph, d * 1.3, d * 1.7); QE.setFromEuler(EU);
    M4.compose(V(s.x + Math.sin(d * .9 + s.ph) * 1.5, y, s.z + Math.cos(d * .7 + s.ph)), QE, ONE); petals.setMatrixAt(i, M4); }); petals.instanceMatrix.needsUpdate = true; }

// ================================================================ camera
const SH = [
  [0.00, 0.88, V(0, 58, 52), V(4, 20, 0), V(10, 22, 34), V(12, 6, 19), 46],                 // crane over the wedding pol down to the pot
  [0.88, 5.30, V(13.0, 6.5, 33), V(11.6, 7.6, 18), V(14.0, 7.5, 30), V(11.6, 8.4, 18), 48],     // the mehndi plant grows; words on the wooden arch
  [5.30, 5.60, null],
  [5.60, 9.20, V(3, 34, 38), V(1, 0, 16), V(0, 40, 30), V(0, 0, 18), 48],                  // top view: the colour crosses the map of Gujarat
  [9.20, 9.55, null],
  [9.55, 14.70, V(1.5, 33.0, -2.0), V(16, 32.6, 0.3), V(4.5, 33.4, -1.0), V(16, 33.2, 0.3), 40],  // her hennaed palms bloom at the window
  [14.70, 14.95, null],
  [14.95, 18.90, V(5, 34, 11), V(-10, 33, 0), V(3.5, 33.6, 9), V(-10, 33.2, 0.5), 46],   // he sees her: hand on heart
  [18.90, 19.15, null],
  [19.15, 28.20, V(0, 30, 44), V(0, 40, -10), V(0, 38, 34), V(0, 42, -14), 50],             // wide: the pol turns henna-gold, lights come on
  [28.20, 29.90, V(0, 38, 34), V(0, 42, -14), V(10, 14, 30), V(0, 9, -20), 46],             // drop to the lane
  [29.90, 35.80, V(8, 7, 22), V(2, 4, -14), V(0, 9, 19), V(10, 4.5, 2), 46],             // the little devar runs in with a mehndi plant
  [35.80, 36.10, null],
  [36.10, 45.80, V(-8, 12, 16), V(12, 15, 0), V(-4, 18, 12), V(13, 21, 0), 52],               // he sends it up in her basket
  [45.80, 50.00, V(0, 40, 40), V(4, 46, -10), V(0, 52, 28), V(3, 58, -18), 52],             // finale: the pol at night, words in the sky
];
function cam(t) {
  for (let i = 0; i < SH.length; i++) { const s = SH[i]; if (t < s[0] || t >= s[1]) continue;
    if (s[2] === null) { const a = SH[i - 1], b = SH[i + 1], k = io(seg(t, s[0], s[1])); return [lv(a[4], b[2], k), lv(a[5], b[3], k), lerp(a[6], b[6], k)]; }
    const k = io(seg(t, s[0], s[1])); return [lv(s[2], s[4], k), lv(s[3], s[5], k), s[6]]; }
  const s = SH[SH.length - 1]; return [s[4], s[5], s[6]];
}
window.BLUR = t => SH.some(s => s[2] === null && t >= s[0] - .02 && t <= s[1] + .02) ? 1 : 0;

// ================================================================ lighting: golden hour -> rose dusk -> wedding night
const ARC = [ // t, top, mid, hor, sunCol, sunInt, hemiSky, hemiGround, hemiInt, fog, stars, night
  [0, '#7A3E4A', '#E8946A', '#FFCB8A', '#FFC07A', 3.4, '#B88AA8', '#6A4A36', 1.35, '#A0645E', 0, 0],
  [14.9, '#5E3456', '#D07A72', '#F4AE86', '#FFA86A', 2.6, '#A47AAA', '#5A3A36', 1.25, '#8A5468', 0, .15],
  [28.0, '#2C2A5E', '#6A4C82', '#B07A8A', '#FF9A70', 1.2, '#7A78C0', '#3E3044', 1.25, '#4A3F78', .5, .7],
  [50.0, '#1C1E50', '#3A3672', '#6A5488', '#B8C8FF', 1.0, '#6A6CC0', '#342C40', 1.25, '#323872', 1, 1],
];
function lighting(t) { let i = 0; while (i < ARC.length - 2 && t > ARC[i + 1][0]) i++; const a = ARC[i], b = ARC[i + 1], k = sm(seg(t, a[0], b[0]));
  const C = j => new THREE.Color(a[j]).lerp(new THREE.Color(b[j]), k), F = j => lerp(a[j], b[j], k);
  skyU.top.value.copy(C(1)); skyU.mid.value.copy(C(2)); skyU.hor.value.copy(C(3)); sun.color.copy(C(4)); sun.intensity = F(5);
  hemi.color.copy(C(6)); hemi.groundColor.copy(C(7)); hemi.intensity = F(8); scene.fog.color.copy(C(9)); skyU.stars.value = F(10);
  const night = F(11); sun.position.lerpVectors(V(-60, 60, -110), V(40, 150, -120), night); skyU.sunSize.value = .014 * (1 - night); skyU.moonAmt.value = sm(seg(t, 40, 46));
  const lightsOn = sm(seg(t, 21.0, 23.0)); strLights.visible = lightsOn > .02; strLights.traverse(o => { if (o.material) { o.material.transparent = true; o.material.opacity = lightsOn; } });
  world.lights.forEach(L => L.intensity = 14 + 30 * night); herKey.intensity = (t > 9.4 && t < 14.85) ? 45 : 170; heroKey.intensity = 170 + 60 * night; fill.intensity = .6 + .3 * night + (t > 36 && t < 46 ? .7 : 0); }

// ================================================================ characters
function pose(t) {
  hero.position.copy(HERO_POS); hero.rotation.set(0, 0, 0); H.setEyes(true); H.torso.rotation.set(0, 0, -.05 + Math.sin(t * 1.5) * .012); H.head.rotation.set(0, 0, 0); H.armL.rotation.set(0, 0, .25); H.armR.rotation.set(0, 0, .25);
  if (t > 14.9 && t < 19.2) { const k = sm(seg(t, 15.3, 16.2)); H.armR.rotation.set(0, 0, .25 + k * 1.75); H.armR.rotation.x = k * .55; H.head.rotation.z = .12 * k; H.torso.rotation.z = -.05 - .06 * k; H.setEyes(!(t > 17.4 && t < 17.55)); }
  heroine.position.copy(HER_POS); heroine.rotation.set(0, Math.PI, 0); R.setEyes(!(Math.abs(t - 12.9) < .07 || Math.abs(t - 33) < .07)); R.torso.rotation.set(0, 0, -.1); R.head.rotation.set(0, 0, .06 + Math.sin(t * 1.3) * .03); R.armL.rotation.set(0, 0, .75); R.armR.rotation.set(0, 0, .75);
  palms.visible = t > 9.4 && t < 14.85;
  if (palms.visible) { R.armL.rotation.z = 2.2; R.armR.rotation.z = 2.2; R.head.rotation.z = .2; }   // palms raised to show the henna
  if (t > 36 && t < 46) { const pull = sm(seg(t, 41.4, 44.2)); R.armR.rotation.z = .9 + Math.sin(t * 5) * .25 * pull; R.armL.rotation.z = .9 + Math.cos(t * 5) * .25 * pull; R.head.rotation.z = .25; }
  if (t > 44.6) { R.armL.rotation.z = 1.25; R.armR.rotation.z = 1.25; }
  // the devar runs in (30-36), stops under her window (36-46)
  devar.visible = t > 28.5; dPot.visible = devar.visible && t < 41.6;
  if (devar.visible) { const D = devar.userData; const run = seg(t, 29.6, 36.0); const p = lv(V(0, 0.5, -22), V(10.5, 0.5, 2.5), io(run)); const bob = run > 0 && run < 1 ? Math.abs(Math.sin(t * 11)) * .6 : 0;
    devar.position.copy(p).add(V(0, bob, 0)); devar.rotation.set(0, run < 1 ? -Math.atan2(24.5, 10.5) : 0, 0);
    D.torso.rotation.set(0, 0, run > 0 && run < 1 ? -.18 : -.05); D.armL.rotation.set(0, 0, 1.1); D.armR.rotation.set(0, 0, 1.1);
    if (t > 36) { devar.rotation.y = 0; const lift = sm(seg(t, 37.0, 38.0)); D.armL.rotation.z = 1.1 + lift * 1.2; D.armR.rotation.z = 1.1 + lift * 1.2; D.head.rotation.z = .35; }
    devar.updateMatrixWorld(true); const hp = new THREE.Vector3(); D.armR.getWorldPosition(hp); dPot.position.copy(devar.position).add(V(0, 7.2 * .72 + (t > 36 ? sm(seg(t, 37, 38)) * 3.2 : 0), 0)).add(V(Math.cos(devar.rotation.y) * 2.2, 0, -Math.sin(devar.rotation.y) * 2.2));
    growPlantSmall(1, t); }
  // rope basket: comes down 38.2-40.2, plant goes in at 41.6, rises 41.6-44.4
  const down = sm(seg(t, 38.0, 40.2)) * (1 - sm(seg(t, 41.6, 44.4))); basket.visible = rope.visible = t > 37.8 && t < 46.5;
  const top = V(14.2, 25.6, 0), bot = V(12.6, 9.6, 2.2); const bp = lv(top, bot, down); basket.position.copy(bp);
  rope.position.copy(lv(top, bp, .5)).add(V(0, 1.2, 0)); rope.scale.y = Math.max(.1, top.distanceTo(bp) + 2.4); rope.lookAt(top.clone().add(V(0, 50, 0))); rope.rotation.set(0, 0, Math.atan2(top.x - bp.x, top.y - bp.y) * -1);
  if (t >= 41.6 && t < 46.5) { dPot.visible = true; dPot.position.copy(bp).add(V(0, .3, 0)); }
  if (t >= 44.4) { dPot.position.copy(V(14.0, 23.6, -2.6)); dPot.visible = true; }
}
function growPlantSmall(g, t) { dPlant.visible = true; }

// ================================================================ frame
window.STORY = t => {
  lighting(t); pose(t); lyrics(t); mapColor(t); petalFx(t); hennaPalms(t);
  growPlant(sm(seg(t, 0.9, 4.6)), t * 1.6);
  const [p, q, fov] = cam(t); camera.position.copy(p); camera.position.y += Math.sin(t * 1.1) * .05; camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(q);
  fadeU.value = 0;
};
