// ચારણ-કન્યા (Zaverchand Meghani, public domain) · Otlo voxel Reel. Times are voice-take seconds (vo/take.wav, 49.3 s); the Reel runs 50.8 s.
import * as THREE from 'three';
import { textGrid } from './voxel.js';
const { scene, camera, sun, hemi, girl, leo, gai, calf, fadeU, ground } = window.S;
const G = girl.userData, LN = leo.userData, CW = gai.userData, CF = calf.userData;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
const io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const oe = x => { x = cl(x); return 1 - Math.pow(1 - x, 3); };
const seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z), lv = (a, b, k) => a.clone().lerp(b, k);
const face = (from, to) => Math.atan2(-(to.z - from.z), to.x - from.x);            // rotation.y that points +X at `to`
const fwd = ry => V(Math.cos(ry), 0, -Math.sin(ry)), side = ry => V(Math.sin(ry), 0, Math.cos(ry));
let rs = 7; const rnd = () => (rs = (rs * 16807) % 2147483647) / 2147483647;
scene.add(camera);

// ---------------------------------------------------------------- beats (from the take's pauses)
const ROARS = [9.7, 11.3, 13.3, 15.5, 17.5, 19.1, 20.6, 22.2];                      // each "ગરજે"
const KANYA = [24.3, 26.2, 28.0, 29.8];                                             // each "ચારણ-કન્યા"

// ---------------------------------------------------------------- blocking
const P = { g0: V(-16, 0, 18), g1: V(-2, 0, 4), g2: V(7, 0, -4), L0: V(66, 0, -64), L1: V(52, 0, -46), L2: V(28, 0, -20), L3: V(22, 0, -14), L4: V(30, 0, -22), L5: V(96, 0, -118), cow: V(-20, 0, -4), calf: V(-11, 0, 7) };
const onG = p => V(p.x, ground(p.x, p.z), p.z);
function girlAt(t) {
  let p = P.g0, walk = 0;
  if (t < 3.6) p = P.g0;
  else if (t < 6.3) { const k = seg(t, 3.6, 6.3); p = lv(P.g0, P.g1, k); walk = k < 1 ? 1 : 0; }
  else if (t < 28.7) p = P.g1;
  else if (t < 30.7) { p = lv(P.g1, P.g2, io(seg(t, 28.7, 30.7))); walk = 1; }
  else if (t < 34.8) p = P.g2;
  else if (t < 35.6) p = lv(P.g2, P.g2.clone().add(V(3, 0, -2)), io(seg(t, 34.8, 35.6)));
  else p = P.g2.clone().add(V(3, 0, -2));
  return { p: onG(p), walk };
}
function lionAt(t) {
  let p = P.L0, gait = 0, target = P.calf, crouch = 0;
  if (t < 7.3) p = P.L0;
  else if (t < 9.2) { p = lv(P.L0, P.L1, io(seg(t, 7.3, 9.2))); gait = 1; }
  else if (t < 11.9) p = P.L1;
  else if (t < 18.4) { p = lv(P.L1, P.L2, seg(t, 11.9, 18.4)); gait = 1; }
  else if (t < 30.6) { p = lv(P.L2, P.L3, seg(t, 18.4, 30.6)); gait = .35; crouch = .4; }
  else if (t < 34.8) { p = P.L3; target = girlAt(t).p; crouch = .4 * (1 - seg(t, 30.6, 31.5)); }
  else if (t < 38.9) { p = lv(P.L3, P.L4, io(seg(t, 34.8, 38.4))); target = girlAt(t).p; crouch = sm(seg(t, 35, 37)); gait = -.5; }
  else { const k = seg(t, 39.2, 42.6); p = lv(P.L4, P.L5, k * k * .6 + k * .4); gait = t < 39.2 ? 0 : 2.2; target = t < 39.2 ? girlAt(t).p : P.L5; crouch = .2; }
  if (t < 30.6 && t >= 7.3) target = t < 11.9 ? girlAt(t).p : P.calf;
  let ry = face(p, target);
  if (t >= 38.9 && t < 39.35) ry = lerp(face(P.L4, girlAt(t).p), face(P.L4, P.L5) + (face(P.L4, P.L5) < 0 ? 0 : 0), io(seg(t, 38.9, 39.35)));
  return { p: onG(p), gait, ry, crouch };
}

