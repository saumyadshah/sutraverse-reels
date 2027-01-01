import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { buildGir, ground, lion, cow, stick } from './gir.js';
import { person, HEROINE } from './people.js';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.08;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(38, W / H, 0.5, 3000);

// dusk sky over the Gir: deep violet top, burnt orange horizon, low sun, first stars
const skyU = { top: { value: new THREE.Color('#2E2246') }, mid: { value: new THREE.Color('#B4563A') }, hor: { value: new THREE.Color('#F2A458') },
  sunDir: { value: new THREE.Vector3(-.6, .06, -1).normalize() }, sunCol: { value: new THREE.Color('#FFD08A') }, sunSize: { value: .02 }, stars: { value: .6 } };
scene.add(new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: skyU,
  vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 top,mid,hor,sunCol,sunDir; uniform float sunSize,stars; varying vec3 vD;
  float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164)))*43758.5453); }
  void main(){ float y = clamp(vD.y,0.,1.); vec3 c = mix(hor, mid, smoothstep(0.,.14,y)); c = mix(c, top, smoothstep(.12,.6,y));
    float sd = dot(vD, sunDir); c += sunCol * smoothstep(1.-sunSize, 1.-sunSize*.7, sd) * .8 + sunCol * pow(max(sd,0.),40.) * .22;
    vec3 q = floor(vD*420.); c += vec3(step(.997, h(q)) * stars * smoothstep(.25,.6,y));
    gl_FragColor = vec4(c,1.); }` })));
scene.fog = new THREE.Fog('#8E5A4E', 120, 620);

const hemi = new THREE.HemisphereLight('#9A7CB0', '#6A4A30', 1.15); scene.add(hemi);
const sun = new THREE.DirectionalLight('#FFB468', 3.0); sun.position.set(-120, 40, -160); sun.target.position.set(0, 0, 0); scene.add(sun, sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); { const c = sun.shadow.camera; c.left = -70; c.right = 70; c.top = 70; c.bottom = -70; c.near = 10; c.far = 500; }
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.5;
const rim = new THREE.DirectionalLight('#C9B4FF', 0.7); rim.position.set(60, 50, 80); scene.add(rim);

const gir = buildGir(scene);
// the Charan girl: red kediyu, dark embroidered skirt, red chundadi with white dots over her head; a daang in her right hand
const GIRL = { ...HEROINE, top: '#B3122E', skirt: '#231A22', skirtB: '#3A2430', border: '#D9A83A', dupatta: '#C21A34', dupattaB: '#F3E6CF', gajra: false, nosering: false, necklace: true, bindi: true, cover: true, dots: true, mirrorDim: true };
const girl = person(GIRL); girl.scale.setScalar(.92); scene.add(girl);
const daang = stick(); daang.position.set(.2, -13.6 * .34, 0); girl.userData.armR.add(daang);
const leo = lion(); scene.add(leo);
const gai = cow(1), calf = cow(.62); scene.add(gai, calf);
const place = (o, x, z, ry = 0, dy = 0) => { o.position.set(x, ground(x, z) + dy, z); o.rotation.y = ry; };
place(girl, 0, 0, 0); place(gai, -18, -6, .3); place(calf, -10, 5, .9); place(leo, 44, -36, Math.PI * .85);

const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.38, 0.55, 0.9); composer.addPass(bloom);
const fadeU = { value: 0 };
composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, amt: { value: .36 }, fade: fadeU },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float amt; uniform float fade; varying vec2 vUv; void main(){ vec4 c=texture2D(tDiffuse,vUv); vec2 d=vUv-.5; d.x*=.75; c.rgb*=1.-amt*smoothstep(.25,.75,length(d)*1.4); c.rgb*=1.-fade; gl_FragColor=c; }' }));
composer.addPass(new OutputPass());

window.S = { THREE, scene, camera, renderer, composer, sun, hemi, rim, skyU, gir, girl, leo, gai, calf, bloom, fadeU, ground, place };
const cams = { wide: [[10, 26, 90], [0, 10, -20], 40], girl: [[14, 12, 30], [0, 9, 0], 34], lion: [[26, 9, -14], [44, 7, -36], 36], top: [[0, 160, 80], [0, 0, -40], 45] };
window.renderAtTime = async t => {
  if (window.STORY) window.STORY(t);
  else { const c = cams[Q.get('cam') || 'wide']; camera.fov = c[2]; camera.updateProjectionMatrix(); camera.position.set(...c[0]); camera.lookAt(...c[1]); }
  composer.render();
  if (window.OVERLAY) window.OVERLAY(t, renderer.domElement);
};
await document.fonts.load('800 64px MV'); await document.fonts.load('700 40px IN');
if (Q.get('story')) { await import('./story.js'); }
window.READY = true;
