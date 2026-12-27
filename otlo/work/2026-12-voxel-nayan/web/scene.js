import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { buildWorld } from './world.js';
import { person, HERO, HEROINE } from './people.js';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.85;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(38, W / H, 0.5, 2000);

// ---- sky dome: vertical gradient + sun/moon discs, colours driven by uniforms (lighting arc)
const skyU = { top: { value: new THREE.Color('#5A2E3A') }, mid: { value: new THREE.Color('#D9825A') }, hor: { value: new THREE.Color('#F2B878') },
  sunDir: { value: new THREE.Vector3(0, .12, -1).normalize() }, sunCol: { value: new THREE.Color('#FFE2B0') }, sunSize: { value: .012 },
  moonDir: { value: new THREE.Vector3(.2, .55, -1).normalize() }, moonAmt: { value: 0 }, stars: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: skyU,
  vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 top,mid,hor,sunCol; uniform vec3 sunDir,moonDir; uniform float sunSize,moonAmt,stars; varying vec3 vD;
  float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164)))*43758.5453); }
  void main(){ float y = clamp(vD.y,0.,1.); vec3 c = mix(hor, mid, smoothstep(0.,.18,y)); c = mix(c, top, smoothstep(.15,.7,y));
    float sd = dot(vD, sunDir); c += sunCol * smoothstep(1.-sunSize, 1.-sunSize*.6, sd) * 1.1 + sunCol * pow(max(sd,0.),60.) * .22;
    float md = dot(vD, moonDir); c += vec3(.85,.9,1.) * moonAmt * (smoothstep(.9985,.999,md) * 1.8 + pow(max(md,0.),300.)*.4);
    vec3 q = floor(vD*420.); float s = step(.9965, h(q)) * stars * smoothstep(.1,.5,y); c += vec3(s);
    gl_FragColor = vec4(c,1.); }` }));
scene.add(sky);
scene.fog = new THREE.Fog('#7B4A58', 90, 360);

// ---- lights
const hemi = new THREE.HemisphereLight('#9C7AA8', '#5A3A2E', 1.1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#FFB870', 3.2);
sun.position.set(-40, 70, -140); sun.target.position.set(0, 20, 0); scene.add(sun, sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); const sc = sun.shadow.camera; sc.left = -90; sc.right = 90; sc.top = 90; sc.bottom = -90; sc.near = 10; sc.far = 400; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.4;

const world = buildWorld(scene);
const fill = new THREE.DirectionalLight('#9AA8E8', 0.55); fill.position.set(30, 50, 80); scene.add(fill);
const herKey = new THREE.SpotLight('#FFC27A', 150, 40, 0.6, 0.6, 2); herKey.position.set(10.5, 34, -1); herKey.target.position.set(19.6, 31.5, 0); scene.add(herKey, herKey.target);
const heroKey = new THREE.SpotLight('#FFB070', 160, 30, 0.7, 0.6, 2); heroKey.position.set(-2, 36, 6); heroKey.target.position.set(-10, 31, 1.5); scene.add(heroKey, heroKey.target);
const hero = person(HERO); hero.position.set(-9.4, 20.5, 1.2); scene.add(hero);
const heroine = person(HEROINE); heroine.position.set(19.6, 20.5, 0); heroine.rotation.y = Math.PI; scene.add(heroine);
{ const u = heroine.userData; u.armL.rotation.z = 0.75; u.armR.rotation.z = 0.75; u.torso.rotation.z = -0.12; u.head.rotation.z = 0.08; }
{ const u = hero.userData; u.armL.rotation.z = 0.9; u.armR.rotation.z = 0.9; u.torso.rotation.z = -0.1; }
hero.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });
heroine.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });

// ---- post: bloom + vignette/grade
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.32, 0.5, 0.93); composer.addPass(bloom);
const fadeU = { value: 0 };
composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, amt: { value: .32 }, fade: fadeU },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float amt; uniform float fade; varying vec2 vUv; void main(){ vec4 c=texture2D(tDiffuse,vUv); vec2 d=vUv-.5; d.x*=.75; c.rgb*=1.-amt*smoothstep(.25,.75,length(d)*1.4); c.rgb*=1.-fade; gl_FragColor=c; }' }));
composer.addPass(new OutputPass());

// ---- the timeline is plugged in by story.js (window.STORY); lookdev uses a fixed camera
window.S = { fadeU, fill, herKey, heroKey, THREE, scene, camera, renderer, composer, sun, hemi, sky, skyU, world, hero, heroine, bloom };
const cams = {
  over: [[-17.6, 33.6, 3.2], [19, 30.5, -2.2], 44],
  her: [[-6, 30, 4], [17, 30, 0]],
  lane: [[0, 12, 34], [0, 34, -40]],
  hero: [[-2, 32, 5], [-12, 30, 1]],
  wide: [[0, 26, 60], [0, 30, -20]],
  heroMed: [[3, 33.5, 9.5], [-9.4, 31.5, 1.2], 40],
  herMed: [[5, 33.5, -7], [19.6, 31, 0], 40],
  est: [[0, 66, 44], [0, 24, -30], 50],
  dbg: [[2, 31, 22], [-12, 29, 1]],
  dbg2: [[2, 31, -18], [18, 30, 0]],
  creditcam: [[-1, 54, -10], [-1, 52, -36], 50],
  chH: [[10, 31, 6], [-12.2, 29, 1]],
  chF: [[-4, 32, -4], [18.5, 31, 0]],
};
window.renderAtTime = async t => {
  if (Q.get('nosunshadow')) sun.castShadow = false;
  if (Q.get('closed')) hero.userData.setEyes(false);
  if (Q.get('noworld')) { world.mesh.visible = false; scene.fog = null; }
  if (Q.get('turn')) { world.mesh.visible = false; scene.fog = null; const a = +Q.get('turn');
    hero.position.set(0, 0, -6); hero.rotation.y = 0; heroine.position.set(0, 0, 7); heroine.rotation.y = 0;
    camera.position.set(Math.cos(a) * 34, 12, Math.sin(a) * 34); camera.lookAt(0, 9, 0); sun.position.set(80, 60, 40); composer.render(); return; }
  if (window.STORY) { window.STORY(t); if (Q.get('cr')) { camera.position.set(-1, 52, -16); camera.lookAt(-1, 51, -36); camera.fov = 50; camera.updateProjectionMatrix(); } } else { const c = cams[Q.get('cam') || 'over']; camera.fov = c[2] || 38; camera.updateProjectionMatrix(); camera.position.set(...c[0]); camera.lookAt(...c[1]); }
  composer.render();
};
await document.fonts.load('800 64px MV');
if (Q.get('story')) { await import('./story.js'); }
window.COUNT = (() => { let n = 0, tri = 0; scene.traverse(o => { if (o.isInstancedMesh) { n += o.count; } }); return n; })();
window.READY = true;