// ---------------------------------------------------------------- props: shockwave, dust, confetti, fireflies
const ring = new THREE.Mesh(new THREE.TorusGeometry(1, .035, 6, 64), new THREE.MeshBasicMaterial({ color: '#FFB347', transparent: true, opacity: 0, depthWrite: false }));
scene.add(ring);
const CUBE = new THREE.BoxGeometry(1, 1, 1), M4 = new THREE.Matrix4(), QE = new THREE.Quaternion(), EU = new THREE.Euler();
const dust = new THREE.InstancedMesh(CUBE, new THREE.MeshStandardMaterial({ color: '#B89A6A', roughness: 1, transparent: true, opacity: .85 }), 90); dust.frustumCulled = false; scene.add(dust);
const DUST = [...Array(90)].map(() => ({ t0: rnd(), dx: (rnd() - .5) * 3, dy: rnd() * 2 + 1, dz: (rnd() - .5) * 3, s: .5 + rnd() * .9 }));
const CONF_COL = ['#F7C430', '#E8502A', '#D62F3A', '#FFFFFF', '#2E9E6A', '#F29E1F'];
const conf = new THREE.InstancedMesh(CUBE, new THREE.MeshStandardMaterial({ roughness: .5, emissive: '#221100' }), 160); conf.frustumCulled = false; scene.add(conf);
const CONF = [...Array(160)].map((_, i) => { conf.setColorAt(i, new THREE.Color(CONF_COL[i % CONF_COL.length])); return { a: rnd() * Math.PI * 2, r: 4 + rnd() * 16, up: 10 + rnd() * 14, sp: V(rnd() * 8, rnd() * 8, rnd() * 8), s: .35 + rnd() * .35, d: rnd() * .5 }; });
const flies = new THREE.InstancedMesh(CUBE, new THREE.MeshBasicMaterial({ color: '#FFD27A' }), 60); flies.frustumCulled = false; scene.add(flies);
const FLY = [...Array(60)].map(() => ({ x: (rnd() - .5) * 90, y: 3 + rnd() * 22, z: (rnd() - .5) * 70 - 10, ph: rnd() * 6.28, f: .4 + rnd() * .6 }));
const lionEyes = new THREE.PointLight('#FFC24A', 0, 30, 2); scene.add(lionEyes);
const nesLamp = new THREE.PointLight('#FF9A40', 60, 70, 2); nesLamp.position.copy(window.S.gir.nes).add(V(0, 6, 14)); scene.add(nesLamp);

