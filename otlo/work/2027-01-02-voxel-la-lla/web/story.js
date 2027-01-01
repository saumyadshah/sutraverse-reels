// ળ કે લ? · Otlo voxel word-play Reel. Times are voice-take seconds (vo/take.wav, 45.2 s); the Reel runs 46.6 s.
import * as THREE from 'three';
import { textGrid } from './voxel.js';
const { scene, camera, sun, hemi, boy, girl, P, OTLO_H } = window.S;
const B = boy.userData, G = girl.userData;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
const io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const oe = x => { x = cl(x); return 1 - Math.pow(1 - x, 3); };
const ob = x => { x = cl(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };   // overshoot
const seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z), lv = (a, b, k) => a.clone().lerp(b, k);
const spike = (t, ts, k = 6) => { let v = 0; for (const e of ts) if (t >= e - .02) v = Math.max(v, Math.exp(-(t - e) * k)); return v; };
const last = (t, ts) => { let v = -1; for (const e of ts) if (t >= e) v = e; return v; };
let rs = 11; const rnd = () => (rs = (rs * 16807) % 2147483647) / 2147483647;
scene.add(camera);
for (const k in P) P[k].visible = true;

// ---------------------------------------------------------------- places
const T1 = V(-24, 0, 20), T2 = V(24, 0, 20), GOAL = V(-52, 0, 44), FACE = V(0, 0, 16), DHOL = V(44, 0, 40), STOOL = V(10, 0, 30), MILK = V(8, 3.75, 30);
P.table.position.copy(T1); P.gol.position.copy(T1).add(V(0, 5.5, 0));
const table2 = P.table.clone(); scene.add(table2); table2.position.copy(T2); P.plate.position.copy(T2).add(V(0, 5.5, 0)); P.vaal.position.copy(T2).add(V(0, 6, 0));
P.goal.position.copy(GOAL); P.goal.rotation.y = Math.PI / 2;
P.dhol.position.copy(DHOL).add(V(0, 4.4, 0));
const stick2 = P.stick.clone(); scene.add(stick2);
const stool = P.table.clone(); stool.scale.set(.7, .7, .7); stool.position.copy(STOOL); scene.add(stool);
P.glass.position.copy(MILK); P.spill.position.copy(MILK).add(V(12, .15, 2)); P.spill.scale.setScalar(.001);
P.bubble.scale.setScalar(.001); P.nope.scale.setScalar(.001);

// ---------------------------------------------------------------- beats
const E = { drop: [0.0], kick: [4.35, 27.95], pinch: [6.85, 29.0], bubble: [9.15, 30.7], nope: [10.0, 31.15], hair: [12.8, 33.3], vaal: [14.85, 34.55],
  hits: [16.8, 35.33, 35.9, 36.38, 36.62], tip: [19.2, 37.75], jump: [24.3, 38.7, 39.3, 39.9, 40.5, 41.1] };

