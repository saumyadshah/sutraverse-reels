// OTLO · Kedar–Bhargav · one record, two sides (Three.js r149, deterministic: drawn from timeline time on hf-seek).
// The payoff shot (lines s6–s7): a vinyl record spins under a warm key light. Side A's label is cut from the official Amba poster
// (the lion), side B's from the official Hun Ane Anand poster (the crimson paint). On "two very different sounds" the record
// lifts and flips over, so the same disc now shows side B: one duo, two films. A gold light runs round the groove (the Reel's wave).
// No text is built in 3D (side names are HTML labels). window.VINYL3D = {a, b, flip} is set by BUILD before the first seek.
(function () {
  const C = document.getElementById('vinyl'); if (!C) return;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  let ready; window.__hf.buildReady.vinyl3d = new Promise(r => ready = r);
  const R = new THREE.WebGLRenderer({canvas: C, antialias: true, alpha: true, preserveDrawingBuffer: true}); R.setPixelRatio(1);
  R.setSize(C.width, C.height, false); R.setClearColor(0x000000, 0);
  const cam = new THREE.PerspectiveCamera(32, C.width / C.height, .05, 60);
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xFFF1DA, 0x1A1420, .55));
  const key = new THREE.DirectionalLight(0xFFE2B0, 1.35); key.position.set(-3, 5, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0xE8A317, .8); rim.position.set(4, 1.5, -3); scene.add(rim);
  const RAD = 2.0, TH = .06, LAB = .78;

  // grooves: a radial texture, fine concentric rings with a few wider gaps between tracks
  const gc = document.createElement('canvas'); gc.width = gc.height = 1024; const g = gc.getContext('2d');
  g.fillStyle = '#0B0A0D'; g.fillRect(0, 0, 1024, 1024);
  let seed = 23; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let r = 512; r > 512 * LAB / RAD + 8; r -= 2.2) {
    const gap = [.92, .8, .69, .58].some(k => Math.abs(r / 512 - k) < .006);
    g.strokeStyle = gap ? 'rgba(0,0,0,1)' : `rgba(${60 + rnd() * 30},${56 + rnd() * 26},${62 + rnd() * 26},${.35 + rnd() * .3})`;
    g.lineWidth = gap ? 5 : 1; g.beginPath(); g.arc(512, 512, r, 0, Math.PI * 2); g.stroke(); }
  const gTex = new THREE.CanvasTexture(gc);
  const discMat = new THREE.MeshStandardMaterial({map: gTex, roughness: .32, metalness: .55, color: 0xFFFFFF});
  const edgeMat = new THREE.MeshStandardMaterial({color: 0x121014, roughness: .4, metalness: .4});
  const rec = new THREE.Group(); scene.add(rec);           // flip group
  const spin = new THREE.Group(); rec.add(spin);           // spinning disc
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(RAD, RAD, TH, 160, 1), [edgeMat, discMat, discMat]); spin.add(disc);
  // labels (side A on top, side B underneath): circular crops of the official posters
  const labelTex = (img, cx, cy, cs, tint) => {
    const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
    x.fillStyle = tint; x.fillRect(0, 0, 512, 512);
    x.save(); x.beginPath(); x.arc(256, 256, 250, 0, Math.PI * 2); x.clip();
    x.drawImage(img, cx - cs / 2, cy - cs / 2, cs, cs, 0, 0, 512, 512); x.restore();
    x.lineWidth = 10; x.strokeStyle = '#E8A317'; x.beginPath(); x.arc(256, 256, 246, 0, Math.PI * 2); x.stroke();
    x.fillStyle = '#0E0D12'; x.beginPath(); x.arc(256, 256, 16, 0, Math.PI * 2); x.fill();
    const t = new THREE.Texture(c); t.needsUpdate = true; if ('colorSpace' in t) t.colorSpace = 'srgb'; else t.encoding = THREE.sRGBEncoding; return t; };
  const labA = new THREE.Mesh(new THREE.CircleGeometry(LAB, 96), new THREE.MeshStandardMaterial({color: 0xFFFFFF, roughness: .7}));
  labA.rotation.x = -Math.PI / 2; labA.position.y = TH / 2 + .002; spin.add(labA);
  const labB = new THREE.Mesh(new THREE.CircleGeometry(LAB, 96), new THREE.MeshStandardMaterial({color: 0xFFFFFF, roughness: .7}));
  labB.rotation.x = Math.PI / 2; labB.position.y = -TH / 2 - .002; spin.add(labB);
  // the gold light in the groove: a short bright arc that runs round the record (the Reel's sound wave, now in the vinyl)
  const arcG = new THREE.TorusGeometry(1.42, .018, 8, 120, Math.PI * .55);
  const arcM = new THREE.MeshBasicMaterial({color: 0xFFC75A, transparent: true, opacity: 0, depthWrite: false});
  const arcA = new THREE.Mesh(arcG, arcM); arcA.rotation.x = -Math.PI / 2; arcA.position.y = TH / 2 + .004; rec.add(arcA);
  const arcB = new THREE.Mesh(arcG, arcM); arcB.rotation.x = Math.PI / 2; arcB.position.y = -TH / 2 - .004; rec.add(arcB);
  // the spindle
  const pin = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, .2, 24), new THREE.MeshStandardMaterial({color: 0xC9B48A, metalness: .9, roughness: .3}));
  scene.add(pin);

  const ease = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, cl = (x) => Math.max(0, Math.min(1, x));
  function draw(t) {
    const V = window.VINYL3D; if (!V || t < V.a - .05 || t > V.b + .05) return;
    const k0 = cl((t - V.a) / .9), e0 = ease(k0);                 // arrival: rises from below and settles flat-ish
    const kf = ease(cl((t - V.flip) / .95));                       // the flip
    const lift = Math.sin(kf * Math.PI) * .9;
    rec.position.set(0, -1.6 * (1 - e0) + lift, 0);
    rec.rotation.set(kf * Math.PI, 0, -.08 + .08 * e0);
    spin.rotation.y = -(t - V.a) * 3.4;                            // ~33 rpm feel
    arcA.rotation.z = (t - V.a) * 3.4; arcB.rotation.z = -(t - V.a) * 3.4;
    arcM.opacity = .9 * cl((t - V.a - .6) / .4);
    pin.position.copy(rec.position); pin.visible = kf < .05 || kf > .95; pin.position.y += kf > .5 ? -.08 : .08;
    // camera: high three-quarter view easing slightly lower and closer through the shot (one move, toward the label)
    const u = ease(cl((t - V.a) / (V.b - V.a)));
    cam.position.set(0, 4.4 - .9 * u, 4.6 - .6 * u); cam.lookAt(0, -.05, 0);
    R.render(scene, cam);
  }
  let n = 0; const imgs = {};
  const go = () => { if (++n < 2) return;
    labA.material.map = labelTex(imgs.a, 420, 395, 330, '#3A2414'); labA.material.needsUpdate = true;
    labB.material.map = labelTex(imgs.b, 860, 300, 460, '#7A0F2E'); labB.material.needsUpdate = true;
    window.addEventListener('hf-seek', e => draw(e.detail.time)); window.VINYL3D_DRAW = draw; ready(); };
  [['a', 'img/amba.jpg'], ['b', 'img/haa_big.jpg']].forEach(([k, src]) => { const im = new Image();
    im.onload = () => { imgs[k] = im; go(); }; im.onerror = () => { const c = document.createElement('canvas'); c.width = c.height = 8; imgs[k] = c; go(); }; im.src = src; });
})();
