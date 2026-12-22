// The island, playable in a browser: plane, parachute, weapons, pick-up, helicopter, zip line. Built by fabriquer.py.
import {people} from './perso.js';
import {railway} from './train.js';
import {brains} from './ia.js';
import {life} from './vie.js';
import * as T from 'three';
import {Capsule} from 'three/examples/jsm/math/Capsule.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import {ARMS,arsenal} from './fusils.js';
import {account} from './compte.js';
import {showcase} from './vitrine.js';
import {dress} from './camos.js';
import {CREDITS} from './credits.js';
import {rules,LEVELS,DAMAGE} from './regles.js';
import {menus} from './menu.js';
import {world,bytes,picture,v3,SUN,FOG} from './monde.js';
const $=i=>document.getElementById(i),F=window.FICHIERS,clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
const step=async(t,p)=>{$('texte').textContent=t;$('barre').style.width=p+'%';await new Promise(r=>setTimeout(r,12))};
const phone=/[?&#]tel/.test(location.href)||matchMedia('(pointer:coarse)').matches&&!matchMedia('(any-pointer:fine)').matches;

async function start(){
const C=account();await C.ready;const opt=C.a.options;
await step('Ciel…',4);
const gl=new T.WebGLRenderer({canvas:$('vue'),antialias:phone,powerPreference:'high-performance'});
gl.toneMapping=T.AgXToneMapping;gl.toneMappingExposure=1.32;gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap;gl.shadowMap.autoUpdate=false;gl.info.autoReset=false;
const scene=new T.Scene,camera=new T.PerspectiveCamera(75,1,.05,1600);camera.rotation.order='YXZ';scene.add(camera);scene.fog=new T.FogExp2(FOG,.00115);
const sun=new T.DirectionalLight(0xffe0ba,4.7);sun.position.copy(SUN).multiplyScalar(630);scene.add(sun,sun.target);sun.castShadow=true;
{const c=sun.shadow.camera,s=Math.min(phone?4096:[2048,4096,8192][opt.ombres],gl.capabilities.maxTextureSize);Object.assign(c,{left:-462,right:462,top:345,bottom:-345,near:60,far:1200});sun.shadow.mapSize.set(s,s);sun.shadow.bias=-.0006;sun.shadow.normalBias=phone?.22:.09}
{const t=new T.Texture(await picture(bytes('ciel.webp')));t.needsUpdate=true;t.wrapS=T.RepeatWrapping;
 const dome=new T.Mesh(new T.SphereGeometry(1200,48,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{t:{value:t},f:{value:FOG}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D t;uniform vec3 f;varying vec3 d;void main(){vec3 n=normalize(d);vec2 u=vec2(atan(n.z,n.x)*.15915494+.5,asin(clamp(n.y,-1.,1.))*.31830989+.5);vec3 c=textureLod(t,u,0.).rgb;c=c*c*4.;c=mix(f,c,smoothstep(-.01,.13,n.y));gl_FragColor=vec4(c,1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`}));dome.frustumCulled=false;dome.renderOrder=-1;
 const s=new T.Scene;s.add(dome);scene.environment=new T.PMREMGenerator(gl).fromScene(s,0,1,1500).texture;scene.add(dome);scene.userData.dome=dome}
scene.environmentIntensity=1.02;
const W=await world(gl,scene,phone,step,opt);

await step('Soldats…',86);const PP=await people(scene,phone,W);
await step('Armes…',88);
// ---------- Weapons ----------
const lens=new T.Group,hands=new T.Group;camera.add(lens);lens.add(hands);
const t1=v3(),t2=v3(),t3=v3(),q1=new T.Quaternion,M=new T.Matrix4;
const handMaterials=[],NONE={n:'',none:1,o:new T.Group,ammo:0,size:0,grip:[-.083,-.055],sight:0,eye:0,tip:[0,0],port:[0,0],cal:'9',wait:.2,zoom:0,load:1,hip:[.128,-.2,-.4],mob:1.1,range:1};
const skinM=new T.MeshStandardMaterial({roughness:1});{const f=async(n,c)=>{const t=await W.tex(n,c,{full:1});return t};skinM.map=await f('gants.webp',true);skinM.normalMap=await f('gants_n.webp',0);skinM.normalScale.set(1,-1);skinM.roughnessMap=await f('gants_r.webp',0)}handMaterials.push(skinM);
const ready=o=>o.traverse(m=>{if(m.isMesh){m.castShadow=false;m.receiveShadow=false;m.frustumCulled=false;for(const x of[].concat(m.material))if(x.envMapIntensity!==undefined&&!handMaterials.includes(x))handMaterials.push(x)}});
hands.userData.fresh=ready;const GUNS=arsenal({single:n=>W.single(n),gants:{info:JSON.parse(new TextDecoder().decode(bytes('gants.json'))),raw:new Float32Array(bytes('gants.bin').buffer)},material:skinM,group:hands});ready(hands);
for(const a of ARMS)a.ammo=a.size;
/** The others use the bare weapon: what the player fits on his own does not change theirs. */
const BOTS=ARMS.map((a,i)=>({i,n:a.n,m:a.m,cal:a.cal,size:a.size,wait:a.wait,snd:a.snd,load:a.shell?2.6:a.load,scope:a.n==='LR-50',bolt:!!(a.hand2||a.pump),shot:a.shot}));
const flash=new T.Mesh(new T.PlaneGeometry(.24,.24),new T.ShaderMaterial({transparent:true,blending:T.AdditiveBlending,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){float r=length(u)*2.,a=atan(u.y,u.x),s=max(0.,1.-r/(.45+.5*pow(abs(cos(a*2.5)),6.)));gl_FragColor=vec4(vec3(6.,3.,.9)*s*s+vec3(3.)*max(0.,1.-r*4.),s);}'}));flash.visible=false;hands.add(flash);
const glow=new T.PointLight(0xffb060,0,9,2);scene.add(glow);
// ---------- Cases thrown out, bullets one can see ----------
const brass={};for(const c of['556','762','9','12'])for(const k of c==='12'?['douille_']:['douille_','balle_']){const g=W.single(k+c).children[0],n=k==='balle_'?8:36,o=new T.InstancedMesh(g.geometry,g.material,n);o.frustumCulled=false;o.count=0;scene.add(o);brass[k+c]={o,at:0,L:Array.from({length:n},()=>({p:v3(),v:v3(),q:new T.Quaternion,w:v3(),t:0,y:0}))}}
const tracer=new T.InstancedMesh(new T.BoxGeometry(.018,.018,1).translate(0,0,-.5),new T.MeshBasicMaterial({color:new T.Color(5,2.6,.8),transparent:true,opacity:.75,blending:T.AdditiveBlending,depthWrite:false,fog:false}),48);tracer.frustumCulled=false;tracer.count=0;scene.add(tracer);const shots=Array.from({length:48},()=>({t:0,a:v3(),d:v3(),L:0,s:0}));let shotAt=0;
function eject(){const a=arm,b=brass['douille_'+a.cal],e=b.L[b.at++%b.L.length];hands.updateWorldMatrix(true,false);e.p.set(.02,a.port[1],-a.port[0]).applyMatrix4(hands.matrixWorld);const r=k=>(Math.random()-.5)*k;e.v.set(1.9+r(.8),1.5+r(.7),.35+r(.5)).applyQuaternion(camera.quaternion).add(speed);e.q.copy(camera.quaternion);e.w.set(r(30),r(50),r(30));e.t=14;e.b=0;e.y=W.under(e.p.x,body.start.y+.5,e.p.z,4)+.006}
function brassMove(dt){for(const k in brass){const b=brass[k];if(k[0]!=='d')continue;let n=0;for(const e of b.L){if(e.t<=0)continue;e.t-=dt;if(e.b<4){e.v.y-=9.8*dt;e.p.addScaledVector(e.v,dt);const l=e.w.length();if(l>.01)e.q.premultiply(q1.setFromAxisAngle(t1.copy(e.w).divideScalar(l),l*dt));if(e.p.y<e.y){e.p.y=e.y;e.b++;if(e.b===1)tinkle(e.p.distanceTo(camera.position));e.v.set(e.v.x*.45,Math.abs(e.v.y)*.34,e.v.z*.45);e.w.multiplyScalar(.5);if(e.b>=4||e.v.y<.25){e.b=4;t1.set(0,0,-1).applyQuaternion(e.q);e.q.setFromEuler(new T.Euler(0,Math.atan2(-t1.x,-t1.z),0))}}}
   b.o.setMatrixAt(n++,M.compose(e.p,e.q,t2.setScalar(1)))}b.o.count=n;b.o.instanceMatrix.needsUpdate=true}
  let n=0;const seen={};for(const s of shots){if(s.t<=0)continue;s.s+=430*dt;s.t-=dt;if(s.s>s.L+6){s.t=0;continue}const l=Math.min(7,s.s,s.L),h=Math.min(s.s,s.L);t1.copy(s.a).addScaledVector(s.d,h);q1.setFromUnitVectors(t2.set(0,0,1),s.d);tracer.setMatrixAt(n++,M.compose(t1,q1,t2.set(s.w??1,s.w??1,Math.max(.1,l))));const b=brass['balle_'+s.c],i=seen[s.c]=(seen[s.c]??0);if(b&&i<8){b.o.setMatrixAt(i,M.compose(t1,q1.setFromUnitVectors(t2.set(0,0,-1),s.d),t3.setScalar(2.2)));seen[s.c]++}}
  tracer.count=n;tracer.instanceMatrix.needsUpdate=true;for(const c of['556','762','9']){const b=brass['balle_'+c];b.o.count=seen[c]??0;b.o.instanceMatrix.needsUpdate=true}}
// ---------- Sounds ----------
let audio,master,noise;const S={};
function sound(){if(audio){audio.resume();return}try{audio=new AudioContext}catch{return}master=audio.createDynamicsCompressor();const g=audio.createGain();g.gain.value=opt.son;loops.vol=g;loops.sfx=audio.createGain();loops.sfx.gain.value=opt.effets;loops.sfx.connect(master);loops.amb=audio.createGain();loops.amb.gain.value=opt.ambiance;loops.amb.connect(master);master.connect(g).connect(audio.destination);for(const n in F)if(n.endsWith('.mp3'))audio.decodeAudioData(bytes(n).buffer).then(b=>S[n.slice(0,-4)]=b,()=>{});
  noise=audio.createBuffer(1,audio.sampleRate*2,audio.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  // Wind, engine and rotor: made here, always on, volume at zero when unused.
  const loop=(type,f,q)=>{const s=audio.createBufferSource(),b=audio.createBiquadFilter(),g=audio.createGain();s.buffer=noise;s.loop=true;b.type=type;b.frequency.value=f;b.Q.value=q;g.gain.value=0;s.connect(b).connect(g).connect(master);s.start();return{b,g}};
  loops.rail=loop('bandpass',900,.5);loops.diesel=loop('lowpass',95,1.2);loops.wind=loop('bandpass',420,.6);loops.blade=loop('lowpass',260,.8);const l=audio.createOscillator(),lg=audio.createGain();l.type='sawtooth';l.frequency.value=13;lg.gain.value=0;l.connect(lg).connect(loops.blade.g.gain);l.start();loops.lfo=l;loops.lg=lg;
  const e=audio.createOscillator(),e2=audio.createOscillator(),f=audio.createBiquadFilter(),eg=audio.createGain();e.type='sawtooth';e2.type='square';f.type='lowpass';f.frequency.value=420;eg.gain.value=0;e.connect(f);e2.connect(f);f.connect(eg).connect(loops.amb);e.start();e2.start();Object.assign(loops,{e,e2,ef:f,eg})}
const loops={};
function play(n,v,r=1){if(!audio||!S[n])return;const s=audio.createBufferSource(),g=audio.createGain();s.buffer=S[n];s.playbackRate.value=r*(.96+Math.random()*.08);g.gain.value=v;s.connect(g).connect(loops.sfx);s.start()}
/** A sound somewhere: weaker, duller and more to one side with distance. */
let voices=0;function at(n,p,v=1,r=1){if(!audio||!S[n]||voices>14)return;const e=camera.position,dx=p.x-e.x,dz=p.z-e.z,d=Math.hypot(dx,p.y-e.y,dz);if(d>330)return;const s=audio.createBufferSource(),g=audio.createGain(),f=audio.createBiquadFilter(),q=audio.createStereoPanner();s.buffer=S[n];s.playbackRate.value=r*(.95+Math.random()*.1);f.type='lowpass';f.frequency.value=clamp(16000/(1+d*.045),500,16000);g.gain.value=v*.85/(1+d*.045);q.pan.value=clamp((dx*Math.cos(yaw)-dz*Math.sin(yaw))/(d+4),-.85,.85);s.connect(f).connect(g).connect(q).connect(master);voices++;s.onended=()=>voices--;s.start(audio.currentTime+Math.min(.5,d/340))}
function growl(a,big){if(!audio||voices>14)return;const e=camera.position,d=Math.hypot(a.x-e.x,a.z-e.z);if(d>55)return;const t=audio.currentTime,L=.7+Math.random()*.9,o=audio.createOscillator(),m=audio.createOscillator(),mg=audio.createGain(),f=audio.createBiquadFilter(),g=audio.createGain(),q=audio.createStereoPanner(),b=(big?48:78)+Math.random()*30;o.type='sawtooth';o.frequency.setValueAtTime(b*1.25,t);o.frequency.linearRampToValueAtTime(b*.8,t+L);m.frequency.value=23+Math.random()*14;mg.gain.value=b*.35;m.connect(mg).connect(o.frequency);f.type='bandpass';f.Q.value=2.2;f.frequency.setValueAtTime(420,t);f.frequency.linearRampToValueAtTime(big?260:760,t+L*.4);f.frequency.linearRampToValueAtTime(330,t+L);const v=(big?1.1:.55)/(1+d*.12);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+L*.25);g.gain.exponentialRampToValueAtTime(.0006,t+L);q.pan.value=clamp(((a.x-e.x)*Math.cos(yaw)-(a.z-e.z)*Math.sin(yaw))/(d+3),-.85,.85);o.connect(f).connect(g).connect(q).connect(master);voices++;o.onended=()=>voices--;o.start(t);m.start(t);o.stop(t+L);m.stop(t+L)}
function bang(p){if(!audio)return;const d=p.distanceTo(camera.position),t=audio.currentTime+Math.min(.6,d/340),s=audio.createBufferSource(),f=audio.createBiquadFilter(),g=audio.createGain(),v=1.9/(1+d*.02);s.buffer=noise;f.type='lowpass';f.frequency.setValueAtTime(clamp(5200/(1+d*.03),300,5200),t);f.frequency.exponentialRampToValueAtTime(70,t+1.6);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+2);s.connect(f).connect(g).connect(master);s.start(t);s.stop(t+2.1);const o=audio.createOscillator(),h=audio.createGain();o.frequency.setValueAtTime(95,t);o.frequency.exponentialRampToValueAtTime(24,t+.7);h.gain.setValueAtTime(v*.8,t);h.gain.exponentialRampToValueAtTime(.001,t+.9);o.connect(h).connect(master);o.start(t);o.stop(t+1)}
const drum=()=>{tone(55,.6,1.6);tone(82,.35,1.4);tone(41,.6,2)};
function tone(f,v,d){if(!audio)return;const t=audio.currentTime,o=audio.createOscillator(),g=audio.createGain();o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0005,t+d);o.connect(g).connect(master);o.start(t);o.stop(t+d)}
const ping=()=>{tone(1870,.16,.5);tone(2960,.09,.5)},tinkle=d=>{if(d<7){const f=4300+Math.random()*1500;tone(f,.022,.12);tone(f*1.52,.012,.09)}};
function hum(dt){if(!audio)return;const s=(p,v)=>p.setTargetAtTime(v,audio.currentTime,.08);{const v=TR.loud(camera.position);s(loops.rail.g.gain,v*.55*(.75+.25*Math.sin(performance.now()/1000*Math.PI*3.2)**8));s(loops.diesel.g.gain,v*.8)}const air=mode==='chute'?.30:mode==='voile'?.09:mode==='avion'?.12:mode==='tyro'?.10:clamp((camera.position.y-14)/60,0,.05);s(loops.wind.g.gain,air);s(loops.wind.b.frequency,mode==='chute'?620:420);
  let car=0,f=40,rot=0;for(const c of cars){const d=c===ride?0:c.p.distanceTo(camera.position);if(c.kind==='pickup'){if(c===ride){car=.10;f=34+Math.abs(c.v)*3.1%46+Math.abs(c.v)*1.1}}else rot=Math.max(rot,c.rpm*.34/(1+d*.09))}if(mode==='avion'){car=.07;f=62}
  s(loops.eg.gain,car);s(loops.e.frequency,f);s(loops.e2.frequency,f*.5);s(loops.ef.frequency,260+f*5);s(loops.blade.g.gain,rot*.5);s(loops.lg.gain,rot*.55)}
// ---------- Marks, dust, targets ----------
const soft=(a,b)=>{const c=document.createElement('canvas');c.width=c.height=64;const p=c.getContext('2d'),g=p.createRadialGradient(32,32,2,32,32,30);a.forEach(([k,v])=>g.addColorStop(k,v));p.fillStyle=g;p.fillRect(0,0,64,64);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
const holeT=soft([[0,'rgba(8,7,6,1)'],[.3,'rgba(20,18,16,.95)'],[.45,'rgba(120,112,100,.6)'],[1,'rgba(120,112,100,0)']]),puffT=soft([[0,'rgba(255,255,255,.9)'],[.5,'rgba(255,255,255,.4)'],[1,'rgba(255,255,255,0)']]);
const holes=new T.InstancedMesh(new T.PlaneGeometry(.09,.09),new T.MeshLambertMaterial({map:holeT,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}),140);holes.count=0;holes.frustumCulled=false;scene.add(holes);let holeAt=0;
const dust=Array.from({length:phone?60:110},()=>{const o=new T.Sprite(new T.SpriteMaterial({map:puffT,color:0xb7a78c,transparent:true,depthWrite:false}));o.visible=false;scene.add(o);return{o,t:0,v:v3()}});let dustAt=0;
const fireM=new T.SpriteMaterial;function puff(p,v,t=.5,size=1,color=0xb7a78c,fire=0){const d=dust[dustAt++%dust.length];if(d.f!==fire){d.f=fire;d.o.material.blending=fire?T.AdditiveBlending:T.NormalBlending;d.o.material.needsUpdate=true}d.t=d.T=t;d.k=size;d.o.visible=true;d.o.material.color.setHex(color);d.o.position.copy(p);d.v.copy(v)}
const blood=(p,d)=>{puff(p,v3(d.x*1.5,.6,d.z*1.5),.38,.8,0x5a0d08);puff(p,v3(d.x*.4,-.8,d.z*.4),.3,.5,0x400805)};
// ---------- Explosions, grenades, guided missile ----------
const boomL=new T.PointLight(0xffa040,0,60,1.6);scene.add(boomL);
function boom(p,r,dmg,by){p=p.clone();bang(p);boomL.position.copy(p).y+=1.5;boomL.intensity=700;const k=r/7,R=x=>(Math.random()-.5)*x;for(let i=0;i<9;i++)puff(t1.set(p.x+R(2*k),p.y+.6+R(k),p.z+R(2*k)),v3(R(9*k),3+Math.random()*5*k,R(9*k)),.45+Math.random()*.25,5*k,[0xffb050,0xff7a20,0xffe0a0][i%3],1);for(let i=0;i<12;i++)puff(t1.set(p.x+R(3*k),p.y+.5,p.z+R(3*k)),v3(R(12*k),2.5+Math.random()*6,R(12*k)),1.6+Math.random()*1.6,8*k,[0x2c2926,0x4a443c,0x6b5f4d][i%3]);
  const d0=p.distanceTo(camera.position);shake=Math.min(.35,shake+2.2*k/(4+d0));const o={x:p.x,y:p.y+.5,z:p.z,eye:0};
  for(const a of [...AI.actors]){if(!a.alive||a.hidden||a.ally&&by?.player)continue;const d=Math.hypot(a.x-p.x,a.y+.9-p.y,a.z-p.z);if(d>r||d>2&&!AI.sight(o,a))continue;const was=a.alive;AI.damage(a,dmg*(1-d/r*.75),by);if(was&&by?.player){hits++;$('touche').style.opacity=1}}
  const m=AI.player;if(m.alive&&mode!=='missile'){const d=Math.hypot(m.x-p.x,m.y+.9-p.y,m.z-p.z);if(d<r*.8&&AI.sight(o,m))BR.hurt(Math.min(85,dmg*.5)*(1-d/r),'Explosion')}
  if(by?.player)BR.SV.blast(p,r,dmg);for(const c of cars){const d=c.p.distanceTo(p);if(d<r+1.5&&d>.75)wreck(c,dmg*1.5*(1-d/(r+2.5)),by)}for(const c of cars)if(c.kind==='pickup'&&c.p.distanceTo(p)<r)c.vy=Math.max(c.vy,3)}
const nadeG=new T.SphereGeometry(.045,10,8),nadeM=new T.MeshStandardMaterial({color:0x2c3320,roughness:.6}),nades=[];
function toss(){const o=new T.Mesh(nadeG,nadeM),d=v3(0,0,-1).applyQuaternion(camera.quaternion);o.scale.y=1.35;o.position.copy(camera.position).addScaledVector(d,.5);scene.add(o);nades.push({o,v:d.multiplyScalar(19).add(v3(speed.x*.6,4.2,speed.z*.6)),t:2.4});play('recharge0',.5,1.4);swap=.5}
function nadeMove(dt){for(let i=nades.length;i--;){const g=nades[i],p=g.o.position;g.t-=dt;const l=g.v.length()*dt;g.v.y-=15*dt;if(l>.002){ray.origin.copy(p);ray.direction.copy(g.v).normalize();const h=W.shot(ray,l+.08);if(h){if(h.wet){g.t=Math.min(g.t,.4)}p.addScaledVector(ray.direction,Math.max(0,h.distance-.06));const n=g.v.dot(h.normal);g.v.addScaledVector(h.normal,-1.45*n).multiplyScalar(.6);if(Math.abs(n)>2)at('pas1',p,.6,2)}else p.addScaledVector(g.v,dt)}if(g.t<=0){scene.remove(g.o);nades.splice(i,1);boom(p,8.5,230*BR.power(BR.G.survie?BR.SV.V.wave*.25:0),AI.player)}}boomL.intensity*=Math.exp(-dt*9)}
const rocket={o:new T.Group,p:v3(),d:v3(),v:0,t:0};{const m=new T.MeshStandardMaterial({color:0x7c8072,roughness:.5,metalness:.4}),k=new T.MeshStandardMaterial({color:0x2a2b28});rocket.o.add(new T.Mesh(new T.CylinderGeometry(.11,.11,1.9,14).rotateX(Math.PI/2),m),new T.Mesh(new T.ConeGeometry(.11,.35,14).rotateX(-Math.PI/2).translate(0,0,-1.12),k));for(let i=0;i<4;i++)rocket.o.add(new T.Mesh(new T.BoxGeometry(.6,.015,.3).translate(0,0,.8).rotateZ(i*Math.PI/4),k));rocket.o.visible=false;scene.add(rocket.o)}
function launch(){const p=body.start;Object.assign(rocket,{yaw,pitch,v:46,t:0});rocket.p.set(p.x+Math.sin(yaw)*70,p.y+150,p.z+Math.cos(yaw)*70);mode='missile';pitch=-.95;aim=0;reload=0;rocket.o.visible=true;$('missile').style.display='block';drum()}
function guide(dt){const r=rocket;r.t+=dt;const fast=keys.M0||pad.fire?1:0;r.v+=((fast?120:52)-r.v)*Math.min(1,dt*3);r.d.set(-Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),-Math.cos(yaw)*Math.cos(pitch));ray.origin.copy(r.p);ray.direction.copy(r.d);const l=r.v*dt,h=W.shot(ray,l+1),a=AI.hit(ray,l+1.5);if(h||a||r.t>14){r.p.addScaledVector(r.d,Math.min(l,a?a.d:h?h.distance-.3:l));mode='sol';yaw=r.yaw;pitch=r.pitch;r.o.visible=false;$('missile').style.display='none';boom(r.p,15,1500,AI.player);return}r.p.addScaledVector(r.d,l);if(Math.random()<dt*50)puff(r.p,v3(),.9,2,0xcfcac0)}
const steel=new T.MeshStandardMaterial({color:0xc2b594,roughness:.55,metalness:.2}),targets=W.PL.cibles.map(([x,y,z,a])=>{const s=new T.Shape;s.moveTo(-.23,.55);s.lineTo(.23,.55);s.lineTo(.25,1.35);s.lineTo(.12,1.48);s.absarc(0,1.62,.15,-.6,Math.PI+.6);s.lineTo(-.12,1.48);s.lineTo(-.25,1.35);
  const o=new T.Group,plate=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.02,bevelEnabled:false}),steel),leg=new T.Mesh(new T.BoxGeometry(.06,.6,.05).translate(0,.3,0),steel);o.add(plate,leg);o.position.set(x,z,-y);o.rotation.set(0,a*Math.PI/180,0,'YXZ');scene.add(o);return{o,plate,down:0,fall:0}});
let hits=0;
// ---------- Pick-ups and helicopters ----------
const blobT=soft([[0,'rgba(0,0,0,.85)'],[.55,'rgba(0,0,0,.6)'],[1,'rgba(0,0,0,0)']]);
const oct={pickup:W.octree(W.A.pickup),helico:W.octree(W.A.helico)};
const FULL={pickup:650,helico:900};
const cars=W.PL.vehicules.map(([kind,x,y,a])=>{const o=new T.Group,yaw=a*Math.PI/180,far=W.single(kind,'far'),near=W.single(kind);o.add(near,far);o.rotation.order='YXZ';const c={kind,o,near,far,home:[x,-y,yaw],hp:FULL[kind],p:v3(x,0,-y),yaw,v:0,vy:0,lat:0,steer:0,pitch:0,roll:0,rpm:0,vel:v3(),wheels:[],spin:0};c.p.y=W.under(x,W.terrain(x,-y)+3,-y,6);
  if(kind==='pickup')for(const[wx,wz]of[[-.865,-1.449],[.865,-1.449],[-.865,1.288],[.865,1.288]]){const g=new T.Group,w=W.single('roue');if(wx<0)w.rotation.y=Math.PI;g.add(w);g.position.set(wx,.421,wz);o.add(g);c.wheels.push({g,w,x:wx,z:wz})}
  else{c.rotor=W.single('rotor');c.rotor.position.set(0,3.715,-.4);c.tail=W.single('rotor_queue');c.tail.position.set(.414,2.9,9.046);o.add(c.rotor,c.tail)}
  o.traverse(m=>{if(m.isMesh)m.receiveShadow=true});c.blob=new T.Mesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:blobT,color:0,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3}));c.blob.renderOrder=1;scene.add(c.blob);
  c.e={o:oct[kind].o,x:0,y:0,z:0,c:1,s:0,k:1,r:oct[kind].r,lo:0,hi:0,R:oct[kind].r+1.5,n:kind};W.movers.push(c.e);scene.add(o);return c});
/** Life of a vehicle: smoke, then fire, then the explosion. The wreck burns, a new one comes back later at its place. */
function wreck(c,d,by){if(c.dead||d<=0)return;c.hp-=d;c.by=by??c.by;if(c===ride)shake=Math.min(.12,shake+.02);if(c.hp<=0)burst(c)}
function burst(c){const mine=c===ride,p=c.p.clone();c.hp=0;c.dead=70;c.v=0;if(mine){leave();speed.set((Math.random()-.5)*7,6,(Math.random()-.5)*7);BR.hurt(130,'Ton véhicule a explosé',false,c.by?.player?null:c.by)}p.y+=.7;boom(p,8,260,c.by??null);if(mine)BR.log('Véhicule détruit');c.o.traverse(m=>{if(m.isMesh){m.userData.m??=m.material;m.material=burnt}});c.vel.y=Math.max(c.vel.y,2)}
const burnt=new T.MeshStandardMaterial({color:0x14110f,roughness:.95,metalness:.2});
function burn(c,dt){if(c.dead){c.dead-=dt;if(c.dead>40&&Math.random()<dt*14)puff(t1.set(c.p.x+(Math.random()-.5)*1.6,c.p.y+1,c.p.z+(Math.random()-.5)*1.6),v3(0,2.6,0),1.8,3.4,0x231f1c);if(c.dead>52&&Math.random()<dt*20)puff(t1.set(c.p.x+(Math.random()-.5)*1.5,c.p.y+.7,c.p.z+(Math.random()-.5)*1.5),v3(0,1.8,0),.5,1.7,0xff8a30,1);
   if(c.dead<=0){const[x,z,a]=c.home;if(Math.hypot(x-body.start.x,z-body.start.z)<60||Math.hypot(c.p.x-body.start.x,c.p.z-body.start.z)<40){c.dead=6;return}c.dead=0;c.hp=FULL[c.kind];c.by=null;c.p.set(x,W.under(x,W.terrain(x,z)+3,z,6),z);c.yaw=a;c.v=c.vy=c.lat=c.pitch=c.roll=c.rpm=0;c.vel.set(0,0,0);c.fall=1;c.o.traverse(m=>{if(m.isMesh&&m.userData.m)m.material=m.userData.m});if(c.kind==='pickup')plant(c)}return}
  const k=c.hp/FULL[c.kind];if(k<.45&&Math.random()<dt*(k<.2?16:7)){const s=Math.sin(c.yaw)*1.7,q=Math.cos(c.yaw)*1.7;puff(t1.set(c.p.x-s,c.p.y+(c.kind==='helico'?2.8:1.1),c.p.z-q),v3((Math.random()-.5),2.2,(Math.random()-.5)),1.3,k<.2?2.6:1.8,k<.2?0x1c1a19:0x8d8a86);if(k<.2)puff(t1,v3(0,1.2,0),.35,1.1,0xff8a30,1)}if(k<.2)wreck(c,dt*22)}
const hitCar=e=>cars.find(c=>c.e===e);
function settle(c){const e=c.e;e.x=c.p.x;e.y=c.p.y;e.z=c.p.z;e.c=Math.cos(c.yaw);e.s=Math.sin(c.yaw);e.lo=c.p.y;e.hi=c.p.y+oct[c.kind].hi;c.o.position.copy(c.p);c.o.rotation.set(c.pitch,c.yaw,c.roll);
  const heli=c.kind==='helico',g=heli?W.under(c.p.x,c.p.y+.6,c.p.z,40,c.e):c.p.y,h=c.p.y-g,k=1+h*.05;c.blob.position.set(c.p.x,g+.05,c.p.z);c.blob.rotation.set(heli?0:c.pitch,c.yaw,heli?0:c.roll,'YXZ');c.blob.scale.set((heli?5.6:3.1)*k,1,(heli?13:5.9)*k);c.blob.material.opacity=clamp(.8-h*.02,.15,.8)}
for(const c of cars){if(c.kind==='pickup')plant(c);settle(c)}
/** The four wheels on the ground: height, front-back and side slopes. */
function plant(c){const s=Math.sin(c.yaw),k=Math.cos(c.yaw),h=c.wheels.map(w=>{const x=c.p.x+w.x*k+w.z*s,z=c.p.z-w.x*s+w.z*k;return W.under(x,c.p.y+1.1,z,3,c.e)});c.h=h;const y=(h[0]+h[1]+h[2]+h[3])/4;c.tp=Math.atan2((h[0]+h[1])/2-(h[2]+h[3])/2,2.74);c.tr=Math.atan2((h[1]+h[3])/2-(h[0]+h[2])/2,1.73);return y}
const cc=new Capsule(v3(),v3(),.8);
function drive(c,dt,on){const go=on?axis():{f:0,s:0},brake=on&&(keys.Space||pad.jump),s=Math.sin(c.yaw),k=Math.cos(c.yaw);
  const r=W.floor(c.p.x,c.p.z,c.p.y)-W.terrain(c.p.x,c.p.z)>.02,max=r?25:17;let a=0;if(c.air)a=0;else if(go.f>0)a=c.v<0?16:9*(1-Math.max(0,c.v)/max);else if(go.f<0)a=c.v>.5?-17:-6*(1-Math.max(0,-c.v)/8);
  c.v+=a*Math.abs(go.f)*dt;if(!c.air){c.v*=Math.exp(-dt*(go.f?.05:.75));c.v-=9.8*Math.sin(c.pitch)*dt*(go.f||Math.abs(c.v)>1?.8:0);if(brake)c.v*=Math.exp(-dt*3.4);if(!on||!go.f&&Math.abs(c.v)<.4)c.v*=Math.exp(-dt*6)}
  c.steer+=(-go.s*(.58/(1+Math.abs(c.v)*.055))-c.steer)*Math.min(1,dt*6);const turn=c.v*Math.tan(c.steer)/2.74;if(!c.air)c.yaw+=turn*dt*(brake?1.35:1);
  c.lat+=((brake?turn*c.v*.055:turn*Math.abs(c.v)*.012)-c.lat)*Math.min(1,dt*5);
  c.p.x+=(-s*c.v+k*c.lat*Math.sign(c.v||1))*dt;c.p.z+=(-k*c.v-s*c.lat*Math.sign(c.v||1))*dt;
  const wade=-W.terrain(c.p.x,c.p.z);if(c.p.y<-.35)c.v*=Math.exp(-dt*Math.min(6,-c.p.y*3));
  const y=plant(c);c.vy-=16*dt;c.p.y+=c.vy*dt;c.air=c.p.y>y+.12;if(c.p.y<=y+.06||!c.air&&c.vy<=0){if(c.vy<-5&&c===ride){shake=Math.min(.12,-c.vy*.008);play('pas1',.4,.5)}c.vy=c.p.y<y-.02?Math.min(5,(y-c.p.y)*9):0;c.p.y+=(y-c.p.y)*Math.min(1,dt*18)}
  if(!c.air){c.pitch+=(c.tp-c.pitch)*Math.min(1,dt*9);c.roll+=(c.tr-c.roll+turn*c.v*.004)*Math.min(1,dt*9)}
  c.near.position.y=0;c.near.rotation.set(clamp(a*.0022,-.035,.035)*(go.f?1:0),0,clamp(turn*c.v*.006,-.05,.05));
  bump(c,1.1,1.15,.82);
  c.spin-=c.v*dt/.36;for(const w of c.wheels){w.w.rotation.x=w.x<0?-c.spin:c.spin;w.g.rotation.y=w.z<0?c.steer:0}
  if(on&&Math.abs(c.v)>6&&!c.air&&!r&&Math.random()<dt*22)puff(t1.set(c.p.x+s*1.6+(Math.random()-.5)*1.6*k,c.p.y+.25,c.p.z+k*1.6),v3((Math.random()-.5),.7,(Math.random()-.5)),1.1,2.6,0xa8977a)}
function bump(c,len,up,rad,face=.7){for(let i=0;i<3;i++){const s=Math.sin(c.yaw)*len,k=Math.cos(c.yaw)*len;cc.start.set(c.p.x+s,c.p.y+up,c.p.z+k);cc.end.set(c.p.x-s,c.p.y+up,c.p.z-k);cc.radius=rad;let hit=false;
   W.touch(cc,(n,d)=>{if(d<.004)return;if(c.kind==='pickup'){if(n.y>face)return;const l=Math.hypot(n.x,n.z)||1;c.p.x+=n.x/l*d;c.p.z+=n.z/l*d;const f=(-Math.sin(c.yaw)*n.x-Math.cos(c.yaw)*n.z)/l,b=Math.abs(c.v*f);if(b>9)wreck(c,(b-8)*9);if(b>4&&c===ride){if(b>15)BR.hurt((b-13)*5,'Accident de pick-up');shake=Math.min(.2,b*.012);play('pas1',Math.min(1,b*.06),.45)}c.v*=1-Math.min(1,Math.abs(f))*.55;hit=true}
     else{c.p.addScaledVector(n,d);const w=c.vel.dot(n);if(w<0){c.vel.addScaledVector(n,-w*1.25);if(w<-5)wreck(c,(-w-4)*26);if(w<-4&&c===ride){if(w<-9)BR.hurt((-w-7)*7,'Accident d’hélicoptère');shake=.12;play('pas1',.7,.5)}}hit=true}},c.e);if(!hit)break}}
function fly(c,dt,on){const go=on?axis():{f:0,s:0};c.rpm=clamp(c.rpm+(on?dt/2.4:-dt/5),0,1);const up=on?(keys.Space||pad.jump?1:0)-(keys.KeyC||keys.ControlLeft||pad.low?1:0):0,s=Math.sin(c.yaw),k=Math.cos(c.yaw),lift=c.rpm>.95;
  const g=W.under(c.p.x,c.p.y+.6,c.p.z,60,c.e),land=c.p.y-g<.06;
  if(on&&lift){let d=yaw-c.yaw;d=Math.atan2(Math.sin(d),Math.cos(d));if(!land)c.yaw+=clamp(d,-1,1)*Math.min(1,dt*2.4);const ax=-s*go.f*13+k*go.s*9,az=-k*go.f*13-s*go.s*9;if(!land||up>0){c.vel.x+=ax*dt;c.vel.z+=az*dt}c.vel.y+=((up?up*(up>0?9:8):0)-c.vel.y)*Math.min(1,dt*1.8);if(c.p.y>150)c.vel.y=Math.min(c.vel.y,(165-c.p.y)*.3)}
  else if(!land)c.vel.y=Math.max(-7,c.vel.y-6*dt);
  const l=Math.exp(-dt*(land?5:.42));c.vel.x*=l;c.vel.z*=l;c.p.addScaledVector(c.vel,dt);
  const sea=Math.max(g,-.2);if(c.p.y<sea){if(c.vel.y<-7)wreck(c,(-c.vel.y-6)*45);if(c.vel.y<-5&&on){shake=.12;if(c.vel.y<-8.5)BR.hurt((-c.vel.y-7)*8,'Accident d’hélicoptère')}c.p.y=sea;c.vel.y=Math.max(0,c.vel.y)}
  const vf=-s*c.vel.x-k*c.vel.z,vs=k*c.vel.x-s*c.vel.z;c.pitch+=((land?0:-clamp(go.f*.20+vf*.006,-.34,.34))-c.pitch)*Math.min(1,dt*2.6);c.roll+=((land?0:-clamp(go.s*.24+vs*.007,-.4,.4))-c.roll)*Math.min(1,dt*2.6);
  bump(c,2.6,1.75,1.3);c.spin+=dt*c.rpm*31;c.rotor.rotation.y=c.spin;c.tail.rotation.x=c.spin*2.3;
  if(c.rpm>.5&&c.p.y-g<9&&Math.random()<dt*26){const a=Math.random()*6.28,q=2+Math.random()*3;puff(t1.set(c.p.x+Math.cos(a)*q,Math.max(0,g)+.2,c.p.z+Math.sin(a)*q),v3(Math.cos(a)*7,.8,Math.sin(a)*7),.9,3.4,g<0?0xdfe7ea:0xa8977a)}}

// ---------- Player ----------
const back={x:0,y:0};let mode='sol',ride=null,climb=null,zip=null,shake=0;const R=.28,TALL=1.8,body=new Capsule(v3(0,20,0),v3(0,21.2,0),R),speed=v3();
let yaw=0,pitch=.02,ground=false,tall=TALL,aim=0,reload=0,wait=0,kick=0,bob=0,run=0,foot=0,eyeFix=0,light=0,recoil=0,arm=ARMS[0],swap=0,bolt=0,turnX=0,turnY=0,dist=7,wet=false;
const keys={},pad={f:0,s:0,fire:0,aim:0,jump:0,low:0,run:0},on=()=>phone?playing||cz.free:document.pointerLockElement===gl.domElement||cz.free;let playing=false;
const axis=()=>{let f=(keys.KeyW||keys.ArrowUp?1:0)-(keys.KeyS||keys.ArrowDown?1:0),s=(keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0);const l=Math.hypot(f,s);if(l>1){f/=l;s/=l}return{f:clamp(f+pad.f,-1,1),s:clamp(s+pad.s,-1,1)}};
const setBody=(x,y,z)=>{body.start.set(x,y+R,z);body.end.set(x,y+tall-R,z)};
/** Holding or switching, as the player prefers. */
const flips={M2:'basVise',KeyC:'basAccroupi',ShiftLeft:'basCourt'},down=new Set;
function push(raw){const c=MENU.way(raw);if(!c||down.has(raw))return;down.add(raw);if(opt[flips[c]]){if(on())keys[c]=keys[c]?0:1}else keys[c]=1;if(on()&&c[0]!=='M')press(c)}
function lift(raw){down.delete(raw);const c=MENU.way(raw);if(c&&!opt[flips[c]])keys[c]=0}
addEventListener('keydown',e=>{if(/INPUT|TEXTAREA/.test(e.target.tagName))return;if(!/^F\d|Escape/.test(e.code))e.preventDefault();if(!e.repeat)push(e.code)});addEventListener('keyup',e=>lift(e.code));addEventListener('blur',()=>{down.clear();for(const k in keys)keys[k]=0});
// ---------- Gamepad ----------
let padWas=[],padIn=false;const PADS=[['Space'],['KeyC'],['KeyR'],['wheel'],['KeyG'],['Digit3'],['M2'],['M0'],['KeyM'],['pause'],['ShiftLeft'],['KeyE'],['Digit4'],['KeyC'],['Digit1'],['Digit2']];
function buzz(a,b,t){if(padIn&&opt.padVibre)pads()?.vibrationActuator?.playEffect?.('dual-rumble',{duration:t,strongMagnitude:a,weakMagnitude:b}).catch(()=>{})}
const pads=()=>opt.manette?[...(navigator.getGamepads?.()??[])].find(g=>g?.connected&&g.mapping==='standard'):null;
function padTick(dt){if(phone)return;const g=pads();if(!g){if(padIn){pad.f=pad.s=pad.fire=pad.aim=pad.jump=pad.run=0;padIn=false}return}const z=(x,y)=>{const l=Math.hypot(x,y),d=opt.padMort;if(l<=d)return[0,0];const k=Math.min(1,(l-d)/(1-d))/l;return[x*k,y*k]},[x,y]=z(g.axes[0],g.axes[1]),[u,v]=z(g.axes[2],g.axes[3]);if(x||y||u||v||g.buttons.some(b=>b.pressed))padIn=true;if(!padIn)return;if(!on()){const p=g.buttons[9]?.pressed;if(p&&!padWas[9]&&started)$('menu').querySelector('[data-go=""]')?.click();padWas=g.buttons.map(b=>b.pressed);return}
  pad.f=-y;pad.s=x;if(u||v){const k=dt*1150*opt.padSens;look(u*Math.abs(u)*k,v*Math.abs(v)*k*.7)}pad.fire=g.buttons[7].value>.35?1:0;pad.aim=g.buttons[6].value>.3?1:0;pad.jump=g.buttons[0].pressed?1:0;if(g.buttons[10].pressed)pad.run=1;if(y>-.5)pad.run=0;
  g.buttons.forEach((b,i)=>{if(!b.pressed||padWas[i])return;const k=PADS[i]?.[0];if(k==='Space')press('Space');else if(k==='KeyC')pad.low=pad.low?0:1;else if(k==='KeyR'){if(offer())use();else doReload()}else if(k==='wheel'){BR.G.on?BR.other():take((ARMS.indexOf(arm)+1)%ARMS.length)}else if(k==='pause')document.exitPointerLock();else if(k&&k[0]!=='M'&&k!=='ShiftLeft')press(k)});padWas=g.buttons.map(b=>b.pressed)}
function press(c){if(BR.press(c))return;if(c==='KeyR')doReload();if(c==='KeyP')setQuality((quality+1)%3);if(c==='KeyT')board();if(c==='KeyM'){big=!big;$('carte').className=big?'grande':''}if(c==='KeyE'||c==='KeyF')use();if(/^Digit[1-9]$/.test(c)&&!BR.G.on&&ARMS[+c[5]-1])take(+c[5]-1);
  if(c==='Space'){if(mode==='spec')next();else if(mode==='avion')leap();else if(mode==='chute')open()}}
const look=(x,y)=>{const z=arm.scope?arm.scope>=8?opt.x8:opt.x4:opt.vise,k=.0021*(1-.0125*Math.max(0,75-camera.fov))*opt.sens*(1+(z-1)*aim);yaw-=x*k;pitch=clamp(pitch-y*k*(opt.invY?-1:1),-1.5,1.5)};
addEventListener('mousemove',e=>{if(on()&&!phone)look(e.movementX,e.movementY)});
addEventListener('mousedown',e=>{if(on())push('M'+e.button)});addEventListener('mouseup',e=>lift('M'+e.button));addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('wheel',e=>{if(!on())return;if(ride)dist=clamp(dist+Math.sign(e.deltaY),4,14);else if(BR.G.on)BR.other();else take((ARMS.indexOf(arm)+(e.deltaY>0?1:ARMS.length-1))%ARMS.length)});
function begin(m,g=MENU.classe[0]){sound();if(m)$('menu').blur();if(phone){playing=true;show(true);document.documentElement.requestFullscreen?.().then(()=>screen.orientation?.lock?.('landscape').catch(()=>{}),()=>{})}else grabMouse();if(m){watched=null;paused=false}if(m==='sol'){BR.stop();arm=ARMS[g];land()}else if(m==='survie'){BR.stop();arm=ARMS[0];land(...START[Math.random()*START.length|0]);BR.begin(false,true)}else if(m){BR.stop();board();BR.begin(m==='duo')}}
const START=[[30,-61,3.1],[60,-24,1],[-184,146,0],[200,186,2]];
let started=false;
/** After Escape the browser refuses the mouse for about a second: keep asking until it gives it back. */
let paused=false,asking=0;
function grabMouse(){const id=++asking,end=performance.now()+4000,again=()=>{if(id===asking&&!on()&&performance.now()<end)setTimeout(ask,120);else if(!on())MENU.wait(false)};MENU.wait(true);const ask=()=>{if(id!==asking||on())return;let q;try{q=gl.domElement.requestPointerLock()}catch{}if(q?.then)q.then(()=>MENU.wait(false),again);else setTimeout(again,200)};ask()}
addEventListener('beforeunload',e=>{if(started&&!cz.free){e.preventDefault();e.returnValue=''}});
function show(p){if(p)V.rest();$('menu').style.display=p?'none':'block';$('ath').style.display=p?'block':'none';if(phone)$('tactile').style.display=p?'block':'none';if(p){started=true;paused=false}else{paused=started;for(const k in keys)keys[k]=0;MENU.pause(started)}}
document.addEventListener('pointerlockchange',()=>{if(!phone)show(on())});
const plane={o:new T.Group,p:v3(),d:v3(),t:0};plane.o.add(W.single('avion'));plane.props=[-7.862,-3.925,3.796,7.733].map(x=>{const h=W.single('helice');h.position.set(x,-1.115,-3.08);plane.o.add(h);return h});scene.add(plane.o);plane.o.visible=false;
function board(){leave();const a=Math.random()*6.283,o=(Math.random()-.5)*220;plane.d.set(Math.cos(a),0,Math.sin(a));plane.p.set(-plane.d.x*520-plane.d.z*o,165,-plane.d.z*520+plane.d.x*o);plane.o.visible=true;plane.o.rotation.y=Math.atan2(-plane.d.x,-plane.d.z);mode='avion';yaw=plane.o.rotation.y;pitch=-.25;speed.set(0,0,0);climb=zip=null;reload=0}
function leap(){if(mode!=='avion')return;setBody(plane.p.x,plane.p.y-5,plane.p.z);speed.copy(plane.d).multiplyScalar(30);mode='chute';play('pas1',.4)}
function open(){mode='voile';speed.y=Math.max(speed.y,-14);play('recharge',.5,.6)}
function land(x=30,z=-61,a=3.1){leave();mode='sol';plane.o.visible=false;tall=TALL;setBody(x,W.under(x,W.terrain(x,z)+1.5,z)+.02,z);speed.set(0,0,0);yaw=a;pitch=.02}
function take(i){if(ARMS[i]===arm||mode!=='sol')return;arm=ARMS[i];reload=0;bolt=0;swap=1;play('recharge0',.35,1.3)}
// ---------- The others ----------
const canopyG=(()=>{const g=new T.BufferGeometry,P=[],C=[],X=[],n=10,m=4;for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const a=(i/n-.5)*2.1,b=(j/m-.5)*2.9;P.push(Math.sin(a)*4.6,5.1+Math.cos(a)*2.3-2.3-.10*b*b,b*(1-.12*a*a));C.push(...(i>>1)%2?[.14,.17,.09]:[.25,.27,.16])}for(let i=0;i<n;i++)for(let j=0;j<m;j++){const k=i*(m+1)+j;X.push(k,k+1,k+m+1,k+1,k+m+2,k+m+1)}for(const i of[0,3,7,10])for(const j of[0,m]){const k=(i*(m+1)+j)*3,q=P.length/3,s=i<5?-.25:.25;P.push(s,1.5,0,s+.02,1.5,0,P[k],P[k+1],P[k+2]);C.push(...Array(9).fill(.05));X.push(q,q+1,q+2)}g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(X);g.computeVertexNormals();return g})();
function tracing(a,b,cal){const s=shots[shotAt++%shots.length];s.a.copy(a);s.d.copy(b).sub(a);s.L=s.d.length()+30;s.d.normalize();s.s=1;s.t=1.4;s.w=1;s.c=cal;puff(a,v3(0,.3,0),.06,1.1,0xffb050,1)}
let whizT=0;
const AI=brains({W,PP,scene,phone,body,DAMAGE,ARMS:BOTS,camera,canopy:canopyG,tracer:tracing,sound:at,whiz(a){if(performance.now()-whizT<90)return;whizT=performance.now();play('herbe'+(Math.random()*2|0),.3,3);if(Math.random()<.4){t2.set(body.start.x+(Math.random()-.5)*2,W.floor(body.start.x,body.start.z,body.start.y),body.start.z+(Math.random()-.5)*2);puff(t2,v3(0,1.2,0),.5,1,0x8d7b5d)}},hurt:(d,a)=>{if(ride){const c=ride;wreck(c,d*1.8,a);if(!ride)return;d*=.5}BR.hurt(d,'Éliminé par '+a.name,false,a)},fallen:(a,b,h)=>BR.fallen(a,b,h),zone:()=>BR.G,get mode(){return BR.G.survie?'survie':'br'},
  me:()=>{const p=ride?ride.p:body.start,s=ride?ride.kind==='helico'?ride.vel:t3.set(-Math.sin(ride.yaw)*ride.v,0,-Math.cos(ride.yaw)*ride.v):speed;return{x:p.x,y:ride?p.y:p.y-R,z:p.z,yaw,eye:ride?1.4:tall-.15,vx:s.x,vz:s.z,alive:BR.G.on&&!BR.G.dead&&/^(sol|pickup|helico|tyro|missile)$/.test(mode)}}});
// ---------- Watching the others after death ----------
let watched=null,watchT=0;
function next(o=1){const L=AI.actors.filter(a=>a.alive&&!a.hidden&&a.team!=='z');if(!L.length){watched=null;return}const i=L.indexOf(watched);watched=L[(i+o+L.length)%L.length];watchT=0;yaw=watched.yaw;pitch=-.12}
function follow(dt){if(mode!=='spec')return;if(!watched||!watched.alive){watchT+=dt;if(watchT>1.4||!watched){const k=watched?.killer;watched=k?.alive&&!k.hidden?k:null;if(!watched)next();else{watchT=0;yaw=watched.yaw}}}if(watched)setBody(watched.x,watched.y,watched.z)}
// ---------- The train ----------
let stand=null,standT=0,crushed=0;
const horn=p=>{const v=.5/(1+p.distanceTo(camera.position)*.022);for(const f of[277,330,415,554])tone(f,v*.5,1.7);setTimeout(()=>{for(const f of[277,330,415,554])tone(f,v*.5,.9)},900)};
const TR=railway({W,scene,blob:blobT,horn,bell:p=>tone(1180,.16/(1+p.distanceTo(camera.position)*.06),.5)});
TR.start=c=>BR.trainLoot(c);
/** The train takes along whoever stands on it, and throws aside whoever is in front of it. */
function train(d){TR.move(d);crushed-=d;if(mode!=='sol'){stand=null;return}
  if(stand){const m=TR.carry(stand,body.start);if(m){m.y=ground||m.y>0?m.y:0;body.translate(m);if(climb){climb.a.add(m);climb.b.add(m)}const q=stand.car;yaw+=q.yaw-q.was.yaw}else stand=null;if(!ground&&(standT+=d)>2.5)stand=null}
  if(TR.deep(body.start)&&stand){const p=TR.beside(body.start);stand=null;setBody(p.x,W.under(p.x,p.y+2,p.z,6)+.05,p.z);speed.set(0,0,0);const e=$('noir');e.style.transition='none';e.style.opacity=1;requestAnimationFrame(()=>{e.style.transition='opacity 1.2s';e.style.opacity=0});BR.log('Le train entre dans le tunnel : tu as sauté à temps')}}
const LIFE=life(scene,W,phone,puff);
// ---------- Rules ----------
const V=await showcase({gl,W,scene,phone});
/** A setting has just changed. */
function applied(o,k){if(loops.vol){loops.vol.gain.value=o.son;loops.sfx.gain.value=o.effets;loops.amb.gain.value=o.ambiance}const all=k==='tout';for(const[a,b]of[['net','nettete'],['con','contraste'],['sat','couleurs'],['gra','grain']])finish.uniforms[a].value=o[b];if(all||/^(echelle|lisse|loin|herbe)$/.test(k))setQuality(quality);
  if(all||k==='ombres'){const s=Math.min(phone?4096:[2048,4096,8192][o.ombres],gl.capabilities.maxTextureSize);if(sun.shadow.mapSize.x!==s){sun.shadow.mapSize.set(s,s);sun.shadow.map?.dispose();sun.shadow.map=null;stale=true}}}
let stale=false;const click=(f,v=.05,d=.03)=>{sound();tone(f,v*opt.menuson,d)};
const MENU=menus({C,V,credits:CREDITS,fit:(a,s)=>GUNS.fitOut(a,s),paint:(a,k)=>{dress(a.o,k);ready(a.o)},arm:()=>arm,apply:applied,tic:()=>click(1450),ding:()=>{click(880,.12,.12);setTimeout(()=>click(1320,.12,.25),90)},$,F,ARMS,DAMAGE,phone,begin,started:()=>started,state:()=>({br:BR.G.on,survie:BR.G.survie,spec:mode==='spec',alive:AI.alive()}),quit:()=>quit(),log:t=>BR.log(t),quality:q=>{if(q===undefined)return quality;setQuality(q)},});
const place=v3(),BR=rules({train:()=>TR.cars,AI,PP,boom,toss,launch,growl,drum,tracer:tracing,sound:at,shake:k=>shake=Math.max(shake,k),event:(k,n,x)=>MENU.event(k,n,x),W,scene,camera,ARMS,NONE,body,targets,play,tone,puff,phone,$,get mode(){return mode},get yaw(){return yaw},leave:()=>leave(),lower(){swap=Math.max(swap,.85)},
  fit:(a,set)=>GUNS.fitOut(a,set),arm(a){arm=a;reload=0;bolt=0;swap=1},where:()=>ride?ride.p:mode==='avion'?plane.p:place.copy(body.start),
  fallen(y){mode='mort';climb=zip=null;speed.set(0,0,0);tall=TALL;if(body.start.y-R>y)setBody(body.start.x,Math.max(y,-1),body.start.z);plane.o.visible=false},
  stand(x,y,z,a){leave();mode='sol';climb=zip=null;tall=TALL;plane.o.visible=false;setBody(x,y+.02,z);speed.set(0,0,0);yaw=a;pitch=0},
  sky(x,y,z){leave();climb=zip=null;tall=TALL;setBody(x,y,z);speed.set(0,-6,0);mode='chute';pitch=-.6},
  out(r){leave();climb=zip=null;mode='spec';watched=r.by?.alive?r.by:null;watchT=0;if(!watched)next();else{yaw=watched.yaw;pitch=-.12}big=false;$('carte').className='';document.body.classList.add('spec');MENU.dead(r);if(phone){playing=false;show(false)}else if(document.pointerLockElement)document.exitPointerLock();else show(false)},
  end(t){watched=null;document.body.classList.remove('spec');asking++;if(mode==='missile'){rocket.o.visible=false;$('missile').style.display='none'}mode='menu';leave();climb=zip=null;plane.o.visible=false;arm=ARMS[0];started=false;playing=false;for(const k in keys)keys[k]=0;Object.assign(pad,{f:0,s:0,fire:0,aim:0,jump:0,low:0,run:0});MENU.result(t);if(document.pointerLockElement)document.exitPointerLock();show(false)}});
/** Leaves for good: only from the button of the pause. */
function quit(){if(BR.G.on)BR.quit();else{mode='menu';leave();climb=zip=null;plane.o.visible=false;started=paused=playing=false;show(false)}}
function doReload(){if(mode==='sol'&&!arm.none&&reload<=0&&arm.ammo<arm.size){if(BR.reserve(arm)<=0){tone(900,.05,.05);return}reload=arm.load;play(arm.shell?'recharge0':'recharge',.6,arm.shell?1.2:1.9/arm.load)}}
/** What the key E would do here. */
function offer(){if(ride)return{t:'Descendre',f:leave};if(mode==='tyro')return{t:'Lâcher',f:()=>{mode='sol';zip=null}};if(mode!=='sol')return null;const r=BR.offer();if(r)return r;const p=body.start;for(let i=0;i<W.cranes.length;i++){const a=W.cranes[i];if(p.distanceTo(a.hook)<3.4)return{t:'Tyrolienne',f:()=>{zip={from:i,s:0,v:3};mode='tyro';play('recharge0',.5)}};const d=Math.hypot(p.x-a.lift.x,p.z-a.lift.z);if(d<2.3&&Math.abs(p.y-R-a.lift.y)<2.6)return{t:'Monter à la corde',f:()=>{zip={lift:a,s:0,v:2,up:1};mode='tyro';play('recharge0',.5)}};if(Math.hypot(p.x-a.up.x,p.z-a.up.z)<1.7&&Math.abs(p.y-R-a.up.y)<1.2)return{t:'Descendre à la corde',f:()=>{zip={lift:a,s:a.h,v:2,up:-1};mode='tyro';play('recharge0',.5)}}}
  let b=null,d=3.6;for(const c of cars){if(c.dead)continue;const e=Math.hypot(c.p.x-p.x,c.p.z-p.z)-(c.kind==='helico'?1.8:0);if(e<d&&Math.abs(c.p.y-p.y)<2.5){d=e;b=c}}return b&&{t:b.kind==='pickup'?'Conduire le pick-up':'Piloter l’hélicoptère',f:()=>{ride=b;mode=b.kind;yaw=b.yaw;pitch=-.16;reload=0;play('pas2',.4)}}}
function use(){offer()?.f()}
function leave(){if(mode==='missile'){rocket.o.visible=false;$('missile').style.display='none';mode='sol';yaw=rocket.yaw;pitch=0}if(!ride)return;const c=ride;ride=null;const h=c.kind==='helico'&&c.p.y-W.under(c.p.x,c.p.y+.6,c.p.z,300,c.e)>3;tall=TALL;let ok=false;
  for(const[x,z]of c.kind==='helico'?[[-2.3,-1.6],[2.3,-1.6],[-2.6,-3.2],[2.6,-3.2],[0,-6.4],[0,0]]:[[-1.9,-.2],[1.9,-.2],[-2.1,1.4],[2.1,1.4],[0,-3.6],[0,3.8],[0,0]]){const X=c.p.x+x*Math.cos(c.yaw)+z*Math.sin(c.yaw),Z=c.p.z-x*Math.sin(c.yaw)+z*Math.cos(c.yaw),y=h?c.p.y:x||z?W.under(X,c.p.y+1.4,Z,4,c.e):c.p.y+3;setBody(X,y+.05,Z);if(!W.touch(new Capsule(body.start.clone(),body.end.clone(),R-.04))){ok=true;break}}
  speed.copy(c.kind==='helico'?c.vel:v3());mode=h?'chute':'sol';if(c.kind==='pickup')c.v*=.4}
const ray=new T.Ray,caster=new T.Raycaster;
/** The dull cough of a silencer: made here. */
function cough(v,big){if(!audio)return;const t=audio.currentTime,s=audio.createBufferSource(),f=audio.createBiquadFilter(),g=audio.createGain();s.buffer=noise;s.playbackRate.value=.9+Math.random()*.2;f.type='bandpass';f.Q.value=.8;f.frequency.setValueAtTime(big?1300:1900,t);f.frequency.exponentialRampToValueAtTime(320,t+.09);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+(big?.17:.11));s.connect(f).connect(g).connect(master);s.start(t,Math.random());s.stop(t+.2);tone(big?120:165,v*.35,.06);setTimeout(()=>tone(2600,v*.05,.03),35)}
function number(p,n,head){const q=t2.copy(p).project(camera);if(q.z>1)return;const e=document.createElement('div');e.className='degat'+(head?' t':'');e.textContent=Math.round(n);e.style.left=(q.x*.5+.5)*100+'%';e.style.top=(.5-q.y*.5)*100+'%';$('ath').append(e);setTimeout(()=>e.remove(),700)}
function shoot(){const a=arm;if(a.none)return;if(a.ammo<=0){doReload();return}a.ammo--;C.a.stats.tirs++;buzz(.35,.2,60);a.turn=(a.turn??0)+1;wait=a.wait;kick=1;recoil=Math.min(1,recoil+.12);if(a.quiet)cough(a.cal==='9'?.30:.42,a.cal!=='9');else play(a.snd,a.hand2||a.shot?.9:.7,a.rate??1);flash.visible=true;flash.rotation.z=Math.random()*6;flash.scale.setScalar(a.quiet?.22:a.shot||a.hand2?1.5:a.n==='TK-50'||a.six?1.35:1);
  if(a.hand2||a.pump)bolt=a.wait;else if(!a.dr)eject();const up=a.up*(1-.35*aim),sway=(Math.random()-.45)*a.wob*1.6;pitch=Math.min(1.5,pitch+up);yaw+=sway;back.y+=up*.42;back.x+=sway*.35;
  const wide=(1-aim)*a.wide+Math.hypot(speed.x,speed.z)*.0016*(1-.6*aim),N=a.shot??1;if(!a.quiet)AI.player.noise=1.5;$('touche').style.color='#fff';hands.updateWorldMatrix(true,false);
  for(let i=0;i<N;i++){const w=wide+(a.spread??0)*(1-.35*aim),q=Math.random()*6.283,m=N>1?w*Math.sqrt((i+Math.random())/N):0;ray.origin.copy(camera.position);if(N>1)ray.direction.set(Math.cos(q)*m,Math.sin(q)*m,-1);else ray.direction.set((Math.random()-.5)*w*2,(Math.random()-.5)*w*2,-1);ray.direction.normalize().applyQuaternion(camera.quaternion);bullet(a,i,N)}}
/** Damage at a distance: full up to a point, then less and less. */
const reach=(a,d)=>{const near=(a.shot?8:a.cal==='9'?18:a.hand2?200:38)*a.range,long=(a.shot?22:a.cal==='9'?55:160)*a.range;return 1-clamp((d-near)/long,0,a.shot?.88:a.cal==='9'?.6:.45)};
function bullet(a,i,N){
  const hit=W.shot(ray,900),far=hit?hit.distance:900;caster.ray.copy(ray);caster.far=far;
  if(i%3===0){const s=shots[shotAt++%shots.length];s.a.set(0,a.tip[1],-a.tip[0]).applyMatrix4(hands.matrixWorld);t1.copy(ray.origin).addScaledVector(ray.direction,Math.min(far,400));s.d.copy(t1).sub(s.a);s.L=s.d.length();s.d.normalize();s.s=2;s.t=2;s.c=a.cal;s.w=a.trace?2.4:a.quiet?.45:1}
  const mark=(c,o=1)=>{$('touche').style.opacity=o*opt.marque;$('touche').style.color=c};
  const who=AI.hit(ray,far);if(who){t1.copy(ray.origin).addScaledVector(ray.direction,who.d);blood(t1,ray.direction);const sniper=a.hand2,high=(t1.y-who.a.y)/(1.8*who.a.size),chest=high>.56&&aim>.75,man=who.a.team!=='z';
    // Head: twice the damage. Sniper: head or well aimed chest kills a man, anywhere else takes 80 % of a life.
    const dm=sniper?who.head?man?9999:460:chest?man?9999:230:man?80:130:DAMAGE[a.n]*(who.head?a.shot?1.3:2:1)*reach(a,who.d)*(who.a.armor>0?a.pierce:a.flesh);if(!i)hits++;AI.damage(who.a,dm*BR.power(a.lv),AI.player,who.head);if(!i)C.a.stats.touches++;if(opt.degats)number(t1,Math.min(dm*BR.power(a.lv),999),who.head);if(i%3===0)who.head?(tone(2350,.2,.3),tone(3500,.1,.3)):ping();mark(!who.a.alive?'#ff3b2b':who.head?'#ffd34d':'#fff');return}
  const sk=BR.G.survie&&BR.SV.shot(ray,far);if(sk){BR.SV.hurtHeli(sk.h,DAMAGE[a.n]*a.pierce*BR.power(a.lv));hits++;ping();mark('#fff');t1.copy(ray.origin).addScaledVector(ray.direction,sk.d);puff(t1,v3(0,1,0),.3,.8,0xffc060,1);return}
  for(const t of targets){if(t.down>0)continue;if(t.o.position.distanceTo(ray.origin)<far+2&&caster.intersectObject(t.plate).length){t.down=4;hits++;BR.target(t);ping();mark('#fff');return}}
  if(!hit)return;{const c=hitCar(hit.e);if(c&&!c.dead){wreck(c,(a.hand2?130:DAMAGE[a.n])*a.pierce*BR.power(a.lv),AI.player);if(!i)hits++;tone(520+Math.random()*90,.09,.07);mark('#ffd34d')}}const n=hit.normal;if(n.dot(ray.direction)>0)n.negate();const p=v3().copy(ray.origin).addScaledVector(ray.direction,far).addScaledVector(n,.012);
  if(hit.wet){puff(p,v3(0,2.2,0),.6,1.6,0xe4eef2);return}
  if(!hit.ground&&hit.e&&!W.movers.includes(hit.e)){holes.setMatrixAt(holeAt,M.compose(p,q1.setFromUnitVectors(t2.set(0,0,1),n),t3.setScalar(N>1?.6:1)));holeAt=(holeAt+1)%140;holes.count=Math.max(holes.count,holeAt);holes.instanceMatrix.needsUpdate=true}
  if(N<2||i%2)puff(p,n.clone().multiplyScalar(.9),.5,hit.ground?1.3:.9,hit.ground?0x8d7b5d:0xc4bcae)}
let blocked=false;
function collide(){let any=false;W.touch(body,(n,d,o)=>{any=true;if(n.y>.45){if(o.wagon){stand=o;standT=0}else if(stand&&!o.wagon)stand=null}else if(o.wagon&&o!==stand&&crushed<=0&&n.x*o.dx+n.z*o.dz>.7*Math.hypot(o.dx,o.dz)&&o.dx){crushed=1;{const c=o.car,x=body.start.x-c.p.x,z=body.start.z-c.p.z,k=(Math.cos(c.yaw)*x-Math.sin(c.yaw)*z<0?-1:1)*11;speed.x+=n.x*6+Math.cos(c.yaw)*k;speed.z+=n.z*6-Math.sin(c.yaw)*k}speed.y=4;shake=.2;play('pas1',.9,.5);BR.hurt(65,'Renversé par le train')}if(n.y<.45&&n.y>-.3)blocked=true;if(n.y>.45){ground=true;speed.y=Math.max(0,speed.y);body.translate(t1.set(0,d/Math.max(.45,n.y),0))}else{const w=speed.dot(n);if(w<0)speed.addScaledVector(n,-w);body.translate(t1.copy(n).multiplyScalar(d))}});
  const p=body.start,y=p.y-R,g=W.floor(p.x,p.z,y);if(y<g){const a=W.terrain(p.x-.4,p.z)-W.terrain(p.x+.4,p.z),b=W.terrain(p.x,p.z-.4)-W.terrain(p.x,p.z+.4),steep=Math.hypot(a,b)/.8;body.translate(t1.set(0,g-y,0));speed.y=Math.max(0,speed.y);ground=true;if(y<g-.001)stand=null;if(steep>2.1&&!wet){speed.x+=a*2;speed.z+=b*2}}return any}
const ledge=new Capsule(v3(),v3(),R-.03);
/** In front of a low wall or a window: finds a free place on it, crouched. */
function findLedge(){const c=ledge,fx=-Math.sin(yaw),fz=-Math.cos(yaw),b=body.start,free=(x,y,z,h)=>{c.start.set(x,y+R,z);c.end.set(x,y+h-R,z);return y>W.terrain(x,z)-.05&&!W.touch(c)},f=b.y-R;
  if(free(b.x+fx*.55,f+.12,b.z+fz*.55,1.1))return null;
  const top=TR.cars.some(c=>c.on&&Math.hypot(c.p.x-b.x,c.p.z-b.z)<8.5)?2.45:2.05;for(let h=.35;h<top;h+=.085)for(const d of[.6,.75])if(free(b.x+fx*d,f+h,b.z+fz*d,1.15)&&free(b.x,f+h,b.z,1.15)){let way=true;for(let s=.1;s<d;s+=.1)way&&=free(b.x+fx*s,f+h,b.z+fz*s,1.15);if(!way)continue;const e=[.1,.2,.3].every(s=>free(b.x+fx*(d+s),f+h,b.z+fz*(d+s),1.15))?d+.3:d;return{t:0,a:b.clone(),b:v3(b.x+fx*e,f+h+R,b.z+fz*e)}}
  return null}
/** Rocks, kerbs, roots: anything lower than the knee is climbed without a jump. */
function stepUp(x,z){const l=Math.hypot(x,z),c=ledge,b=body.start,f=b.y-R,free=(X,y,Z)=>{c.start.set(X,y+R,Z);c.end.set(X,y+tall-R,Z);return y>W.terrain(X,Z)-.05&&!W.touch(c)};x/=l;z/=l;for(let h=.09;h<.62;h+=.075)if(free(b.x,f+h,b.z)&&free(b.x+x*.16,f+h,b.z+z*.16)&&free(b.x+x*.32,f+h,b.z+z*.32)){body.translate(t1.set(x*.05,h,z*.05));speed.y=0;ground=true;return true}return false}
function walk(dt){
  if(climb){climb.t+=dt/.34;const k=Math.min(1,climb.t),up=Math.min(1,k*1.8),go=Math.max(0,(k-.35)/.65);tall=Math.max(1.15,tall-dt*5);setBody(climb.a.x+(climb.b.x-climb.a.x)*go,climb.a.y+(climb.b.y-climb.a.y)*up-R,climb.a.z+(climb.b.z-climb.a.z)*go);speed.set(0,0,0);if(k>=1){climb=null;ground=true}return}
  const low=keys.KeyC||pad.low,want=low?1.15:TALL,p=body.start;
  if(want<tall)tall=Math.max(want,tall-dt*5);else if(want>tall){ledge.start.set(p.x,p.y+.05,p.z);ledge.end.set(p.x,p.y+want-2*R,p.z);if(!W.touch(ledge))tall=Math.min(want,tall+dt*5)}
  body.end.set(p.x,p.y+tall-2*R,p.z);
  const{f,s}=axis(),jump=keys.Space||pad.jump,y0=p.y-R;wet=y0<-1.15&&W.floor(p.x,p.z,y0)<-1.2;
  const fast=(keys.ShiftLeft||keys.ShiftRight||pad.run)&&f>.3&&!low&&aim<.3&&!keys.M0&&!pad.fire&&!wet;run+=((fast?1:0)-run)*Math.min(1,dt*9);
  const v=(wet?3.2:low?3.1:fast?8.4:5.7-2*aim)*(arm.none?1.04:.90+.12*arm.mob),c=Math.cos(yaw),n=Math.sin(yaw),wx=(-n*f+c*s)*v,wz=(-c*f-n*s)*v,k=1-Math.exp(-dt*(ground?18:wet?4:3));
  speed.x+=(wx-speed.x)*k;speed.z+=(wz-speed.z)*k;
  if((ground||wet)&&jump&&f>.2&&(climb=findLedge())){play('pas2',.3);const q=climb.b,c=TR.cars.find(c=>{const x=q.x-c.p.x,z=q.z-c.p.z;return c.on&&Math.abs(Math.cos(c.yaw)*x-Math.sin(c.yaw)*z)<2&&Math.abs(Math.sin(c.yaw)*x+Math.cos(c.yaw)*z)<c.h&&q.y>c.p.y+1});if(c){stand=c.e;standT=0}return}
  if(ground&&jump&&!wet){speed.y=5.4;ground=false;play('pas1',.3)}
  const was=ground,b0=p.y,drop=speed.y;if(wet){speed.y+=((-1.28-y0)*6-speed.y*3)*dt*3}else speed.y-=16*dt;ground=false;blocked=false;const X0=p.x,Z0=p.z;body.translate(t1.copy(speed).multiplyScalar(dt));for(let i=0;i<3;i++)if(!collide())break;if(blocked&&was&&!wet&&Math.hypot(wx,wz)>1&&Math.hypot(p.x-X0,p.z-Z0)<Math.hypot(wx,wz)*dt*.55)stepUp(wx,wz);
  if(!was&&ground&&drop<-11)BR.hurt((-drop-10)*9,'Chute trop haute',true);
  // Keep the feet on stairs and slopes on the way down.
  if(was&&!ground&&speed.y<=0&&!wet){const g=W.under(p.x,p.y,p.z,R+.4),d=p.y-R-g;if(d>0&&d<.36){body.translate(t1.set(0,-d,0));ground=true;speed.y=0}}
  eyeFix+=(p.y-b0)*(was&&ground?1:0);eyeFix*=Math.exp(-dt*14);eyeFix=clamp(eyeFix,-.3,.3);
  const go=Math.hypot(speed.x,speed.z);if(ground&&go>1){foot+=go*dt;bob+=go*dt*1.5;if(foot>(fast?2.7:2)){foot=0;const e=W.floor(p.x,p.z,p.y),soil=Math.abs(p.y-R-W.terrain(p.x,p.z))<.03;play(soil?'herbe'+(Math.random()*2|0):'pas'+(Math.random()*4|0),fast?.3:.17)}}}
function fall(dt){const p=body.start,veil=mode==='voile',{f,s}=axis(),c=Math.cos(yaw),n=Math.sin(yaw);tall=TALL;
  if(!veil){const dive=clamp(-pitch,0,1.2)/1.2,vy=-34-24*dive*Math.max(0,f),v=26-6*dive;speed.x+=((-n*f+c*s*.7)*v-speed.x)*Math.min(1,dt*1.1);speed.z+=((-c*f-n*s*.7)*v-speed.z)*Math.min(1,dt*1.1);speed.y+=(vy-speed.y)*Math.min(1,dt*1.2)}
  else{const v=10+4*f;speed.x+=(-n*v+c*s*4-speed.x)*Math.min(1,dt*1.5);speed.z+=(-c*v-n*s*4-speed.z)*Math.min(1,dt*1.5);speed.y+=((f>.5?-7:f<-.2?-3.6:-5)-speed.y)*Math.min(1,dt*2)}
  body.translate(t1.copy(speed).multiplyScalar(dt));body.end.set(p.x,p.y+tall-2*R,p.z);const h=p.y-R-Math.max(-1,W.under(p.x,p.y+.5,p.z,60));if(!veil&&h<48)open();
  ground=false;const hit=W.touch(body,(n,d)=>{body.translate(t1.copy(n).multiplyScalar(d));if(n.y>.5)ground=true});const g=W.floor(p.x,p.z,p.y);if(p.y-R<=Math.max(g,-1.2)+.02||ground){if(p.y-R<g)body.translate(t1.set(0,g-p.y+R,0));mode='sol';speed.multiplyScalar(.3);speed.y=0;shake=.06;play('pas1',.6,.7)}}
function slide(dt){if(zip.lift){const a=zip.lift,o=zip.up;zip.v+=(12-zip.v)*Math.min(1,dt*2);zip.s+=o*zip.v*dt;speed.set(0,0,0);tall=TALL;const x=a.lift.x+(a.lift.x-a.up.x)*.0,z=a.lift.z,dx=a.foot.x-a.lift.x,dz=a.foot.z-a.lift.z;setBody(x+dx*.55+(a.lift.x-W.cranesMid(a).x)*.12,a.lift.y+clamp(zip.s,.6,a.h+.3),z+dz*.55+(a.lift.z-W.cranesMid(a).z)*.12);if(o>0&&zip.s>=a.h+.2){setBody(a.up.x,a.up.y,a.up.z);mode='sol';zip=null;play('pas1',.5)}else if(o<0&&zip.s<.8){const m=W.cranesMid(a),q=v3(a.lift.x-m.x,0,a.lift.z-m.z).normalize();const X=a.lift.x+q.x*1.1,Z=a.lift.z+q.z*1.1;setBody(X,W.under(X,a.lift.y+2,Z,5)+.03,Z);mode='sol';zip=null;play('pas1',.5)}return}
  const a=W.cranes[zip.from],b=W.cranes[a.to],L=a.hook.distanceTo(b.hook),down=a.hook.y>b.hook.y;zip.v+=((down?19:15)-zip.v)*Math.min(1,dt*.9);if(L-zip.s<9)zip.v=Math.max(4,zip.v-22*dt);zip.s+=zip.v*dt;const t=clamp(zip.s/L,0,1);a.line.getPoint(zip.from%2?1-t:t,t1);tall=TALL;setBody(t1.x,t1.y-2.25,t1.z);speed.copy(b.hook).sub(a.hook).normalize().multiplyScalar(zip.v);
  if(t>=1){setBody(b.stand.x,b.stand.y,b.stand.z);mode='sol';zip=null;speed.multiplyScalar(.15);speed.y=0;play('pas1',.5)}}
// Canopy of the parachute, hung above the player.
const veil=new T.Group;{const g=new T.BufferGeometry,P=[],C=[],X=[],n=14,m=6;for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const a=(i/n-.5)*2.1,b=(j/m-.5)*2.9,puffy=.16*Math.abs(Math.sin(i/n*Math.PI*7));P.push(Math.sin(a)*4.6,5.1+Math.cos(a)*2.3-2.3+puffy-.10*b*b,b*(1-.12*a*a));const c=Math.floor(i/2)%2?[.14,.17,.09]:[.25,.27,.16];C.push(...c)}for(let i=0;i<n;i++)for(let j=0;j<m;j++){const k=i*(m+1)+j;X.push(k,k+1,k+m+1,k+1,k+m+2,k+m+1)}g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(X);g.computeVertexNormals();veil.add(new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8})));
 const l=[];for(let i=0;i<=n;i+=2)for(const j of[0,m]){const k=(i*(m+1)+j)*3;l.push(P[k],P[k+1],P[k+2],i<n/2?-.28:.28,1.15,0)}const h=new T.BufferGeometry;h.setAttribute('position',new T.Float32BufferAttribute(l,3));veil.add(new T.LineSegments(h,new T.LineBasicMaterial({color:0x22241c})));scene.add(veil);veil.visible=false}

// ---------- Picture ----------
let composer,quality=phone?1:2,slow=0,frames=0,since=performance.now(),fps=0,big=false;
const finish=new ShaderPass({uniforms:{tDiffuse:{value:null},px:{value:new T.Vector2(1/1280,1/720)},net:{value:.35},con:{value:1},sat:{value:1},gra:{value:.5},tt:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform vec2 px;uniform float net,con,sat,gra,tt;void main(){vec3 c=texture2D(tDiffuse,u).rgb;
   if(net>.01){vec3 a=texture2D(tDiffuse,u+vec2(px.x,0.)).rgb,b=texture2D(tDiffuse,u-vec2(px.x,0.)).rgb,d=texture2D(tDiffuse,u+vec2(0.,px.y)).rgb,e=texture2D(tDiffuse,u-vec2(0.,px.y)).rgb,lo=min(c,min(min(a,b),min(d,e))),hi=max(c,max(max(a,b),max(d,e)));vec3 w=sqrt(clamp(min(lo,1.-hi)/max(hi,vec3(1e-3)),0.,1.))*(-.20*net);c=clamp((c+(a+b+d+e)*w)/(1.+4.*w),0.,1.);}
   float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g),c,1.16*sat);c=(c-.5)*1.12*con+.5;c*=mix(vec3(.96,1.,1.04),vec3(1.03,1.,.96),smoothstep(.15,.7,g));vec2 d=(u-.5)*vec2(1.,.9);c*=1.-.45*dot(d,d);c+=(fract(sin(dot(gl_FragCoord.xy+tt,vec2(12.98,78.2)))*43758.5)-.5)*(.004+.026*gra);gl_FragColor=vec4(c,1.);}`});
function setQuality(q){quality=q;const w=innerWidth,h=innerHeight,p=phone?Math.min(devicePixelRatio,2.6)*[.42,.56,.72][q]:Math.min(devicePixelRatio,1.5)*[.65,.85,1][q]*opt.echelle;gl.setPixelRatio(p);gl.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
  W.detail=phone?[{near:30,big:42,inner:20,tree:22,prop:22,cull:.55},{near:36,big:50,inner:24,tree:28,prop:26,cull:.65},{near:44,big:60,inner:28,tree:34,prop:30,cull:.75}][q]:[{near:42,big:60,inner:28,tree:34,prop:30,cull:.7},{near:60,big:80,inner:34,tree:48,prop:42,cull:.9},{near:85,big:115,inner:42,tree:64,prop:56,cull:1.1}][q];{const d={...W.detail};for(const k in d)d[k]*=opt.loin;W.detail=d}
  {const[n,l]=(phone?[[900,26],[1500,30],[2400,36]]:[[3500,44],[9000,60],[17000,76]])[q];W.grass(Math.round(n*opt.herbe),l)}finish.uniforms.px.value.set(1/(w*p),1/(h*p));Object.entries({net:'nettete',con:'contraste',sat:'couleurs',gra:'grain'}).forEach(([k,o])=>finish.uniforms[k].value=opt[o]);
  composer?.dispose();composer=null;if(!phone){const t=new T.WebGLRenderTarget(w*p,h*p,{type:T.HalfFloatType,samples:Math.min(opt.lisse,gl.capabilities.maxSamples)});composer=new EffectComposer(gl,t);composer.setPixelRatio(p);composer.setSize(w,h);composer.addPass(new RenderPass(scene,camera));composer.addPass(new OutputPass);composer.addPass(finish)}$('qualite').textContent=['Rapide','Normale','Belle'][q]}
addEventListener('resize',()=>setQuality(quality));
let map;{map=await picture(bytes('carte.webp'))}const mc=$('carte'),mp=mc.getContext('2d');
function chart(){const S=mc.width=mc.height=big?760:220,x=ride?ride.p.x:mode==='avion'?plane.p.x:body.start.x,z=ride?ride.p.z:mode==='avion'?plane.p.z:body.start.z,k=big?S/1024:.62,u=p=>(p+448.5)*1024/897;mp.save();if(big)mp.scale(k,k);else{mp.beginPath();mp.arc(S/2,S/2,S/2,0,7);mp.clip();mp.fillStyle='#3e5a6e';mp.fillRect(0,0,S,S);mp.translate(S/2,S/2);if(opt.carteN)mp.rotate(yaw);mp.scale(k*1.6,k*1.6);mp.translate(-u(x),-u(z))}mp.drawImage(map,0,0);BR.chart(mp,u,big);
  for(const c of cars){if(c.dead)continue;mp.fillStyle=c.kind==='pickup'?'#ffd34d':'#6fd3ff';mp.beginPath();mp.arc(u(c.p.x),u(c.p.z),big?7:4.5,0,7);mp.fill();mp.strokeStyle='#111';mp.stroke()}
  for(const c of TR.cars)if(c.on){mp.save();mp.translate(u(c.p.x),u(c.p.z));mp.rotate(-c.yaw);mp.fillStyle=c===TR.cars[0]?'#ff3b2b':'#e9e6de';mp.strokeStyle='#111';mp.lineWidth=1;mp.fillRect(-3,-c.h*1.1,6,c.h*2.2);mp.strokeRect(-3,-c.h*1.1,6,c.h*2.2);mp.restore()}
  for(const[X,Y]of W.PL.helis){const a=big?15:11;mp.save();mp.translate(u(X),u(-Y));mp.rotate(big?0:-yaw);mp.fillStyle='rgba(18,58,92,.92)';mp.strokeStyle='#fff';mp.lineWidth=2;mp.beginPath();mp.arc(0,0,a,0,7);mp.fill();mp.stroke();mp.fillStyle='#fff';mp.font=`800 ${a*1.35}px Arial`;mp.textAlign='center';mp.textBaseline='middle';mp.fillText('H',0,1);mp.restore()}
  mp.translate(u(x),u(z));mp.rotate(-yaw);const a=big?2:1.1;mp.scale(a,a);mp.fillStyle='#fff';mp.strokeStyle='#000';mp.beginPath();mp.moveTo(0,-9);mp.lineTo(6,7);mp.lineTo(0,3);mp.lineTo(-6,7);mp.closePath();mp.fill();mp.stroke();mp.restore()}
let offered=null,hud=0;
function draw(dt,now){const e=camera.position,p=body.start;W.temps.value=now/1000%2000;const wide0=opt.champ;let fov=wide0;
  shake*=Math.exp(-dt*7);
  if(mode==='missile'){e.copy(rocket.p).addScaledVector(rocket.d,-6.5);e.x-=Math.sin(yaw)*2.1*Math.max(0,-rocket.d.y);e.z-=Math.cos(yaw)*2.1*Math.max(0,-rocket.d.y);e.y+=1.6;camera.rotation.set(pitch,yaw,0);fov=78;rocket.o.position.copy(rocket.p);rocket.o.rotation.set(pitch,yaw,0,'YXZ')}
  else if(ride||mode==='avion'){const c=ride?.p??plane.p,heli=ride?.kind==='helico',D=mode==='avion'?33:dist+(heli?9:0),up=heli?3.2:mode==='avion'?2:1.9;
    if(ride?.kind==='pickup'&&Math.abs(ride.v)>3){let d=ride.yaw-yaw;d=Math.atan2(Math.sin(d),Math.cos(d));if(Math.abs(d)<1.9)yaw+=d*Math.min(1,dt*1.1)}
    camera.rotation.set(pitch,yaw,0);const b=v3(0,0,1).applyQuaternion(camera.quaternion);t1.set(c.x,c.y+up,c.z);ray.origin.copy(t1);ray.direction.copy(b);const h=mode==='avion'?null:W.shot(ray,D+.5,ride?.e),l=Math.max(1.2,Math.min(D,h?h.distance-.35:D));e.copy(t1).addScaledVector(b,l);e.y=Math.max(e.y,Math.max(0,W.terrain(e.x,e.z))+.35);if(ride)fov=wide0+Math.min(14,(heli?ride.vel.length()*.4:Math.abs(ride.v)*.55))}
  else if(mode==='spec'){const w=watched,h=w?w.y+1.62*(w.size??1):p.y+1.4;t1.set(w?.x??p.x,h,w?.z??p.z);camera.rotation.set(pitch,yaw,0);const b=v3(.13,.02,1).normalize().applyQuaternion(camera.quaternion);ray.origin.copy(t1);ray.direction.copy(b);const q=W.shot(ray,3.6),l=clamp((q?q.distance:3.4)-.25,.5,3.1);e.copy(t1).addScaledVector(b,l);e.y=Math.max(e.y,W.terrain(e.x,e.z)+.25);fov=68}
  else{e.set(p.x,p.y-R+tall-.12-eyeFix,p.z);if(mode==='sol')e.y+=Math.sin(bob*2)*.018*opt.balance*Math.min(1,Math.hypot(speed.x,speed.z)/6);if(mode==='chute')fov=84;camera.rotation.set(pitch,yaw,mode==='voile'?-axis().s*.06:0);if(mode==='mort'){e.y-=1.15;camera.rotation.z=.9}}
  e.x+=(Math.random()-.5)*shake;e.y+=(Math.random()-.5)*shake;
  const armed=mode==='sol'&&!arm.none;hands.visible=armed;const wantAim=armed&&(keys.M2||pad.aim)&&reload<=0&&swap<=0&&!climb&&!(arm.hand2&&bolt>0&&bolt<arm.wait-.25)?1:0;aim+=(wantAim-aim)*Math.min(1,dt*(7+9*arm.mob));{const k=Math.min(1,dt*7);pitch=clamp(pitch-back.y*k,-1.5,1.5);yaw-=back.x*k;back.y*=1-k;back.x*=1-k};if(armed)fov=wide0+(Math.min(75,wide0)-arm.zoom-wide0)*aim;if(shake>0&&opt.secousse<1)shake*=1-(1-opt.secousse)*Math.min(1,dt*30);
  camera.fov=fov;camera.updateProjectionMatrix();{const k=Math.tan(fov*Math.PI/360)/Math.tan(25*Math.PI/180)*(1/opt.arme);lens.scale.set(k,k,1)}
  // Is there a roof above? The eye gets used to the dark.
  if((frames&7)===0||cz.manual){ray.origin.copy(e);ray.direction.set(0,1,0);const h=W.shot(ray,16,null,true);cz.roof=h&&!/arbre|sapin/.test(h.e.n)?1:0}
  light+=((cz.roof??0)-light)*Math.min(1,dt*2.5);gl.toneMappingExposure=(1.32+.34*light)*opt.lumiere;
  kick=Math.max(0,kick-dt*(arm.hand2?3:arm.shot||arm.six?5:9));recoil=Math.max(0,recoil-dt*2);swap=Math.max(0,swap-dt*(1.9+1.9*arm.mob));flash.visible=kick>.6&&armed;glow.intensity=flash.visible&&!arm.quiet?14:0;
  const a=arm,free=1-aim,go=Math.min(1,Math.hypot(speed.x,speed.z)/6),lt=reload>0?1-reload/a.load:0,r=reload>0?Math.sin(Math.min(1,lt)*Math.PI):0,rr=Math.min(1,r*1.6),bt=a.hand2&&bolt>0?Math.sin(clamp((a.wait-bolt-.25)/.85,0,1)*Math.PI):0;
  hands.position.set(a.hip[0]*free+Math.sin(bob)*.012*go*free*opt.balance,a.hip[1]*free-a.sight*aim+Math.abs(Math.cos(bob))*.012*go*free*opt.balance-run*.03-rr*.04-swap*.25+Math.sin(now/900)*.0016*free,a.hip[2]*free+a.eye*aim+kick*(a.hand2?.06:a.shot||a.six||a.n==='TK-50'?.045:.024)+run*.05);
  hands.rotation.set(kick*(a.small?a.wait>.2?.16:.09:.018)*(free*.8+.2)-rr*.18-run*.22-swap*.6,run*.5,rr*.42+run*.22+bt*.16,'YXZ');
  const scoped=a.scope&&aim>.82&&armed;$('lunette').style.display=scoped?'block':'none';lens.visible=!scoped;W.blades.visible=!scoped;
  if(armed){GUNS.show(a,{reload:reload>0?lt:-1,kick,bolt:bolt>0?1-bolt/a.wait:0,pull:keys.M0||pad.fire,empty:a.ammo===0});GUNS.light(a,aim);flash.position.set(0,a.tip[1],-a.tip[0]-.05);if(flash.visible)glow.position.copy(flash.getWorldPosition(t1))}
  for(const m of handMaterials)m.envMapIntensity=.95-.5*light;
  for(const d of dust)if(d.t>0){d.t-=dt;d.o.position.addScaledVector(d.v,dt);d.v.multiplyScalar(Math.exp(-dt*2));const k=1-d.t/d.T;d.o.scale.setScalar((.1+k*.75)*d.k);d.o.material.opacity=Math.max(0,1-k)*(d.f?.95:.62);if(d.t<=0)d.o.visible=false}
  for(const t of targets){t.down=Math.max(0,t.down-dt);t.fall+=((t.down>0?1:0)-t.fall)*Math.min(1,dt*(t.down>0?14:5));t.o.rotation.x=-t.fall*1.45;t.o.visible=t.o.position.distanceToSquared(e)<48400}
  for(const c of cars){const d=c.p.distanceTo(e);c.o.visible=d<700;c.near.visible=d<(phone?45:110)||c===ride;c.far.visible=!c.near.visible;c.blob.visible=d<160}
  veil.visible=mode==='voile';if(veil.visible){veil.position.set(p.x,p.y-R+.2,p.z);veil.rotation.set(0,yaw,-axis().s*.12,'YXZ')}
  if(plane.o.visible){plane.o.position.copy(plane.p);for(const h of plane.props)h.rotation.z=now*.05}
  if(stale){stale=false;gl.shadowMap.needsUpdate=true}scene.userData.dome.position.copy(e);W.sea.position.set(Math.round(e.x/50)*50,0,Math.round(e.z/50)*50);W.eye.value.copy(e);brassMove(dt);hum(dt);camera.updateMatrixWorld();W.choose(camera);AI.draw(camera,Math.max(1,Math.tan(37.5*Math.PI/180)/Math.tan(fov*Math.PI/360)*.8));LIFE(now/1000,dt,e);TR.draw(dt,e);
  gl.info.reset();composer?composer.render():gl.render(scene,camera);
  frames++;if(now-since>500){fps=frames*1000/(now-since);frames=0;since=now;$('ips').textContent=Math.round(fps)+' images/s';if(on()&&!cz.free&&fps<(phone?38:33)&&quality>0&&opt.auto){if(++slow>5){slow=0;setQuality(quality-1)}}else slow=0}
  if(!big||hud>.03)chart();if((hud+=dt)>.08||cz.manual){hud=0;offered=on()?offer():null;const w=$('action');w.style.display=offered?'block':'none';if(offered)w.innerHTML=(phone?'':`<b>${MENU.keyName('KeyE')}</b> `)+offered.t;$('b_use').style.display=offered?'flex':'none';
   const h=Math.max(0,(ride?ride.p.y:mode==='avion'?plane.p.y:p.y-R)),info=mode==='pickup'?Math.round(Math.abs(ride.v)*3.6)+' km/h':mode==='helico'?Math.round(ride.vel.length()*3.6)+' km/h · '+Math.round(h)+' m':mode==='avion'?(phone?'SAUTER':'ESPACE : sauter'):mode==='chute'?Math.round(h)+' m · '+(phone?'saut':'Espace')+' : parachute':mode==='voile'?Math.round(h)+' m':mode==='spec'?`${watched?.name??''} · ${phone?'TIRER':'clic'} : joueur suivant · ${phone?'':'Échap : quitter'}`:'';$('grand').textContent=info;$('char').style.display=ride?'block':'none';if(ride){const k=Math.max(0,ride.hp/FULL[ride.kind]);$('b_char').style.width=k*100+'%';$('b_char').style.background=k<.2?'#ff3b2b':k<.45?'#e08a3a':'#e9e6de';$('t_char').textContent=(ride.kind==='helico'?'HÉLICOPTÈRE':'PICK-UP')+(k<.2?' · EN FEU, SORS !':'')}
   $('arme').style.display=armed?'block':'none';$('nom').textContent=a.n+(a.lv?' · '+LEVELS[a.lv]:'');BR.hud();$('max').textContent=BR.G.on?BR.reserve(a):a.size;$('balles').textContent=reload>0?'…':a.ammo;$('cibles').textContent=hits}
  $('touche').style.opacity=Math.max(0,$('touche').style.opacity-dt*4);$('viseur').style.opacity=armed?(1-aim)*opt.viseurO:0;BR.draw(dt)}
let held=false;
function tick(dt){if(!on()||mode==='menu')return;AI.tick(dt);for(const a of AI.actors)if(a.alive&&!a.duel)TR.dodge(a,dt);BR.tick(dt);if(mode==='menu')return;if(mode==='spec'){follow(dt);const f=keys.M0||pad.fire;if(f&&!held)next();held=f;train(dt);if(plane.o.visible){plane.p.addScaledVector(plane.d,48*dt);if(plane.p.dot(plane.d)>620)plane.o.visible=false;AI.plane(plane.p,plane.d)}for(const c of cars)settle(c);return}nadeMove(dt);if(mode==='avion'||plane.o.visible)AI.plane(plane.p,plane.d);if(mode==='missile')guide(dt);if(ride&&Math.abs(ride.v)>6&&ride.kind==='pickup')for(const a of AI.actors)if(a.alive&&!a.ally&&Math.hypot(a.x-ride.p.x,a.z-ride.p.z)<1.7&&Math.abs(a.y-ride.p.y)<2){AI.damage(a,Math.abs(ride.v)*11,AI.player);ride.v*=a.boss?.3:.93;shake=.05;play('pas1',.7,.6);t1.set(a.x,a.y+1,a.z);blood(t1,ray.direction)}const fire=keys.M0||pad.fire;if(reload>0){reload-=dt;if(reload<=0){const n=Math.min(arm.shell?1:arm.size-arm.ammo,arm.size-arm.ammo,BR.reserve(arm));BR.spend(arm,n);arm.ammo+=n;if(arm.shell&&!fire&&n&&arm.ammo<arm.size)doReload()}else if(arm.shell&&fire&&!held&&arm.ammo)reload=0}wait-=dt;if(bolt>0){const b=bolt;bolt-=dt;if(b>arm.wait-.62&&bolt<=arm.wait-.62){eject();play('pompe',.5)}}
  if(mode==='sol'&&!BR.G.shop&&fire&&wait<=0&&reload<=0&&swap<=0&&(arm.auto||!held))shoot();held=fire;
  if(plane.o.visible){plane.p.addScaledVector(plane.d,48*dt);if(plane.p.dot(plane.d)>330&&mode==='avion')leap();if(plane.p.dot(plane.d)>620)plane.o.visible=false;if(mode==='avion')setBody(plane.p.x,plane.p.y-5,plane.p.z)}
  const n=Math.max(1,Math.ceil(dt*(mode==='sol'?100:60)));for(let i=0;i<n;i++){const d=dt/n;train(d);if(mode==='sol')walk(d);else if(mode==='chute'||mode==='voile')fall(d);else if(mode==='tyro')slide(d);
   for(const c of cars){if(c.kind==='pickup'){if(c===ride||Math.abs(c.v)>.05||c.air)drive(c,d,c===ride)}else if(c===ride||c.rpm>0||c.vel.lengthSq()>.01||c.fall!==0){const y=c.p.y;fly(c,d,c===ride);c.fall=Math.abs(c.p.y-y)>1e-4?1:0}}}
  for(const c of cars){settle(c);burn(c,dt);if(!c.dead)for(const w of TR.cars)if(w.on&&Math.abs(c.p.y-w.p.y)<2.2){const x=c.p.x-w.p.x,z=c.p.z-w.p.z,f=-Math.sin(w.yaw)*x-Math.cos(w.yaw)*z,r=Math.cos(w.yaw)*x-Math.sin(w.yaw)*z;if(Math.abs(f)<w.h+1.9&&Math.abs(r)<2.4){const k=(r<0?-1:1);c.p.x+=Math.cos(w.yaw)*k*.35;c.p.z-=Math.sin(w.yaw)*k*.35;if(!(c.bang>0)){c.bang=1;wreck(c,260);shake=c===ride?.25:shake;play('pas1',.9,.4)}}}c.bang=Math.max(0,(c.bang??0)-dt)}if(ride)setBody(ride.p.x,ride.p.y+.3,ride.p.z)}
// ---------- Touch ----------
if(phone){const t={},z=$('tactile'),st=$('manche'),kn=$('pouce');const down=e=>{for(const q of e.changedTouches){const b=q.target.closest?.('[data-b]');if(b){const k=b.dataset.b;t[q.identifier]={b:k,x:q.clientX,y:q.clientY,el:b};b.classList.add('appui');if(k==='use')use();else if(k==='reload')doReload();else if(k==='plaque'||k==='soin')BR.use(k);else if(k==='nade')BR.nade();else if(k==='missile')BR.missile();else if(k==='arme')BR.G.on?BR.other():take((ARMS.indexOf(arm)+1)%ARMS.length);else if(k==='carte')press('KeyM');else if(k==='aim')pad.aim=pad.aim?0:1;else if(k==='low'&&mode!=='helico')pad.low=pad.low?0:1;else{pad[k]=1;if(k==='jump')press('Space')}}
    else if(q.clientX<innerWidth*.42&&!Object.values(t).some(o=>o.m)){t[q.identifier]={m:1,x:q.clientX,y:q.clientY};st.style.cssText=`display:block;left:${q.clientX}px;top:${q.clientY}px`;kn.style.transform=''}else t[q.identifier]={x:q.clientX,y:q.clientY}}e.preventDefault()};
  const move=e=>{for(const q of e.changedTouches){const o=t[q.identifier];if(!o)continue;if(o.m){let x=(q.clientX-o.x)/52,y=(q.clientY-o.y)/52,l=Math.hypot(x,y);pad.run=l>1.35&&y<-.8?1:0;if(l>1){x/=l;y/=l}pad.s=Math.abs(x)<.12?0:x;pad.f=Math.abs(y)<.12?0:-y;kn.style.transform=`translate(${x*46}px,${y*46}px)`}else if(!o.b||o.b==='fire'||o.b==='aim'){look((q.clientX-o.x)*2.3,(q.clientY-o.y)*2.3);o.x=q.clientX;o.y=q.clientY}}e.preventDefault()};
  const up=e=>{for(const q of e.changedTouches){const o=t[q.identifier];if(!o)continue;if(o.m){pad.f=pad.s=pad.run=0;st.style.display='none'}if(o.b){o.el.classList.remove('appui');if(o.b==='fire'||o.b==='jump'||o.b==='low'&&mode==='helico')pad[o.b]=0}delete t[q.identifier]}e.preventDefault()};
  z.addEventListener('touchstart',down,{passive:false});z.addEventListener('touchmove',move,{passive:false});z.addEventListener('touchend',up,{passive:false});z.addEventListener('touchcancel',up,{passive:false})}
const cz=window.cz={free:false,V,C,opt,TR,wreck,get stand(){return stand},BR,MENU,begin,W,T,body,keys,pad,targets,cars,scene,gl,camera,arms:ARMS,GUNS,get arm(){return arm},hands,lens,brass,phone,PP,AI,boom,launch,get mode(){return mode},get state(){return{mode,x:body.start.x,y:body.start.y-R,z:body.start.z,ground,ammo:arm.ammo,hits,fps,quality,calls:gl.info.render.calls,tri:gl.info.render.triangles,ride:ride?.kind,offer:offer()?.t}},look(a,b){yaw=a;pitch=b},go(x,y,z){leave();mode='sol';climb=zip=null;plane.o.visible=false;setBody(x,y+.01,z);speed.set(0,0,0)},use,take,board,leap,land,tick,draw,setQuality,press,get speed(){return speed},get watched(){return watched},next,quit,show};
await step('Ombres…',95);
MENU.apply();MENU.mine();if(MENU.set.q>=0)quality=MENU.set.q;setQuality(quality);W.everything();{const r=new T.WebGLRenderTarget(8,8);gl.shadowMap.needsUpdate=true;gl.setRenderTarget(r);camera.position.set(0,900,0);camera.rotation.set(1.5,0,0);camera.updateMatrixWorld();gl.render(scene,camera);gl.setRenderTarget(null);r.dispose()}
// Behind the menu: the plane's view of the island.
camera.position.set(-190,92,190);mode='menu';yaw=-.78;pitch=-.38;
let last=performance.now(),seen=0,shown=0;const loop=now=>{if(cz.manual)return;requestAnimationFrame(loop);const dt=Math.min(.05,(now-last)/1000);last=now;padTick(dt);if(opt.ipsMax&&now-shown<1000/opt.ipsMax-1.5)return;const real=Math.min(.05,(now-shown)/1000);shown=now;if($('menu').style.display!=='none'){if(!started){V.draw(real,now);if(MENU.where)MENU.wires();return}if(++seen>4)return}else seen=0;
  tick(real);draw(real,now)};
$('charge').style.display='none';MENU.draw();$('menu').style.display='block';cz.ready=true;requestAnimationFrame(loop)}
start().catch(e=>{$('texte').textContent='Erreur : '+e.message;console.error(e)});