// ---------------------------------------------------------------- props animation
function props(t) {
  // jaggery drops onto the table with a bounce at frame 0 (and pulses on each ગોળ)
  const d = seg(t, 0, .55); P.gol.position.y = T1.y + 5.5 + (1 - ob(d)) * 14; P.gol.scale.setScalar(1 + spike(t, [2.3, 25.76, 26.82]) * .15);
  // the kick: ball from the girl's foot into the net, net bounce
  const kk = last(t, E.kick); const kb = kk < 0 ? 0 : seg(t, kk, kk + .45);
  const k0 = GOAL.clone().add(V(24, 2, 1)), k1 = GOAL.clone().add(V(-3, 6, 1));
  if (kk < 0) P.ball.position.copy(k0); else { P.ball.position.copy(lv(k0, k1, oe(kb))); P.ball.position.y += Math.sin(kb * Math.PI) * 4; if (kb >= 1) P.ball.position.y = lerp(k1.y, 2, sm(seg(t, kk + .45, kk + .9))); }
  P.ball.rotation.set(0, 0, kk < 0 ? 0 : (t - kk) * 14); P.goal.scale.set(1, 1, 1 + spike(t, E.kick.map(e => e + .45), 7) * .1);
  // the bad-word bubble and the big red X
  const bb = last(t, E.bubble), nn = last(t, E.nope);
  let bs = 0; if (bb >= 0 && t < bb + 2.0) bs = ob(seg(t, bb, bb + .35)) * (1 - sm(seg(t, bb + 1.6, bb + 2.0)));
  P.bubble.scale.setScalar(Math.max(.001, bs)); P.bubble.position.copy(boy.position).add(V(-3, 10, 3)); P.bubble.rotation.set(0, 0, Math.sin(t * 9) * .03 * bs);
  let ns = 0; if (nn >= 0 && t < nn + 1.15) ns = ob(seg(t, nn, nn + .25)) * (1 - sm(seg(t, nn + .9, nn + 1.15)));
  P.nope.scale.setScalar(Math.max(.001, ns * 2)); P.nope.position.copy(P.bubble.position).add(V(0, 1, 8)); P.nope.rotation.set(0, 0, (1 - ns) * .6);
  // vaal bowl: beans jump
  P.vaal.position.y = T2.y + 6 + spike(t, E.vaal, 5) * 3 * Math.abs(Math.cos((t - last(t, E.vaal)) * 12)); P.vaal.scale.setScalar(1 + spike(t, E.vaal, 5) * .12);
  // dhol: rocks on each hit; sticks swing
  const h = spike(t, E.hits, 9); P.dhol.rotation.set(h * .05, 0, 0); P.dhol.scale.setScalar(1 + h * .05);
  const sw = Math.max(0, Math.sin((t - last(t, E.hits)) * 9)) * (1 - h) * .9;
  P.stick.position.copy(DHOL).add(V(4, 14, -4)); P.stick.rotation.set(0, 0, 2.6 - h * .35 + sw * .4);
  stick2.position.copy(DHOL).add(V(-4, 14, -4)); stick2.rotation.set(0, 0, -2.6 + h * .35 - sw * .4);
  // milk: the glass tips toward camera, the puddle spreads (reset before each tip)
  const tp = last(t, E.tip); const tk = tp < 0 ? 0 : oe(seg(t, tp, tp + .35));
  P.glass.rotation.set(0, 0, -tk * 1.45); P.glass.position.copy(MILK).add(V(tk * 2.2, tk * 1.2, 0));
  const sp = tp < 0 ? 0 : oe(seg(t, tp + .25, tp + 1.1)); P.spill.scale.set(Math.max(.001, sp * .7), 1, Math.max(.001, sp * .7));
}