// ---------------------------------------------------------------- 3D voxel words, held in camera space (always framed, lit by the scene)
const GOLD = new THREE.Color('#FFC35A'), FIRE = new THREE.Color('#FF6A2A'), RED = new THREE.Color('#E8303A'), CREAM = new THREE.Color('#FFF2D6');
const W = (txt, a, b, o = {}) => ({ txt, a, b, y: Math.min(o.y ?? .22, .22), x: o.x ?? 0, wf: o.wf ?? .78, hf: o.hf ?? .12, col: o.col ?? GOLD, pulses: o.pulses || [], tilt: o.tilt ?? 0 });
const WORDS = [
  W('૧૯૨૮', 0.0, 2.05, { hf: .16, wf: .6, y: .28 }),
  W('ગીરનું જંગલ', 2.12, 3.7, { hf: .09, y: .3 }),
  W('ચૌદ વરસની છોકરી', 3.78, 6.1, { hf: .075, y: .32 }),
  W('સાવજ!', 7.3, 8.75, { hf: .15, wf: .7, col: FIRE, y: .26 }),
  W('ગરજે!', 8.98, 11.85, { hf: .13, col: FIRE, y: .3, pulses: [9.7, 11.3] }),
  W('ગરજે!', 11.92, 14.05, { hf: .13, col: FIRE, y: .3, pulses: [13.3], tilt: -.08 }),
  W('ગરજે!', 14.18, 18.3, { hf: .13, col: FIRE, y: .3, pulses: [15.5, 17.5], tilt: .08 }),
  W('ક્યાં ક્યાં?', 18.45, 19.65, { hf: .1, y: .3, col: CREAM }),
  W('બાવળના જાળામાં', 19.7, 21.0, { hf: .075, y: .3 }),
  W('ડુંગરના ગાળામાં', 21.05, 22.75, { hf: .075, y: .3 }),
  W('ચારણ-કન્યા', 23.2, 30.55, { hf: .11, wf: .8, col: GOLD, pulses: KANYA }),
  W('ડાંગ ઉઠાવે', 30.75, 32.8, { hf: .095, y: .3 }),
  W('ત્રાડ ગજાવે!', 32.9, 34.7, { hf: .1, y: .3, col: FIRE, pulses: [33.3] }),
  W("ઊભો રે'જે!", 34.8, 38.6, { hf: .12, y: .3, col: RED, pulses: [36.4, 38.0] }),
  W('ભાગ્યો!', 39.3, 42.9, { hf: .15, wf: .66, y: .28, col: GOLD, pulses: [41.9] }),
  W('ચારણ-કન્યા', 43.85, 50.8, { hf: .11, wf: .8, col: GOLD }),
  W('ઝવેરચંદ મેઘાણી', 44.4, 50.8, { hf: .06, y: .1, col: CREAM }),
];
const D = 30;                                                                          // camera-space depth of the words
for (const w of WORDS) {
  const g = textGrid(w.txt, { font: '800 40px MV', depth: 4, col: '#ffffff' }); const keys = [...g.m.keys()];
  w.mat = new THREE.MeshStandardMaterial({ color: w.col, roughness: .45, emissive: w.col, emissiveIntensity: .35, depthTest: false });
  w.mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(.92, .92, .92), w.mat, keys.length); w.mesh.castShadow = false; w.mesh.frustumCulled = false; w.mesh.renderOrder = 10;
  w.base = keys.map(k => { const [a, b, c] = k.split(',').map(Number); return V(a - g.w / 2, b - g.h / 2, c - 2); });
  w.vel = w.base.map(() => V((rnd() - .5) * 60, rnd() * 50 - 10, (rnd() - .2) * 40)); w.spin = w.base.map(() => V(rnd() * 9, rnd() * 9, rnd() * 9));
  w.gw = g.w; w.gh = 40; w.grp = new THREE.Group(); w.grp.add(w.mesh); camera.add(w.grp);
}
function words(t) {
  const vh = 2 * D * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2), vw = vh * camera.aspect;
  for (const w of WORDS) {
    const vis = t >= w.a - .02 && t < w.b + .5; w.grp.visible = vis; if (!vis) continue;
    const s = Math.min(Math.min(w.wf, w.pulses.length ? .64 : .74) * vw / w.gw, w.hf * vh / w.gh);
    const pop = oe(seg(t, w.a, w.a + .32)), over = 1 + Math.sin(seg(t, w.a, w.a + .45) * Math.PI) * .14;
    let pulse = 0; for (const p of w.pulses) pulse = Math.max(pulse, Math.exp(-Math.max(0, t - p) * 6) * (t >= p - .02 ? 1 : 0));
    w.grp.position.set(w.x * vw, w.y * vh + (1 - pop) * -.08 * vh, -D); w.grp.rotation.set(0, 0, w.tilt + Math.sin(t * 2.1) * .015);
    const shat = t - w.b;
    w.base.forEach((b, k) => {
      let p = b.clone().multiplyScalar(s), sc = s * pop * over * (1 + pulse * .18);
      if (shat > 0) { p.addScaledVector(w.vel[k], shat * s * 1.0).add(V(0, -40 * s * shat * shat, 0)); EU.set(w.spin[k].x * shat, w.spin[k].y * shat, 0); QE.setFromEuler(EU); sc *= Math.max(0, 1 - shat * 2); }
      else { p.multiplyScalar(over * (1 + pulse * .18) * (.6 + .4 * pop)); QE.identity(); }
      M4.compose(p, QE, V(sc, sc, sc)); w.mesh.setMatrixAt(k, M4); });
    w.mesh.instanceMatrix.needsUpdate = true;
    w.mat.emissiveIntensity = .3 + pulse * 1.1;
  }
}

