// The set: a clearing in the Gir at dusk, near a Maldhari nes. Dry golden grass, rocky knolls, flat-topped babool trees,
// a low mud hut with a thatched roof inside a thorn fence (vado), hills behind. 1 voxel = 1 world unit. Girl stands near (0,1,0).
import * as THREE from 'three';
import { Grid, build, rnd, setSeed } from './voxel.js';

export const C = { grassA: '#B89A55', grassB: '#A4884A', grassC: '#C8AC66', dirt: '#8C6A45', rock: '#7E705F', rockD: '#5F5447', rockL: '#9A8B76',
  bark: '#4A3020', barkD: '#34200F', leaf: '#5C7632', leafD: '#465D26', leafL: '#72893C', mud: '#A8744A', mudD: '#8C5E3A', thatch: '#C9A25A', thatchD: '#A6833E',
  thorn: '#5A4030', glow: '#FFB25A', hill: '#6F6A5A', hillD: '#5A5648' };

const ell = (g, cx, cy, cz, rx, ry, rz, col, test) => { for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let z = Math.floor(cz - rz); z <= Math.ceil(cz + rz); z++) {
  const d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + ((z - cz) / rz) ** 2; if (d <= 1 && (!test || test(x, y, z, d))) g.set(x, y, z, typeof col === 'function' ? col(x, y, z, d) : col); } };

export function hgt(x, z) {   // terrain height: flat clearing, gentle rises, knolls, hills far behind (-z)
  let h = 0;
  h += 1.6 * Math.sin(x * .07) * Math.cos(z * .05) + 1.2 * Math.sin((x + z) * .04);
  const knoll = (kx, kz, r, a) => { const d = Math.hypot(x - kx, z - kz) / r; return d < 1 ? a * (1 - d * d) : 0; };
  h += knoll(-46, -30, 22, 9) + knoll(52, -40, 26, 11) + knoll(-20, -95, 40, 26) + knoll(40, -110, 46, 34) + knoll(-70, -80, 30, 18) + knoll(90, -70, 30, 16);
  const clear = Math.hypot(x, z + 4) < 30 ? (1 - Math.hypot(x, z + 4) / 30) : 0;
  return Math.max(0, Math.round(h * (1 - clear * .8)));
}