// ---------------------------------------------------------------- kids: placed per shot, always animated
function pose(U, o) {
  U.torso.rotation.set(0, 0, o.lean || 0); U.head.rotation.set(0, o.turn || 0, o.nod || 0);
  U.armL.rotation.set(0, 0, o.aL ?? .15); U.armR.rotation.set(0, 0, o.aR ?? .15);
}
function kid(K, p, ry, t, o = {}) { K.position.copy(p); K.position.y += o.hop || 0; K.rotation.set(0, ry, 0); pose(K.userData, o); }
const CAM_RY = -Math.PI / 2;   // facing +z (the camera side)
function kids(t) {
  const bob = Math.sin(t * 3.2) * .04, jp = spike(t, E.jump, 4.5), hop = Math.abs(Math.sin((t - last(t, E.jump)) * 7)) * 3 * jp;
  B.setEyes(!(Math.abs(t - 3.1) < .07 || Math.abs(t - 13.2) < .07 || Math.abs(t - 33.8) < .07)); G.setEyes(!(Math.abs(t - 5.0) < .07 || Math.abs(t - 17.5) < .07 || Math.abs(t - 42.9) < .07));
  B.mouth.scale.set(1, 1, 1); G.mouth.scale.set(1, 1, 1); G.head.scale.setScalar(1);
  if (t < 2.88 || (t >= 25.2 && t < 27.9)) {                     // boy points at the jaggery
    kid(boy, T1.clone().add(V(-12, 0, 4)), CAM_RY + .9, t, { aR: 1.6 + Math.sin(t * 6) * .05, lean: bob }); kid(girl, V(0, 0, 60), CAM_RY, t);
  } else if (t < 5.94 || (t >= 27.9 && t < 29.0)) {              // girl kicks
    const kk = last(t, E.kick); const k = kk < 0 ? 0 : spike(t, [kk], 5);
    kid(girl, GOAL.clone().add(V(27, 0, 1)), Math.PI, t, { lean: -.25 * k, aL: .6 + k, aR: .3 - .2 * k });
    kid(boy, GOAL.clone().add(V(33, 0, -9)), Math.PI - .6, t, { aL: 2.6 * spike(t, E.kick.map(e => e + .5), 2), aR: 2.6 * spike(t, E.kick.map(e => e + .5), 2), hop: 2 * spike(t, E.kick.map(e => e + .5), 3) });
  } else if (t < 11.66 || (t >= 29.0 && t < 32.0)) {             // cheek pinch, then the bad word
    const pk = spike(t, E.pinch, 2.5), wag = (t > 9.9 && t < 11.3) || (t > 31.0 && t < 31.9) ? 1 : 0;
    kid(boy, FACE.clone().add(V(-3.5, 0, 0)), CAM_RY + .45, t, { nod: -.1 * pk, lean: bob, aL: .2, aR: .2 });
    kid(girl, FACE.clone().add(V(4.5, 0, -1)), CAM_RY - .55, t, { aR: .2 + pk * 1.9 + wag * (1.9 + Math.sin(t * 14) * .35), aL: .2, lean: -.05 * pk });
    const bb = last(t, E.bubble); if (bb >= 0 && t < bb + 1.2) B.mouth.scale.set(1, 1.8, 1.2);
    if (wag) G.mouth.scale.set(1, 1.5, 1);
  } else if (t < 13.6 || (t >= 32.0 && t < 33.9)) {              // her hair
    kid(girl, FACE.clone(), CAM_RY + .2, t, { nod: spike(t, E.hair, 3) * .12, aL: .3 + spike(t, E.hair, 2) * 2.2, aR: .3 + spike(t, E.hair, 2) * 2.2 });
    girl.userData.head.scale.setScalar(1 + spike(t, E.hair, 6) * .06);
    kid(boy, V(0, 0, 80), CAM_RY, t);
  } else if (t < 15.84 || (t >= 33.9 && t < 35.2)) {             // beans
    kid(boy, T2.clone().add(V(12, 0, 4)), CAM_RY - .9, t, { aL: 1.5, lean: bob }); kid(girl, T2.clone().add(V(-12, 0, 5)), CAM_RY + .8, t, { aR: 1.2 + Math.sin(t * 5) * .1 });
    girl.userData.head.scale.setScalar(1);
  } else if (t < 17.8 || (t >= 35.2 && t < 37.5)) {              // the dhol
    const h = spike(t, E.hits, 9); kid(boy, DHOL.clone().add(V(0, 0, -9)), CAM_RY, t, { aL: 1.3 + h * .5, aR: 1.3 + h * .5, nod: h * .08, hop: h * .6 });
    kid(girl, DHOL.clone().add(V(-16, 0, 10)), CAM_RY + .5, t, { aL: 2.4 + Math.sin(t * 8) * .3, aR: 2.4 - Math.sin(t * 8) * .3, hop: Math.abs(Math.sin(t * 8)) * 1.2 });
  } else if (t < 20.58 || (t >= 37.5 && t < 38.6)) {             // the milk
    const tp = last(t, E.tip); const s = tp < 0 ? 0 : sm(seg(t, tp + .2, tp + .5));
    kid(girl, MILK.clone().add(V(14, -3.75, 2)), CAM_RY - .6, t, { aL: .2 + s * 2.4, aR: .2 + s * 2.4, nod: .12 * s }); G.mouth.scale.set(1, 1 + s * 1.2, 1);
    kid(boy, MILK.clone().add(V(-12, -3.75, 2)), CAM_RY + .5, t, { aR: .2 + s * 2.6, aL: .2, lean: .06 * s });
  } else {                                                           // together: letters, the chant finale, the goodbye
    const dance = t >= 24.3 ? 1 : 0, ph = t * 7.5;
    kid(boy, FACE.clone().add(V(-5, 0, 2)), CAM_RY + .12, t, { hop: dance * Math.abs(Math.sin(ph)) * 1.4 + hop * (t < 38 ? 1 : 0), aL: dance ? 2.2 + Math.sin(ph) * .5 : .3, aR: dance ? 2.2 - Math.sin(ph) * .5 : .3, lean: dance * Math.sin(ph) * .06 });
    kid(girl, FACE.clone().add(V(5, 0, 2)), CAM_RY - .12, t, { hop: dance * Math.abs(Math.cos(ph)) * 1.4, aL: dance ? 2.2 - Math.sin(ph) * .5 : .3, aR: dance ? 2.2 + Math.sin(ph) * .5 : .3, lean: -dance * Math.sin(ph) * .06 });
    if (t > 41.9) { const w = Math.sin(t * 9) * .35; pose(B, { aR: 2.6 + w, aL: .3 }); pose(G, { aL: 2.6 - w, aR: .3 }); boy.position.y = 0; girl.position.y = 0; }
    girl.userData.head.scale.setScalar(1);
  }
}

