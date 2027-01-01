// Chibi micro-voxel characters (0.34 world units per voxel): big expressive heads, rounded (ellipsoid) forms,
// catch-lit eyes, blush, shaped hair. Pivoted parts for animation: root > legs, torso > [armL, armR, head > (eyesOpen|eyesClosed|mouth)].
// Faces +X. Feet at y=0.
import * as THREE from 'three';
import { Grid, build } from './voxel.js';

export const S = 0.34;
const ell = (g, cx, cy, cz, rx, ry, rz, col, test) => { for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let z = Math.floor(cz - rz); z <= Math.ceil(cz + rz); z++) {
  const d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + ((z - cz) / rz) ** 2; if (d <= 1 && (!test || test(x, y, z, d))) g.set(x, y, z, typeof col === 'function' ? col(x, y, z, d) : col); } };
const cyl = (g, cx, y0, y1, cz, r0, r1, col, rx = 1) => { for (let y = y0; y <= y1; y++) { const r = r0 + (r1 - r0) * (y - y0) / Math.max(1, y1 - y0); for (let x = Math.floor(cx - r * rx); x <= Math.ceil(cx + r * rx); x++) for (let z = Math.floor(cz - r); z <= Math.ceil(cz + r); z++) if (((x - cx) / (r * rx)) ** 2 + ((z - cz) / r) ** 2 <= 1) g.set(x, y, z, typeof col === 'function' ? col(x, y, z) : col); } };
function part(fn) { const g = new Grid(); fn(g); const p = new THREE.Group(); p.add(build(g, { scale: S, ao: .06, jitterAmt: .5, emissiveBoost: 1.1 })); return p; }

