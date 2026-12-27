// The set: an Ahmedabad pol lane at dusk. Two facing havelis (his: indigo plaster; hers: rose plaster) with carved teak
// bands, brackets, a jharokho balcony, arched windows with green shutters, tiled roofs, a chabutro (bird feeder) in the lane,
// kites caught on strings, marigold torans, lanterns. All voxels, built procedurally.
import * as THREE from 'three';
import { Grid, build, rnd } from './voxel.js';

export const C = {
  paveA: '#8A7A6A', paveB: '#6F6256', heroWall: '#3F5FAE', heroWallD: '#2E4686', herWall: '#C8705E', herWallD: '#A35548',
  sideA: '#D8A94A', sideB: '#7FB3A0', sideC: '#E3B58F', teak: '#5A3220', teakL: '#7A4A2E', teakD: '#3A1F14',
  shutter: '#2F8A6E', shutterD: '#1D5A47', lime: '#E9DFC8', tile: '#B4543A', tileD: '#8E3E2A', glow: '#B8642A', glowCore: '#FFD080',
  marigold: '#F29E1F', mariD: '#D9731A', leaf: '#3E7A3A', pigeon: '#7A7F96', interior: '#2A1A14', brass: '#C9852E',
  kite: ['#E2384A', '#F2C230', '#3A7BD5', '#2BB673', '#E8509A'],
};