// ---------------------------------------------------------------- shots [a, b, camFrom, camTo, lookFrom, lookTo, fov]
const S = (a, b, p0, p1, l0, l1, fov) => [a, b, p0, p1, l0, l1, fov];
const faceAt = (K, h) => K.position.clone().add(V(0, h, 0));
const SHOTS = [
  S(0.0, 2.88, T1.clone().add(V(10, 16, 40)), T1.clone().add(V(4, 12, 26)), T1.clone().add(V(0, 8, 0)), T1.clone().add(V(0, 7, 0)), 40),
  S(2.88, 5.94, GOAL.clone().add(V(64, 15, 14)), GOAL.clone().add(V(58, 14, 12)), GOAL.clone().add(V(4, 6, 0)), GOAL.clone().add(V(0, 6, 0)), 40),
  S(5.94, 8.1, FACE.clone().add(V(1, 10, 26)), FACE.clone().add(V(0, 10, 21)), FACE.clone().add(V(-2, 9.5, 0)), FACE.clone().add(V(-2.5, 9.5, 0)), 34),
  S(8.1, 11.66, FACE.clone().add(V(2, 12, 34)), FACE.clone().add(V(2, 12, 28)), FACE.clone().add(V(2, 11, 0)), FACE.clone().add(V(2, 11.5, 0)), 38),
  S(11.66, 13.6, FACE.clone().add(V(3, 15, 16)), FACE.clone().add(V(2, 14, 12)), FACE.clone().add(V(0, 10.5, 0)), FACE.clone().add(V(0, 10.5, 0)), 36),
  S(13.6, 15.84, T2.clone().add(V(-4, 18, 24)), T2.clone().add(V(-2, 15, 17)), T2.clone().add(V(0, 6, 0)), T2.clone().add(V(0, 6, 0)), 40),
  S(15.84, 17.8, DHOL.clone().add(V(-12, 12, 44)), DHOL.clone().add(V(-8, 11, 36)), DHOL.clone().add(V(-2, 7, 0)), DHOL.clone().add(V(-2, 7, 0)), 42),
  S(17.8, 20.58, MILK.clone().add(V(2, 9, 34)), MILK.clone().add(V(2, 8, 27)), MILK.clone().add(V(2, 4, 0)), MILK.clone().add(V(3, 3, 0)), 40),
  S(20.58, 24.2, V(0, 12, 70), V(0, 11, 60), V(0, 9, 14), V(0, 9, 14), 40),
  S(24.2, 25.2, V(-12, 9, 44), V(12, 9, 44), V(0, 8, 16), V(0, 8, 16), 44),
  // chant: one cut per pair, cameras moving faster
  S(25.2, 27.9, T1.clone().add(V(-6, 13, 26)), T1.clone().add(V(6, 11, 22)), T1.clone().add(V(0, 7, 0)), T1.clone().add(V(0, 7, 0)), 40),
  S(27.9, 29.0, GOAL.clone().add(V(46, 8, -8)), GOAL.clone().add(V(40, 8, -4)), GOAL.clone().add(V(4, 6, 0)), GOAL.clone().add(V(0, 6, 0)), 42),
  S(29.0, 30.55, FACE.clone().add(V(-3, 10.5, 17)), FACE.clone().add(V(-2, 10.5, 14)), FACE.clone().add(V(-2, 9.5, 0)), FACE.clone().add(V(-2, 9.5, 0)), 34),
  S(30.55, 32.0, FACE.clone().add(V(8, 12, 30)), FACE.clone().add(V(-2, 12, 28)), FACE.clone().add(V(2, 11.5, 0)), FACE.clone().add(V(2, 11.5, 0)), 38),
  S(32.0, 33.9, FACE.clone().add(V(-6, 15, 15)), FACE.clone().add(V(4, 14, 13)), FACE.clone().add(V(0, 10.5, 0)), FACE.clone().add(V(0, 10.5, 0)), 36),
  S(33.9, 35.2, T2.clone().add(V(6, 17, 20)), T2.clone().add(V(0, 14, 16)), T2.clone().add(V(0, 6, 0)), T2.clone().add(V(0, 6, 0)), 40),
  S(35.2, 37.5, DHOL.clone().add(V(10, 11, 40)), DHOL.clone().add(V(-6, 11, 36)), DHOL.clone().add(V(-2, 7, 0)), DHOL.clone().add(V(-2, 7, 0)), 42),
  S(37.5, 38.6, MILK.clone().add(V(-4, 8, 28)), MILK.clone().add(V(4, 7, 24)), MILK.clone().add(V(3, 3, 0)), MILK.clone().add(V(3, 3, 0)), 40),
  S(38.6, 41.9, V(0, 6, 46), V(0, 10, 38), V(0, 9, 16), V(0, 8.5, 16), 44),
  S(41.9, 46.6, V(0, 10, 38), V(0, 28, 90), V(0, 8.5, 16), V(0, 10, 0), 42),
];
function cam(t) {
  const s = SHOTS.find(s => t >= s[0] && t < s[1]) || SHOTS[SHOTS.length - 1];
  const k = io(seg(t, s[0], s[1])) * .6 + seg(t, s[0], s[1]) * .4;
  const p = lv(s[2], s[3], k), l = lv(s[4], s[5], k);
  const sh = spike(t, [...E.hits, ...E.nope, 0.5], 8) * .25; p.add(V(Math.sin(t * 61) * sh, Math.sin(t * 53) * sh, 0));
  camera.fov = s[6]; camera.updateProjectionMatrix(); camera.position.copy(p); camera.lookAt(l);
}