export function buildGir(scene) {
  setSeed(777);
  const g = new Grid();
  for (let x = -110; x <= 110; x++) for (let z = -140; z <= 60; z++) {
    const h = hgt(x, z);
    for (let y = Math.max(0, h - 2); y <= h; y++) {
      let c = y < h ? C.dirt : ((x * 7 + z * 13) % 7 < 2 ? C.grassB : ((x * 3 + z * 5) % 11 < 2 ? C.grassC : C.grassA));
      if (h > 14) c = y === h ? ((x + z) % 3 ? C.hill : C.hillD) : C.hillD;
      else if (h > 6 && (x * 11 + z * 7) % 5 === 0) c = C.rock;
      g.set(x, y, z, c);
    }
    // dry grass tufts
    if (h < 6 && rnd() < .018 && Math.hypot(x, z + 4) > 10) { g.set(x, h + 1, z, C.grassC); }
  }
  // a dirt path from the nes into the clearing
  for (let z = -40; z <= 20; z++) for (let w = -2; w <= 2; w++) { const x = Math.round(Math.sin(z * .08) * 6) + w; const h = hgt(x, z); g.set(x, h, z, C.dirt); }
  // boulders
  const boulder = (bx, bz, r) => { const b = hgt(bx, bz); ell(g, bx, b + r * .5, bz, r * 1.2, r * .8, r, (x, y) => y > b + r * .9 ? C.rockL : (rnd() < .2 ? C.rockD : C.rock)); };
  [[-34, -12, 2.5], [36, -8, 3], [-34, 14, 2], [30, 14, 2.5], [8, -54, 4], [-30, -40, 3]].forEach(a => boulder(...a));
  // babool (acacia): crooked trunk that forks, flat wide canopy
  const babool = (tx, tz, H = 16, R = 9) => { const b = hgt(tx, tz); let x = tx, z = tz;
    for (let y = b; y < b + H * .6; y++) { g.set(Math.round(x), y, Math.round(z), C.bark); g.set(Math.round(x) + 1, y, Math.round(z), C.barkD); x += (rnd() - .5) * .5; z += (rnd() - .5) * .5; }
    [[-1, 0], [1, .4], [0, -1]].forEach(([dx, dz]) => { let bx = x, bz = z; for (let y = b + H * .6; y < b + H; y++) { bx += dx * .6; bz += dz * .6; g.set(Math.round(bx), Math.round(y), Math.round(bz), C.bark); } });
    ell(g, x, b + H + .5, z, R, 2.2, R * .8, (xx, yy) => yy > b + H + 1 ? C.leafL : (rnd() < .4 ? C.leafD : C.leaf), (xx, yy, zz, d) => rnd() < .9 - d * .3);
    ell(g, x - R * .5, b + H - 1, z + 2, R * .55, 1.6, R * .5, C.leafD, () => rnd() < .8); };
  [[-30, -8, 17, 10], [34, -14, 19, 11], [-14, -34, 15, 8], [20, -48, 18, 10], [-52, -18, 16, 9], [56, 4, 15, 9], [-40, 28, 14, 8], [44, 30, 14, 8], [0, -70, 20, 12], [-70, -50, 18, 10], [70, -60, 18, 10]].forEach(a => babool(...a));
  // thicket (jali) where the lion waits: dense low bushes at the clearing's far right
  for (let i = 0; i < 26; i++) { const bx = 22 + rnd() * 24, bz = -40 + rnd() * 12; const b = hgt(bx | 0, bz | 0); ell(g, bx, b + 2, bz, 3 + rnd() * 2, 2.2 + rnd(), 3, () => rnd() < .5 ? C.leafD : C.leaf, () => rnd() < .85); }
  // the nes: low mud hut, thatched roof, inside a thorn fence; a warm lamp in the doorway
  const NX = -12, NZ = -24, nb = hgt(NX, NZ);
  g.fill(NX - 8, nb + 1, NZ - 6, NX + 8, nb + 7, NZ + 6, (x, y, z) => (y + x) % 5 === 0 ? C.mudD : C.mud);
  g.clear(NX - 7, nb + 1, NZ - 5, NX + 7, nb + 6, NZ + 5);
  g.clear(NX - 1, nb + 1, NZ + 6, NX + 1, nb + 5, NZ + 6);
  g.fill(NX - 1, nb + 1, NZ + 3, NX + 1, nb + 4, NZ + 3, C.glow, true);
  for (let i = 0; i < 6; i++) g.fill(NX - 10 + i, nb + 8 + i, NZ - 8 + i, NX + 10 - i, nb + 8 + i, NZ + 8 - i, (x, y, z) => (x + z) % 2 ? C.thatch : C.thatchD);
  for (let a = 0; a < 120; a++) { const t = a / 120 * Math.PI * 2; if (t > 1.3 && t < 1.8) continue; const fx = Math.round(NX + Math.cos(t) * 20), fz = Math.round(NZ + Math.sin(t) * 15); const b = hgt(fx, fz);
    g.set(fx, b + 1, fz, C.thorn); g.set(fx, b + 2, fz, C.thorn); if (a % 3 === 0) g.set(fx, b + 3, fz, C.thorn); }
  const mesh = build(g, { scale: 2, ao: .3, jitterAmt: 1, emissiveBoost: 1.6 });
  scene.add(mesh);
  return { mesh, nes: new THREE.Vector3(NX * 2, nb * 2 + 1, NZ * 2) };
}

// ---------------- animals (their own finer voxels, pivoted parts) ----------------
const part = (fn, s) => { const g = new Grid(); fn(g); const p = new THREE.Group(); p.add(build(g, { scale: s, ao: .08, jitterAmt: .6, emissiveBoost: 1.4 })); return p; };
const cylY = (g, cx, y0, y1, cz, r0, r1, col) => { for (let y = y0; y <= y1; y++) { const r = r0 + (r1 - r0) * (y - y0) / Math.max(1, y1 - y0); for (let x = Math.floor(cx - r); x <= Math.ceil(cx + r); x++) for (let z = Math.floor(cz - r); z <= Math.ceil(cz + r); z++) if ((x - cx) ** 2 + (z - cz) ** 2 <= r * r) g.set(x, y, z, col); } };