// ---------------------------------------------------------------- shots: [start, end, camFrom, camTo, lookFrom, lookTo, fov]  (functions of t so they can follow actors)
const gp = t => girlAt(t).p, lp = t => lionAt(t).p;
const rel = (b, ry, f, sd, h) => b.clone().add(fwd(ry).multiplyScalar(f)).add(side(ry).multiplyScalar(sd)).add(V(0, h, 0));
const gr = (f, sd, h) => t => rel(gp(t), girlRy(t), f, sd, h), lr = (f, sd, h) => t => rel(lp(t), lionAt(t).ry, f, sd, h);
const SHOTS = [
  [0.0, 2.1, () => V(-150, 100, 150), () => V(-78, 52, 84), () => V(10, 6, -26), () => V(-4, 8, -8), 44],                       // over the Gir, descending
  [2.1, 3.78, () => V(-70, 10, 70), () => V(-42, 11, 44), () => V(-24, 10, -46), () => V(-20, 11, -40), 40],                     // low glide to the nes
  [3.78, 6.18, gr(4, 50, 13), gr(10, 46, 12), gr(5, 0, 8), gr(6, 0, 8), 38],   // tracking the girl and her cows
  [6.18, 7.3, gr(24, 7, 13), gr(19, 5, 13), gr(0, 0, 12.2), gr(0, 0, 12.2), 30], // she senses it
  [7.3, 8.6, () => V(36, 8, -26), () => V(40, 8, -32), t => lp(t).clone().add(V(0, 7, 0)), t => lp(t).clone().add(V(0, 7, 0)), 34],       // the thicket: eyes, then the lion steps out
  [8.6, 11.9, lr(26, 14, 2.5), lr(17, 9, 3), lr(4, 0, 9), lr(4, 0, 10), 36],   // low-angle roar push-in
  [11.9, 14.06, lr(-4, 30, 6), lr(8, 27, 6), lr(0, 0, 6), lr(2, 0, 6), 36],   // side dolly as it prowls
  [14.06, 16.0, lr(-12, 5, 12), lr(-9, 4, 12), () => P.calf.clone().add(V(0, 5, 0)), () => P.calf.clone().add(V(0, 5, 0)), 32],  // over the calf: it comes closer
  [16.0, 18.3, lr(24, 5, 4), lr(16, 3, 4), lr(3, 0, 7), lr(3, 0, 8), 34],       // head-on creep
  [18.3, 19.65, () => V(0, 22, 20), () => V(2, 22, 18), t => V(0, 22, 20).add(V(Math.cos(lerp(2.4, .3, io(seg(t, 18.3, 19.65)))) * 50, -4, -Math.sin(lerp(2.4, .3, io(seg(t, 18.3, 19.65)))) * 50)), t => V(0, 0, 0), 44], // whip-pan across the Gir
  [19.65, 21.0, () => V(30, 10, -6), () => V(38, 12, -14), () => V(56, 12, -62), () => V(60, 14, -66), 34],                       // babool thicket
  [21.0, 22.9, () => V(10, 30, 30), () => V(0, 46, 24), () => V(20, 30, -200), () => V(30, 36, -220), 40],                        // the gaps in the hills
  [22.9, 24.95, gr(40, -12, 4), gr(32, -8, 5), gr(0, 0, 9), gr(0, 0, 9.5), 36],   // hero wide
  [24.95, 26.85, gr(-10, 18, 16), gr(-6, 19, 15.5), gr(0, 0, 13.5), gr(0, 0, 13.8), 32], // her chundadi
  [26.85, 28.7, gr(27, -6, 12.5), gr(22, -4, 12.5), gr(0, 0, 14), gr(0, 0, 14), 30], // her face
  [28.7, 30.6, gr(20, 14, 1.5), gr(16, 20, 2), gr(0, 0, 9), gr(0, 0, 10), 40],      // low angle as she steps up
  [30.6, 32.85, gr(14, 28, 4), gr(10, 23, 5), gr(2, 0, 14), gr(2, 0, 16), 40],   // the stick goes up
  [32.85, 34.75, t => gp(t).clone().add(fwd(face(P.g2, P.L3)).multiplyScalar(34)).add(V(0, 12, 0)), t => gp(t).clone().add(fwd(face(P.g2, P.L3)).multiplyScalar(25)).add(V(0, 12, 0)), t => gp(t).clone().add(V(0, 15, 0)), t => gp(t).clone().add(V(0, 15, 0)), 36], // the shout
  [34.75, 36.7, t => gp(t).clone().add(fwd(face(P.g2, P.L3)).multiplyScalar(-17)).add(side(face(P.g2, P.L3)).multiplyScalar(7)).add(V(0, 19, 0)), t => gp(t).clone().add(fwd(face(P.g2, P.L3)).multiplyScalar(-14)).add(side(face(P.g2, P.L3)).multiplyScalar(6)).add(V(0, 18, 0)), t => lp(t).clone().add(V(0, 6, 0)), t => lp(t).clone().add(V(0, 5, 0)), 36], // over her shoulder: it backs off
  [36.7, 38.85, gr(-22, 14, 11), gr(-19, 12, 12), t => gp(t).clone().lerp(lp(t), .55).add(V(0, 7, 0)), t => gp(t).clone().lerp(lp(t), .6).add(V(0, 7, 0)), 38], // two-shot from behind her
  [38.85, 41.0, gr(-18, 8, 18), gr(-16, 7, 19), t => lp(t).clone().add(V(0, 5, 0)), t => lp(t).clone().add(V(0, 5, 0)), 36],     // it runs
  [41.0, 43.1, gr(30, 12, 9), gr(24, 10, 10), gr(0, 3, 13), gr(0, 3, 13.5), 38],     // proud, the calf is safe
  [43.1, 50.8, t => gp(t).clone().add(V(26, 8, 22)), t => gp(t).clone().add(V(70, 44, 80)), t => gp(t).clone().add(V(-4, 10, 0)), t => gp(t).clone().add(V(-10, 12, -10)), 40],   // crane up into the dusk
];
let shake = 0;
function cam(t) {
  const s = SHOTS.find(s => t >= s[0] && t < s[1]) || SHOTS[SHOTS.length - 1];
  const k = io(seg(t, s[0], s[1])) * .7 + seg(t, s[0], s[1]) * .3;
  const p = lv(s[2](t), s[3](t), k), l = lv(s[4](t), s[5](t), k);
  camera.fov = s[6]; camera.updateProjectionMatrix();
  shake = 0; for (const r of ROARS) shake = Math.max(shake, t >= r - .05 ? Math.exp(-(t - r) * 5) : 0);
  if (t > 32.9 && t < 34.6) shake = Math.max(shake, Math.exp(-(t - 33.2) * 4) * .8);
  const sh = shake * .45; p.add(V(Math.sin(t * 61) * sh, Math.sin(t * 53) * sh, Math.cos(t * 47) * sh));
  camera.position.copy(p); camera.lookAt(l);
}

