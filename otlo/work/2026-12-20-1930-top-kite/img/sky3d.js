// OTLO · "2026's highest kite" · one custom Three.js sky over Ahmedabad's terraces (r186, deterministic: drawn from timeline time in hf-seek)
// Height = money. Every poster kite flies at its real India net; the climb uses King of Salangpur's real daily figures (Sacnilk).
//   hook: five poster kites · launch: Dhabkaaro goes up · high: alone on top · low: day 1 · climb: days 1-17, then today · train: 75 films on one string vs Laalo, to scale
// window.SKY (shot times) is set by BUILD. No kite is ever cut.
import * as THREE from '../vendor/three.module.js';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => cl((t - a) / (b - a));
const o3 = x => 1 - Math.pow(1 - x, 3), io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, sm = x => x * x * (3 - 2 * x), L = (a, b, k) => a + (b - a) * k;
let seed = 23; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
const ld = new THREE.TextureLoader(), tex = async u => { const t = await ld.loadAsync(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), SC = new THREE.Vector3(), EU = new THREE.Euler(), UP = new THREE.Vector3(0, 1, 0);
const CUM = [0, .20, .65, 1.55, 2.0, 2.7, 3.17, 3.55, 3.8, 4.48, 5.43, 5.67, 6.25, 6.5, 6.7, 6.87, 7.3, 7.78], K2 = 4;   // crore net, running total by day; 4 units = 1 crore

(async () => {
  const host = document.querySelector('#sky'), w = host.clientWidth, h = host.clientHeight;
  const r = new THREE.WebGLRenderer({antialias: true, alpha: false, preserveDrawingBuffer: true}); r.setPixelRatio(1); r.setSize(w, h, false); r.outputColorSpace = THREE.SRGBColorSpace;
  Object.assign(r.domElement.style, {position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px'}); host.appendChild(r.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, w / h, .1, 900);
  // sky: warm dusk at the terraces, indigo and stars high up
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({depthTest: false, depthWrite: false, uniforms: {hi: {value: 0}, pan: {value: 0}},
    vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}',
    fragmentShader: `varying vec2 u;uniform float hi,pan;float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
     void main(){float y=u.y;vec3 a=mix(vec3(1.,.64,.27),vec3(.90,.36,.36),smoothstep(.12,.5,y));a=mix(a,vec3(.28,.20,.47),smoothstep(.42,1.,y));
     float s=exp(-distance(vec2(u.x*.56,y),vec2(.38,.30))*5.5);a+=vec3(.75,.42,.12)*s*.75;
     vec3 b=mix(vec3(.47,.25,.47),vec3(.10,.10,.28),smoothstep(0.,.7,y));b=mix(b,vec3(.035,.045,.15),smoothstep(.55,1.,y));
     vec2 g=vec2(u.x*54.,(y+pan)*96.);vec2 c=floor(g);float q=hs(c);float d=length(fract(g)-.5-.3*(vec2(hs(c+3.),hs(c+7.))-.5));float st=step(.962,q)*smoothstep(.11,.0,d)*(.4+.6*hs(c+1.));
     b+=st*smoothstep(.25,.7,y);gl_FragColor=vec4(pow(mix(a,b,hi),vec3(2.2)),1.);\n#include <colorspace_fragment>\n}`}));
  sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky);
  scene.add(new THREE.HemisphereLight(0xffd9b8, 0x4a2c4a, 1.5)); const sun = new THREE.DirectionalLight(0xffb366, 2.6); sun.position.set(14, 8, -16); scene.add(sun); const fill = new THREE.DirectionalLight(0xffe6cc, 1.1); fill.position.set(-6, 8, 14); scene.add(fill);

  // the old city: flat terraces, parapets, water tanks, lit windows, people looking up
  const city = new THREE.Group(); scene.add(city);
  const wc = document.createElement('canvas'); wc.width = wc.height = 256; { const g = wc.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { if (rnd() < .62) { g.fillStyle = ['#ffcf7a', '#ffb450', '#ffe2a8'][Math.floor(rnd() * 3)]; g.fillRect(i * 64 + 18, j * 64 + 14, 28, 36); g.fillStyle = '#000'; g.fillRect(i * 64 + 31, j * 64 + 14, 2, 36); } } }
  const wt = new THREE.CanvasTexture(wc); wt.colorSpace = THREE.SRGBColorSpace;
  const NB = 520, bm = new THREE.MeshStandardMaterial({color: 0xffffff, roughness: .9, emissive: 0xffffff, emissiveMap: wt, emissiveIntensity: .85}), top = new THREE.MeshStandardMaterial({color: 0xd79f84, roughness: .95});
  const blk = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), [bm, bm, top, top, bm, bm], NB), par = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({color: 0xc98d78, roughness: .95}), NB * 2), tank = new THREE.InstancedMesh(new THREE.CylinderGeometry(.34, .36, .8, 14), new THREE.MeshStandardMaterial({color: 0x1c1a22, roughness: .6}), 90), ppl = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.12, .42, 4, 10), new THREE.MeshStandardMaterial({roughness: .8}), 120), hd = new THREE.InstancedMesh(new THREE.SphereGeometry(.11, 12, 10), new THREE.MeshStandardMaterial({color: 0x5a3526, roughness: .8}), 120);
  const col = new THREE.Color(), cs = [0x9c6b6a, 0xb07a66, 0x84596b, 0xc08d6f, 0x75506a, 0xa56f5a], sh = [0xE8A317, 0xC7362B, 0x2BB3A6, 0xF4EAD7, 0xC2185B, 0x3F7FC4]; let ti = 0, pi = 0, bi = 0;
  for (let i = 0; i < 26 && bi < NB; i++) for (let j = 0; j < 20 && bi < NB; j++) { const x = (j - 9.5) * 3.1 + (rnd() - .5) * .9, z = 4 - i * 3.2 + (rnd() - .5) * .8, bh = 2.2 + rnd() * 2.2 + (i > 6 ? rnd() * 2.2 : 0), bw = 2.5 + rnd() * .7, bd = 2.5 + rnd() * .6, ty = bh - 5.2;
    blk.setMatrixAt(bi, M.compose(V.set(x, ty - bh / 2, z), Q.identity(), SC.set(bw, bh, bd))); blk.setColorAt(bi, col.setHex(cs[Math.floor(rnd() * 6)]));
    par.setMatrixAt(bi * 2, M.compose(V.set(x, ty + .17, z + bd / 2 - .05), Q, SC.set(bw, .36, .1))); par.setMatrixAt(bi * 2 + 1, M.compose(V.set(x - bw / 2 + .05, ty + .17, z), Q, SC.set(.1, .36, bd)));
    if (rnd() < .34 && ti < 90) tank.setMatrixAt(ti++, M.compose(V.set(x + bw * .27, ty + .42, z - bd * .22), Q, SC.setScalar(1)));
    const n = rnd() < .4 ? 1 + Math.floor(rnd() * 3) : 0; for (let k = 0; k < n && pi < 120; k++) { const px = x - .8 + k * .55 + rnd() * .2, pz = z + .5 - rnd(); ppl.setMatrixAt(pi, M.compose(V.set(px, ty + .34, pz), Q, SC.setScalar(1))); ppl.setColorAt(pi, col.setHex(sh[Math.floor(rnd() * 6)])); hd.setMatrixAt(pi++, M.compose(V.set(px, ty + .78, pz), Q, SC)); } bi++; }
  [blk, par, tank, ppl, hd].forEach(m => m.frustumCulled = false); tank.count = ti; ppl.count = hd.count = pi; const gnd = new THREE.Mesh(new THREE.PlaneGeometry(420, 420), new THREE.MeshBasicMaterial({map: (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), q = g.createRadialGradient(128, 128, 10, 128, 128, 128); q.addColorStop(0, 'rgba(92,52,74,1)'); q.addColorStop(.35, 'rgba(84,46,78,.9)'); q.addColorStop(1, 'rgba(70,38,84,0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); const x = new THREE.CanvasTexture(c); x.colorSpace = THREE.SRGBColorSpace; return x; })(), transparent: true, depthWrite: false, fog: false})); gnd.rotation.x = -Math.PI / 2; gnd.position.y = -5.3; city.add(blk, par, tank, ppl, hd, gnd); scene.fog = new THREE.Fog(0xd9745c, 26, 100);

  // clouds
  const cc = document.createElement('canvas'); cc.width = 512; cc.height = 256; { const g = cc.getContext('2d'); for (let i = 0; i < 46; i++) { const x = 256 + (rnd() - .5) * 330, y = 138 + (rnd() - .5) * 76 - (1 - Math.abs(x - 256) / 180) * 18, q = 26 + rnd() * 46, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, 'rgba(255,235,220,.22)'); gr.addColorStop(1, 'rgba(255,235,220,0)'); g.fillStyle = gr; g.fillRect(0, 0, 512, 256); } }
  const ct = new THREE.CanvasTexture(cc), clouds = []; const cloud = (x, y, z, s, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s / 2), new THREE.MeshBasicMaterial({map: ct, transparent: true, opacity: o, depthWrite: false, fog: false, color: 0xffd2bd})); m.position.set(x, y, z); m.userData = {x}; scene.add(m); clouds.push(m); };
  for (let i = 0; i < 16; i++) cloud((rnd() - .5) * 26, 8 + i * 3.1, -14 - rnd() * 14, 13 + rnd() * 12, .5 + rnd() * .4);

  // kites: paper diamond, bowed cross-spar, coloured rim, fish tail at the foot, string to the terrace
  const dia = (s, bend, crop) => { const N = 14, g = new THREE.BufferGeometry(), p = [], uv = [], ix = []; for (let i = 0; i <= N; i++) for (let j = 0; j <= N; j++) { const a = i / N - .5, b = j / N - .5, x = (a - b) * s, y = (a + b) * s; p.push(x, y, -bend * x * x / s); uv.push(crop[0] + (x / s) * crop[2] / 2, crop[1] + (y / s) * crop[3] / 2); if (i < N && j < N) { const q = i * (N + 1) + j; ix.push(q, q + N + 1, q + N + 2, q, q + N + 2, q + 1); } }
    g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); return g; };
  const strM = new THREE.MeshBasicMaterial({color: 0xfff0dc, transparent: true, opacity: .8, fog: false}), strG = new THREE.CylinderGeometry(1, 1, 1, 5, 1, true);
  const kite = (t, crop, s, c) => { const g = new THREE.Group(), q = new THREE.Group(); g.add(q);
    const face = new THREE.Mesh(dia(s, .16, crop), new THREE.MeshBasicMaterial({map: t, side: THREE.DoubleSide, fog: false})); face.position.z = .02 * s; q.add(face);
    const rim = new THREE.Mesh(dia(s * 1.085, .16, [0, 0, 1, 1]), new THREE.MeshBasicMaterial({color: c, side: THREE.DoubleSide, fog: false})); rim.position.z = -.015 * s; q.add(rim);
    const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute([0, -s * .98, -.01, -s * .24, -s * 1.36, -.01, s * .24, -s * 1.36, -.01], 3)); const tl = new THREE.Mesh(tg, new THREE.MeshBasicMaterial({color: c, side: THREE.DoubleSide, fog: false})); q.add(tl);
    const st = new THREE.Mesh(strG, strM); scene.add(st); scene.add(g);
    return {g, q, s, st, put(x, y, z, t, ph, o = {}) { g.visible = st.visible = true; const sw = Math.sin(t * 1.5 + ph), s2 = Math.sin(t * 2.3 + ph * 1.7); g.position.set(x + sw * .12 * s * (o.amp ?? 1), y + s2 * .07 * s * (o.amp ?? 1), z); q.rotation.set(-.08 + .05 * s2, (o.ry ?? 0) + .13 * sw, (o.rz ?? 0) + .085 * Math.sin(t * 1.9 + ph));
      const A = g.position, B = o.to || [x * .4 + 1.2, -3, z + 5], fy = A.y - s * .98 * q.scale.y, d = V.set(B[0] - A.x, B[1] - fy, B[2] - A.z), len = d.length(); st.position.set(A.x + d.x / 2, fy + d.y / 2, A.z + d.z / 2); st.scale.set(o.r ?? .012, len, o.r ?? .012); st.quaternion.setFromUnitVectors(UP, d.clone().normalize()); },
      hide() { g.visible = st.visible = false; }}; };
  const T = {}; for (const k of ['dhab', 'kos', 'jom', 'mit', 'llr', 'laalo']) T[k] = await tex(`img/${k}.jpg`);
  const CR = window.SKY.crop, ar = k => T[k].image.width / T[k].image.height, cr = k => { const [cx, cy, wd] = CR[k]; return [cx, 1 - cy, wd, wd * ar(k)]; };
  const D = kite(T.dhab, cr('dhab'), 1.5, 0xE8A317), K = kite(T.kos, cr('kos'), 1.5, 0xC7362B), J = kite(T.jom, cr('jom'), 1.5, 0xC2185B), Mi = kite(T.mit, cr('mit'), 1.5, 0xF6D23A), Lg = kite(T.llr, cr('llr'), 1.5, 0x2BB3A6), LA = kite(T.laalo, cr('laalo'), 6.2, 0xFFC72C); const all = [D, K, J, Mi, Lg, LA];
  // small paper kites (two-tone)
  const pal = [0xE8A317, 0xC7362B, 0x2BB3A6, 0xC2185B, 0xF4EAD7, 0x3F7FC4, 0x7DB84A, 0xF07B2C];
  const half = k => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([0, 1, 0, 0, -1, 0, k, 0, -.12], 3)); g.computeVertexNormals(); return g; };
  const flock = n => { const a = new THREE.InstancedMesh(half(1), new THREE.MeshBasicMaterial({side: THREE.DoubleSide, fog: false}), n), b = new THREE.InstancedMesh(half(-1), new THREE.MeshBasicMaterial({side: THREE.DoubleSide, fog: false}), n); a.frustumCulled = b.frustumCulled = false; for (let i = 0; i < n; i++) { const c = Math.floor(rnd() * 8); a.setColorAt(i, col.setHex(pal[c])); b.setColorAt(i, col.setHex(pal[(c + 1 + Math.floor(rnd() * 6)) % 8])); } scene.add(a, b); return {a, b, set(i, x, y, z, s, rz, ry = 0, rx = 0) { M.compose(V.set(x, y, z), Q.setFromEuler(EU.set(rx, ry, rz)), SC.setScalar(s)); a.setMatrixAt(i, M); b.setMatrixAt(i, M); }, done() { a.instanceMatrix.needsUpdate = b.instanceMatrix.needsUpdate = true; }, vis(v) { a.visible = b.visible = v; }}; };
  const F = flock(60), FP = [...Array(60)].map(() => [(rnd() - .5) * 30, 1 + Math.pow(rnd(), 1.2) * 21, -7 - rnd() * 22, .3 + rnd() * .42, rnd() * 6.28]);
  const TR = flock(75), TH = .5, trainStr = new THREE.Mesh(strG, strM); scene.add(trainStr);       // the train: 75 kites, .5 unit = 1 crore
  const trPos = i => { const y = (i + 1) / 75 * 58.78 * TH; return [Math.sin(y * .13) * 1.5, y, 0]; };

  const C3 = (t, keys) => { let i = 0; while (i < keys.length - 2 && t >= keys[i + 1][0]) i++; const a = keys[i], b = keys[i + 1], u = (b[3] || io)(seg(t, a[0], b[0])); cam.position.set(...a[1].map((v, q) => L(v, b[1][q], u))); cam.lookAt(...a[2].map((v, q) => L(v, b[2][q], u))); };
  const draw = t => { const S = window.SKY; let n = null; for (const k of Object.keys(S.win)) if (t >= S.win[k][0] - .02 && t < S.win[k][1]) n = k; if (!n) return; const [a, b] = S.win[n], u = seg(t, a, b);
    all.forEach(k => k.hide()); F.vis(n !== 'train'); TR.vis(n === 'train'); trainStr.visible = n === 'train'; city.visible = true; gnd.visible = false; sky.material.uniforms.hi.value = 0; sky.material.uniforms.pan.value = 0; scene.fog.color.setHex(0xd9745c); scene.fog.near = 26; scene.fog.far = 100; clouds.forEach((m, i) => { m.visible = n !== 'train' || i < 9; m.position.x = m.userData.x + Math.sin(t * .12 + i) * 1.2; });
    const CITY0 = y => { city.position.y = y; };
    if (n !== 'train') { FP.forEach((p, i) => F.set(i, p[0] + Math.sin(t * .7 + p[4]) * .7, p[1] + (n === 'high' || n === 'climb' ? 0 : 0) + Math.sin(t * .9 + p[4] * 2) * .3, p[2], p[3], .35 * Math.sin(t * 1.4 + p[4]), .5 * Math.sin(t + p[4]))); F.done(); }
    if (n === 'hook') { CITY0(0); const k = sm(u); K.q.scale.setScalar(.8); J.q.scale.setScalar(.8); Mi.q.scale.setScalar(.95); Lg.q.scale.setScalar(.95); D.q.scale.setScalar(L(1.06, 1, k)); D.put(0, 4.75, 0, t, 0); K.put(-1.55, 2.75, .5, t, 2, {rz: .1}); J.put(1.55, 2.85, .2, t, 4, {rz: -.1}); Mi.put(-2.75, 5.3, -4, t, 1, {}); Lg.put(2.75, 5.45, -4.4, t, 3, {});
      cam.position.set(L(-1.3, .9, k), L(2.9, 2.3, k), L(13.1, 14.2, k)); cam.lookAt(0, L(4.5, 4.45, k), 0); }
    else { [D, K, J, Mi, Lg].forEach(k => k.q.scale.setScalar(1)); }
    if (n === 'launch') { CITY0(0); const y = L(-1.2, 8.2, sm(u)); D.put(L(-.9, 0, u), y, 0, t, 0, {rz: L(.35, 0, u), to: [1.6, -2.6, 3]}); cam.position.set(L(2.4, .7, u), L(-.8, 3.6, sm(u)), 10.5); cam.lookAt(0, L(.6, 7.4, sm(u)), 0); }
    if (n === 'high') { CITY0(-9); D.put(0, 22, 0, t, 0, {to: [2, -10, 8]}); D.q.scale.setScalar(1.05); cam.position.set(L(-4.2, 3.4, sm(u)), L(25.5, 24.6, u), 11); cam.lookAt(0, L(21.9, 22.2, u), 0); sky.material.uniforms.hi.value = .12; }
    if (n === 'low') { CITY0(0); const y = L(-2.2, .95, o3(cl(u * 1.5))); K.q.scale.setScalar(.8); K.put(L(-1.1, 0, o3(u)), y, 0, t, 2, {rz: .18 - .1 * u, to: [1.4, -2.8, 2.6]}); D.put(2.6, 16.5, -10, t, 0); cam.position.set(L(-2.2, .4, u), L(1.2, .4, u), L(12, 11, u)); cam.lookAt(0, L(.6, .75, u), 0); }
    if (n === 'climb') { CITY0(0); const f = L(1, 17, io(seg(t, S.climb[0], S.climb[1]))), i = Math.min(16, Math.floor(f)), v = L(CUM[i], CUM[Math.min(17, i + 1)], f - i) + (8.32 - 7.78) * io(seg(t, S.climb[2], S.climb[2] + .9)), y = v * K2;
      K.put(-1.0, y, .6, t, 2, {to: [-.2, -3, 5]}); D.put(1.45, 7.65 * K2, -1.2, t, 0, {to: [2.4, -3, 5]}); const c = cl((y - 3) / 27), bob = L(y + 1.2, y - 1.15, sm(seg(t, S.climb[1] - .5, S.climb[1] + .3))); cam.position.set(L(2.6, -1.6, c), y - 1.4 + 1.6 * c, L(10.2, 15, c)); cam.lookAt(0, bob, 0); sky.material.uniforms.hi.value = .42 * c; }
    if (n === 'train') { const g = S.train; CITY0(1); trainStr.position.set(0, 58.78 * TH / 2, -.15); trainStr.scale.set(.02, 58.78 * TH, .02); trainStr.quaternion.identity(); trainStr.visible = false;
      for (let i = 0; i < 75; i++) { const [x, y, z] = trPos(i), k = o3(seg(t, L(g.in0, g.in1, i / 75), L(g.in0, g.in1, i / 75) + .3)), q = t * 1.6 - i * .16; TR.set(i, x + .55 * Math.sin(q) * (i / 75), L(y - 3.5, y, k), z - i * .012, 1.85 * k + 1e-4, .16 * Math.sin(q + 1), .22 * Math.sin(q), -.25); } TR.done();
      LA.put(0, 96.32 * TH, 0, t, 1, {r: .05, amp: .6, to: [10, 2, 12]}); C3(t, g.cam); const al = cl((cam.position.y - 2) / 30); sky.material.uniforms.hi.value = L(.15, 1, al); sky.material.uniforms.pan.value = cam.position.y * .004; const far = cl((cam.position.z - 30) / 90); scene.fog.color.setHex(0xd9745c).lerp(col.setHex(0x5e3470), al); gnd.visible = far > .02; gnd.material.opacity = far; scene.fog.near = L(26, 120, far); scene.fog.far = L(100, 420, far); }
    r.render(scene, cam); };
  // where is a point on screen? (used once while designing labels)
  window.__skyPx = (x, y, z) => { V.set(x, y, z).project(cam); return [(V.x + 1) * 540, (1 - V.y) * 960]; };
  addEventListener('hf-seek', e => draw(e.detail.time)); window.__boDraw = draw; draw(0);
})().then(() => window.__boDone && window.__boDone(), e => { console.error(e); window.__boDone && window.__boDone(); throw e; });