// ---------------------------------------------------------------- confetti (on the goal, and the chant finale)
const CUBE = new THREE.BoxGeometry(1, 1, 1), M4 = new THREE.Matrix4(), QE = new THREE.Quaternion(), EU = new THREE.Euler();
const COLS = ['#F7C430', '#E8502A', '#2E6FD0', '#FFFFFF', '#2E9E6A', '#E8508A'];
const conf = new THREE.InstancedMesh(CUBE, new THREE.MeshStandardMaterial({ roughness: .5 }), 180); conf.frustumCulled = false; scene.add(conf);
const CF = [...Array(180)].map((_, i) => { conf.setColorAt(i, new THREE.Color(COLS[i % COLS.length])); return { a: rnd() * 6.283, r: 4 + rnd() * 18, up: 8 + rnd() * 16, sp: V(rnd() * 8, rnd() * 8, rnd() * 8), s: .4 + rnd() * .4, d: rnd() * .4 }; });
const BURSTS = [[4.8, GOAL.clone().add(V(0, 10, 0))], [24.3, FACE.clone().add(V(0, 18, 0))], [41.4, FACE.clone().add(V(0, 20, 0))]];
function confetti(t) {
  const b = BURSTS.filter(b => t >= b[0] && t < b[0] + 4).pop();
  CF.forEach((c, i) => { if (!b) { M4.makeScale(0, 0, 0); conf.setMatrixAt(i, M4); return; }
    const a = t - b[0] - c.d * .3; if (a < 0) { M4.makeScale(0, 0, 0); conf.setMatrixAt(i, M4); return; }
    const r = c.r * oe(a / 1.1), y = c.up * oe(a / .8) - 3.4 * a * a; EU.set(c.sp.x * a, c.sp.y * a, c.sp.z * a); QE.setFromEuler(EU); const s = c.s * (a > 3 ? 4 - a : 1);
    M4.compose(b[1].clone().add(V(Math.cos(c.a) * r, y, Math.sin(c.a) * r)), QE, V(s, s * .3, s)); conf.setMatrixAt(i, M4); });
  conf.instanceMatrix.needsUpdate = true;
}
const ring = new THREE.Mesh(new THREE.TorusGeometry(1, .06, 6, 48), new THREE.MeshBasicMaterial({ color: '#FFE08A', transparent: true, opacity: 0, depthWrite: false })); scene.add(ring);
function fx(t) {
  const h = last(t, E.hits), rk = h < 0 ? 1 : seg(t, h, h + .5); ring.visible = rk < 1; ring.position.copy(DHOL).add(V(11.5 * .45, 4.4, 0)); ring.rotation.set(0, Math.PI / 2, 0); ring.scale.setScalar(4 + rk * 12); ring.material.opacity = (1 - rk) * .8;
  confetti(t);
}