export function person(o) {
  const root = new THREE.Group();
  const legs = part(g => {
    if (o.skirt) {
      for (let y = 0; y <= 15; y++) { const r = 6.2 + (15 - y) * 0.2; for (let x = -Math.ceil(r); x <= Math.ceil(r); x++) for (let z = -Math.ceil(r); z <= Math.ceil(r); z++) { const d = (x * x + z * z) / (r * r); if (d > 1) continue;
        let c = y <= 1 ? o.border : (y === 2 ? o.skirtB : o.skirt); if (y > 2 && d > .72 && (x * 3 + z * 5 + y * 7) % 13 === 0) { g.set(x, y, z, o.mirrorDim ? '#D8CBA8' : '#F6EBC8', !o.mirrorDim); continue; }
        if (y > 2 && (x + z + y) % 7 === 0 && d > .72) c = o.skirtB; g.set(x, y, z, c); } }
    } else {
      [-2.6, 2.6].forEach(z => { cyl(g, 0, 2, 13, z, 2.4, 2.8, o.lower); ell(g, 1, 1, z, 3.2, 1.3, 1.8, o.shoe); g.set(4, 2, Math.round(z), o.shoe); });
    }
  });
  root.add(legs);
  const torso = part(g => {
    for (let y = 0; y <= 15; y++) { const w = o.skirt ? (y < 5 ? 4.6 : 5.4) : 5.8 + (y > 11 ? -0.4 : 0), dpt = o.skirt ? 3.4 : 3.9;
      for (let x = -Math.ceil(dpt); x <= Math.ceil(dpt); x++) for (let z = -Math.ceil(w); z <= Math.ceil(w); z++) if ((x / dpt) ** 2 + (z / w) ** 2 <= 1) {
        let c = o.top; if (o.skirt && y < 5 && !o.cover) c = o.skin;
        if (!o.skirt && x >= 3 && z === 0 && y % 3 === 1 && y > 6) c = o.button;
        g.set(x, y, z, c); } }
    if (!o.skirt) for (let y = -4; y < 0; y++) { const w = 6.3, dpt = 4.2; for (let x = -4; x <= 4; x++) for (let z = -6; z <= 6; z++) if ((x / dpt) ** 2 + (z / w) ** 2 <= 1) g.set(x, y, z, y === -4 ? o.trim : o.top); }
    if (o.stole) for (let y = 2; y <= 15; y++) { const z = Math.round(-5 + (y - 2) * 0.62); g.set(4, y, z, o.stole); g.set(4, y, z + 1, o.stole); g.set(3, y, z + 1, o.stole); }
    { const sw = o.skirt ? 5.0 : 5.6; [-1, 1].forEach(sd => ell(g, 0, 13.2, sd * sw, 2.3, 2.1, 2.3, o.top)); }
    cyl(g, 0, 15, 17, 0, 1.6, 1.6, o.skin);
    if (o.necklace) for (let z = -2; z <= 2; z++) g.set(2, 15, z, '#E8B84A', true);
  });
  torso.position.y = (o.skirt ? 15 : 13) * S; root.add(torso);
  const arm = side => part(g => { cyl(g, 0, -12, 0, 0, 1.7, 2.0, o.sleeve || o.top); if (o.shortSleeve) cyl(g, 0, -12, -5, 0, 1.4, 1.5, o.skin); ell(g, 0.3, -13.5, 0, 1.7, 1.8, 1.7, o.skin);
    if (o.bangles) { cyl(g, 0, -11, -10, 0, 1.6, 1.6, '#E8B84A'); } });
  const armL = arm(-1), armR = arm(1);
  const az = o.skirt ? 5.7 : 6.5; armL.position.set(0, 13.6 * S, -az * S); armR.position.set(0, 13.6 * S, az * S); torso.add(armL, armR);
  const head = new THREE.Group(); head.position.y = 17 * S; torso.add(head);
  // ---- head at a finer voxel (HS) for expressive faces
  const HS = 0.235, rx = 9.6, ry = 11, rz = 9.9, cy = 11;
  const hpart = fn => { const g = new Grid(); fn(g); const p = new THREE.Group(); p.add(build(g, { scale: HS, ao: 0, jitterAmt: .35, emissiveBoost: 1.1 })); return p; };
  const PW = 3.2;   // superellipse in the horizontal plane: a flatter face, fewer voxel terraces
  const surf = (y, z) => { const a = Math.max(0, 1 - ((y - cy) / ry) ** 2); const b = Math.pow(a, PW / 2) - Math.pow(Math.abs(z / rz), PW); return Math.floor(rx * Math.pow(Math.max(0, b), 1 / PW)); };
  const headFill = (g, col) => { for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let z = -Math.ceil(rz); z <= Math.ceil(rz); z++) { const xs = surf(y, z); if (Math.pow(Math.max(0, 1 - ((y - cy) / ry) ** 2), PW / 2) - Math.pow(Math.abs(z / rz), PW) < 0) continue; for (let x = -xs; x <= xs; x++) g.set(x, y, z, col); } };
  const mix = (a, b, t) => '#' + new THREE.Color(a).lerp(new THREE.Color(b), t).getHexString();
  const skull = hpart(g => {
    headFill(g, o.skin);
    // ears
    [-1, 1].forEach(sd => ell(g, -0.5, cy - 0.5, sd * 9.6, 1.4, 2.4, 1.2, o.skinD));
    // nose
    g.set(surf(9, 0) + 1, 9, 0, o.skinD); g.set(surf(10, 0) + 1, 10, 0, o.skin);
    // blush
    [-1, 1].forEach(sd => { for (let z = 5; z <= 6; z++) g.set(surf(8, sd * z), 8, sd * z, mix(o.skin, o.blush, .55)); });
    // hair
    const hairTest = (x, y, z, d) => d > .55 && ((x < -1.5 && y > 3) || (x <= 2 && y > 13) || y > 17.5);
    ell(g, -0.6, cy + 0.8, 0, rx + 1.3, ry + 1.2, rz + 1.2, o.hair, hairTest);
    for (let z = -8; z <= 8; z++) { const fy = 18 - Math.round(Math.abs(z - (o.part || 0)) * 0.25); for (let y = fy; y <= 20; y++) g.set(surf(Math.min(y, 19), z) + 1, y, z, o.hair); }
    if (o.mustache) { for (let z = -3; z <= 3; z++) g.set(surf(7.6, z) + 1, 7, z, o.hair);  }
    if (o.bun) ell(g, -10.4, cy + 1, 0, 3.4, 3.8, 3.8, o.hair);
    if (o.gajra) for (let a = 0; a < 16; a++) { const t = a / 16 * Math.PI * 2; g.set(-12, Math.round(cy + 1 + Math.sin(t) * 4.4), Math.round(Math.cos(t) * 4.4), '#F7F2E8'); }
    if (o.bindi) g.set(surf(15, 0) + 1, 15, 0, '#D62828', true);
    if (o.nosering) g.set(surf(9, -2) + 1, 8, -2, '#F0C24A', true);
    if (o.earring) [-1, 1].forEach(sd => { g.set(-0.5, cy - 3, sd * 10.5, '#F0C24A', true); g.set(-0.5, cy - 4, sd * 10.5, '#F0C24A', true); });
    if (o.cap) { for (let y = 19; y <= 23; y++) for (let z = -9; z <= 9; z++) for (let x = -9; x <= 9; x++) { const r = 9.6 - (y - 19) * 0.25; if (x * x + z * z <= r * r && (x * x + z * z >= (r - 1.4) ** 2 || y === 23)) g.set(x, y, z, (y === 19) ? o.capB : o.cap); } }
    if (o.dupattaHead) ell(g, -1.8, cy + 1.4, 0, rx + 2.3, ry + 2.4, rz + 2.4, (x, y, z) => (o.dots && (x * 5 + y * 3 + z * 7) % 6 === 0) ? o.dupattaB : ((!o.dots && Math.abs(x + 0.5) < 1 && y > 20) ? o.dupattaB : o.dupatta), (x, y, z, d) => d > .7 && x < -0.5 && y > 4);
  });
  skull.position.y = -1 * HS; head.add(skull);
  const eye = (closed) => hpart(g => { [-1, 1].forEach(sd => {
    const z0 = sd < 0 ? -5 : 2;   // eye spans z0..z0+2
    if (!closed) { for (let y = 10; y <= 13; y++) for (let z = z0; z <= z0 + 2; z++) { g.set(surf(y, z), y, z, (y === 13 && (sd < 0 ? z === z0 + 2 : z === z0)) ? '#F6F2EA' : (y <= 10 ? '#3A2420' : '#150D10')); }
      if (o.lashes) { const zo = sd < 0 ? z0 - 1 : z0 + 3; g.set(surf(13, zo) + 1, 13, zo, '#150D10'); g.set(surf(14, zo) + 1, 14, zo + (sd < 0 ? -1 : 1), '#150D10'); } }
    else { for (let z = z0 - 1; z <= z0 + 3; z++) { const y = (z === z0 - 1 || z === z0 + 3) ? 12 : 11; g.set(surf(y, z) + 1, y, z, '#150D10'); } }
    for (let z = z0 - 1; z <= z0 + 3; z++) { const y = 15 + ((z === z0 || z === z0 + 1 || z === z0 + 2) ? 1 : 0); g.set(surf(y, z) + 1, y, z, o.brow || o.hair); }
  }); });
  const eyesOpen = eye(false), eyesClosed = eye(true);
  const mouth = hpart(g => { for (let z = -1; z <= 1; z++) g.set(surf(6, z) + 1, 6, z, o.lip); g.set(surf(7, -2) + 1, 7, -2, o.lip); g.set(surf(7, 2) + 1, 7, 2, o.lip); });
  [eyesOpen, eyesClosed, mouth].forEach(p => p.position.y = -1 * HS);
  eyesClosed.visible = false; head.add(eyesOpen, eyesClosed, mouth);
  root.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = false; } });
  root.userData = { legs, torso, armL, armR, head, eyesOpen, eyesClosed, mouth, setEyes: open => { eyesOpen.visible = open; eyesClosed.visible = !open; } };
  return root;
}

