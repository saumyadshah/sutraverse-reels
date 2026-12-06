// Otlo 3D layer v1 (28 Nov 2026): Three.js r186 scenes that render frame by frame from the Reel clock (no rAF).
// Use one canvas per effect inside a scene:
//   <canvas class="fx3d" data-fx="bokeh"></canvas>                          full-frame drifting brand-colour bokeh
//   <canvas class="fx3d inbox" data-fx="poster" data-img="#posterImg" width="620" height="820"></canvas>
//        a 3D poster card: swings in from the side, tilts, catches a moving light, then settles into a slow float.
//        data-img points at an <img> in the page (hidden is fine) so the texture is ready before the first frame.
//   <canvas class="fx3d" data-fx="confetti"></canvas>                       falling marigold/turmeric petals for payoffs
// Effects start at their scene's data-s; add data-at="<seconds>" to start later.
import * as THREE from './vendor/three.module.js';

const PAL = [0xE3A21A, 0xA8322A, 0xC2185B, 0x1B2A4A, 0xF7EFE0];
const rng = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const sceneSpan = el => { const s = el.closest('.scene'); return s ? [+s.dataset.s, +s.dataset.e] : [0, 999]; };
const ease = x => { x = Math.max(0, Math.min(1, x)); return 1 - Math.pow(1 - x, 3); };
const fx = [];

function mkRenderer(cv){
  const full = !cv.hasAttribute('width');
  const w = full ? 1080 : cv.width, h = full ? 1920 : cv.height;
  const r = new THREE.WebGLRenderer({canvas: cv, antialias: true, alpha: true, preserveDrawingBuffer: true});
  r.setPixelRatio(1); r.setSize(w, h, false); r.outputColorSpace = THREE.SRGBColorSpace;
  return [r, w, h];
}

function bokeh(cv, petals){
  const [r, w, h] = mkRenderer(cv); const sc = new THREE.Scene();
  const cam = new THREE.OrthographicCamera(-w/2, w/2, h/2, -h/2, -10, 10);
  const R = rng(petals ? 7 : 42), N = petals ? 70 : 34, items = [];
  const disc = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.55, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  for (let i = 0; i < N; i++) {
    const size = petals ? 16 + R() * 20 : 40 + R() * 120;
    const geo = petals ? new THREE.CircleGeometry(size / 2, 5) : new THREE.PlaneGeometry(size, size);
    const mat = petals ? new THREE.MeshBasicMaterial({color: PAL[i % 3], transparent: true, opacity: 0.9})
                       : new THREE.MeshBasicMaterial({map: disc, color: PAL[i % 4], transparent: true, opacity: 0.06 + R() * 0.10, depthWrite: false});
    const m = new THREE.Mesh(geo, mat); sc.add(m);
    items.push({m, x: (R() - .5) * w, y: (R() - .5) * h, vx: (R() - .5) * 40, vy: petals ? -(160 + R() * 220) : (R() - .5) * 30, spin: (R() - .5) * 4, ph: R() * 6.28});
  }
  return t => { for (const it of items) {
      let y = it.y + it.vy * t; if (petals) { y = h/2 + 60 - ((h/2 + 60 - y) % (h + 120)); }
      it.m.position.set(it.x + it.vx * t + Math.sin(t * 0.9 + it.ph) * 18, y, 0); it.m.rotation.z = it.spin * t; }
    r.render(sc, cam); };
}