// ---------------------------------------------------------------- actors
function girlRy(t) {
  const p = girlAt(t).p; let ry = t < 6.3 ? face(P.g0, P.g1) : face(p, lionAt(t).p);
  if (t >= 6.3 && t < 7.0) ry = lerp(face(P.g0, P.g1), face(p, lionAt(t).p), io(seg(t, 6.3, 7.0)));
  if (t > 40.6) ry = lerp(face(p, P.L4), face(p, P.calf) + .4, io(seg(t, 40.6, 42.2)));
  return ry;
}
function actGirl(t) {
  const { p, walk } = girlAt(t); const ry = girlRy(t);
  const bob = walk ? Math.abs(Math.sin(t * 9)) * .45 : 0;
  girl.position.copy(p).add(V(0, bob, 0)); girl.rotation.set(0, ry, 0);
  G.torso.rotation.set(0, 0, walk ? -.06 : 0); G.head.rotation.set(0, 0, 0);
  G.armL.rotation.set(0, 0, walk ? Math.sin(t * 9) * .4 : .12); G.armR.rotation.set(0, 0, walk ? -Math.sin(t * 9) * .4 + .3 : .55);
  G.setEyes(!(Math.abs(t - 4.6) < .07 || Math.abs(t - 25.5) < .07 || Math.abs(t - 45) < .07));
  G.mouth.scale.set(1, 1, 1);
  if (t >= 6.3 && t < 8.9) G.head.rotation.set(0, 0, .12);                                                   // looks up at the danger
  if (t >= 22.9 && t < 30.6) { G.head.rotation.z = -.05 + Math.sin(t * 1.4) * .03; G.torso.rotation.z = -.03; }
  // ડાંગ ઉઠાવે: the stick goes up; ત્રાડ ગજાવે: the shout; ઊભો રે'જે: stick forward, a step in
  const up = io(seg(t, 30.85, 31.7)), fwdStick = io(seg(t, 34.8, 35.3)), rest = io(seg(t, 40.6, 41.6));
  if (t >= 30.85) { G.armR.rotation.z = lerp(.55, 2.9, up); G.armR.rotation.x = -.15 * up; G.torso.rotation.z = -.08 * up; G.armL.rotation.z = .5 * up; }
  if (t >= 34.8) { G.armR.rotation.z = lerp(2.9, 1.75, fwdStick) + Math.sin(t * 7) * .06 * (1 - rest); G.torso.rotation.z = -.16 * fwdStick; }
  if (t >= 32.95 && t < 34.6) { const s = sm(seg(t, 32.95, 33.2)) * (1 - sm(seg(t, 34.2, 34.6))); G.mouth.scale.set(1, 1 + s * 2.2, 1 + s * .4); G.head.rotation.z = .16 * s; G.torso.rotation.z -= .06 * s; }
  if (t >= 34.9 && t < 38.4) { const s = Math.exp(-((t - 35.0) % 1.6) * 3) * .9; G.mouth.scale.set(1, 1 + s * 1.6, 1); }
  if (t >= 40.6) { G.armR.rotation.z = lerp(G.armR.rotation.z, .9, rest); G.torso.rotation.z = lerp(G.torso.rotation.z, .02, rest); G.head.rotation.z = lerp(0, -.06, rest); }
  // ring shockwave from her shout
  const rk = seg(t, 33.0, 34.3); ring.visible = rk > 0 && rk < 1;
  if (ring.visible) { ring.position.copy(p).add(V(0, 12.5, 0)); ring.rotation.set(0, ry + Math.PI / 2, 0); ring.scale.setScalar(2 + rk * 26); ring.material.opacity = (1 - rk) * .7; }
}
function actLion(t) {
  const { p, gait, ry, crouch } = lionAt(t); const L = LN;
  leo.position.copy(p); leo.rotation.set(0, ry, 0);
  const ph = t * (gait > 1.5 ? 13 : 6.5), amp = gait > 1.5 ? .85 : .42 * Math.min(1, Math.abs(gait));
  const sw = Math.sin(ph) * amp * Math.sign(gait || 1);
  L.legFL.rotation.z = sw; L.legBR.rotation.z = sw * .9; L.legFR.rotation.z = -sw; L.legBL.rotation.z = -sw * .9;
  if (gait > 1.5) { L.legFL.rotation.z = Math.sin(ph) * amp; L.legFR.rotation.z = Math.sin(ph + .5) * amp; L.legBL.rotation.z = Math.sin(ph + Math.PI) * amp; L.legBR.rotation.z = Math.sin(ph + Math.PI + .5) * amp; }
  const bob = gait ? Math.abs(Math.sin(ph)) * (gait > 1.5 ? 1.1 : .35) : Math.sin(t * 2) * .08;
  L.hips.position.y = 18 * L.S - crouch * 2.2 + bob; L.hips.rotation.set(0, 0, gait > 1.5 ? Math.sin(ph) * .08 : -crouch * .06);
  L.head.rotation.set(0, Math.sin(t * .9) * .08, -crouch * .25); L.jaw.rotation.set(0, 0, 0); L.tail.rotation.set(Math.sin(t * 2.3) * .3, 0, Math.sin(t * 1.7) * .15 + (gait > 1.5 ? .5 : 0));
  // roars: head up, jaw wide, chest lifts; strongest in the roar lines, smaller echoes in ક્યાં ક્યાં
  let roar = 0; for (const r of ROARS) { const d = t - r + .35; if (d > 0 && d < 1.1) roar = Math.max(roar, Math.sin(cl(d / 1.1) * Math.PI)); }
  if (t > 22.5 && t < 30.6) roar *= .3;
  if (t >= 7.3) { L.jaw.rotation.z = -.75 * roar; L.head.rotation.z += .32 * roar; L.chest.rotation.z = .07 * roar; }
  // backing off: head low, a flinch at each ઊભો રે'જે
  if (t >= 34.8 && t < 39.2) { const f = Math.max(Math.exp(-Math.max(0, t - 34.9) * 4) * (t > 34.9 ? 1 : 0), Math.exp(-Math.max(0, t - 36.5) * 4) * (t > 36.5 ? 1 : 0)); L.head.rotation.z -= .2 + f * .2; L.hips.rotation.z = .06 * f; leo.position.add(fwd(ry).multiplyScalar(-f * 1.2)); L.jaw.rotation.z = -.2 * f; }
  leo.visible = t < 43.1 || t > 100;
  // the eyes in the dark thicket
  lionEyes.intensity = t < 9.2 ? 140 * sm(seg(t, 7.35, 7.6)) : 0; lionEyes.position.copy(p).add(fwd(ry).multiplyScalar(6)).add(V(0, 9, 0));
}
function actCows(t) {
  const lpos = lionAt(t).p;
  gai.position.copy(onG(P.cow)); gai.rotation.y = t > 7 ? face(P.cow, lpos) : face(P.cow, P.g1) + .6;
  calf.position.copy(onG(t > 41 ? lv(P.calf, P.g2.clone().add(V(-5, 0, 6)), io(seg(t, 41, 43))) : P.calf)); calf.rotation.y = t > 41 ? face(P.calf, P.g2) : (t > 7 ? face(P.calf, lpos) : .9);
  if (t < 6.3) { const k = seg(t, 3.6, 6.3); gai.position.copy(onG(lv(P.cow.clone().add(V(-10, 0, 10)), P.cow, k))); calf.position.copy(onG(lv(P.calf.clone().add(V(-8, 0, 10)), P.calf, k))); }
  const scared = t > 14 && t < 38.8 ? 1 : 0;
  CW.head.rotation.set(0, 0, scared ? -.15 + Math.sin(t * 7) * .03 : Math.sin(t * .8) * .06); CF.head.rotation.set(0, 0, scared ? .1 : 0);
  calf.position.y += scared ? Math.abs(Math.sin(t * 11)) * .15 : 0;
  CW.tail.rotation.x = Math.sin(t * 2.1) * .3; CF.tail.rotation.x = Math.sin(t * 2.6) * .4;
}
function fx(t) {
  // dust kicked up behind the running lion (39.2–42.8) and when it steps out of the thicket
  let n = 0; const runs = [[39.25, 42.8], [7.4, 9.2]];
  for (let i = 0; i < 90; i++) { const d = DUST[i]; const [a, b] = runs[i % 2];
    const born = lerp(a, b, d.t0), age = t - born, life = 1.4;
    if (age < 0 || age > life) { M4.makeScale(0, 0, 0); dust.setMatrixAt(i, M4); continue; }
    const at = lionAt(born).p; const s = d.s * (1 + age * 2.2) * (1 - age / life);
    M4.compose(at.clone().add(V(d.dx * age * 3, d.dy * age * 2 + 1, d.dz * age * 3)), QE.identity(), V(s, s, s)); dust.setMatrixAt(i, M4); n++; }
  dust.instanceMatrix.needsUpdate = true;
  // voxel confetti burst at "નાનકડી છોડીથી ભાગ્યો!"
  const c0 = 40.85;
  CONF.forEach((c, i) => { const a = t - c0 - c.d * .3; if (a < 0 || a > 5) { M4.makeScale(0, 0, 0); conf.setMatrixAt(i, M4); return; }
    const o = gp(t).clone().add(V(0, 14, 0)); const r = c.r * oe(a / 1.2), y = c.up * oe(a / .9) - 3.2 * a * a;
    EU.set(c.sp.x * a, c.sp.y * a, c.sp.z * a); QE.setFromEuler(EU); const s = c.s * (a > 4 ? 5 - a : 1);
    M4.compose(o.add(V(Math.cos(c.a) * r, y, Math.sin(c.a) * r)), QE, V(s, s * .25 + s * .5, s)); conf.setMatrixAt(i, M4); });
  conf.instanceMatrix.needsUpdate = true;
  // fireflies waking as the dusk deepens
  const fk = sm(seg(t, 20, 30)) * .6 + sm(seg(t, 42, 46)) * .4;
  FLY.forEach((f, i) => { const s = fk * (.25 + .12 * Math.sin(t * 3 * f.f + f.ph)); M4.compose(V(f.x + Math.sin(t * f.f + f.ph) * 3, f.y + Math.sin(t * .7 * f.f) * 2, f.z + Math.cos(t * .8 * f.f + f.ph) * 3), QE.identity(), V(s, s, s)); flies.setMatrixAt(i, M4); });
  flies.instanceMatrix.needsUpdate = true;
  // dusk deepens across the Reel; warm rim when she stands up to the lion
  const dk = seg(t, 0, 50);
  sun.intensity = lerp(3.1, 2.0, dk); hemi.intensity = lerp(1.2, .95, dk); window.S.skyU.stars.value = .3 + dk * .9;
  fadeU.value = sm(seg(t, 50.3, 50.8)) * 0;
}