// ---------------------------------------------------------------- 3D words in camera space: Gujarati (coloured by ળ / લ), English underneath
const ORANGE = new THREE.Color('#FF7A1A'), TEAL = new THREE.Color('#14A89E'), CREAM = new THREE.Color('#FFF6E6'), RED = new THREE.Color('#E8303A'), NAVY = new THREE.Color('#1B2F6B');
const D = 30;
function wordMesh(txt, font, col) {
  const g = textGrid(txt, { font, depth: 4, col: '#ffffff' }); const keys = [...g.m.keys()];
  const mat = new THREE.MeshStandardMaterial({ color: col, roughness: .45, emissive: col, emissiveIntensity: .25, depthTest: false });
  const sh = new THREE.MeshBasicMaterial({ color: '#2A1420', depthTest: false });
  const geo = new THREE.BoxGeometry(.92, .92, .92);
  const m = new THREE.InstancedMesh(geo, mat, keys.length), s = new THREE.InstancedMesh(geo, sh, keys.length);
  [m, s].forEach(x => { x.frustumCulled = false; x.castShadow = false; }); m.renderOrder = 11; s.renderOrder = 10;
  const base = keys.map(k => { const [a, b, c] = k.split(',').map(Number); return V(a - g.w / 2, b - g.h / 2, c - 2); });
  return { m, s, mat, base, w: g.w, h: parseInt(font.match(/(\d+)px/)[1]), vel: base.map(() => V((rnd() - .5) * 60, rnd() * 50 - 10, (rnd() - .2) * 40)), spin: base.map(() => V(rnd() * 9, rnd() * 9, rnd() * 9)) };
}
const W = (gu, en, col, a, b, o = {}) => ({ gu, en, col, a, b, y: o.y ?? .24, x: o.x ?? 0, hf: o.hf ?? .13, pulses: o.pulses || [], tilt: o.tilt ?? 0 });
const WORDS = [
  W('ગોળ', 'jaggery', ORANGE, 2.2, 2.9, { pulses: [2.26] }),
  W('ગોલ', 'goal', TEAL, 4.6, 5.9, { pulses: [4.76] }),
  W('ગાલ', 'cheek', TEAL, 7.0, 8.1, { pulses: [7.08] }),
  W('ગાળ', 'a bad word', ORANGE, 9.1, 11.6, { pulses: [9.18, 10.6] }),
  W('વાળ', 'hair', ORANGE, 12.75, 13.6, { pulses: [12.82] }),
  W('વાલ', 'beans', TEAL, 14.8, 15.8, { pulses: [14.88] }),
  W('ઢોલ', 'drum', TEAL, 16.8, 17.8, { pulses: [16.9] }),
  W('ઢોળ', "spill", ORANGE, 19.5, 20.5, { pulses: [19.58] }),
  W('ળ', '', ORANGE, 20.6, 24.2, { x: -.22, y: .2, hf: .24, pulses: [20.9, 23.2] }),
  W('લ', '', TEAL, 21.75, 24.2, { x: .22, y: .2, hf: .24, pulses: [22.1, 23.6] }),
  W('હવે બધા સાથે!', 'now all together!', CREAM, 24.2, 25.2, { hf: .09 }),
  W('ગોળ', 'jaggery', ORANGE, 25.6, 27.9, { pulses: [25.76, 26.82] }),
  W('ગોલ', 'goal', TEAL, 28.0, 29.0, { pulses: [28.3] }),
  W('ગાલ', 'cheek', TEAL, 29.0, 30.55, { pulses: [29.04] }),
  W('ગાળ નહીં!', 'no bad words!', ORANGE, 30.6, 32.0, { hf: .11, pulses: [30.74] }),
  W('વાળ', 'hair', ORANGE, 32.0, 33.9, { pulses: [33.3] }),
  W('વાલ', 'beans', TEAL, 33.9, 35.2, { pulses: [34.56] }),
  W('ઢોલ', 'drum', TEAL, 35.25, 37.5, { pulses: [35.34, 36.38, 36.62] }),
  W('ઢોળ', 'spill', ORANGE, 37.5, 38.6, { pulses: [37.96] }),
  W('ળ', '', ORANGE, 38.65, 41.85, { x: -.22, y: .2, hf: .24, pulses: [38.72, 39.62] }),
  W('લ', '', TEAL, 38.9, 41.85, { x: .22, y: .2, hf: .24, pulses: [39.32, 40.5] }),
];
for (const w of WORDS) {
  w.A = wordMesh(w.gu, '800 40px MV', w.col); w.B = w.en ? wordMesh(w.en, '700 22px IN', w.col === CREAM ? CREAM : (w.col === TEAL ? new THREE.Color('#0B6F68') : new THREE.Color('#D2540A'))) : null;
  w.grp = new THREE.Group(); [w.A, w.B].forEach(x => x && w.grp.add(x.s, x.m)); camera.add(w.grp);
}
function place(o, s, off, pop, over, shat, t) {
  o.base.forEach((b, k) => { let p = b.clone().multiplyScalar(s).add(off), sc = s * pop * over;
    if (shat > 0) { p.addScaledVector(o.vel[k], shat * s).add(V(0, -40 * s * shat * shat, 0)); EU.set(o.spin[k].x * shat, o.spin[k].y * shat, 0); QE.setFromEuler(EU); sc *= Math.max(0, 1 - shat * 2.2); } else QE.identity();
    M4.compose(p, QE, V(sc, sc, sc)); o.m.setMatrixAt(k, M4); M4.compose(p.clone().add(V(s * .9, -s * .9, -s * 1.5)), QE, V(sc, sc, sc)); o.s.setMatrixAt(k, M4); });
  o.m.instanceMatrix.needsUpdate = true; o.s.instanceMatrix.needsUpdate = true;
}
function words(t) {
  const vh = 2 * D * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2), vw = vh * camera.aspect;
  for (const w of WORDS) {
    const vis = t >= w.a - .02 && t < w.b + .45; w.grp.visible = vis; if (!vis) continue;
    const s = Math.min(.7 * vw / w.A.w, w.hf * vh / w.A.h), pop = ob(seg(t, w.a, w.a + .35)), pulse = spike(t, w.pulses, 6), over = 1 + pulse * .16;
    w.grp.position.set(w.x * vw, w.y * vh, -D); w.grp.rotation.set(0, Math.sin(t * 1.7) * .05, w.tilt + Math.sin(t * 2.3) * .02);
    const shat = t - w.b;
    place(w.A, s, V(0, 0, 0), pop, over, shat, t);
    w.A.mat.emissiveIntensity = .22 + pulse * .9;
    if (w.B) { const s2 = Math.min(.5 * vw / w.B.w, .042 * vh / w.B.h); place(w.B, s2, V(0, -w.A.h * s * .62 - w.B.h * s2 * .5, 0), oe(seg(t, w.a + .15, w.a + .45)), 1, shat, t); }
  }
}

