// OTLO STUDIO v8 3D scenes (17 Dec 2026). Three.js r186, HyperFrames seek protocol: every frame is drawn from timeline time
// in the hf-seek listener (no requestAnimationFrame, no clock), every random choice is seeded, so frames can render in any order.
// Comps never import this: the shell helper scene3d(sel, at, dur, {type, ...}) queues a config in window.OTLO_3D and this
// module builds one transparent canvas inside each host. No text is ever drawn in 3D (titles stay HTML in the approved fonts).
// Presets (camera moves are part of the shot's meaning, never random):
//   card3d  {img, tilt=16}                 a real photo/poster card rises from a tilt and settles facing us; a light sweeps across it
//   diorama {layers:[{img,z,x,y,w}], push} stacked photo planes, one slow dolly push into the place (parallax).
//           Keep every layer inside x 60-1020 / y 220-1150 at the END of the push (w about 320-400); snapshot to check.
//   map3d   {to:[lon,lat], tint}           extruded Gujarat with district lines; the camera dives from the whole state to a pin
//   stack3d {n, kind:'coin'|'block'|'cup', color, cols}  n objects drop into a stack, the camera rises with it (scale, quantity)
//   petals  {n=140, seed}                  marigold petals fall across the frame (payoffs and celebrations only)
import * as THREE from './three.module.js';