function poster(cv){
  const img = document.querySelector(cv.dataset.img); if (!img) { console.warn('otlo-3d: poster img missing'); return () => {}; }
  const [r, w, h] = mkRenderer(cv); const sc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(32, w / h, 1, 100); cam.position.set(0, 0, 12);
  const tex = new THREE.Texture(img); tex.needsUpdate = true; tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const aspect = (img.naturalWidth || 3) / (img.naturalHeight || 4);
  const vh = 2 * Math.tan(THREE.MathUtils.degToRad(16)) * 12, vw = vh * (w / h);
  let ph = vh * 0.9, pw = ph * aspect; if (pw > vw * 0.9) { pw = vw * 0.9; ph = pw / aspect; }
  const card = new THREE.Mesh(new THREE.BoxGeometry(pw, ph, 0.06), [
    new THREE.MeshStandardMaterial({color: 0xF7EFE0}), new THREE.MeshStandardMaterial({color: 0xF7EFE0}),
    new THREE.MeshStandardMaterial({color: 0xF7EFE0}), new THREE.MeshStandardMaterial({color: 0xF7EFE0}),
    new THREE.MeshStandardMaterial({map: tex, roughness: 0.38, metalness: 0.0}), new THREE.MeshStandardMaterial({color: 0x1B2A4A})]);
  sc.add(card);
  sc.add(new THREE.AmbientLight(0xffffff, 1.6));
  const key = new THREE.PointLight(0xfff1d6, 90, 40); sc.add(key);
  const [s0] = sceneSpan(cv); const at = +(cv.dataset.at ?? s0);
  return t => { const u = t - at; const p = ease(u / 0.9);
    card.rotation.y = (1 - p) * -1.25 + Math.sin(u * 0.9) * 0.07 * p;
    card.rotation.x = Math.sin(u * 0.7) * 0.04 * p - (1 - p) * 0.15;
    card.position.set((1 - p) * -3.5, Math.sin(u * 1.1) * 0.08 * p, (1 - p) * -4);
    key.position.set(-6 + Math.min(u, 4) * 3, 3, 6);   // the light sweeps across the card, a glossy glint
    r.render(sc, cam); };
}


