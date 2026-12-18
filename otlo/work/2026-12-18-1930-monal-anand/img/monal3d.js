// OTLO · Monal's story · two custom Three.js shots (r186, deterministic: drawn from timeline time in hf-seek).
//   crown: a gold tiara drops, turns once and settles over the words "Miss Gujarat".
//   wall:  six official posters, one per language. Camera starts on the first (Telugu), pulls back as the others swing in,
//          then the six go dark and an EMPTY gold frame steps forward: who is the producer?
// window.M3D is set by BUILD: {crown:{a,b,land}, wall:{a,b,pull,drops:[5],dim}}
import * as THREE from '../vendor/three.module.js';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => cl((t - a) / (b - a));
const o3 = x => 1 - Math.pow(1 - x, 3), io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, L = (a, b, k) => a + (b - a) * k;
const bounce = x => { const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375; };
const ld = new THREE.TextureLoader(), tex = async u => { const t = await ld.loadAsync(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
function stage(sel, fov) { const host = document.querySelector(sel), w = host.clientWidth, h = host.clientHeight;
  const r = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true}); r.setPixelRatio(1); r.setSize(w, h, false); r.setClearColor(0, 0);
  r.outputColorSpace = THREE.SRGBColorSpace; Object.assign(r.domElement.style, {position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px'}); host.appendChild(r.domElement);
  return {r, scene: new THREE.Scene(), cam: new THREE.PerspectiveCamera(fov, w / h, .1, 100)}; }
const live = [];
function envTex(r) { const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#fff6df'); gr.addColorStop(.42, '#d9a441'); gr.addColorStop(.55, '#3a2410'); gr.addColorStop(1, '#120c08'); g.fillStyle = gr; g.fillRect(0, 0, 512, 256);
  g.fillStyle = '#fff'; g.fillRect(70, 30, 60, 70); g.fillRect(330, 20, 90, 50); const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace;
  const p = new THREE.PMREMGenerator(r), e = p.fromEquirectangular(t).texture; p.dispose(); return e; }
function crown() { const S = stage('#crown', 30), {scene, cam, r} = S; scene.environment = envTex(r);
  const gold = new THREE.MeshStandardMaterial({color: 0xFFC44D, metalness: 1, roughness: .22}), G = new THREE.Group(); scene.add(G);
  const band = (y, R, t) => { const m = new THREE.Mesh(new THREE.TorusGeometry(R, t, 16, 120), gold); m.rotation.x = Math.PI / 2; m.position.y = y; G.add(m); };
  band(0, 1.5, .07); band(.3, 1.53, .05);
  const wallG = new THREE.Mesh(new THREE.CylinderGeometry(1.52, 1.49, .3, 120, 1, true), new THREE.MeshStandardMaterial({color: 0xC7362B, roughness: .45, metalness: .2, side: THREE.DoubleSide})); wallG.position.y = .15; G.add(wallG);
  const gems = [0xF4EAD7, 0xD2306A, 0xF4EAD7, 0x2BB3A6], N = 16;
  for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2 + Math.PI / 2, big = i % 2 === 0, front = (1 + Math.sin(a)) / 2, h = (big ? .55 : .3) + .75 * front * (big ? 1 : .6);
    const x = Math.cos(a) * 1.53, z = Math.sin(a) * 1.53;
    const sp = new THREE.Mesh(new THREE.ConeGeometry(.17, h, 4), gold); sp.scale.z = .4; sp.position.set(x, .3 + h / 2, z); sp.rotation.y = -a + Math.PI / 2; G.add(sp);
    const ball = new THREE.Mesh(new THREE.SphereGeometry(big ? .085 : .055, 20, 14), new THREE.MeshStandardMaterial({color: 0xFFF6E6, roughness: .15, metalness: .1})); ball.position.set(x, .33 + h, z); G.add(ball);
    const gm = new THREE.Mesh(new THREE.OctahedronGeometry(big ? .12 : .075), new THREE.MeshStandardMaterial({color: gems[i % 4], roughness: .08, metalness: .25, emissive: gems[i % 4], emissiveIntensity: .25})); gm.position.set(x * 1.03, .15, z * 1.03); gm.rotation.y = -a; G.add(gm); }
  const k = new THREE.DirectionalLight(0xffffff, 2); k.position.set(-2, 4, 6); scene.add(k);
  cam.position.set(0, 1.6, 6.9); cam.lookAt(0, .74, 0);
  return t => { const C = window.M3D.crown; if (t < C.a - .05 || t > C.b + .05) return; const u = seg(t, C.a, C.land);
    G.position.y = L(3.6, 0, bounce(u)); G.rotation.y = L(-2.6, 0, o3(seg(t, C.a, C.land + .5))) + .22 * Math.sin((t - C.land) * 1.5) * seg(t, C.land + .5, C.land + .9); G.rotation.x = .04; k.position.x = L(-5, 5, seg(t, C.land, C.b)); r.render(scene, cam); }; }
async function wall() { const S = stage('#wall', 30), {scene, cam, r} = S; scene.environment = envTex(r); scene.environmentIntensity = .5;
  const T = await Promise.all([1, 2, 3, 4, 5, 6].map(i => tex(`img/w${i}.jpg`))), W = 2, H = 2.8, gx = .4, gy = .75;
  const gold = new THREE.MeshStandardMaterial({color: 0xE8A317, metalness: .9, roughness: .3});
  const bars = (w, h, t, d, mat) => { const g = new THREE.Group(); [[w + 2 * t, t, 0, h / 2 + t / 2], [w + 2 * t, t, 0, -h / 2 - t / 2], [t, h, -w / 2 - t / 2, 0], [t, h, w / 2 + t / 2, 0]].forEach(([a, b, x, y]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(a, b, d), mat); m.position.set(x, y, 0); g.add(m); }); return g; };
  const cards = T.map((t, i) => { const g = new THREE.Group(), face = new THREE.MeshBasicMaterial({map: t}), fr = gold.clone();
    const p = new THREE.Mesh(new THREE.PlaneGeometry(W, H), face); p.position.z = .05; g.add(p);
    const bk = new THREE.Mesh(new THREE.BoxGeometry(W, H, .08), new THREE.MeshStandardMaterial({color: 0x2A2632})); g.add(bk); g.add(bars(W, H, .06, .16, fr));
    g.userData = {x: (i % 3 - 1) * (W + gx), y: (i < 3 ? 1 : -1) * (H + gy) / 2, face, fr}; scene.add(g); return g; });
  const key = new THREE.DirectionalLight(0xfff1dc, 1.6); key.position.set(-3, 5, 8); scene.add(key);
  const hg = new THREE.MeshStandardMaterial({color: 0xFFC44D, metalness: 1, roughness: .2}), hero = bars(2.9, 3.5, .2, .3, hg); scene.add(hero);
  const hb = new THREE.Mesh(new THREE.PlaneGeometry(2.9, 3.5), new THREE.MeshBasicMaterial({color: 0x15131A})); hero.add(hb);
  const D = 14.46;
  return t => { const C = window.M3D.wall; if (t < C.a - .05 || t > C.b + .05) return; const k = io(seg(t, C.pull, C.pull + 1.1)), f = cards[0].userData;
    cam.position.set(L(f.x, 0, k) + .5 * Math.sin((t - C.a) * .5) * (1 - k), L(f.y, 0, k), L(6.6, D, k)); cam.lookAt(L(f.x, 0, k), L(f.y, 0, k), 0);
    const dim = io(seg(t, C.dim, C.dim + .45));
    cards.forEach((g, i) => { const u = i ? o3(seg(t, C.drops[i - 1], C.drops[i - 1] + .5)) : 1, d = g.userData; g.visible = u > 0; g.position.set(d.x, d.y + (1 - u) * 1.2, (1 - u) * 4); g.rotation.y = (1 - u) * (i % 2 ? 1.7 : -1.7);
      d.face.color.setScalar(1 - .78 * dim); d.fr.color.setHex(0xE8A317).multiplyScalar(1 - .7 * dim); });
    const h = o3(seg(t, C.dim + .1, C.dim + .7)); hero.visible = h > 0; hero.position.set(0, (1 - h) * -5 - .42, 4.2); hero.rotation.y = (1 - h) * 1.2 + .1 * Math.sin((t - C.dim) * 1.6); r.render(scene, cam); }; }
const draw = T => live.forEach(f => f(T));
addEventListener('hf-seek', e => draw(e.detail.time));
(async () => { live.push(crown()); live.push(await wall()); draw(0); })().then(() => window.__m3dDone && window.__m3dDone(), e => { console.error(e); window.__m3dDone && window.__m3dDone(); throw e; });
