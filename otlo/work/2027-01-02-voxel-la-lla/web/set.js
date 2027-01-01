// The set: a bright morning courtyard in front of a Gujarati house with its otlo (raised front platform): lime-washed wall,
// blue door, green-shuttered window, a toran, a tulsi kyaro, potted plants, a neem tree, checker tiles. 1 voxel = 1 unit.
// Plus every prop of the word-play: jaggery, a football goal and ball, a bad-word speech bubble, a bowl of vaal beans,
// a dhol with sticks, a glass of milk and its spill.
import * as THREE from 'three';
import { Grid, build, textGrid, setSeed, rnd } from './voxel.js';

const ell = (g, cx, cy, cz, rx, ry, rz, col, test, em) => { for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let z = Math.floor(cz - rz); z <= Math.ceil(cz + rz); z++) {
  const d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + ((z - cz) / rz) ** 2; if (d <= 1 && (!test || test(x, y, z, d))) g.set(x, y, z, typeof col === 'function' ? col(x, y, z, d) : col, em); } };
const cylY = (g, cx, y0, y1, cz, r0, r1, col, hollow) => { for (let y = y0; y <= y1; y++) { const r = r0 + (r1 - r0) * (y - y0) / Math.max(1, y1 - y0);
  for (let x = Math.floor(cx - r); x <= Math.ceil(cx + r); x++) for (let z = Math.floor(cz - r); z <= Math.ceil(cz + r); z++) { const q = (x - cx) ** 2 + (z - cz) ** 2; if (q <= r * r && (!hollow || q >= (r - 1.2) ** 2 || y === y0)) g.set(x, y, z, typeof col === 'function' ? col(x, y, z) : col); } } };
const part = (fn, s = .5, o = {}) => { const g = new Grid(); fn(g); const p = new THREE.Group(); p.add(build(g, { scale: s, ao: .12, jitterAmt: .5, emissiveBoost: 1.3, ...o })); p.traverse(m => { if (m.isMesh) m.castShadow = true; }); return p; };

// ------------------------------------------------------------------ the courtyard (z = 0 is the otlo's front edge; house behind, -z)
export const OTLO_H = 4;   // the otlo is 4 units high; kids stand on the courtyard floor (y = 0) in front of it
export function buildSet(scene) {
  setSeed(31);
  const g = new Grid();
  // floor: cream and terracotta checker tiles
  for (let x = -70; x <= 70; x++) for (let z = -30; z <= 80; z++) g.set(x, -1, z, ((x >> 2) + (z >> 2)) & 1 ? '#E9D9B8' : '#C96F4A');
  // otlo: a long plinth with a teak edge and two steps in the middle
  g.fill(-46, 0, -14, 46, OTLO_H - 1, -1, (x, y, z) => y === OTLO_H - 1 ? (z === -1 ? '#8A5A32' : '#D8C8A8') : (z === -1 && y % 2 ? '#B8A68A' : '#CBB894'));
  g.fill(-6, 0, 0, 6, 1, 2, '#CBB894'); g.fill(-6, 0, 0, 6, 0, 4, '#BFAE8C');
  // house wall: lime wash with an ochre band, a blue door, a green-shuttered window each side, a jharokho above
  g.fill(-46, OTLO_H, -16, 46, OTLO_H + 30, -14, (x, y) => y < OTLO_H + 3 ? '#C98A3A' : (y > OTLO_H + 27 ? '#9A4E2A' : '#F3EAD6'));
  g.clear(-5, OTLO_H, -14, 5, OTLO_H + 16, -14);
  g.fill(-5, OTLO_H, -15, 5, OTLO_H + 16, -15, (x, y) => (Math.abs(x) === 5 || y === OTLO_H + 16) ? '#6A4226' : (x === 0 ? '#1E3F7A' : ((y % 4 === 1 && Math.abs(x) % 3 === 1) ? '#E8B84A' : '#2C5BA8')));
  [-26, 26].forEach(cx => { g.fill(cx - 7, OTLO_H + 7, -14, cx + 7, OTLO_H + 18, -14, (x, y) => (Math.abs(x - cx) >= 6 || y === OTLO_H + 7 || y === OTLO_H + 18) ? '#6A4226' : ((Math.abs(x - cx) === 0) ? '#1E6A4A' : '#2E8A5E')); });
  // toran over the door: marigold + mango leaves
  for (let x = -9; x <= 9; x++) { const y = OTLO_H + 19 - Math.round((1 - (x / 9) ** 2) * 2); g.set(x, y, -13, x % 2 ? '#F29E1F' : '#F7C430'); if (x % 3 === 0) { g.set(x, y - 1, -13, '#3E8A3A'); g.set(x, y - 2, -13, '#3E8A3A'); } }
  // tulsi kyaro on the left of the courtyard
  g.fill(-34, 0, 14, -28, 5, 20, (x, y, z) => y === 5 ? '#B8482E' : (y % 2 ? '#E0C27A' : '#D9B66A')); ell(g, -31, 9, 17, 3, 3.5, 3, (x, y) => y > 10 ? '#5FAE4A' : '#3E8A3A', () => rnd() < .85);
  // neem tree, right
  { const tx = 40, tz = 22; for (let y = 0; y < 26; y++) { g.set(tx, y, tz, '#5A3A22'); g.set(tx + 1, y, tz, '#4A2E18'); g.set(tx, y, tz + 1, '#4A2E18'); }
    ell(g, tx, 32, tz, 14, 7, 12, (x, y) => y > 34 ? '#6DB84E' : (rnd() < .4 ? '#3E8A3A' : '#4E9E3E'), (x, y, z, d) => rnd() < 1 - d * .25); }
  // potted plants on the otlo
  [[-40, -6], [-16, -6], [16, -6], [40, -6]].forEach(([px, pz]) => { g.fill(px - 2, OTLO_H, pz - 2, px + 2, OTLO_H + 3, pz + 2, '#C0562E'); ell(g, px, OTLO_H + 6, pz, 3, 3, 3, (x, y) => y > OTLO_H + 7 ? '#7CC25A' : '#4E9E3E', () => rnd() < .8); });
  // compound wall at the sides and a far back hedge
  g.fill(-70, 0, -30, -68, 10, 80, (x, y) => y === 10 ? '#C96F4A' : '#EFE3C8'); g.fill(68, 0, -30, 70, 10, 80, (x, y) => y === 10 ? '#C96F4A' : '#EFE3C8');
  const mesh = build(g, { scale: 1, ao: .3, jitterAmt: .8, emissiveBoost: 1.3 }); mesh.traverse(m => { if (m.isMesh) { m.receiveShadow = true; m.castShadow = true; } });
  scene.add(mesh); return mesh;
}