export const HERO = { skin: '#C98B63', skinD: '#AE7050', blush: '#D27A6A', lip: '#7E3A32', hair: '#1E1719', top: '#F1E6CC', trim: '#C9A24A', button: '#C9A24A',
  lower: '#E6D8BC', shoe: '#6A3A22', stole: '#9A2338', mustache: true, part: -2 };
export const HEROINE = { skin: '#D39A72', skinD: '#B67D5C', blush: '#E07C78', lip: '#B23A48', hair: '#1C1416', brow: '#2A1A18', lashes: true, top: '#A51E30', shortSleeve: true,
  skirt: '#1E7A52', skirtB: '#14603F', border: '#D9A83A', dupatta: '#E9B23C', dupattaB: '#D62828', dupattaHead: true, bindi: true, nosering: true, earring: true,
  bun: true, gajra: true, necklace: true, bangles: true, part: 0 };

export const DEVAR = { skin: '#C98B63', skinD: '#AE7050', blush: '#D88070', lip: '#8E4038', hair: '#1E1719', top: '#F2B632', trim: '#D62F2A', button: '#D62F2A',
  lower: '#F4EEDF', shoe: '#7A4A22', cap: '#F4EEDF', capB: '#D62F2A', part: 1 };
export const BRIDE = { ...HEROINE, top: '#B81E36', skirt: '#C2273A', skirtB: '#9E1A2E', border: '#E8B23A', dupatta: '#D62F3A', dupattaB: '#F2C04A' };
export const GROOM = { ...HERO, top: '#F4E9D0', stole: '#C2273A', trim: '#E8B23A' };