// Asiatic lion, facing +X. ~9 units long. Parts: root > [hips > (legBL, legBR, tail)], chest > (legFL, legFR, head > jaw)
export function lion() {
  const S = .28, T = '#C99A52', TD = '#A87C3C', TL = '#DDB673', M = '#6E4422', MD = '#4E2E16', N = '#2A1810';
  const root = new THREE.Group();
  const hips = new THREE.Group(); hips.position.set(-4 * S, 18 * S, 0); root.add(hips);
  const body = part(g => { ell(g, 0, 0, 0, 14, 7.5, 6.5, (x, y) => y < -3 ? TL : (y > 5 ? TD : T)); ell(g, 10, 1.5, 0, 7, 8, 7, (x, y) => y < -3 ? TL : T); }, S);
  hips.add(body);
  const leg = (front) => part(g => { cylY(g, 0, -17, 0, 0, 2.4, front ? 3.2 : 3.6, T); ell(g, 1, -17.5, 0, 3, 1.6, 2.6, TL); for (let z = -2; z <= 2; z += 2) g.set(3, -18, z, N); }, S);
  const legBL = leg(false), legBR = leg(false), legFL = leg(true), legFR = leg(true);
  legBL.position.set(-9 * S, -2 * S, -4 * S); legBR.position.set(-9 * S, -2 * S, 4 * S); hips.add(legBL, legBR);
  const chest = new THREE.Group(); chest.position.set(10 * S, 0, 0); hips.add(chest);
  legFL.position.set(2 * S, -2 * S, -4 * S); legFR.position.set(2 * S, -2 * S, 4 * S); chest.add(legFL, legFR);
  const tail = part(g => { for (let i = 0; i < 16; i++) { const x = -i, y = -i * .9 + Math.sin(i * .35) * 2; g.set(x, Math.round(y), 0, T); g.set(x, Math.round(y) + 1, 0, T); } ell(g, -16, -13, 0, 2, 2.6, 2, M); }, S);
  tail.position.set(-14 * S, 2 * S, 0); hips.add(tail);
  const head = new THREE.Group(); head.position.set(8 * S, 6 * S, 0); chest.add(head);
  const skull = part(g => {
    ell(g, -1, 0, 0, 8.5, 10, 10, (x, y, z, d) => (Math.abs(z) > 6 || y > 6 || x < -3) ? (d > .75 ? MD : M) : M, (x, y, z, d) => x <= 1 && (d > .3 || x < -2));   // mane: a ruff behind the face
    ell(g, 3, 1, 0, 5.2, 5.4, 5, T); ell(g, 7, -1, 0, 3.4, 2.6, 3.2, TL);                       // face + muzzle
    g.set(10, 0, 0, N); g.set(10, 0, -1, N); g.set(10, 0, 1, N); g.set(9, 1, 0, N);             // nose
    [-2.5, 2.5].forEach(z => { g.set(6, 3, Math.round(z), '#F2C54A', true); g.set(6, 4, Math.round(z), N); });   // eyes (glow)
    [-4, 4].forEach(z => ell(g, 0, 6, z, 1.4, 1.6, 1.2, TD));                                  // ears
  }, S);
  head.add(skull);
  const jaw = new THREE.Group(); jaw.position.set(5 * S, -3 * S, 0); head.add(jaw);
  jaw.add(part(g => { ell(g, 2.5, -1, 0, 3.4, 1.6, 3, TL); for (let z = -2; z <= 2; z++) g.set(5, 0, z, '#8E2E2A'); [-2, 2].forEach(z => { g.set(5, 1, z, '#F4EEDC'); g.set(5, 2, z, '#F4EEDC'); }); }, S));
  root.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });
  root.userData = { hips, body, chest, head, jaw, tail, legBL, legBR, legFL, legFR, S };
  return root;
}

// Gir cow: red-brown, hump, curved horns, long ears. Facing +X. Parts: root > body, head, legs, tail
export function cow(scale = 1) {
  const S = .3 * scale, B = '#8E3E26', BD = '#6E2E1C', W = '#E9DCC6', HN = '#3A2A20';
  const root = new THREE.Group();
  const body = part(g => { ell(g, 0, 0, 0, 13, 6.5, 6, (x, y) => (y < -3 && x > -4 && x < 6 && scale > .8) ? W : (((x + y) % 9 === 0) ? BD : B)); ell(g, 7, 7, 0, 3.6, 3, 3.2, B); }, S);
  body.position.y = 17 * S; root.add(body);
  const legs = []; [[-9, -3.5], [-9, 3.5], [8, -3.5], [8, 3.5]].forEach(([x, z]) => { const l = part(g => { cylY(g, 0, -15, 0, 0, 1.8, 2.3, B); ell(g, 0, -15.5, 0, 1.8, 1, 1.8, HN); }, S); l.position.set(x * S, 13 * S, z * S); root.add(l); legs.push(l); });
  const head = new THREE.Group(); head.position.set(14 * S, 21 * S, 0); root.add(head);
  head.add(part(g => { ell(g, 2, 0, 0, 5, 4, 3.6, B); ell(g, 6, -2, 0, 2.6, 2.4, 2.8, BD); [-1, 1].forEach(sd => { ell(g, 0, 0, sd * 5.2, 1.2, 3.4, 1.6, B);
    for (let i = 0; i < 6; i++) g.set(-1 - i * .4 | 0, 3 + i, sd * (3 + Math.round(i * .5)), '#D8C8A6'); g.set(3, 1, sd * 3, '#1A1008'); }); }, S));
  const tail = part(g => { for (let i = 0; i < 12; i++) g.set(0, -i, 0, B); ell(g, 0, -13, 0, 1, 2, 1, HN); }, S); tail.position.set(-13 * S, 19 * S, 0); root.add(tail);
  root.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });
  root.userData = { body, head, legs, tail };
  return root;
}

export function stick() {   // the girl's daang: a long staff held in her right hand (pivot at the hand)
  return part(g => { for (let y = -22; y <= 14; y++) { g.set(0, y, 0, y % 6 === 0 ? '#5A3A20' : '#7A5230'); if (y > 10) g.set(0, y, 1, '#7A5230'); } }, .24);
}

export const ground = (x, z) => 2 * hgt(Math.round(x / 2), Math.round(z / 2)) + 1;