const Q = window.OTLO_3D || [];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (u, a, b) => clamp((u - a) / (b - a));
const io3 = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;      // power3.inOut
const out3 = x => 1 - Math.pow(1 - x, 3);                                        // power3.out
const outBack = x => { const c = 1.4; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
const rng = s => () => (s = (s * 9301 + 49297) % 233280) / 233280;
const HALDI = 0xE8A317, KUMKUM = 0xC7362B, IVORY = 0xF4EAD7, INK = 0x0E0D12;
const loader = new THREE.TextureLoader();
const tex = async url => { const t = await loader.loadAsync(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };

function stage(host) {
  const w = host.clientWidth || 1080, h = host.clientHeight || 1920;
  const r = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true});
  r.setPixelRatio(1); r.setSize(w, h, false); r.setClearColor(0x000000, 0);
  r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05;
  Object.assign(r.domElement.style, {position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px'});
  host.appendChild(r.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(32, w / h, 1, 20000);
  scene.add(new THREE.HemisphereLight(0xfff1dc, 0x1b2a4a, .75));
  const key = new THREE.DirectionalLight(0xffe2b0, 1.6); key.position.set(-500, 700, 900); scene.add(key);
  const rim = new THREE.DirectionalLight(0x7fb7ff, .7); rim.position.set(600, 300, -500); scene.add(rim);
  return {r, scene, cam, w, h};
}
const shadow = (size) => {   // soft contact shadow (radial gradient on a plane)
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(0,0,0,.55)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size * .35), new THREE.MeshBasicMaterial({map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false}));
  m.rotation.x = -Math.PI / 2; return m;
};

const PRESETS = {
  async card3d(S, o) {
    const t = await tex(o.img), ar = t.image.width / t.image.height;
    const W = o.w || Math.min(S.w * .8, S.h * .62 * ar), H = W / ar, D = W * .016;
    const edge = new THREE.MeshStandardMaterial({color: IVORY, roughness: .6});
    const face = new THREE.MeshStandardMaterial({map: t, roughness: .5, metalness: 0});
    const card = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), [edge, edge, edge, edge, face, edge]);
    const g = new THREE.Group(); g.add(card); S.scene.add(g);
    const sh = shadow(W * 1.2); sh.position.y = -H / 2 - 60; S.scene.add(sh);
    const sweep = new THREE.PointLight(0xfff4dd, 0, 0, 0); S.scene.add(sweep);
    const tf = Math.tan(THREE.MathUtils.degToRad(S.cam.fov / 2));          // fit both sides with a margin, so the card never touches an edge
    const dist = Math.max((H / 2) / tf / .74, (W / 2) / (tf * S.cam.aspect) / .8);
    const tilt = THREE.MathUtils.degToRad(o.tilt ?? 16);
    return u => {
      const a = out3(seg(u, 0, .38)), b = seg(u, .22, .62);
      g.position.y = lerp(-H * .55, 0, a); g.rotation.x = lerp(tilt * 1.4, 0, a); g.rotation.y = lerp(-tilt, 0, a); g.scale.setScalar(lerp(.9, 1, a));
      sh.material.opacity = a * .9;
      sweep.intensity = 1.8 * Math.sin(Math.PI * b); sweep.position.set(lerp(-W * .9, W * .9, io3(b)), H * .25, 420);
      S.cam.position.set(0, 0, lerp(dist * 1.04, dist * .97, io3(u))); S.cam.lookAt(0, 0, 0);   // a slow settle in, not a wander
    };
  },
  async diorama(S, o) {
    const L = await Promise.all(o.layers.map(async l => ({...l, t: await tex(l.img)})));
    const span = S.h * 1.1;
    L.forEach((l, i) => {
      const z = l.z ?? -i * 600, ar = l.t.image.width / l.t.image.height, k = (1500 - z) / 1500;    // farther layers drawn bigger
      const w = (l.w || S.w * 1.15) * k, m = new THREE.Mesh(new THREE.PlaneGeometry(w, w / ar), new THREE.MeshBasicMaterial({map: l.t, transparent: true}));
      m.position.set((l.x || 0) * k, (l.y || 0) * k, z); S.scene.add(m);
    });
    const d0 = (span / 2) / Math.tan(THREE.MathUtils.degToRad(S.cam.fov / 2)), push = o.push ?? .18;
    return u => { const k = io3(u); S.cam.position.set(0, lerp(0, 40, k), d0 * (1 - push * k)); S.cam.lookAt(0, lerp(0, 25, k), -600); };
  },
  async map3d(S, o) {
    const G = window.OTLO_GEO; if (!G) throw new Error('map3d needs vendor/gujarat.js');
    const lon0 = 71.5, lat0 = 22.4, kx = 100 * Math.cos(lat0 * Math.PI / 180), ky = 100;
    const P = ([lo, la]) => new THREE.Vector2((lo - lon0) * kx, (la - lat0) * ky);
    const polys = f => f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
    const guj = G.features.find(f => f.properties.name === 'Gujarat');
    const shapes = polys(guj).filter(p => p[0].length > 40).map(p => { const s = new THREE.Shape(p[0].map(P)); p.slice(1).forEach(h => s.holes.push(new THREE.Path(h.map(P)))); return s; });
    const land = new THREE.Mesh(new THREE.ExtrudeGeometry(shapes, {depth: 14, bevelEnabled: true, bevelThickness: 2, bevelSize: 1.5, bevelSegments: 2}),
      [new THREE.MeshStandardMaterial({color: o.tint ?? 0x4A3F52, roughness: .8}), new THREE.MeshStandardMaterial({color: HALDI, roughness: .55})]);
    const map = new THREE.Group(); map.add(land); map.rotation.x = -Math.PI / 2; S.scene.add(map);
    const pts = [];
    G.features.filter(f => f.properties.kind === 'district').forEach(f => polys(f).forEach(p => { const r = p[0].map(P);
      for (let i = 0; i < r.length - 1; i++) pts.push(r[i].x, r[i].y, 16.5, r[i + 1].x, r[i + 1].y, 16.5); }));
    const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
    map.add(new THREE.LineSegments(lg, new THREE.LineBasicMaterial({color: IVORY, transparent: true, opacity: .3})));
    const to = P(o.to || [72.57, 23.03]), pin = new THREE.Group();
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, 40, 12), new THREE.MeshStandardMaterial({color: IVORY}));
    const head = new THREE.Mesh(new THREE.SphereGeometry(7, 24, 16), new THREE.MeshStandardMaterial({color: KUMKUM, roughness: .4})); head.position.y = 22;
    stem.position.y = 2; pin.add(stem, head); pin.position.set(to.x, 16, -to.y); S.scene.add(pin);
    const ring = new THREE.Mesh(new THREE.RingGeometry(6, 9, 40), new THREE.MeshBasicMaterial({color: KUMKUM, transparent: true, side: THREE.DoubleSide}));
    ring.rotation.x = -Math.PI / 2; ring.position.set(to.x, 17.5, -to.y); S.scene.add(ring);
    const wide = new THREE.Vector3(0, 900, 520), near = new THREE.Vector3(to.x, 300, -to.y + 260);
    return u => {
      const d = io3(seg(u, .25, .8)), p = outBack(seg(u, .72, .9)), r = seg(u, .82, 1);
      S.cam.position.lerpVectors(wide, near, d); S.cam.lookAt(lerp(0, to.x, d), 0, lerp(0, -to.y, d));
      pin.scale.setScalar(Math.max(p, .0001)); ring.scale.setScalar(1 + r * 2.2); ring.material.opacity = (1 - r) * (r > 0);
    };
  },
  async stack3d(S, o) {
    const n = Math.min(o.n || 60, 400), cols = o.cols || 6, kind = o.kind || 'coin', col = new THREE.Color(o.color ?? HALDI);
    const geo = kind === 'block' ? new THREE.BoxGeometry(60, 30, 60) : kind === 'cup' ? new THREE.CylinderGeometry(22, 16, 40, 20, 1, true) : new THREE.CylinderGeometry(30, 30, 8, 32);
    const mat = new THREE.MeshStandardMaterial({color: col, roughness: kind === 'coin' ? .35 : .6, metalness: kind === 'coin' ? .55 : 0, side: THREE.DoubleSide});
    const im = new THREE.InstancedMesh(geo, mat, n); im.frustumCulled = false; S.scene.add(im);   // instances move: no stale bounds
    const h = kind === 'block' ? 30 : kind === 'cup' ? 34 : 8, gap = kind === 'block' ? 64 : 66, rnd = rng(o.seed || 7);
    const per = cols * Math.max(1, Math.floor(cols / 2)), rows = Math.ceil(n / per);
    const items = [...Array(n)].map((_, i) => { const lay = Math.floor(i / per), j = i % per;
      return {x: (j % cols - (cols - 1) / 2) * gap + (rnd() - .5) * 6, z: (Math.floor(j / cols) - (per / cols - 1) / 2) * gap, y: lay * h + h / 2, r: rnd() * 6.28}; });
    const sh = shadow(cols * gap * 1.6); sh.position.y = -1; S.scene.add(sh);
    const top = rows * h, M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1);
    return u => {
      const fill = seg(u, .05, .8);
      items.forEach((it, i) => { const k = clamp(fill * n - i), drop = 1 - out3(k);
        v.set(it.x, it.y + drop * 700, it.z); e.set(0, it.r + drop * 2, 0); q.setFromEuler(e);
        M.compose(v, q, k > 0 ? one : v.clone().set(1e-4, 1e-4, 1e-4)); im.setMatrixAt(i, M); });
      im.instanceMatrix.needsUpdate = true;
      const lvl = Math.min(fill * n / per, rows) * h, k = io3(u);           // the camera follows the stack's height
      S.cam.position.set(cols * gap * .6, lvl * .6 + 300 + 40 * k, cols * gap * 2.4 - 60 * k); S.cam.lookAt(0, lvl * .55 + 20, 0);
    };
  },
  async petals(S, o) {
    const n = o.n || 140, rnd = rng(o.seed || 11), cols = [0xF4A300, 0xE8A317, 0xF26B1D, 0xFFC94A];
    const geo = new THREE.CircleGeometry(20, 12); geo.scale(1, .62, 1);
    const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({side: THREE.DoubleSide, roughness: .7}), n);
    const P = [...Array(n)].map((_, i) => { im.setColorAt(i, new THREE.Color(cols[i % 4]));
      return {x: (rnd() - .5) * S.w * 1.1, y0: S.h * .55 + rnd() * S.h * .9, z: (rnd() - .5) * 500, v: 380 + rnd() * 260, a: 30 + rnd() * 50, w: 1 + rnd() * 2, p: rnd() * 6.28, s: .7 + rnd() * .7}; });
    im.frustumCulled = false; S.scene.add(im); S.cam.position.set(0, 0, (S.h / 2) / Math.tan(THREE.MathUtils.degToRad(S.cam.fov / 2))); S.cam.lookAt(0, 0, 0);
    const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    return (u, t) => { P.forEach((p, i) => { v.set(p.x + p.a * Math.sin(p.w * t + p.p), p.y0 - p.v * t, p.z); e.set(t * p.w + p.p, t * p.w * .7, p.p);
      q.setFromEuler(e); sc.setScalar(p.s); M.compose(v, q, sc); im.setMatrixAt(i, M); }); im.instanceMatrix.needsUpdate = true; };
  },
};

const live = [];
async function setup() {
  for (const c of Q) {
    const host = document.querySelector(c.host); if (!host) throw new Error('scene3d: no host ' + c.host);
    const S = stage(host), f = await PRESETS[c.type](S, c);
    live.push({c, S, f}); S.r.compile(S.scene, S.cam);
  }
  renderAt(0);
}
function renderAt(T) {
  for (const {c, S, f} of live) {
    const t = clamp(T - c.start, 0, c.dur); if (T < c.start - .05 || T > c.start + c.dur + .05) continue;
    f(t / c.dur, t); S.r.render(S.scene, S.cam);
  }
}
window.addEventListener('hf-seek', e => renderAt(e.detail.time));
setup().then(() => window.__otlo3dDone && window.__otlo3dDone(), err => { console.error(err); window.__otlo3dDone && window.__otlo3dDone(); throw err; });
