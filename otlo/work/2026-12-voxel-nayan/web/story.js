// The story timeline for "Nayan ne bandh rakhine" (32.4 s clip). Lines (clip time): A1 1.36, A2 7.48, B1 13.46, A3 19.5, B2 25.46, end 31.44.
// No lyrics on screen; every line is acted. window.STORY(t) poses the whole scene for time t; window.BLUR(t) > 0 marks whip frames.
import * as THREE from 'three';
import { Grid, build, textGrid } from './voxel.js';
import { person, HEROINE } from './people.js';
const { scene, camera, sun, hemi, skyU, world, hero, heroine, bloom, fill, herKey, heroKey } = window.S;
const H = hero.userData, R = heroine.userData;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
const io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const seg = (t, a, b) => cl((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const lv = (a, b, k) => a.clone().lerp(b, k);
let rs = 77; const rnd = () => (rs = (rs * 16807) % 2147483647) / 2147483647;

// ---------------------------------------------------------------- props
const HERO_POS = V(-9.4, 20.5, 1.2), HER_POS = V(19.6, 20.5, 0);
const EYE = V(-7.0, 33.25, 1.2);           // between his eyes (approx), for the eye dive
// dream heroine built from glowing cubes that fly in and assemble beside him
const dreamBody = person(HEROINE); dreamBody.position.set(-11.0, 20.5, 5.4); dreamBody.rotation.y = Math.PI / 2; scene.add(dreamBody); dreamBody.updateMatrixWorld(true);
const targets = [];
dreamBody.traverse(o => { if (o.isInstancedMesh && o.material && !o.material.isMeshBasicMaterial) { const m = new THREE.Matrix4(); for (let i = 0; i < o.count; i += 2) { o.getMatrixAt(i, m); m.premultiply(o.matrixWorld); targets.push(new THREE.Vector3().setFromMatrixPosition(m)); } } });
scene.remove(dreamBody);
const dreamN = targets.length;
const dream = new THREE.InstancedMesh(new THREE.BoxGeometry(.3, .3, .3), new THREE.MeshStandardMaterial({ color: '#FFB868', emissive: '#E07A2A', emissiveIntensity: .9, roughness: .5, transparent: true, opacity: .95 }), dreamN);
const dStart = targets.map(p => p.clone().add(V((rnd() - .5) * 6, (rnd() - .3) * 7, (rnd() - .5) * 6)));
const dDelay = targets.map(p => (p.y - 20) / 18 * 0.9 + rnd() * .5);
const dVel = targets.map(() => V((rnd() - .5) * 8, rnd() * 6, (rnd() - .5) * 8));
scene.add(dream);
// floating diyas (dream) and a hichko swing
const diyaGeo = new THREE.BoxGeometry(.9, .45, .9), flameGeo = new THREE.BoxGeometry(.32, .5, .32);
const NDIYA = 46;
const diyas = new THREE.InstancedMesh(diyaGeo, new THREE.MeshStandardMaterial({ color: '#B84D2E', roughness: .85 }), NDIYA);
const flames = new THREE.InstancedMesh(flameGeo, new THREE.MeshBasicMaterial({ color: new THREE.Color('#FFD27A').multiplyScalar(2.2), toneMapped: false }), NDIYA);
const diyaSeed = Array.from({ length: NDIYA }, () => ({ x: (rnd() - .5) * 26, z: -30 + rnd() * 44, y0: 2 + rnd() * 8, sp: 1.2 + rnd() * 1.6, ph: rnd() * 6 }));
scene.add(diyas, flames);
const swing = new THREE.Group(); { const g = new Grid(); for (let x = -3; x <= 3; x++) for (let z = -1; z <= 1; z++) g.set(x, 0, z, '#7A4A2E'); for (let y = 1; y <= 22; y++) { g.set(-3, y, 0, '#C9A86A'); g.set(3, y, 0, '#C9A86A'); }
  [-3, 3].forEach(x => { g.set(x, 6, 0, '#F29E1F'); g.set(x, 12, 0, '#D62F7A'); g.set(x, 18, 0, '#F29E1F'); });
  const m = build(g, { scale: .5, offset: [0, -11, 0] }); swing.add(m); }
swing.position.set(1, 41, 1.2); scene.add(swing);
const beam = build((() => { const g = new Grid(); for (let x = -15; x <= 15; x++) g.set(x, 0, 0, '#5A3220'); return g; })(), { scale: 1, offset: [0, 41.5, 1.2] }); scene.add(beam);
const swingGirl = person(HEROINE); swing.add(swingGirl); swingGirl.position.set(-.2, -11 + .3, 0); swingGirl.rotation.y = Math.PI;   // faces him (-x)
swingGirl.scale.setScalar(.92);
// pigeon
const pigeon = new THREE.Group(); { const body = new Grid(); for (let x = -2; x <= 2; x++) for (let y = 0; y <= 2; y++) for (let z = -1; z <= 1; z++) body.set(x, y, z, y === 2 && x > 0 ? '#47539E' : '#9EA4BC');
  body.set(3, 2, 0, '#9EA4BC'); body.set(4, 2, 0, '#E8B04A'); body.set(-3, 1, 0, '#5A5E72'); body.set(3, 3, 0, '#9EA4BC'); body.set(3, 3, 1, '#141018');
  pigeon.add(build(body, { scale: .46 })); const wing = s => { const g = new Grid(); for (let x = -1; x <= 1; x++) for (let z = 1; z <= 4; z++) g.set(x, 0, z * s, '#6F748D'); const w = new THREE.Group(); w.add(build(g, { scale: .46 })); w.position.y = 2 * .46; return w; };
  pigeon.userData.wl = wing(-1); pigeon.userData.wr = wing(1); pigeon.add(pigeon.userData.wl, pigeon.userData.wr); }
scene.add(pigeon);
// red paper plane
const plane = new THREE.Group(); { const g = new Grid(); for (let x = -4; x <= 4; x++) { const w = Math.round((4 - x) * .7); for (let z = -w; z <= w; z++) g.set(x, Math.abs(z) > 1 ? 0 : -1, z, Math.abs(z) % 2 ? '#D63A3E' : '#B82528'); }
  plane.add(build(g, { scale: .22 })); }
scene.add(plane);
// glowing heart (in his hands, then on her sill from the moon stream)
const heartGrid = (() => { const g = new Grid(); const M = ['.XX.XX.', 'XXXXXXX', 'XXXXXXX', '.XXXXX.', '..XXX..', '...X...']; M.forEach((r, y) => [...r].forEach((c, z) => { if (c === 'X') { g.set(0, 5 - y, z - 3, '#FF7A6A', true); g.set(-1, 5 - y, z - 3, '#FF5A50', true); } })); return g; })();
const heart = build(heartGrid, { scale: .26, emissiveBoost: 1.5 }); scene.add(heart);
// the voxel moon (night), a chunk of which streams down to her sill
const moon = new THREE.Group(); const moonPos = V(30, 118, -250); moon.position.copy(moonPos); scene.add(moon);
{ const g = new Grid(); for (let x = -9; x <= 9; x++) for (let y = -9; y <= 9; y++) for (let z = -9; z <= 9; z++) if (x * x + y * y + z * z <= 81) g.set(x, y, z, ((x * 3 + y * 5) % 7 === 0) ? '#B8C4E4' : '#E4EAF8', true);
  moon.add(build(g, { scale: 1.4, emissiveBoost: .9, castShadow: false })); moon.traverse(o => { if (o.material) o.material.fog = false; }); }
const NST = 240, stream = new THREE.InstancedMesh(new THREE.BoxGeometry(.5, .5, .5), new THREE.MeshBasicMaterial({ color: new THREE.Color('#EAF0FF').multiplyScalar(1.8), toneMapped: false, fog: false }), NST);
const sill = V(14, 25.2, -0.5), stSeed = Array.from({ length: NST }, () => ({ d: rnd() * 1.1, o: V((rnd() - .5) * 4, (rnd() - .5) * 4, (rnd() - .5) * 4) }));
scene.add(stream);
const sillHeart = build(heartGrid, { scale: .34, emissiveBoost: 1.7 }); sillHeart.position.copy(sill).add(V(.4, -.6, 0)); scene.add(sillHeart);
// end credit as voxel text on her wall
const credit = new THREE.Group(); { const t1 = textGrid(new URLSearchParams(location.search).get('tt') || 'નયન ને બંધ રાખીને', { font: '800 24px MV', depth: 2, col: '#FFE7B0', em: true });
  const m1 = build(t1, { scale: .19, emissiveBoost: 1.3, castShadow: false }); m1.position.set(-t1.w * .095, 0, 0); credit.add(m1);
  const t2 = textGrid('બેફામ · મનહર ઉધાસ', { font: '800 16px MV', depth: 2, col: '#F2C98A', em: true }); const m2 = build(t2, { scale: .19, emissiveBoost: 1.0, castShadow: false }); m2.position.set(-t2.w * .095, -6.5, 0); credit.add(m2); }
credit.position.set(3.5, 64, -20); credit.scale.setScalar(.88); credit.rotation.y = 0; scene.add(credit);
// glow at the eye dive and an overall fade
const fadeU = window.S.fadeU || { value: 0 };

// ---------------------------------------------------------------- camera script: shots + whip transitions
const SH = [
  // [t0, t1, fromPos, fromTarget, toPos, toTarget, fov]
  [0.00, 1.36, V(0, 64, 46), V(0, 26, -24), V(2, 40, 22), V(-9, 30, 0), 48],          // establishing crane down the lane to his balcony
  [1.36, 4.20, V(4.5, 33.6, 10.5), V(-9.4, 31.6, 1.2), V(3.2, 33.4, 9.2), V(-9.4, 31.8, 1.2), 38],   // his face: he closes his eyes
  [4.20, 7.20, V(8.4, 33, 3.9), V(-10.2, 29.8, 3.9), V(6.8, 32.6, 3.9), V(-10.2, 30.2, 3.9), 46],   // pull back: the dream girl assembles beside him
  [7.20, 7.62, V(-1.2, 33.3, 3.2), V(-7.0, 33.25, 1.2), V(-6.2, 33.25, 1.4), V(-7.2, 33.25, 1.2), 40],   // dive into his closed eye
  [7.62, 13.30, V(-3, 41, 31), V(-1, 36, 1), V(-1, 38, 23), V(-2, 35, 1), 50],         // dream: swing, floating diyas (orbit)
  [13.46, 15.80, V(4.2, 33.6, 10), V(-9.4, 31.8, 1.2), V(3.4, 33.5, 9.2), V(-9.4, 31.8, 1.2), 38],   // he opens his eyes
  [16.05, 19.50, V(4, 33, -7), V(19.6, 32, 0), V(8.4, 33.2, -3.4), V(19.6, 32.6, 0), 40],   // her real window: she lights a diya, smiles
  [19.50, 24.10, V(9, 38.5, 18.5), V(-10, 35.5, 4.5), V(8, 39, 17), V(-10.5, 36.5, 5.5), 46],   // he shuts his eyes, bumps the swing; a pigeon lands on his head
  [24.10, 25.46, V(6, 33.2, -5), V(19.6, 32.4, 0), V(7.4, 33.2, -4.2), V(19.6, 32.6, 0), 40],   // she giggles
  [25.46, 27.00, V(7, 33, -6), V(19.6, 31, 0), V(8, 33, -5), V(19.6, 31, 0), 42],       // she throws the paper plane
  [27.00, 28.40, null, null, null, null, 46],                                             // follow the plane (computed)
  [28.40, 29.40, V(3, 32, 9.5), V(-9.4, 30, 1.2), V(2, 32, 8.6), V(-9.4, 30.2, 1.2), 40],   // he opens it: a glowing heart
  [29.40, 32.40, V(-2, 40, 44), V(8, 60, -120), V(0, 44, 40), V(6, 40, -40), 54],     // the moon breaks a chunk down to her sill; night lane
];
const planeA = V(16.6, 31, -0.5), planeB = V(-7.2, 29.2, 1.6);
const planeAt = k => { const p = lv(planeA, planeB, k); p.y += Math.sin(k * Math.PI) * 6; p.z += Math.sin(k * Math.PI * 2) * 2.4; return p; };
function cam(t) {
  for (let i = 0; i < SH.length; i++) { const s = SH[i];
    if (t >= s[0] && t < s[1]) {
      let k = io(seg(t, s[0], s[1]));
      if (s[2] === null) { const pk = io(seg(t, 27.0, 28.4)); const p = planeAt(pk); return [p.clone().add(V(2.6, 1.2, 3.4)), p, s[6]]; }
      if (i === 3) k = seg(t, s[0], s[1]) ** 2.4;
      return [lv(s[2], s[3] ? s[2] : s[2], 0).lerp(s[4], k), lv(s[3], s[5], k), s[6]];
    }
    // whip transition into the next shot
    const n = SH[i + 1]; if (n && t >= s[1] && t < n[0]) { const k = io(seg(t, s[1], n[0]));
      const a = s[4] || V(10, 33, 0), aq = s[5] || V(-9, 30, 1), b = n[2] || V(10, 33, 0), bq = n[3] || V(0, 30, 0);
      return [lv(a, b, k), lv(aq, bq, k), lerp(s[6], n[6], k)]; }
  }
  const s = SH[SH.length - 1]; return [s[4], s[5], s[6]];
}
window.BLUR = t => { const W = [[13.30, 13.46], [15.80, 16.05], [26.95, 27.15], [28.35, 28.45], [7.5, 7.62]]; return W.some(([a, b]) => t >= a - .02 && t <= b + .02) ? 1 : 0; };

// ---------------------------------------------------------------- lighting arc
const C = (h) => new THREE.Color(h);
const ARC = [ // t, skyTop, skyMid, skyHor, sunCol, sunInt, hemiSky, hemiGround, hemiInt, fog, stars, moon
  [0, '#5A2E3A', '#D9825A', '#F2B878', '#FFB870', 3.2, '#9C7AA8', '#5A3A2E', 1.1, '#7B4A58', 0, 0],
  [7.4, '#4A2A44', '#B86A5A', '#E8A070', '#FFA860', 2.6, '#8C6AA0', '#4A3030', 1.0, '#6A4258', 0, 0],
  [7.62, '#1C1A4A', '#3A2E6A', '#6A4A8A', '#C8B8FF', 1.0, '#7A70C8', '#3A2A50', 1.3, '#2E2A5A', 1, .6],   // dream night
  [13.3, '#1C1A4A', '#3A2E6A', '#6A4A8A', '#C8B8FF', 1.0, '#7A70C8', '#3A2A50', 1.3, '#2E2A5A', 1, .6],
  [13.46, '#3A2448', '#8A5070', '#C07A70', '#FF9A60', 1.4, '#7A6AA0', '#3A2A30', .95, '#5A3A5A', .2, .3],   // real twilight
  [19.5, '#24224E', '#4A3A6E', '#7A5A80', '#B8C8FF', 1.2, '#6A70B8', '#3A2E40', 1.25, '#343B73', .7, 1],
  [32.4, '#1A1E4A', '#2E3468', '#4A4A80', '#B8C8FF', 1.2, '#5A64B0', '#2E2838', 1.2, '#2A3068', 1, 1],
];
function lighting(t) {
  let i = 0; while (i < ARC.length - 2 && t > ARC[i + 1][0]) i++;
  const a = ARC[i], b = ARC[i + 1], k = sm(seg(t, a[0], b[0]));
  const mc = (j) => C(a[j]).lerp(C(b[j]), k), mf = (j) => lerp(a[j], b[j], k);
  skyU.top.value.copy(mc(1)); skyU.mid.value.copy(mc(2)); skyU.hor.value.copy(mc(3));
  sun.color.copy(mc(4)); sun.intensity = mf(5); hemi.color.copy(mc(6)); hemi.groundColor.copy(mc(7)); hemi.intensity = mf(8);
  scene.fog.color.copy(mc(9)); skyU.stars.value = mf(10); skyU.moonAmt.value = 0;
  const night = mf(11);
  // the sun sets: move it lower and turn it to moonlight direction at night
  sun.position.lerpVectors(V(-40, 70, -140), V(60, 160, -120), night);
  moon.visible = night > .05; moon.traverse(o => { if (o.material) { o.material.transparent = true; o.material.opacity = cl(night * 1.2); } });
  skyU.sunSize.value = .012 * (1 - night);
  world.lights.forEach(L => L.intensity = 18 + 22 * night);
  herKey.intensity = 150 + 60 * night; heroKey.intensity = 160 + 120 * night; heroKey.position.set(-2, 36, 6 + (hero ? hero.position.z - 1.2 : 0)); heroKey.target.position.copy(hero.position).add(V(0, 11, 0));
  fill.intensity = .55 + .25 * night;
}

// ---------------------------------------------------------------- characters
function poseHero(t) {
  hero.position.copy(HERO_POS); hero.rotation.set(0, 0, 0);
  const u = H; u.torso.rotation.set(0, 0, -0.06 + Math.sin(t * 1.6) * 0.015); u.head.rotation.set(0, 0, 0); u.armL.rotation.set(0, 0, .25); u.armR.rotation.set(0, 0, .25);
  // eyes: open, closed on "bandh" (2.0), stay closed through the dream, open at 13.6 (startled), close again 19.9, open 28.4
  const closed = (t > 2.0 && t < 13.62) || (t > 19.9 && t < 28.42);
  u.setEyes(!closed);
  if (t > 1.36 && t < 7.48) { u.head.rotation.z = sm(seg(t, 2.0, 3.0)) * .22; u.head.rotation.x = Math.sin(t * 1.3) * .05; u.torso.rotation.z = -0.06 - sm(seg(t, 2, 3.5)) * .05; }
  if (t > 4.2 && t < 7.48) u.head.rotation.y = sm(seg(t, 5.6, 6.6)) * .35;                     // he leans toward the dream girl
  if (t >= 7.48 && t < 13.46) { u.head.rotation.z = .18 + Math.sin(t * 1.1) * .04; u.armL.rotation.z = .25 + Math.sin(t * 2) * .05; }
  if (t >= 13.46 && t < 16.0) { const k = sm(seg(t, 13.6, 14.1)); u.head.rotation.set(-.08 * k, -.06 * k, -.06 * k + .18 * (1 - k)); u.torso.rotation.z = -.02; }
  if (t >= 16.0 && t < 19.5) { u.head.rotation.z = .05; }
  if (t >= 19.5 && t < 25.46) {          // dreamy, steps back, bumps the swing rope/pillar, pigeon lands
    const back = sm(seg(t, 20.2, 21.8)); hero.position.z = HERO_POS.z + back * 4.8; hero.rotation.y = back * .5;
    const bump = Math.exp(-Math.pow((t - 22.0) * 6, 2)); hero.position.x -= bump * .6; u.head.rotation.z = .18 - bump * .4; u.torso.rotation.x = bump * .25;
    u.armR.rotation.z = .25 + sm(seg(t, 22.1, 22.5)) * 1.9 * (1 - sm(seg(t, 23.0, 23.5)));        // rubs his head
    u.head.rotation.x = Math.sin(t * 1.4) * .05;
  }
  if (t >= 25.46) { const back = 1 - sm(seg(t, 25.5, 26.8)); hero.position.z = HERO_POS.z + back * 4.8; hero.rotation.y = back * .5; }
  if (t >= 27.6 && t < 30) { const k = sm(seg(t, 27.6, 28.3)); u.armL.rotation.z = .25 + k * 1.1; u.armR.rotation.z = .25 + k * 1.1; u.armL.rotation.x = -k * .3; u.armR.rotation.x = k * .3; u.head.rotation.z = -.15 * k; }
  if (t >= 29.4) { u.armL.rotation.z = 1.0; u.armR.rotation.z = 1.0; u.head.rotation.set(0, -.25, .12); }
}
function poseHer(t) {
  heroine.position.copy(HER_POS); heroine.rotation.set(0, Math.PI, 0);
  const u = R; u.torso.rotation.set(0, 0, -.1); u.head.rotation.set(0, 0, .06 + Math.sin(t * 1.3) * .03); u.armL.rotation.set(0, 0, .75); u.armR.rotation.set(0, 0, .75);
  u.setEyes(!(Math.abs(t - 17.2) < .08 || Math.abs(t - 26.1) < .08));                    // blinks
  if (t >= 16.0 && t < 19.5) { const k = sm(seg(t, 16.2, 17.0)); u.armR.rotation.z = .75 + k * .5; u.head.rotation.z = .06 + .12 * sm(seg(t, 18.0, 18.8)); }   // lights the diya, looks up and smiles at him
  if (t >= 24.1 && t < 25.46) { const g = Math.sin((t - 24.1) * 18) * .05; u.armR.rotation.z = 1.9; u.armR.rotation.x = -.35; u.head.rotation.z = .12 + g; u.torso.rotation.z = -.14 + g * .6; }   // giggles behind her hand
  if (t >= 25.46 && t < 27.2) { const w = seg(t, 25.6, 27.0); u.armR.rotation.z = .75 + Math.sin(w * Math.PI) * 1.6 + (w > .7 ? -(w - .7) * 2 : 0); u.torso.rotation.z = -.1 - Math.sin(w * Math.PI) * .12; }   // folds & throws
  if (t >= 29.4) { u.head.rotation.z = .2; u.armL.rotation.z = .9; }
}

// ---------------------------------------------------------------- effects
const M4 = new THREE.Matrix4(), Q0 = new THREE.Quaternion(), S1 = V(1, 1, 1), E = new THREE.Euler();
function fx(t) {
  // dream girl: assemble 4.4-6.4, hold, shatter 13.3-14.4
  dream.visible = t > 4.3 && t < 14.6;
  if (dream.visible) for (let i = 0; i < dreamN; i++) {
    let p; const a = seg(t, 4.4 + dDelay[i] * 1.3, 5.6 + dDelay[i] * 1.3);
    if (t < 13.3) { p = lv(dStart[i], targets[i], io(a)); p.y += Math.sin(t * 2 + i) * .03; }
    else { const s = t - 13.3; p = targets[i].clone().addScaledVector(dVel[i], s).add(V(0, -9.8 * s * s * .5, 0)); }
    const sc = t < 13.3 ? (a > 0 ? .4 + .6 * a : 0) : Math.max(0, 1 - (t - 13.3) * .9);
    M4.compose(p, Q0, S1.clone().setScalar(sc)); dream.setMatrixAt(i, M4);
  }
  dream.instanceMatrix.needsUpdate = true;
  dream.material.opacity = t < 13.3 ? .55 + .35 * sm(seg(t, 5.2, 6.4)) : .9;
  // dream world: swing + diyas only inside the dream
  const inDream = t >= 7.55 && t < 13.46;
  swing.visible = beam.visible = inDream; diyas.visible = flames.visible = inDream;
  if (inDream) { swing.rotation.z = Math.sin((t - 7.55) * 1.9) * .42; const d = t - 7.55;
    for (let i = 0; i < NDIYA; i++) { const s = diyaSeed[i]; const p = V(s.x + Math.sin(d * .8 + s.ph) * .8, s.y0 + d * s.sp * 2.2, s.z);
      M4.compose(p, Q0, S1); diyas.setMatrixAt(i, M4); M4.compose(p.clone().add(V(0, .5 + Math.sin(d * 9 + s.ph) * .05, 0)), Q0, S1); flames.setMatrixAt(i, M4); }
    diyas.instanceMatrix.needsUpdate = flames.instanceMatrix.needsUpdate = true; }
  // the real heroine hides while we are in the dream (she's in the swing)
  heroine.visible = !inDream;
  // pigeon: flies in 22.4-23.4, lands on his head, flaps, stays
  pigeon.visible = t > 22.3 && t < 25.46;
  if (pigeon.visible) { hero.updateMatrixWorld(true); const head = new THREE.Vector3(); H.head.getWorldPosition(head); head.y += 5.4;
    const k = sm(seg(t, 22.4, 23.4)); const from = V(4, 52, -10); const p = lv(from, head, k); p.y += Math.sin(k * Math.PI) * 4;
    pigeon.position.copy(p); pigeon.rotation.set(0, Math.atan2(-(head.z - from.z), head.x - from.x) * (1 - k) + .8 * k, 0);
    const flap = k < 1 ? Math.sin(t * 40) * .9 : Math.sin(t * 6) * .15 * (t < 24 ? 1 : 0); pigeon.userData.wl.rotation.x = flap; pigeon.userData.wr.rotation.x = -flap; }
  // paper plane 26.6-28.4 from her hand to his
  plane.visible = t > 26.7 && t < 29.4;
  if (plane.visible) { const k = io(seg(t, 27.0, 28.4)); const p = planeAt(k), q = planeAt(Math.min(1, k + .02)); plane.position.copy(p); plane.lookAt(q); plane.rotateY(-Math.PI / 2); plane.rotateX(Math.sin(t * 6) * .3);
    if (t < 27.0) { plane.position.copy(planeA); plane.rotation.set(0, Math.PI, 0); } if (t > 28.4) { plane.position.copy(planeB); } }
  // heart in his hands 28.5-32
  heart.visible = t > 28.5; if (heart.visible) { heart.position.set(-6.9, 29.6 + Math.sin(t * 3) * .1, 1.4); heart.rotation.y = 0; heart.scale.setScalar(sm(seg(t, 28.5, 29.0)) * (1 + Math.sin(t * 5) * .05)); }
  // moon chunk -> stream -> heart on her sill 29.6-31.4
  stream.visible = t > 29.6 && t < 31.6;
  if (stream.visible) { const mp = moonPos.clone().add(V(-8, -10, 6)); for (let i = 0; i < NST; i++) { const s = stSeed[i]; const k = io(seg(t, 29.6 + s.d * .6, 30.9 + s.d * .6));
      const p = lv(mp, sill, k).add(s.o.clone().multiplyScalar(1 - k)); p.y += Math.sin(k * Math.PI) * 12; M4.compose(p, Q0, S1.clone().setScalar(k < 1 ? 1 : 0)); stream.setMatrixAt(i, M4); }
    stream.instanceMatrix.needsUpdate = true; }
  sillHeart.visible = t > 30.6; sillHeart.scale.setScalar(sm(seg(t, 30.6, 31.2)));
  credit.visible = t > 30.4; credit.traverse(o => { if (o.material) { o.material.transparent = true; o.material.opacity = sm(seg(t, 30.4, 31.4)); } });
  // her diya lights at 16.8
  herKey.intensity += t > 16.8 ? 40 : 0;
}

// ---------------------------------------------------------------- frame
window.STORY = t => {
  lighting(t); poseHero(t); poseHer(t); fx(t);
  const [p, q, fov] = cam(t); camera.position.copy(p); camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(q);
  // eye dive: a dark wipe as we pass the lashes, then the dream opens
  const dive = Math.max(sm(seg(t, 7.42, 7.6)) * (1 - sm(seg(t, 7.6, 7.85))), 0);
  window.S.fadeU.value = dive;
  // gentle camera breath
  camera.position.y += Math.sin(t * 1.1) * .05;
};