function flip(cv){
  // a card that flips over at data-at: front = data-front <img>, back = data-back <img>; cinematic key light sweep
  const A = document.querySelector(cv.dataset.front), B = document.querySelector(cv.dataset.back);
  const [r, w, h] = mkRenderer(cv); const sc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(30, w / h, 1, 100); cam.position.set(0, 0, 12);
  const aspect = +(cv.dataset.aspect || 2.15);
  const tex = im => { // cover-crop the image onto a canvas of the card's aspect, so photos never stretch
    const c = document.createElement('canvas'); c.width = 1400; c.height = Math.round(1400 / aspect); const g = c.getContext('2d');
    const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, sc_ = Math.max(c.width / iw, c.height / ih);
    g.drawImage(im, (c.width - iw * sc_) / 2, (c.height - ih * sc_) / 2, iw * sc_, ih * sc_);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const vh = 2 * Math.tan(THREE.MathUtils.degToRad(15)) * 12, vw = vh * (w / h); let cw = vw * 0.92, ch = cw / aspect;
  const edge = new THREE.MeshStandardMaterial({color: 0xd9cfe6});
  const card = new THREE.Mesh(new THREE.BoxGeometry(cw, ch, 0.03), [edge, edge, edge, edge,
    new THREE.MeshStandardMaterial({map: tex(A), roughness: 0.55}), new THREE.MeshStandardMaterial({map: tex(B), roughness: 0.55})]);
  sc.add(card); sc.add(new THREE.AmbientLight(0xffffff, 1.7));
  const key = new THREE.PointLight(0xfff0dc, 70, 40); sc.add(key);
  const [s0] = sceneSpan(cv); const at = +(cv.dataset.at ?? s0 + 1.2);
  return t => { const u = t - s0; const f = ease((t - at) / 0.8);
    card.rotation.y = Math.PI * f + Math.sin(u * 0.8) * 0.06;
    card.rotation.x = -0.12 + Math.sin(u * 0.6) * 0.04;
    card.rotation.z = -0.05;
    card.position.set(0, Math.sin(u * 1.1) * 0.06, -0.6 + Math.min(u, 3) * 0.15);
    key.position.set(-5 + Math.min(u, 4) * 2.6, 2.5, 6);
    r.render(sc, cam); };
}

function garbo(cv){
  // OTLO STUDIO v2 (6 Dec 2026): a 3D Gujarati garbo, a perforated terracotta pot with a lamp inside; light glows through
  // every hole and throws flickering specks around it. data-cy = pot centre (px from top), data-size = pot height (px).
  const [r, w, h] = mkRenderer(cv); const sc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(28, w / h, 0.1, 100); cam.position.set(0, 0.55, 14); cam.lookAt(0, 0, 0);
  const vh = 2 * Math.tan(THREE.MathUtils.degToRad(14)) * 14, pxu = h / vh;              // world units per pixel
  const size = (+(cv.dataset.size || 760)) / pxu, cy = -((+(cv.dataset.cy || 1060)) - h / 2) / pxu;
  const prof = [[0,-1.05],[.34,-1.05],[.56,-.96],[.84,-.72],[1,-.32],[1.02,0],[.96,.34],[.78,.62],[.54,.83],[.4,.93],[.43,1.0],[.45,1.06],[.37,1.08]]
    .map(([x, y]) => new THREE.Vector2(x * size / 2.1, y * size / 2.1));
  const geo = new THREE.LatheGeometry(prof, 160);
  const W = 2048, H = 1024, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
  const cc = mk(), ec = mk(), g = cc.getContext('2d'), e = ec.getContext('2d');
  const grd = g.createLinearGradient(0, 0, 0, H); grd.addColorStop(0, '#6e2d15'); grd.addColorStop(.5, '#a4532b'); grd.addColorStop(1, '#5c2410');
  g.fillStyle = grd; g.fillRect(0, 0, W, H); e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
  for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${40 + (i * 37) % 60},${15 + (i * 11) % 25},5,${.05 + (i % 7) * .012})`; g.fillRect((i * 733) % W, (i * 389) % H, 3, 2); }   // clay grain
  const band = (v, col, th) => { g.fillStyle = col; g.fillRect(0, H * (1 - v) - th / 2, W, th); };
  band(.30, '#efe3c8', 10); band(.33, '#b8322a', 14); band(.69, '#efe3c8', 10); band(.72, '#b8322a', 14);
  g.strokeStyle = '#efe3c8'; g.lineWidth = 6; g.beginPath();                              // painted zigzag
  for (let x = 0; x <= W; x += 64) g.lineTo(x, H * (1 - .80) + ((x / 64) % 2 ? 22 : -22)); g.stroke();
  const hole = (u, v, rad) => { const x = u * W, y = H * (1 - v);
    g.fillStyle = '#1a0800'; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill();
    const rg = e.createRadialGradient(x, y, 0, x, y, rad * 2.2); rg.addColorStop(0, 'rgba(255,236,170,1)'); rg.addColorStop(.45, 'rgba(255,170,60,.95)'); rg.addColorStop(1, 'rgba(255,120,20,0)');
    e.fillStyle = rg; e.beginPath(); e.arc(x, y, rad * 2.2, 0, 7); e.fill(); };
  const N = 22;                                                                            // rows of punched dots + triangles
  for (let k = 0; k < N; k++) { const u0 = (k + .5) / N;
    for (const [dv, du, rd] of [[.40, 0, 9], [.47, 0, 11], [.54, 0, 13], [.61, 0, 11], [.47, .5 / N, 7], [.56, .5 / N, 7], [.25, .25 / N, 6], [.86, .25 / N, 6]])
      hole((u0 + du) % 1, dv, rd); }
  const tc = new THREE.CanvasTexture(cc), te = new THREE.CanvasTexture(ec); tc.colorSpace = te.colorSpace = THREE.SRGBColorSpace; tc.anisotropy = te.anisotropy = 8;
  const mat = new THREE.MeshStandardMaterial({map: tc, emissiveMap: te, emissive: 0xffb04a, emissiveIntensity: 2.4, roughness: .82, metalness: 0, side: THREE.DoubleSide});
  const pot = new THREE.Mesh(geo, mat); pot.position.y = cy; sc.add(pot);
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(size * .62, size * .66, size * .035, 96), new THREE.MeshStandardMaterial({color: 0xc9962e, metalness: .9, roughness: .32}));
  plate.position.y = cy - size / 2.1 * 1.07; sc.add(plate);
  const sprite = (col, sz, op) => { const c = document.createElement('canvas'); c.width = c.height = 256; const q = c.getContext('2d');
    const rg = q.createRadialGradient(128, 128, 0, 128, 128, 128); rg.addColorStop(0, col); rg.addColorStop(1, 'rgba(0,0,0,0)'); q.fillStyle = rg; q.fillRect(0, 0, 256, 256);
    const m = new THREE.SpriteMaterial({map: new THREE.CanvasTexture(c), blending: THREE.AdditiveBlending, transparent: true, opacity: op, depthWrite: false});
    const sp = new THREE.Sprite(m); sp.scale.set(sz, sz, 1); return sp; };
  const halo = sprite('rgba(255,170,60,.9)', size * 2.6, .55); halo.position.set(0, cy, -2); sc.add(halo);
  const flame = sprite('rgba(255,225,150,1)', size * .55, .9); flame.position.set(0, cy + size / 2.1 * 1.15, .2); sc.add(flame);
  const R = rng(11), specks = new THREE.Group(); sc.add(specks);                        // light thrown on the walls
  for (let i = 0; i < 140; i++) { const a = R() * Math.PI * 2, d = size * (1.0 + R() * 2.2);
    const sp = sprite('rgba(255,190,90,1)', size * (.03 + R() * .05), .25 + R() * .45); sp.position.set(Math.cos(a) * d, cy + Math.sin(a) * d * .9, -4); sp.userData.ph = R() * 9; specks.add(sp); }
  sc.add(new THREE.HemisphereLight(0x6a4a3a, 0x050302, 1.1));
  const key = new THREE.PointLight(0xffc27a, 260, 60); key.position.set(-5, cy + 3, 6); sc.add(key);
  const rim = new THREE.PointLight(0xff8a3a, 180, 40); rim.position.set(4.5, cy + 1.5, -3); sc.add(rim);
  const [s0] = sceneSpan(cv); const at = +(cv.dataset.at ?? s0);
  return t => { const u = t - at, f = ease(u / 0.9);
    const fl = 1 + .10 * Math.sin(t * 13.1) + .06 * Math.sin(t * 7.7 + 1) + .04 * Math.sin(t * 23.3);
    pot.rotation.y = t * .32; mat.emissiveIntensity = 2.4 * fl * f; halo.material.opacity = .55 * fl * f; flame.material.opacity = .9 * fl * f;
    specks.rotation.z = -t * .05; specks.children.forEach(sp => sp.material.opacity = (.2 + .35 * (.5 + .5 * Math.sin(t * 3 + sp.userData.ph))) * f);
    cam.position.x = Math.sin(u * .35) * .4; cam.lookAt(0, cy * .2, 0);
    r.render(sc, cam); };
}

document.querySelectorAll('canvas.fx3d').forEach(cv => {
  const k = cv.dataset.fx; let f = null;
  try { f = k === 'poster' ? poster(cv) : k === 'flip' ? flip(cv) : k === 'garbo' ? garbo(cv) : bokeh(cv, k === 'confetti'); } catch (e) { console.error('otlo-3d', k, e); }
  if (f) fx.push([cv, f]);
});
window.OTLO3D = t => { for (const [cv, f] of fx) { const [s, e] = sceneSpan(cv); if (t >= s - 0.05 && t < e + 0.05) f(t); } };
window.OTLO3D_READY = true;
if (window.render) window.render(0);
