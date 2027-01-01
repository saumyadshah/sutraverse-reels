import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { buildSet, PROPS, OTLO_H } from './set.js';
import { person, HEROINE, DEVAR } from './people.js';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(38, W / H, 0.5, 3000);

// dusk sky over the Gir: deep violet top, burnt orange horizon, low sun, first stars
const skyU = { top: { value: new THREE.Color('#3E86D8') }, mid: { value: new THREE.Color('#8CC0EC') }, hor: { value: new THREE.Color('#F6E2B8') },
  sunDir: { value: new THREE.Vector3(.5, .5, -1).normalize() }, sunCol: { value: new THREE.Color('#FFF2D0') }, sunSize: { value: .012 }, stars: { value: 0 } };
scene.add(new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: skyU,
  vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 top,mid,hor,sunCol,sunDir; uniform float sunSize,stars; varying vec3 vD;
  float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164)))*43758.5453); }
  void main(){ float y = clamp(vD.y,0.,1.); vec3 c = mix(hor, mid, smoothstep(0.,.14,y)); c = mix(c, top, smoothstep(.12,.6,y));
    float sd = dot(vD, sunDir); c += sunCol * smoothstep(1.-sunSize, 1.-sunSize*.7, sd) * .8 + sunCol * pow(max(sd,0.),40.) * .22;
    vec3 q = floor(vD*420.); c += vec3(step(.997, h(q)) * stars * smoothstep(.25,.6,y));
    gl_FragColor = vec4(c,1.); }` })));
scene.fog = new THREE.Fog('#CFE0EE', 160, 700);

const hemi = new THREE.HemisphereLight('#CFE4FF', '#B08A60', 1.5); scene.add(hemi);
const sun = new THREE.DirectionalLight('#FFF0D8', 3.2); sun.position.set(70, 110, 90); sun.target.position.set(0, 0, 0); scene.add(sun, sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); { const c = sun.shadow.camera; c.left = -80; c.right = 80; c.top = 80; c.bottom = -80; c.near = 10; c.far = 500; }
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.5;
const rim = new THREE.DirectionalLight('#FFE2B8', 0.9); rim.position.set(-60, 40, -60); scene.add(rim);

const set = buildSet(scene);
const BOY = { ...DEVAR, cover: true };
const GIRL = { ...HEROINE, top: '#E8508A', skirt: '#2E6FD0', skirtB: '#1E55A8', border: '#F2C04A', dupattaHead: false, nosering: false, gajra: false, earring: true, cover: true, mirrorDim: true, lashes: true };
const boy = person(BOY), girl = person(GIRL); boy.scale.setScalar(.72); girl.scale.setScalar(.72); scene.add(boy, girl);
boy.position.set(-8, 0, 14); girl.position.set(8, 0, 14); boy.rotation.y = Math.PI / 2; girl.rotation.y = Math.PI / 2;
boy.traverse(o => { if (o.isMesh) o.castShadow = true; }); girl.traverse(o => { if (o.isMesh) o.castShadow = true; });
const P = {}; for (const k in PROPS) { P[k] = PROPS[k](); scene.add(P[k]); P[k].visible = !!new URLSearchParams(location.search).get('props'); }
{ let x = -60; for (const k of ['gol', 'goal', 'bubble', 'vaal', 'dhol', 'glass', 'table']) { P[k].position.set(x, 0, 34); x += 20; } }
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.25, 0.5, 0.95); composer.addPass(bloom);
const fadeU = { value: 0 };
composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, amt: { value: .22 }, fade: fadeU },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float amt; uniform float fade; varying vec2 vUv; void main(){ vec4 c=texture2D(tDiffuse,vUv); vec2 d=vUv-.5; d.x*=.75; c.rgb*=1.-amt*smoothstep(.25,.75,length(d)*1.4); c.rgb*=1.-fade; gl_FragColor=c; }' }));
composer.addPass(new OutputPass());

window.S = { THREE, scene, camera, renderer, composer, sun, hemi, rim, skyU, set, boy, girl, P, bloom, fadeU, OTLO_H };
const cams = { wide: [[0, 24, 110], [0, 12, 0], 40], kids: [[0, 10, 40], [0, 8, 14], 36], props: [[0, 30, 120], [0, 6, 34], 50] };
window.renderAtTime = async t => {
  if (window.STORY) window.STORY(t);
  else { const c = cams[Q.get('cam') || 'wide']; camera.fov = c[2]; camera.updateProjectionMatrix(); camera.position.set(...c[0]); camera.lookAt(...c[1]); }
  composer.render();
  if (window.OVERLAY) window.OVERLAY(t, renderer.domElement);
};
await document.fonts.load('800 64px MV'); await document.fonts.load('700 40px IN');
if (Q.get('story')) { await import('./story.js'); }
window.READY = true;