export function buildWorld(scene) {
  const g = new Grid();
  // ---- lane paving
  for (let x = -15; x <= 15; x++) for (let z = -90; z <= 40; z++) g.set(x, 0, z, ((x * 7 + z * 13) % 5 < 2) ? C.paveB : C.paveA);
  for (let z = -90; z <= 40; z++) { g.set(-14, 1, z, C.paveB); g.set(14, 1, z, C.paveB); }   // kerb
  // ---- a haveli facade builder. side = -1 (left, facing +x) or +1 (right, facing -x)
  const haveli = (side, z0, z1, H, wall, wallD, opts = {}) => {
    const fx = side < 0 ? -16 : 16, dir = -side;           // facade plane x, and the direction toward the lane
    const back = fx - dir * 14;
    // walls (front 2 thick + roof slab + side caps); interior hollow
    g.fill(fx, 1, z0, fx - dir, H, z1, (x, y, z) => ((y + z) % 9 === 0 && rnd() < .3) ? wallD : wall);
    g.fill(fx - dir * 2, H, z0, back, H, z1, wallD);
    // plinth
    g.fill(fx + dir, 1, z0, fx + dir, 3, z1, C.lime);
    // floor bands (teak) with brackets
    [20, 40].forEach(y => { if (y >= H) return;
      g.fill(fx + dir, y, z0, fx + dir * 2, y + 1, z1, C.teak);
      g.fill(fx + dir, y + 2, z0, fx + dir, y + 2, z1, C.teakL);
      for (let z = z0 + 2; z <= z1 - 2; z += 5) { g.set(fx + dir, y - 1, z, C.teakD); g.set(fx + dir, y - 2, z, C.teakD); g.set(fx + dir * 2, y - 1, z, C.teakD); g.set(fx + dir, y - 3, z, C.teak); }
    });
    // roof: sloped clay tiles toward the lane
    for (let i = 0; i < 6; i++) g.fill(fx + dir * (3 - i), H + 1 + i, z0 - 1, fx + dir * (3 - i), H + 1 + i, z1 + 1, (x, y, z) => (z % 2 ? C.tile : C.tileD));
    // window builder (arched, shutters open toward the lane, warm interior)
    const win = (zc, y0, w = 4, h = 7, lit = true) => {
      g.clear(fx, y0, zc - w / 2, fx - dir, y0 + h, zc + w / 2 - 1);
      for (let z = zc - w / 2; z < zc + w / 2; z++) for (let y = y0; y <= y0 + h; y++) g.set(fx - dir * 3, y, z, lit ? (y > y0 + 1 ? C.glow : C.interior) : C.interior, lit && y > y0 + 1);
      // arch: round off top corners
      g.set(fx, y0 + h, zc - w / 2, wall); g.set(fx, y0 + h, zc + w / 2 - 1, wall);
      // teak frame + sill
      g.fill(fx + dir, y0 - 1, zc - w / 2 - 1, fx + dir, y0 - 1, zc + w / 2, C.teak);
      g.fill(fx + dir, y0 + h + 1, zc - w / 2, fx + dir, y0 + h + 1, zc + w / 2 - 1, C.teakL);
      // shutters open outward, perpendicular-ish
      for (let y = y0; y < y0 + h; y++) { g.set(fx + dir, y, zc - w / 2 - 1, (y % 2) ? C.shutter : C.shutterD); g.set(fx + dir * 2, y, zc - w / 2 - 1, C.shutterD);
        g.set(fx + dir, y, zc + w / 2, (y % 2) ? C.shutter : C.shutterD); g.set(fx + dir * 2, y, zc + w / 2, C.shutterD); }
    };
    // door with marigold toran
    const door = (zc) => { g.clear(fx, 2, zc - 3, fx - dir, 15, zc + 2); g.fill(fx - dir * 3, 2, zc - 3, fx - dir * 3, 15, zc + 2, C.teakD);
      g.fill(fx + dir, 16, zc - 4, fx + dir, 17, zc + 3, C.teak);
      for (let z = zc - 4; z <= zc + 3; z++) { g.set(fx + dir * 2, 15, z, z % 2 ? C.marigold : C.mariD); if (z % 2 === 0) g.set(fx + dir * 2, 14, z, C.leaf); } };
    return { fx, dir, win, door };
  };
  // HIS haveli (left) and HERS (right)
  const his = haveli(-1, -40, 20, 60, C.heroWall, C.heroWallD);
  const her = haveli(1, -40, 20, 60, C.herWall, C.herWallD);
  his.door(-22); her.door(-26);
  [-30, -18, 12].forEach(z => his.win(z, 44)); [-33, -12, 8].forEach(z => her.win(z, 44));
  [-32, 13].forEach(z => his.win(z, 25)); [-30, -14].forEach(z => her.win(z, 25));
  // HER main window (the hero window of the story): wider, at first floor, z=0, with a sill pot and a diya
  her.win(0, 24, 10, 15);
  g.fill(15, 23, -5, 13, 23, 4, C.lime);   // sill projecting into the lane
  [-4, 3].forEach(z => { g.fill(13, 24, z, 13, 25, z, C.tileD); g.set(13, 26, z, C.leaf); g.set(13, 27, z, C.marigold); });
  // HIS jharokho balcony (first floor, z -6..8) with railing, pillars and a canopy
  g.fill(-15, 20, -7, -8, 20, 9, C.teak);
  for (let z = -7; z <= 9; z++) { g.set(-8, 26, z, C.teakL); if (z % 2 === 0) for (let y = 21; y <= 25; y++) g.set(-8, y, z, C.teak); else { g.set(-8, 21, z, C.teak); g.set(-8, 23, z, C.teakD); } }
  for (let x = -15; x <= -8; x++) { g.set(x, 26, -7, C.teakL); g.set(x, 26, 9, C.teakL); if (x % 2 === 0) for (let y = 21; y <= 25; y++) { g.set(x, y, -7, C.teak); g.set(x, y, 9, C.teak); } }
  [[-8, -7], [-8, 9]].forEach(([x, z]) => g.fill(x, 27, z, x, 37, z, C.teakD));
  for (let i = 0; i < 3; i++) g.fill(-15, 38 + i, -8 - i, -7 + i, 38 + i, 10 + i, (x, y, z) => (z % 2 ? C.tile : C.tileD));
  g.clear(-16, 21, -4, -17, 34, 5); g.fill(-19, 21, -4, -19, 34, 5, C.glow, true);   // the room behind him glows
  // lanterns hanging from his canopy and over the lane
  const lanterns = [[-9, 34, -6], [-9, 34, 8], [0, 42, -14], [0, 46, 14]];
  lanterns.forEach(([x, y, z]) => { g.set(x, y + 2, z, C.teakD); g.fill(x, y - 1, z, x, y, z, C.glowCore, true); g.set(x, y - 2, z, C.brass); });
  // side houses down the lane for depth
  const side = (sideSign, z0, z1, H, col) => { const fx = sideSign < 0 ? -16 : 16, dir = -sideSign;
    g.fill(fx, 1, z0, fx - dir, H, z1, col); for (let i = 0; i < 5; i++) g.fill(fx + dir * (2 - i), H + 1 + i, z0, fx + dir * (2 - i), H + 1 + i, z1, (x, y, z) => (z % 2 ? C.tile : C.tileD));
    for (let z = z0 + 3; z < z1 - 3; z += 7) for (let y of [8, 26]) if (y + 7 < H) { g.clear(fx, y, z, fx - dir, y + 6, z + 2); g.fill(fx - dir * 3, y, z, fx - dir * 3, y + 6, z + 2, rnd() < .5 ? C.glow : C.interior, false); }
    g.fill(fx + dir, 20, z0, fx + dir, 21, z1, C.teak); };
  side(-1, -70, -41, 46, C.sideA); side(1, -72, -41, 52, C.sideB); side(-1, -90, -71, 54, C.sideC); side(1, -90, -73, 40, C.sideA);
  // the chabutro (bird feeder) in the lane
  const cz = -52; g.fill(-4, 1, cz - 4, 4, 3, cz + 4, C.lime); g.fill(-1, 4, cz - 1, 1, 30, cz + 1, C.lime);
  g.fill(-5, 31, cz - 5, 5, 31, cz + 5, C.teak); for (let i = 0; i < 4; i++) g.fill(-4 + i, 35 + i, cz - 4 + i, 4 - i, 35 + i, cz + 4 - i, i % 2 ? C.herWall : C.lime);
  [[-5, -5], [5, -5], [-5, 5], [5, 5]].forEach(([x, z]) => g.fill(x, 32, cz + z, x, 34, cz + z, C.teakD));
  [[-3, 1], [2, -3], [4, 3], [0, 0]].forEach(([x, z]) => { g.set(x, 32, cz + z, C.pigeon); g.set(x, 33, cz + z, C.pigeon); });
  // kite strings across the lane with caught kites
  const kites = [];
  [[56, -8], [50, -24], [62, -36]].forEach(([y, z], i) => { for (let x = -15; x <= 15; x++) g.set(x, y + Math.round(Math.abs(x) * 0.15), z, '#E8E0D0');
    const kx = -6 + i * 6, ky = y + Math.round(Math.abs(kx) * 0.15), col = C.kite[i];
    for (let a = -3; a <= 3; a++) for (let b = -3; b <= 3; b++) if (Math.abs(a) + Math.abs(b) <= 3) g.set(kx + a, ky - 4 + b, z, (a === 0 || b === 0) ? '#F4ECD8' : col);
    for (let t = 1; t < 5; t++) g.set(kx, ky - 8 - t, z, C.kite[(i + 2) % 5]); });
  const mesh = build(g, { scale: 1 });
  scene.add(mesh);
  // point lights for the lanterns and the two glowing rooms
  const lights = [];
  lanterns.forEach(([x, y, z]) => { const L = new THREE.PointLight(0xffb060, 18, 22, 2); L.position.set(x, y - 1, z); scene.add(L); lights.push(L); });
  const herRoom = new THREE.PointLight(0xffb868, 40, 30, 2); herRoom.position.set(20, 30, 0); scene.add(herRoom);
  const hisRoom = new THREE.PointLight(0xffb060, 22, 20, 2); hisRoom.position.set(-18, 28, 0); scene.add(hisRoom);
  return { mesh, lights, herRoom, hisRoom };
}
