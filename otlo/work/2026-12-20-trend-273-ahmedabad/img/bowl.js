// OTLO · "273, twice" · one Three.js stadium bowl, drawn from timeline time only. 1 light in the stands = 1 run (3 rows x 91 = 273).
// First ring (ivory) = Conway + Ravindra 2023, second ring (haldi) = Gill + Kohli 2026. window.BW is set by BUILD.
import * as THREE from '../vendor/three.module.js';
const cl = x => Math.min(1, Math.max(0, x)), seg = (t, a, b) => cl((t - a) / (b - a)), L = (a, b, k) => a + (b - a) * k, o3 = x => 1 - Math.pow(1 - x, 3), io = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
let sd = 7; const rnd = () => (sd = (sd * 9301 + 49297) % 233280) / 233280;
const host = document.querySelector('#bowl'), w = 1080, h = 1920, r = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true});
r.setPixelRatio(1); r.setSize(w, h, false); r.setClearColor(0x0B0D13, 1); r.outputColorSpace = THREE.SRGBColorSpace; Object.assign(r.domElement.style, {position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px'}); host.appendChild(r.domElement);
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(44, w / h, .1, 200); 
// field: mown circles, pitch, rope
const fc = document.createElement('canvas'); fc.width = fc.height = 1024; const g = fc.getContext('2d');
for (let i = 12; i > 0; i--) { g.fillStyle = i % 2 ? '#2c7a3c' : '#35904a'; g.beginPath(); g.arc(512, 512, 512 * i / 12, 0, 7); g.fill(); }
g.strokeStyle = '#F4EAD7'; g.lineWidth = 9; g.beginPath(); g.arc(512, 512, 478, 0, 7); g.stroke(); g.lineWidth = 3; g.setLineDash([16, 12]); g.beginPath(); g.arc(512, 512, 215, 0, 7); g.stroke(); g.setLineDash([]);
g.fillStyle = '#c9ab72'; g.fillRect(490, 412, 44, 200); g.fillStyle = '#fff'; g.fillRect(490, 430, 44, 4); g.fillRect(490, 590, 44, 4);
const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace; ft.anisotropy = 8;
const field = new THREE.Mesh(new THREE.CircleGeometry(6.4, 96), new THREE.MeshBasicMaterial({map: ft})); field.rotation.x = -Math.PI / 2; scene.add(field);
// stands: two sloped rings + roof with a lit rim
const cone = (r0, r1, y0, y1, c, side = THREE.DoubleSide) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, y1 - y0, 128, 1, true), new THREE.MeshBasicMaterial({color: c, side})); m.position.y = (y0 + y1) / 2; scene.add(m); return m; };
cone(6.8, 9.2, .25, 2.0, 0x1b2234); cone(9.3, 9.35, 2.0, 2.5, 0x2c3a5c); cone(9.4, 12.2, 2.5, 5.3, 0x161c2b); cone(12.3, 12.3, 0, 5.4, 0x10141f);
const roof = new THREE.Mesh(new THREE.RingGeometry(10.8, 13.2, 128), new THREE.MeshBasicMaterial({color: 0x5c6373, side: THREE.DoubleSide, transparent: true, opacity: .13})); roof.rotation.x = -Math.PI / 2; roof.position.y = 6.5; scene.add(roof);
const rim = new THREE.Mesh(new THREE.TorusGeometry(13.1, .05, 8, 160), new THREE.MeshBasicMaterial({color: 0xfff3d6})); rim.rotation.x = Math.PI / 2; rim.position.y = 6.5; scene.add(rim);
const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const q = c.getContext('2d'), gr = q.createRadialGradient(32, 32, 1, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.28, 'rgba(255,255,255,.95)'); gr.addColorStop(.42, 'rgba(255,255,255,.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = gr; q.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const pts = (P, C, size, op = 1) => { const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); b.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); const m = new THREE.Points(b, new THREE.PointsMaterial({size, map: dot, vertexColors: true, transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending})); m.frustumCulled = false; scene.add(m); return m; };
// the crowd: dim specks
{ const P = [], C = []; for (let i = 0; i < 5200; i++) { const up = rnd() > .4, k = rnd(), R = up ? L(9.5, 12.1, k) : L(6.95, 9.1, k), y = up ? L(2.6, 5.25, k) : L(.35, 1.95, k), a = rnd() * 6.2832; P.push(Math.cos(a) * R, y + .05, Math.sin(a) * R); const s = .12 + rnd() * .26, b = rnd(); C.push(s * (b > .6 ? .5 : 1), s * .8, s * (b > .35 ? 1.5 : .7)); } pts(P, C, .34); }
// 273 runs: 3 rows of 91
const N = 273, pos = []; for (let i = 0; i < N; i++) { const row = i % 3, a = -Math.PI * 1.5 + Math.floor(i / 3) / 91 * Math.PI * 2, R = [9.75, 10.6, 11.45][row], y = [3.0, 3.85, 4.7][row]; pos.push(Math.cos(a) * R, y, Math.sin(a) * R); }
const ring = (c, dy, size) => { const P = pos.map((v, i) => i % 3 === 1 ? v + dy : v); const m = pts(P, new Array(N * 3).fill(0), size); return {m, c: new THREE.Color(c)}; };
const A = ring(0xE9F1FF, .12, 1.15), B = ring(0xFF9A14, .12, 1.35);
const paint = (o, f, amp, t) => { const a = o.m.geometry.attributes.color; for (let i = 0; i < N; i++) { const on = cl(f * N - i), fl = on > 0 ? 1 + 1.2 * Math.exp(-Math.max(0, f * N - i) / 9) * (f < 1 ? 1 : 0) : 0, v = on * amp * fl * (.92 + .08 * Math.sin(t * 5 + i * 2.4)); a.setXYZ(i, o.c.r * v, o.c.g * v, o.c.b * v); } a.needsUpdate = true; };
const draw = t => { const X = window.BW; if (!X) return; const W = X.win.find(v => t >= v.a - .1 && t <= v.b + .1); if (!W) return;
  const u = seg(t, W.a, W.b), k = io(u), an = L(W.cam[0][0], W.cam[1][0], k), R = L(W.cam[0][1], W.cam[1][1], k), y = L(W.cam[0][2], W.cam[1][2], k); cam.position.set(Math.sin(an) * R, y, Math.cos(an) * R); cam.lookAt(0, W.ly ?? 3.2, 0);
  const f = W.f0 === undefined ? 1 : seg(t, W.f0, W.f1); paint(A, W.who === 'A' ? f : 1, W.who === 'A' ? 1 : W.who === 'B' ? .16 : 1 - seg(t, W.sw, W.sw + .5) * .84, t); paint(B, W.who === 'A' ? 0 : W.who === 'B' ? f : seg(t, W.sw, W.sw + .6), 1, t);
  rim.material.color.setScalar(.75 + .25 * Math.sin(t * 2)); r.render(scene, cam); };
addEventListener('hf-seek', e => draw(e.detail.time)); window.__boDraw = draw; draw(0); window.__boDone && window.__boDone();