// ---------------------------------------------------------------- 2D layer: the 3D frame + English subtitles + logo + end card
const OUT = document.createElement('canvas'); OUT.width = 1080; OUT.height = 1920; const X = OUT.getContext('2d'); window.OUT = OUT;
const logo = new Image(); logo.src = './logo.svg'; await new Promise(r => { logo.onload = r; logo.onerror = r; });
const SUBS = [
  [0.22, 2.9, 'What do we call this in Gujarati? Jaggery!'], [2.88, 5.9, 'And this? A goal!'],
  [5.94, 7.9, "What's this? A cheek!"], [8.16, 9.9, 'And this? A bad word!'], [9.96, 11.6, 'No, no, no bad words!'],
  [11.66, 13.6, 'On the head? Hair!'], [13.76, 15.8, 'And on the plate? Beans!'],
  [15.84, 17.8, "What's this? A drum!"], [17.86, 20.5, "And this? Don't spill the milk!"],
  [20.58, 24.1, 'One ળ, one લ: the whole meaning changes!'], [24.28, 25.2, 'Now all together!'],
  [25.76, 28.9, 'Sweet, sweet jaggery, and a goal on the field!'], [29.04, 31.9, 'A kiss on the cheek, but never a bad word!'],
  [32.1, 34.9, 'Black hair on your head, and beans on your plate!'], [35.34, 38.5, "Beat the drum, dham dham, but don't spill the milk!"],
  [38.72, 41.88, 'ળ and લ, ળ and લ, say them right!'], [42.32, 46.6, 'Know more words like these? Write them in the comments!'],
];
function wrap(txt, maxW) { const out = []; let line = ''; for (const w of txt.split(' ')) { const tr = line ? line + ' ' + w : w; if (X.measureText(tr).width > maxW && line) { out.push(line); line = w; } else line = tr; } out.push(line); return out; }
function overlay(t, gl) {
  X.drawImage(gl, 0, 0);
  const s = SUBS.find(s => t >= s[0] - .05 && t < s[1]);
  if (s) { const a = Math.min(1, (t - s[0] + .05) / .15, (s[1] - t) / .12);
    X.font = '700 44px IN, MV'; const lines = wrap(s[2], 900); const y0 = 1500 - (lines.length - 1) * 30;
    X.globalAlpha = a * .55; X.fillStyle = '#1B1020'; const bw = Math.max(...lines.map(l => X.measureText(l).width)) + 60;
    X.beginPath(); X.roundRect(540 - bw / 2, y0 - 46, bw, lines.length * 60 + 34, 22); X.fill();
    X.globalAlpha = a; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#FFF4E0'; lines.forEach((l, i) => X.fillText(l, 540, y0 + i * 60)); X.globalAlpha = 1; }
  if (logo.width) { X.globalAlpha = .95; const h = 120, w = logo.width / logo.height * h; X.fillStyle = 'rgba(27,47,107,.55)'; X.beginPath(); X.roundRect(52, 158, w - 30, h - 36, 20); X.fill(); X.drawImage(logo, 40, 140, w, h); X.globalAlpha = 1; }
  const e = sm(seg(t, 42.3, 42.8));
  if (e > 0) { X.globalAlpha = e; X.fillStyle = '#C8102E'; X.beginPath(); X.roundRect(110, 1250 + (1 - e) * 30, 860, 116, 58); X.fill();
    X.fillStyle = '#FFF4E0'; X.font = '800 48px MV'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('બીજા આવા શબ્દો? કોમેન્ટમાં લખો!', 540, 1310 + (1 - e) * 30); X.globalAlpha = 1; }
}
window.STORY = t => { props(t); kids(t); fx(t); words(t); cam(t); };
window.OVERLAY = overlay;
window.BLUR = t => 0;
// cover plate: the two kids on the courtyard mid-dance with the jaggery and the goal ball, no words or subtitles
const CQ = new URLSearchParams(location.search);
if (CQ.get('cover')) {
  const ct = +(CQ.get('ct') || 39.0);
  window.STORY = () => { const t = ct; props(t); kids(t); fx(t); for (const w of WORDS) w.grp.visible = false; conf.visible = false;
    P.ball.position.set(-11, 3.5, 24); P.gol.position.set(11, 2.5, 24); P.gol.scale.setScalar(.6);
    camera.fov = 40; camera.updateProjectionMatrix(); camera.position.set(0, 9, 66); camera.lookAt(0, 2.5, 16); };
  window.OVERLAY = (t, gl) => X.drawImage(gl, 0, 0);
}