// ---------------------------------------------------------------- 2D output layer: the 3D frame + English subtitles + logo + end card
const OUT = document.createElement('canvas'); OUT.width = 1080; OUT.height = 1920; const X = OUT.getContext('2d'); window.OUT = OUT;
const logo = new Image(); logo.src = './logo.svg'; await new Promise(r => { logo.onload = r; logo.onerror = r; });
const SUBS = [
  [0.3, 5.6, '1928, the Gir forest. A fourteen-year-old girl…'], [6.18, 8.55, 'and in front of her, a lion!'],
  [8.98, 11.8, 'The lion roars! The king of the forest roars,'], [11.92, 14.0, "the lion of the Gir's edge roars,"],
  [14.18, 16.0, 'the foe of the elephant clan roars,'], [16.14, 18.2, 'the slim-waisted warrior roars!'],
  [18.56, 21.0, 'Where does it roar? In the babool thickets,'], [21.0, 22.85, 'in the gaps between the hills!'],
  [23.28, 26.85, 'The fourteen-year-old Charan girl, in her chundadi,'], [26.96, 30.55, 'fair and gentle, a simple young Charan girl!'],
  [30.82, 34.7, 'The Charan girl raises her stick, her shout thunders!'], [34.86, 38.75, 'Stop right there, you thief! Stop, you cow-killer!'],
  [39.34, 40.75, 'It ran in fear…'], [40.82, 43.05, 'it ran from a little girl!'],
  [43.92, 46.4, "Zaverchand Meghani's Charan Kanya."], [46.52, 50.8, 'Did you sing this poem in school? Tell us in the comments!'],
];
function wrap(txt, maxW) { const out = []; let line = ''; for (const w of txt.split(' ')) { const tr = line ? line + ' ' + w : w; if (X.measureText(tr).width > maxW && line) { out.push(line); line = w; } else line = tr; } out.push(line); return out; }
function overlay(t, gl) {
  X.drawImage(gl, 0, 0);
  // subtitles: cream on a soft dark band, lower third (kept above the platform's own UI)
  const s = SUBS.find(s => t >= s[0] - .05 && t < s[1]);
  if (s) { const a = Math.min(1, (t - s[0] + .05) / .15, (s[1] - t) / .12);
    X.font = '700 44px IN'; const lines = wrap(s[2], 900); const y0 = 1500 - (lines.length - 1) * 30;
    X.globalAlpha = a * .5; X.fillStyle = '#140C10'; const bw = Math.max(...lines.map(l => X.measureText(l).width)) + 60;
    X.beginPath(); X.roundRect(540 - bw / 2, y0 - 46, bw, lines.length * 60 + 34, 22); X.fill();
    X.globalAlpha = a; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#FFF4E0';
    X.shadowColor = 'rgba(0,0,0,.6)'; X.shadowBlur = 8; lines.forEach((l, i) => X.fillText(l, 540, y0 + i * 60)); X.shadowBlur = 0; X.globalAlpha = 1; }
  // logo, top left, inside the safe area
  if (logo.width) { X.globalAlpha = .92; const h = 120, w = logo.width / logo.height * h; X.drawImage(logo, 40, 140, w, h); X.globalAlpha = 1; }
  // end card strip: the comment question in Gujarati
  const e = sm(seg(t, 46.5, 47.0));
  if (e > 0) { X.globalAlpha = e; X.fillStyle = '#C8102E'; X.beginPath(); X.roundRect(140, 1250 + (1 - e) * 30, 800, 116, 58); X.fill();
    X.fillStyle = '#FFF4E0'; X.font = '800 50px MV'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('તમે શાળામાં ગાઈ છે? કોમેન્ટમાં લખો!', 540, 1310 + (1 - e) * 30); X.globalAlpha = 1; }
}
window.STORY = t => { actGirl(t); actLion(t); actCows(t); fx(t); words(t); cam(t); };
window.OVERLAY = overlay;
window.BLUR = t => (t > 18.35 && t < 19.6) || (t > 39.3 && t < 40.2) ? 1 : 0;
// cover plate: same world, no words/subtitles; a low shot past the lion's mane up at the girl with her stick raised
const CQ = new URLSearchParams(location.search);
if (CQ.get('cover')) {
  const ct = +(CQ.get('ct') || 33.9);
  window.STORY = () => { const t = ct; actGirl(t); actLion(t); actCows(t); fx(t); for (const w of WORDS) w.grp.visible = false; ring.visible = false;
    const L = lionAt(t), g = gp(t); const e = CQ.get('cam') || 'a';
    const P0 = e === 'a' ? rel(L.p, L.ry, -(+(CQ.get('bk') || 13)), +(CQ.get('sd') || 9), +(CQ.get('ch') || 7)) : rel(g, girlRy(t), 30, 10, 6);
    camera.fov = +(CQ.get('fov') || 38); camera.updateProjectionMatrix(); camera.position.copy(P0); camera.lookAt(g.clone().add(V(0, +(CQ.get('ly') || 14), 0))); };
  const fill = new THREE.PointLight('#FFC890', 900, 80, 2); scene.add(fill);
  const st = window.STORY; window.STORY = () => { st(); fill.position.copy(camera.position).add(V(0, 4, 0)); };
  window.OVERLAY = (t, gl) => X.drawImage(gl, 0, 0);
}
