// The test street, walkable in a browser. Built by fabriquer.py.
import * as T from 'three';
import {Octree} from 'three/examples/jsm/math/Octree.js';
import {Capsule} from 'three/examples/jsm/math/Capsule.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {GTAOPass} from 'three/examples/jsm/postprocessing/GTAOPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
const $=i=>document.getElementById(i),F=window.FICHIERS;
const bytes=n=>{const s=atob(F[n]),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b};
const step=async(t,p)=>{$('texte').textContent=t;$('barre').style.width=p+'%';await new Promise(r=>setTimeout(r,15))};
const picture=(b,type)=>new Promise((ok,no)=>{const i=new Image(),u=URL.createObjectURL(new Blob([b],{type}));i.onload=()=>{URL.revokeObjectURL(u);ok(i)};i.onerror=()=>no(Error('image'));i.src=u});
const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const touch=matchMedia('(pointer:coarse)').matches&&!matchMedia('(any-pointer:fine)').matches;

async function start(){
await step('Lumière…',5);
const gl=new T.WebGLRenderer({canvas:$('vue'),antialias:true,powerPreference:'high-performance'});
gl.toneMapping=T.AgXToneMapping;gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap;gl.shadowMap.autoUpdate=false;gl.info.autoReset=false;
const scene=new T.Scene,camera=new T.PerspectiveCamera(75,1,.05,400);camera.rotation.order='YXZ';scene.add(camera);
const SUN=v3(-.696,.616,.37);
const sun=new T.DirectionalLight(0xffdcb0,4.6);sun.position.copy(SUN).multiplyScalar(90).add(v3(28,0,0));sun.target.position.set(28,0,0);scene.add(sun,sun.target);
Object.assign(sun.shadow.camera,{left:-56,right:56,top:36,bottom:-30,near:5,far:180});sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;
// Sky: stored as the square root of a quarter, to keep its strength.
{const im=await picture(bytes('ciel.webp'),'image/webp'),t=new T.Texture(im);t.needsUpdate=true;t.wrapS=T.RepeatWrapping;
 const dome=new T.Mesh(new T.SphereGeometry(300,48,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{t:{value:t}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D t;varying vec3 d;void main(){vec3 n=normalize(d);vec2 u=vec2(atan(n.z,n.x)*.15915494+.5,asin(clamp(n.y,-1.,1.))*.31830989+.5);vec3 c=textureLod(t,u,0.).rgb;c=c*c*4.;if(n.y<0.)c=mix(c,vec3(.10,.09,.075),smoothstep(0.,-.06,n.y));gl_FragColor=vec4(c,1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`}));dome.frustumCulled=false;dome.renderOrder=-1;
 const s=new T.Scene;s.add(dome);const p=new T.PMREMGenerator(gl);scene.environment=p.fromScene(s,0,1,400).texture;scene.add(dome)}
scene.environmentIntensity=1.05;

await step('Murs et matières…',15);
const D=JSON.parse(new TextDecoder().decode(bytes('rue.json'))),bin=bytes('rue.bin').buffer;
const cache={};
const tex=(f,color)=>{const n=f.replace(/\.\w+$/,'.webp'),k=n+(color?1:0);return cache[k]??=(async()=>{const t=new T.Texture(await picture(bytes(n),'image/webp'));t.flipY=false;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(color)t.colorSpace=T.SRGBColorSpace;t.needsUpdate=true;return t})()};
const INSIDE=`bool inHouse(vec3 p){return p.x>.1&&p.x<17.9&&p.z<-8.1&&p.z>-18.9&&p.y>0.&&p.y<15.2;}`;
const lum=await(async()=>{const t=new T.Texture(await picture(bytes('lumiere.webp'),'image/webp'));t.flipY=false;t.generateMipmaps=false;t.minFilter=T.LinearFilter;t.needsUpdate=true;return t})();
/** Less sky light deep in the street, and the light of the lamps inside the building. */
function shade(m,baked){m.onBeforeCompile=s=>{
  s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>\nvarying vec3 vW;${baked?'attribute vec2 lumiere;varying vec2 vL;':''}`).replace('#include <project_vertex>',`#include <project_vertex>
    {vec4 w=vec4(transformed,1.);
    #ifdef USE_INSTANCING
    w=instanceMatrix*w;
    #endif
    vW=(modelMatrix*w).xyz;}${baked?'vL=lumiere;':''}`);
  if(baked)s.uniforms.lum={value:lum};
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec3 vW;${baked?'varying vec2 vL;uniform sampler2D lum;':''}${INSIDE}`)
   .replace('#include <aomap_fragment>',baked?`{vec3 l=texture2D(lum,vL).rgb;l=l*l*${D.force.toFixed(3)};reflectedLight.directDiffuse=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*l;reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectSpecular*=.18;}`
    :`if(inHouse(vW)){vec3 up=inverseTransformDirection(normal,viewMatrix);reflectedLight.indirectDiffuse=diffuseColor.rgb*vec3(.62,.54,.43)*(.75+.3*up.y);reflectedLight.indirectSpecular*=.22;}
     else{float open=mix(.50,1.,smoothstep(0.,17.,vW.y));reflectedLight.indirectDiffuse*=open;reflectedLight.indirectSpecular*=mix(.6,1.,smoothstep(0.,17.,vW.y));}`)};m.customProgramCacheKey=()=>baked?'b':'o';return m}
const mats={};let count=0,names=Object.keys(D.mats);
await Promise.all(names.map(async n=>{const d=D.mats[n],m=new T.MeshStandardMaterial({roughness:d.rugosite??.9,metalness:0});
  if(d.verre)Object.assign(m,{color:new T.Color(.016,.02,.023),roughness:.07,envMapIntensity:1.3});
  else if(/aircon.*02$/.test(n))m.color.setRGB(.03,.03,.03);
  else{if(d.couleur)m.map=await tex(d.couleur,true);if(d.teinte)m.color.setRGB(...d.teinte)}
  if(d.relief&&!d.verre){m.normalMap=await tex(d.relief)}
  if(/^Route/.test(n))m.envMapIntensity=.55;if(/table/i.test(n))m.color.setRGB(.42,.36,.3);
  if(d.rugosite_metal&&!d.verre){m.roughnessMap=await tex(d.rugosite_metal);m.roughness=1;if(/_arm_/.test(d.rugosite_metal)){m.metalnessMap=m.roughnessMap;m.metalness=1}}
  if(/shrub|chainlink/.test(n))m.side=T.DoubleSide;mats[n]=m;if(++count%8===0)await step('Murs et matières…',15+45*count/names.length)}));
const baked={};for(const n in mats)baked[n]=shade(mats[n].clone(),true);for(const n in mats)shade(mats[n],false);

await step('Construction de la rue…',62);
const world=new T.Group;world.rotation.x=-Math.PI/2;scene.add(world);world.updateMatrixWorld();
const lists={};for(const [g,m] of D.inst){const inside=m[3]>.05&&m[3]<17.95&&m[7]>8.15&&m[7]<18.9;(lists[g+(inside?'|in':'')]??=[]).push(m)}
const indoor=[],M=new T.Matrix4,Q=new T.Matrix4;
for(const k in lists)for(const p of D.geo[k.split('|in')[0]]){
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Uint16Array(bin,p.p,p.n*4),4,true));
  g.setAttribute('normal',new T.BufferAttribute(new Int8Array(bin,p.r,p.n*4),4,true));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(bin,p.u,p.n*2),2));
  g.setIndex(new T.BufferAttribute(p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i),1));
  // Real size of the piece, stored apart from the rounded points. Normals must not be stretched: points are rebuilt.
  {const q=g.attributes.position.array,a=new Float32Array(p.n*3),r=g.attributes.normal.array,b=new Int8Array(p.n*3);for(let i=0;i<p.n;i++)for(let c=0;c<3;c++){a[i*3+c]=q[i*4+c]/65535*p.sz[c]+p.mn[c];b[i*3+c]=r[i*4+c]}
   g.setAttribute('position',new T.BufferAttribute(a,3));g.setAttribute('normal',new T.BufferAttribute(b,3,true))}
  const L=lists[k],o=new T.InstancedMesh(g,mats[p.m]??mats.Cable,L.length);L.forEach((m,i)=>o.setMatrixAt(i,M.set(...m,0,0,0,1)));
  o.computeBoundingSphere();o.castShadow=o.receiveShadow=true;world.add(o);if(k.endsWith('|in')&&!/^wall|^window|^crown|^dado|^cornice/.test(k))indoor.push(o)}
for(const p of D.inside){const g=new T.BufferGeometry();const f=(k,n)=>new T.BufferAttribute(new Float32Array(bin,p[k],p.n*n),n);g.setAttribute('position',f('p',3));g.setAttribute('normal',f('r',3));g.setAttribute('uv',f('u',2));g.setAttribute('lumiere',f('l',2));g.setIndex(new T.BufferAttribute(new Uint32Array(bin,p.x,p.i),1));
  const o=new T.Mesh(g,baked[p.m]);o.castShadow=true;o.receiveShadow=false;world.add(o)}
// Lamps that shine, and a halo.
const bulb=new T.InstancedMesh(new T.SphereGeometry(.06,10,8),new T.MeshBasicMaterial({color:new T.Color(7,5.6,3.8)}),D.lamps.length);D.lamps.forEach(([x,y,z],i)=>bulb.setMatrixAt(i,M.makeTranslation(x,z+.12,-y)));scene.add(bulb);

await step('Collisions…',78);
const tree=c=>{const o=new Octree,a=new Float32Array(bin,c.p,c.n*9),p=i=>v3(a[i],a[i+2],-a[i+1]);for(let i=0;i<c.n*9;i+=9){const t=new T.Triangle(p(i),p(i+3),p(i+6));if(t.getArea()>1e-6)o.addTriangle(t)}o.build();return o};
const solid=tree(D.col),bounds=tree(D.col2);

await step('Arme et sons…',90);
async function glb(n){const b=bytes(n).buffer,view=new DataView(b),size=view.getUint32(12,true),j=JSON.parse(new TextDecoder().decode(new Uint8Array(b,20,size))),at=28+size,C={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},N={SCALAR:1,VEC2:2,VEC3:3,VEC4:4};
  const read=i=>{const a=j.accessors[i],v=j.bufferViews[a.bufferView],K=C[a.componentType],s=at+(v.byteOffset||0)+(a.byteOffset||0),n=a.count*N[a.type];return new T.BufferAttribute(new K(b.slice(s,s+n*K.BYTES_PER_ELEMENT)),N[a.type],K!==Float32Array)};
  const node=j.nodes.find(n=>n.mesh!==undefined),p=j.meshes[node.mesh].primitives[0],g=new T.BufferGeometry();g.setAttribute('position',read(p.attributes.POSITION));g.setAttribute('normal',read(p.attributes.NORMAL));g.setAttribute('uv',read(p.attributes.TEXCOORD_0));const ix=read(p.indices);ix.normalized=false;g.setIndex(ix);
  if(node.translation||node.rotation||node.scale)g.applyMatrix4(new T.Matrix4().compose(v3(...node.translation??[0,0,0]),new T.Quaternion(...node.rotation??[0,0,0,1]),v3(...node.scale??[1,1,1])));
  const im=j.images[0],v=j.bufferViews[im.bufferView],t=new T.Texture(await picture(new Uint8Array(b,at+(v.byteOffset||0),v.byteLength),im.mimeType));t.colorSpace=T.SRGBColorSpace;t.flipY=false;t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return{g,t}}
// Drawn as if the lens were longer, so the gun does not look stretched.
const lens=new T.Group,hands=new T.Group;camera.add(lens);lens.add(hands);
const GUN={grip:[-.068,-.062],front:[.280,-.045],sight:.0985,muzzle:[.562,.030],hip:[.15,-.175,-.42],aim:-.25};
const handMaterials=[];
{const m=await glb('braise71.glb'),a=new T.MeshStandardMaterial({map:m.t,roughness:.5,metalness:.35});hands.add(new T.Mesh(m.g,a));handMaterials.push(a)}
const arms={};
{const m=await glb('bras.glb'),p=m.g.attributes.position,ix=m.g.index.array,a=new T.MeshStandardMaterial({map:m.t,roughness:.9});handMaterials.push(a);
 for(const k of[1,-1]){const keep=[];for(let i=0;i<ix.length;i+=3)if(p.getX(ix[i])*k>0)keep.push(ix[i],ix[i+1],ix[i+2]);const h=m.g.clone();h.setIndex(keep);h.translate(-k*.71,-1.42,0);const o=new T.Mesh(h,a);hands.add(o);arms[k]=o}}
const m1=new T.Matrix4,m2=new T.Matrix4,t1=v3(),t2=v3(),t3=v3();
function turnTo(q,d0,r0,d1,r1){const basis=(m,d,r)=>{t1.copy(d).normalize();t2.crossVectors(t1,r).normalize();t3.crossVectors(t2,t1);m.makeBasis(t1,t3,t2)};basis(m1,d0,r0);basis(m2,d1,r1);return q.setFromRotationMatrix(m2.multiply(m1.transpose()))}
const PALM=v3(.0925,-.024,0),down=v3(0,-1,0);
const flash=new T.Mesh(new T.PlaneGeometry(.24,.24),new T.ShaderMaterial({transparent:true,blending:T.AdditiveBlending,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){float r=length(u)*2.,a=atan(u.y,u.x),s=max(0.,1.-r/(.45+.5*pow(abs(cos(a*2.5)),6.)));gl_FragColor=vec4(vec3(6.,3.,.9)*s*s+vec3(3.)*max(0.,1.-r*4.),s);}'}));flash.position.set(0,GUN.muzzle[1],-GUN.muzzle[0]-.05);flash.visible=false;hands.add(flash);
const dot=new T.Mesh(new T.CircleGeometry(.0011,12),new T.MeshBasicMaterial({color:new T.Color(4,.2,.1)}));dot.position.set(0,GUN.sight,-.06);hands.add(dot);
const glow=new T.PointLight(0xffb060,0,9,2);scene.add(glow);
let audio,master;const S={};
function sound(){if(audio){audio.resume();return}try{audio=new AudioContext}catch{return}master=audio.createDynamicsCompressor();const g=audio.createGain();g.gain.value=.8;master.connect(g).connect(audio.destination);for(const n in F)if(n.endsWith('.mp3'))audio.decodeAudioData(bytes(n).buffer).then(b=>S[n.slice(0,-4)]=b,()=>{})}
function play(n,v,r=1){if(!audio||!S[n])return;const s=audio.createBufferSource(),g=audio.createGain();s.buffer=S[n];s.playbackRate.value=r*(.96+Math.random()*.08);g.gain.value=v;s.connect(g).connect(master);s.start()}
function ping(){if(!audio)return;const t=audio.currentTime;for(const[f,v]of[[1870,.16],[2960,.09]]){const o=audio.createOscillator(),g=audio.createGain();o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+.5);o.connect(g).connect(master);o.start(t);o.stop(t+.5)}}

// Steel targets that fall when hit.
const targets=[[24,.0,-1.2,-90],[36,0,2.6,-90],[52,0,-.6,-90],[65,0,2,-90],[31,.15,6.4,-90],[1.1,.16,-13.6,90],[5,3.16,-9.6,0],[2.2,6.16,-13.5,90],[16.6,9.16,-10.8,-90],[1.2,12.16,-13.5,90]].map(([x,y,z,a])=>{
  const s=new T.Shape;s.moveTo(-.23,.55);s.lineTo(.23,.55);s.lineTo(.25,1.35);s.lineTo(.12,1.48);s.absarc(0,1.62,.15,-.6,Math.PI+.6);s.lineTo(-.12,1.48);s.lineTo(-.25,1.35);
  const o=new T.Group,plate=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.02,bevelEnabled:false}),shade(new T.MeshStandardMaterial({color:0xb8ab8c,roughness:.6,metalness:.2}),false)),leg=new T.Mesh(new T.BoxGeometry(.06,.6,.05).translate(0,.3,0),plate.material);
  o.add(plate,leg);o.position.set(x,y,z);o.rotation.set(0,a*Math.PI/180,0,'YXZ');plate.castShadow=false;scene.add(o);return{o,plate,down:0,fall:0}});
let hits=0;
const holeTexture=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const p=c.getContext('2d'),g=p.createRadialGradient(32,32,2,32,32,30);g.addColorStop(0,'rgba(8,7,6,1)');g.addColorStop(.3,'rgba(20,18,16,.95)');g.addColorStop(.45,'rgba(120,112,100,.6)');g.addColorStop(1,'rgba(120,112,100,0)');p.fillStyle=g;p.fillRect(0,0,64,64);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})();
const holes=new T.InstancedMesh(new T.PlaneGeometry(.09,.09),new T.MeshLambertMaterial({map:holeTexture,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}),120);holes.count=0;holes.frustumCulled=false;scene.add(holes);let holeAt=0;
const dust=Array.from({length:14},()=>{const o=new T.Sprite(new T.SpriteMaterial({map:holeTexture,color:0xd8cdb8,transparent:true,depthWrite:false}));o.visible=false;scene.add(o);return{o,t:0,v:v3()}});let dustAt=0;

// ---------- Player ----------
let climb=null;const R=.28,TALL=1.8,body=new Capsule(v3(-4,R+.02,1.5),v3(-4,TALL-R,1.5),R),speed=v3();
let yaw=-Math.PI/2,pitch=.02,ground=false,tall=TALL,aim=0,ammo=30,reload=0,wait=0,kick=0,bob=0,run=0,foot=0,eyeFix=0,light=0,recoil=0;
const keys={},on=()=>document.pointerLockElement===gl.domElement||cz.free;
addEventListener('keydown',e=>{keys[e.code]=1;if(!/^F\d|Escape/.test(e.code))e.preventDefault();if(!on())return;if(e.code==='KeyR')doReload();if(e.code==='KeyG')setQuality((quality+1)%3);if(e.code==='KeyT')home()});addEventListener('keyup',e=>keys[e.code]=0);addEventListener('blur',()=>{for(const k in keys)keys[k]=0});
addEventListener('mousemove',e=>{if(!on())return;const k=.0021*(1-.45*aim);yaw-=e.movementX*k;pitch=Math.max(-1.5,Math.min(1.5,pitch-e.movementY*k))});
addEventListener('mousedown',e=>{if(on())keys['M'+e.button]=1});addEventListener('mouseup',e=>keys['M'+e.button]=0);addEventListener('contextmenu',e=>e.preventDefault());
$('jouer').onclick=()=>{sound();gl.domElement.requestPointerLock()?.catch?.(()=>{})};
document.addEventListener('pointerlockchange',()=>{const p=on();$('menu').style.display=p?'none':'flex';$('ath').style.display=p?'block':'none';$('jouer').textContent='REPRENDRE'});
function home(){body.start.set(-4,R+.02,1.5);body.end.set(-4,tall-R,1.5);speed.set(0,0,0);yaw=-Math.PI/2;pitch=.02}
function doReload(){if(reload<=0&&ammo<30){reload=1.9;play('recharge',.6)}}
const ray=new T.Ray,caster=new T.Raycaster;
function shoot(){
  if(ammo<=0){doReload();return}ammo--;wait=.088;kick=1;recoil=Math.min(1,recoil+.12);play('tir1',.7);flash.visible=true;flash.rotation.z=Math.random()*6;
  pitch+=.0065*(1-.35*aim);yaw+=(Math.random()-.45)*.006;
  const wide=(1-aim)*.012+Math.hypot(speed.x,speed.z)*.0016;ray.origin.copy(camera.position);ray.direction.set((Math.random()-.5)*wide*2,(Math.random()-.5)*wide*2,-1).normalize().applyQuaternion(camera.quaternion);
  const hit=solid.rayIntersect(ray),far=hit?hit.distance:1e9;caster.ray.copy(ray);caster.far=Math.min(far,300);
  for(const t of targets){if(t.down>0)continue;if(caster.intersectObject(t.plate).length){t.down=4;hits++;ping();$('touche').style.opacity=1;return}}
  if(!hit)return;const n=hit.triangle.getNormal(v3());if(n.dot(ray.direction)>0)n.negate();
  const q=new T.Quaternion().setFromUnitVectors(v3(0,0,1),n),p=v3().copy(hit.position).addScaledVector(n,.012);holes.setMatrixAt(holeAt,M.compose(p,q,v3(1,1,1)));holeAt=(holeAt+1)%120;holes.count=Math.max(holes.count,holeAt);holes.instanceMatrix.needsUpdate=true;
  const d=dust[dustAt++%14];d.t=.5;d.o.visible=true;d.o.position.copy(p);d.v.copy(n).multiplyScalar(.7)}
function collide(tree){const r=tree.capsuleIntersect(body);if(!r)return false;if(r.normal.y>.45){ground=true;speed.y=Math.max(0,speed.y);body.translate(v3(0,r.depth/Math.max(.45,r.normal.y),0))}
  else{const w=speed.dot(r.normal);if(w<0)speed.addScaledVector(r.normal,-w);body.translate(r.normal.clone().multiplyScalar(r.depth))}return true}
/** In front of a low wall or a window: finds a free place on it, crouched. */
function findLedge(){
  const c=new Capsule(v3(),v3(),R-.03),fx=-Math.sin(yaw),fz=-Math.cos(yaw),b=body.start,free=(x,y,z,h)=>{c.start.set(x,y+R,z);c.end.set(x,y+h-R,z);return!solid.capsuleIntersect(c)&&!bounds.capsuleIntersect(c)},f=b.y-R;
  if(free(b.x+fx*.55,f+.1,b.z+fz*.55,1.1))return null;
  for(let h=.35;h<1.5;h+=.08)for(const d of[.6,.75])if(free(b.x+fx*d,f+h,b.z+fz*d,1.15)&&free(b.x,f+h,b.z,1.15)){let way=true;for(let s=.1;s<d;s+=.1)way&&=free(b.x+fx*s,f+h,b.z+fz*s,1.15);if(!way)continue;const e=[.1,.2,.3].every(s=>free(b.x+fx*(d+s),f+h,b.z+fz*(d+s),1.15))?d+.3:d;return{t:0,a:b.clone(),b:v3(b.x+fx*e,f+h+R,b.z+fz*e)}}
  return null}
function move(dt){
  if(climb){climb.t+=dt/.42;const k=Math.min(1,climb.t),up=Math.min(1,k*1.8),go=Math.max(0,(k-.35)/.65);tall=Math.max(1.15,tall-dt*5);
    body.start.set(climb.a.x+(climb.b.x-climb.a.x)*go,climb.a.y+(climb.b.y-climb.a.y)*up,climb.a.z+(climb.b.z-climb.a.z)*go);body.end.set(body.start.x,body.start.y+tall-2*R,body.start.z);speed.set(0,0,0);if(k>=1){climb=null;ground=true}return}
  const low=keys.KeyC||climb,want=low?1.15:TALL;
  if(want<tall)tall=Math.max(want,tall-dt*5);else if(want>tall){const t=new Capsule(body.start.clone().add(v3(0,.05,0)),v3(body.start.x,body.start.y+want-2*R,body.start.z),R-.03);if(!solid.capsuleIntersect(t))tall=Math.min(want,tall+dt*5)}
  body.end.set(body.start.x,body.start.y+tall-2*R,body.start.z);
  const f=(keys.KeyW||keys.ArrowUp?1:0)-(keys.KeyS||keys.ArrowDown?1:0),s=(keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0),l=Math.hypot(f,s)||1;
  const fast=(keys.ShiftLeft||keys.ShiftRight)&&f>0&&!low&&aim<.3&&!keys.M0;run+=((fast?1:0)-run)*Math.min(1,dt*9);
  const v=low?2.3:fast?6.6:4.3-1.6*aim,c=Math.cos(yaw),n=Math.sin(yaw),wx=(-n*f+c*s)/l*v,wz=(-c*f-n*s)/l*v,k=1-Math.exp(-dt*(ground?14:2.2));
  speed.x+=(wx-speed.x)*k;speed.z+=(wz-speed.z)*k;
  if(ground&&keys.Space&&(keys.KeyW||keys.ArrowUp)&&(climb=findLedge())){play('pas2',.3);return}
  if(ground&&keys.Space){speed.y=5.4;ground=false;play('pas1',.3)}
  const was=ground,y0=body.start.y;speed.y-=16*dt;ground=false;body.translate(v3(speed.x*dt,speed.y*dt,speed.z*dt));for(let i=0;i<3;i++){const a=collide(solid),b=collide(bounds);if(!a&&!b)break}
  // Keep the feet on the stairs on the way down.
  if(was&&!ground&&speed.y<=0){ray.origin.copy(body.start);ray.direction.set(0,-1,0);const h=solid.rayIntersect(ray);if(h&&h.distance<R+.32){body.translate(v3(0,-(h.distance-R),0));ground=true;speed.y=0}}
  eyeFix+=(body.start.y-y0)*(was&&ground?1:0);eyeFix*=Math.exp(-dt*14);eyeFix=Math.max(-.3,Math.min(.3,eyeFix));
  if(body.start.y<-8)home();
  const go=Math.hypot(speed.x,speed.z);if(ground&&go>1){foot+=go*dt;bob+=go*dt*1.5;if(foot>(fast?2.3:1.7)){foot=0;play('pas'+(Math.random()*4|0),fast?.3:.17)}}}

// ---------- Picture ----------
let composer,ao,quality=touch?0:2,slow=0,frames=0,since=performance.now(),fps=0;
const finish=new ShaderPass({uniforms:{tDiffuse:{value:null},flou:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;void main(){vec3 c=texture2D(tDiffuse,u).rgb;float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g),c,1.10);c=(c-.5)*1.13+.5;c*=mix(vec3(.96,1.,1.04),vec3(1.03,1.,.96),smoothstep(.15,.7,g));vec2 d=(u-.5)*vec2(1.,.9);c*=1.-.55*dot(d,d);c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.2)))*43758.5)-.5)*.012;gl_FragColor=vec4(c,1.);}`});
function setQuality(q){quality=q;const w=innerWidth,h=innerHeight,p=Math.min(devicePixelRatio,1.5)*[.62,.85,1][q];gl.setPixelRatio(p);gl.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
  composer?.dispose();const t=new T.WebGLRenderTarget(w*p,h*p,{type:T.HalfFloatType,samples:[0,4,4][q]});composer=new EffectComposer(gl,t);composer.setPixelRatio(p);composer.setSize(w,h);composer.addPass(new RenderPass(scene,camera));
  if(q===2){ao=new GTAOPass(scene,camera,w,h);ao.updateGtaoMaterial({radius:.6,distanceExponent:1.3,thickness:1,scale:1.15,samples:12});ao.blendIntensity=.9;composer.addPass(ao)}
  composer.addPass(new OutputPass);composer.addPass(finish);$('qualite').textContent=['Rapide','Normale','Belle'][q]}
addEventListener('resize',()=>setQuality(quality));
function draw(dt,now){
  const e=camera.position;e.set(body.start.x,body.start.y-R+tall-.12-eyeFix,body.start.z);e.y+=Math.sin(bob*2)*.018*Math.min(1,Math.hypot(speed.x,speed.z)/6);
  camera.rotation.set(pitch,yaw,0);const inside=e.x>0&&e.x<18&&e.z<-8.15&&e.z>-18.9;
  light+=((inside?1:0)-light)*Math.min(1,dt*2.5);gl.toneMappingExposure=.0+1.45+.2*light;
  aim+=((keys.M2&&reload<=0?1:0)-aim)*Math.min(1,dt*13);camera.fov=75-24*aim;camera.updateProjectionMatrix();{const k=Math.tan(camera.fov*Math.PI/360)/Math.tan(25*Math.PI/180);lens.scale.set(k,k,1)}
  kick=Math.max(0,kick-dt*9);recoil=Math.max(0,recoil-dt*2);flash.visible=kick>.6;glow.intensity=flash.visible?14:0;if(flash.visible)glow.position.copy(flash.getWorldPosition(t1));
  const free=1-aim,go=Math.min(1,Math.hypot(speed.x,speed.z)/6),r=reload>0?Math.sin(Math.min(1,(1.9-reload)/1.9)*Math.PI):0,rr=Math.min(1,r*1.6);
  hands.position.set(GUN.hip[0]*free+Math.sin(bob)*.012*go*free,GUN.hip[1]*free-GUN.sight*aim+Math.abs(Math.cos(bob))*.012*go*free-run*.03-rr*.04+Math.sin(now/900)*.0016*free,GUN.hip[2]*free+GUN.aim*aim+kick*.024+run*.05);
  hands.rotation.set(kick*.018*free-rr*.18-run*.22,run*.55,rr*.42+run*.22,'YXZ');
  const put=(k,p,d,palm)=>{const o=arms[k];turnTo(o.quaternion,v3(k,0,0),down,d,palm);o.position.set(0,p[1],-p[0]).sub(t1.set(k*PALM.x,PALM.y,0).applyQuaternion(o.quaternion))};
  put(1,GUN.grip,v3(-.22,.42,-1),v3(-1,-.05,.2));put(-1,[GUN.front[0]+(.085-GUN.front[0])*rr,GUN.front[1]+(-.15-GUN.front[1])*rr],v3(.42,.55,-1),v3(1,-.1,.4));
  dot.visible=aim>.6;for(const m of handMaterials){m.envMapIntensity=.8-.35*light}
  for(const o of indoor)o.visible=e.x>-6&&e.x<26&&e.z<3;
  for(const d of dust)if(d.t>0){d.t-=dt;d.o.position.addScaledVector(d.v,dt);d.o.scale.setScalar(.12+(.5-d.t)*1.0);d.o.material.opacity=Math.max(0,d.t)*.9;if(d.t<=0)d.o.visible=false}
  for(const t of targets){t.down=Math.max(0,t.down-dt);t.fall+=((t.down>0?1:0)-t.fall)*Math.min(1,dt*(t.down>0?14:5));t.o.rotation.x=-t.fall*1.45}
  gl.info.reset();composer.render();
  frames++;if(now-since>500){fps=frames*1000/(now-since);frames=0;since=now;$('ips').textContent=Math.round(fps)+' images/s';
    // Too slow for this computer: one step down.
    if(on()&&!cz.free&&fps<33&&quality>0){if(++slow>5){slow=0;setQuality(quality-1)}}else slow=0}
  $('balles').textContent=reload>0?'…':ammo;$('cibles').textContent=hits;$('touche').style.opacity=Math.max(0,$('touche').style.opacity-dt*4);$('viseur').style.opacity=1-aim}
function tick(dt){if(!on())return;if(reload>0){reload-=dt;if(reload<=0)ammo=30}wait-=dt;if(keys.M0&&wait<=0&&reload<=0)shoot();const n=Math.max(1,Math.ceil(dt*120));for(let i=0;i<n;i++)move(dt/n)}
const cz=window.cz={free:false,body,keys,targets,scene,gl,get state(){return{x:body.start.x,y:body.start.y-R,z:body.start.z,ground,ammo,hits,fps,quality,calls:gl.info.render.calls,tri:gl.info.render.triangles}},look(a,b){yaw=a;pitch=b},go(x,y,z){body.start.set(x,y+R+.01,z);body.end.set(x,y+tall-R,z);speed.set(0,0,0)},tick,draw,setQuality};
await step('Prêt',100);gl.shadowMap.needsUpdate=true;setQuality(quality);
let last=performance.now();const loop=now=>{if(cz.manual)return;requestAnimationFrame(loop);const dt=Math.min(.05,(now-last)/1000);last=now;tick(dt);draw(dt,now)};
$('charge').style.display='none';$('menu').style.display='flex';cz.ready=true;requestAnimationFrame(loop)}
start().catch(e=>{$('texte').textContent='Erreur : '+e.message;console.error(e)});