// ------------------------------------------------------------------ props (each a Group centred on its base, facing +z = the camera side)
export const PROPS = {
  gol: () => part(g => {                                             // ગોળ: a lump of jaggery on a steel thali
    cylY(g, 0, 0, 0, 0, 11, 11, '#C8CDD2'); for (let a = 0; a < 64; a++) { const t = a / 64 * 6.283; g.set(Math.round(Math.cos(t) * 11), 1, Math.round(Math.sin(t) * 11), '#DDE2E6'); }
    ell(g, 0, 5, 0, 7, 5, 6, (x, y, z) => (x * 7 + y * 3 + z * 5) % 9 === 0 ? '#8A4A16' : (y > 7 ? '#C07A2E' : '#A65E1E'), (x, y, z, d) => y >= 1 && d < 1 - rnd() * .12);
    ell(g, 7, 3, 5, 2.4, 2, 2, '#B06A24'); }, .45),
  goal: () => part(g => {                                            // ગોલ: a white goal with a net
    const W = 26, H = 16, Dp = 9;
    for (let y = 0; y <= H; y++) { g.set(-W, y, 0, '#FFFFFF'); g.set(-W + 1, y, 0, '#FFFFFF'); g.set(W, y, 0, '#FFFFFF'); g.set(W - 1, y, 0, '#FFFFFF'); }
    for (let x = -W; x <= W; x++) { g.set(x, H, 0, '#FFFFFF'); g.set(x, H - 1, 0, '#FFFFFF'); }
    for (let x = -W; x <= W; x += 3) for (let z = -Dp; z <= 0; z++) g.set(x, H - Math.round(-z * .6), z, '#D8DEE6');
    for (let y = 0; y <= H; y += 3) for (let x = -W; x <= W; x++) g.set(x, y, -Dp + Math.round((H - y) * 0), '#D8DEE6');
    for (let y = 0; y <= H; y++) for (let x = -W; x <= W; x += 3) g.set(x, y, -Dp, '#D8DEE6');
    for (let z = -Dp; z <= 0; z++) for (let y = 0; y <= H; y += 3) { g.set(-W, y, z, '#D8DEE6'); g.set(W, y, z, '#D8DEE6'); }
  }, .5),
  ball: () => part(g => ell(g, 0, 0, 0, 4, 4, 4, (x, y, z) => ((x + 9) % 4 < 2) !== ((y + 9) % 4 < 2) !== ((z + 9) % 4 < 2) ? '#1E1E22' : '#FAFAFA'), .5),
  bubble: () => part(g => {  // scaled small below                                          // ગાળ: a speech bubble full of censored symbols
    ell(g, 0, 0, 0, 22, 12, 2.5, '#FFFFFF'); for (let i = 0; i < 6; i++) g.fill(-10 - i, -11 - i, -2, -6 - i, -11 - i, 2, '#FFFFFF');
    let x = -17; for (const ch of ['#', '@', '$', '%', '!']) { const t = textGrid(ch, { font: '700 20px IN', depth: 1, col: '#D62F3A' });
      for (const k of t.m.keys()) { const [a, b] = k.split(',').map(Number); g.set(x + a, b - t.h / 2, 3, '#D62F3A'); } x += t.w + 1; }
  }, .28),
  nope: () => part(g => { for (let i = -7; i <= 7; i++) for (let w = -1; w <= 1; w++) { g.set(i + w, i, 0, '#E8303A', true); g.set(i + w, -i, 0, '#E8303A', true); } }, .45),
  vaal: () => part(g => {                                            // વાલ: a steel vaatki of vaal beans
    cylY(g, 0, 0, 6, 0, 7, 10, '#C8CDD2', true); for (let a = 0; a < 70; a++) { const t = a / 70 * 6.283; g.set(Math.round(Math.cos(t) * 10), 6, Math.round(Math.sin(t) * 10), '#E6EAEE'); }
    for (let i = 0; i < 110; i++) { const r = Math.sqrt(rnd()) * 8.5, t = rnd() * 6.283, y = 4 + Math.round(rnd() * 3 + (1 - r / 9) * 2.5); const x = Math.round(Math.cos(t) * r), z = Math.round(Math.sin(t) * r);
      const c = rnd() < .5 ? '#E8D2A6' : (rnd() < .5 ? '#D9B886' : '#C89A6A'); g.set(x, y, z, c); g.set(x + 1, y, z, c); if (rnd() < .3) g.set(x, y, z, '#6A4A2E'); }
  }, .45),
  dhol: () => part(g => {                                            // ઢોલ: a barrel drum, red with rope lacing and brass rings
    for (let x = -11; x <= 11; x++) { const r = 7.5 + (1 - (x / 11) ** 2) * 1.6; for (let y = -Math.ceil(r); y <= r; y++) for (let z = -Math.ceil(r); z <= r; z++) { const q = y * y + z * z; if (q <= r * r && q >= (r - 1.4) ** 2 || (Math.abs(x) === 11 && q <= r * r)) {
      let c = Math.abs(x) === 11 ? '#F2E2C0' : ((Math.abs(x) > 9) ? '#D9A83A' : '#C2273A'); if (Math.abs(x) <= 9 && (x + Math.round(Math.atan2(y, z) * 6)) % 5 === 0) c = '#F4EEDF'; g.set(x, y, z, c); } } }
  }, .45),
  stick: () => part(g => { for (let y = 0; y <= 16; y++) g.set(0, y, 0, '#7A4A22'); ell(g, 0, 17, 0, 1.2, 1.2, 1.2, '#5A3418'); }, .45),
  glass: () => part(g => { cylY(g, 0, 0, 12, 0, 3.4, 4, (x, y, z) => y < 10 ? '#FFFFFF' : '#CFE6F2', true); cylY(g, 0, 1, 9, 0, 2.6, 3.2, '#FFFFFF'); }, .45),
  spill: () => part(g => { for (let x = -16; x <= 16; x++) for (let z = -10; z <= 10; z++) { const r = Math.hypot(x / 16, z / 10) + Math.sin(x * .7) * .06 + Math.cos(z * .9) * .06; if (r < 1) g.set(x, 0, z, '#FFFFFF'); } for (let i = 0; i < 5; i++) for (let y = -1; y >= -6 + i; y--) g.set(12 + i * 2 - 4, y, 9, '#FFFFFF'); }, .45, { emissiveBoost: 1 }),
  plate: () => part(g => { cylY(g, 0, 0, 0, 0, 12, 12, '#C8CDD2'); for (let a = 0; a < 64; a++) { const t = a / 64 * 6.283; g.set(Math.round(Math.cos(t) * 12), 1, Math.round(Math.sin(t) * 12), '#DDE2E6'); } }, .45),
  table: () => part(g => { g.fill(-14, 9, -9, 14, 10, 9, (x, y, z) => y === 10 ? ((x + z) % 2 ? '#B0683A' : '#A45E34') : '#8A4E2A'); [[-12, -7], [12, -7], [-12, 7], [12, 7]].forEach(([x, z]) => g.fill(x, 0, z, x + 1, 8, z + 1, '#7A4424')); }, .5),
};
