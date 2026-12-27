// Voxel engine for the Otlo voxel song Reel: a sparse voxel grid -> one InstancedMesh of beveled cubes
// with per-voxel HSL jitter and neighbour-count ambient occlusion; emissive voxels go to a separate bloom mesh.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const GEO = new RoundedBoxGeometry(1, 1, 1, 1, 0.08);
let seed = 1234567;
export const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
export const setSeed = s => { seed = s; };

export class Grid {
  constructor() { this.m = new Map(); this.e = new Map(); }
  k(x, y, z) { return x + ',' + y + ',' + z; }
  set(x, y, z, col, emissive = false) { const k = this.k(x, y, z); if (emissive) { this.e.set(k, col); this.m.delete(k); } else { this.m.set(k, col); this.e.delete(k); } }
  del(x, y, z) { const k = this.k(x, y, z); this.m.delete(k); this.e.delete(k); }
  has(x, y, z) { const k = this.k(x, y, z); return this.m.has(k) || this.e.has(k); }
  fill(x0, y0, z0, x1, y1, z1, col, em = false) {
    for (let x = Math.min(x0, x1); x <= Math.max(x0, x1); x++) for (let y = Math.min(y0, y1); y <= Math.max(y0, y1); y++) for (let z = Math.min(z0, z1); z <= Math.max(z0, z1); z++)
      this.set(x, y, z, typeof col === 'function' ? col(x, y, z) : col, em);
  }
  clear(x0, y0, z0, x1, y1, z1) { for (let x = Math.min(x0, x1); x <= Math.max(x0, x1); x++) for (let y = Math.min(y0, y1); y <= Math.max(y0, y1); y++) for (let z = Math.min(z0, z1); z <= Math.max(z0, z1); z++) this.del(x, y, z); }
  // hollow box shell (only the outer layer), for walls of big buildings
  shell(x0, y0, z0, x1, y1, z1, col) { for (let x = x0; x <= x1; x++) for (let y = y0; y <= y1; y++) for (let z = z0; z <= z1; z++)
    if (x === x0 || x === x1 || y === y0 || y === y1 || z === z0 || z === z1) this.set(x, y, z, typeof col === 'function' ? col(x, y, z) : col); }
}

const _c = new THREE.Color(), _hsl = {};
export function jitter(hex, amt = 1) {
  _c.set(hex); _c.getHSL(_hsl);
  _c.setHSL((_hsl.h + (rnd() - .5) * 0.014 * amt + 1) % 1, THREE.MathUtils.clamp(_hsl.s + (rnd() - .5) * 0.1 * amt, 0, 1), THREE.MathUtils.clamp(_hsl.l + (rnd() - .5) * 0.12 * amt, 0, 1));
  return _c.clone();
}

// Build meshes from a grid. scale = world size of one voxel; offset = world position of voxel (0,0,0)
export function build(grid, { scale = 1, offset = [0, 0, 0], rough = 0.82, ao = 0.28, emissiveBoost = 1.25, castShadow = true, jitterAmt = 1 } = {}) {
  const group = new THREE.Group();
  const solid = (x, y, z) => grid.has(x, y, z);
  const keys = [...grid.m.keys()].filter(k => { const [x, y, z] = k.split(',').map(Number); return !(solid(x + 1, y, z) && solid(x - 1, y, z) && solid(x, y + 1, z) && solid(x, y - 1, z) && solid(x, y, z + 1) && solid(x, y, z - 1)); });
  const mat = new THREE.MeshStandardMaterial({ roughness: rough, metalness: 0.0 });
  const mesh = new THREE.InstancedMesh(GEO, mat, Math.max(1, keys.length));
  const M = new THREE.Matrix4();
  keys.forEach((k, i) => {
    const [x, y, z] = k.split(',').map(Number);
    M.makeScale(scale, scale, scale).setPosition(offset[0] + x * scale, offset[1] + y * scale, offset[2] + z * scale);
    mesh.setMatrixAt(i, M);
    // AO: count occupied neighbours in the 3x3 above/side shell
    let n = 0; for (let dx = -1; dx <= 1; dx++) for (let dy = 0; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) if ((dx || dy || dz) && grid.has(x + dx, y + dy, z + dz)) n++;
    const c = jitter(grid.m.get(k), jitterAmt).multiplyScalar(1 - ao * Math.min(1, n / 12));
    mesh.setColorAt(i, c);
  });
  mesh.count = keys.length; mesh.castShadow = castShadow; mesh.receiveShadow = true;
  if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  group.add(mesh);
  const ek = [...grid.e.keys()];
  if (ek.length) {
    const em = new THREE.InstancedMesh(GEO, new THREE.MeshBasicMaterial({ toneMapped: false }), ek.length);
    ek.forEach((k, i) => { const [x, y, z] = k.split(',').map(Number);
      M.makeScale(scale, scale, scale).setPosition(offset[0] + x * scale, offset[1] + y * scale, offset[2] + z * scale); em.setMatrixAt(i, M);
      em.setColorAt(i, new THREE.Color(grid.e.get(k)).multiplyScalar(emissiveBoost)); });
    em.instanceColor.needsUpdate = true; group.add(em); group.userData.em = em;
  }
  group.userData.mesh = mesh;
  return group;
}

// Rasterize text (any script) into a voxel grid on the XY plane, extruded `depth` voxels in Z.
export function textGrid(str, { font = '800 64px "Noto Sans Gujarati"', px = 1, depth = 3, col = '#FFF6E6', em = false } = {}) {
  const cv = document.createElement('canvas'); const g = cv.getContext('2d'); g.font = font;
  const w = Math.ceil(g.measureText(str).width) + 8, h = parseInt(font.match(/(\d+)px/)[1]) * 1.6 | 0;
  cv.width = w; cv.height = h; g.font = font; g.fillStyle = '#fff'; g.textBaseline = 'middle'; g.fillText(str, 4, h / 2);
  const d = g.getImageData(0, 0, w, h).data, grid = new Grid();
  for (let y = 0; y < h; y += px) for (let x = 0; x < w; x += px) if (d[(y * w + x) * 4 + 3] > 110) for (let z = 0; z < depth; z++) grid.set(x / px | 0, (h - y) / px | 0, z, col, em);
  grid.w = w / px; grid.h = h / px; return grid;
}
