// People: one draw call for each kind, whatever their number. The movements are read in a picture by the graphics card.
import * as T from 'three';
import {ARMS,pieces} from './fusils.js';
import {bytes,json,v3,LEGER} from './monde.js';
export async function people(scene,phone,W,only=null){
const D=json('perso.json'),bin=bytes('perso.bin').buffer,NB=D.os,raw=new Uint16Array(bytes('anim.bin').buffer);
const anim=new T.DataTexture(raw,NB*3,D.images,T.RGBAFormat,T.HalfFloatType);anim.needsUpdate=true;
const MAX=phone?40:70,kinds={},GUN=NB-1;
const HEAD=`uniform sampler2D anim;attribute vec4 iA,iB,iC;attribute vec2 os,poids;attribute float haut,pli;varying vec3 vI;varying float vO;mat3 RT;
vec4 ligne(float f,float b,int r){return texelFetch(anim,ivec2(int(b)*3+r,int(f)),0);}
void osse(float b,float w,inout vec4 a,inout vec4 c,inout vec4 d){if(w<.004)return;float m=iB.z;if(m<.99){float k=w*(1.-m);a+=ligne(iB.x,b,0)*k;c+=ligne(iB.x,b,1)*k;d+=ligne(iB.x,b,2)*k;}if(m>.01){float k=w*m;a+=ligne(iB.y,b,0)*k;c+=ligne(iB.y,b,1)*k;d+=ligne(iB.y,b,2)*k;}}\n`;
const N0=`vec4 mA=vec4(0.),mB=vec4(0.),mC=vec4(0.);osse(os.x,poids.x,mA,mB,mC);osse(os.y,poids.y,mA,mB,mC);float cy=cos(iA.w),sy=sin(iA.w),cp=cos(iB.w*haut),sp=sin(iB.w*haut);
 mat3 Y=mat3(cy,0.,-sy,0.,1.,0.,sy,0.,cy),X=mat3(1.,0.,0.,0.,cp,sp,0.,-sp,cp);vec3 nq=normal;vec3 objectNormal=Y*(X*vec3(dot(mA.xyz,nq),dot(mB.xyz,nq),dot(mC.xyz,nq)));vI=iC.rgb;vO=pli;`;
const P0='vec3 transformed;{vec4 q=vec4(position,1.);vec3 p=vec3(dot(mA,q),dot(mB,q),dot(mC,q));p.y-=1.25;p=X*p;p.y+=1.25;transformed=Y*(p*iC.w)+iA.xyz;}';
function skin(m){m.onBeforeCompile=s=>{s.uniforms.anim={value:anim};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+HEAD).replace('#include <beginnormal_vertex>',N0).replace('#include <begin_vertex>',P0);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vI;varying float vO;').replace('#include <aomap_fragment>','{float o=vO*vO;reflectedLight.indirectDiffuse*=o*.78;reflectedLight.indirectSpecular*=o*.6;reflectedLight.directDiffuse*=.35+.65*vO;}').replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb*=min(vI,vec3(1.6));').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=max(vI-1.6,vec3(0.));')};m.customProgramCacheKey=()=>'perso'+(m.normalMap?1:0);return m}
const inst=()=>['iA','iB','iC'].map(()=>{const a=new T.InstancedBufferAttribute(new Float32Array(MAX*4),4);a.setUsage(T.DynamicDrawUsage);return a});
function mesh(g,mat,at){const h=new T.InstancedBufferGeometry;for(const k in g.attributes)h.setAttribute(k,g.attributes[k]);h.setIndex(g.index);['iA','iB','iC'].forEach((k,i)=>h.setAttribute(k,at[i]));h.instanceCount=0;const o=new T.Mesh(h,mat);o.frustumCulled=false;o.visible=false;scene.add(o);return o}
function body(r){const g=new T.BufferGeometry,n=r.nv,S=20,dv=new DataView(bin,r.v,n*S),p=new Float32Array(n*3),q=new Int8Array(n*3),t=new Float32Array(n*2),b=new Float32Array(n*2),w=new Float32Array(n*2),u=new Float32Array(n),O=new Float32Array(n);
  for(let i=0;i<n;i++){const o=i*S;for(let k=0;k<3;k++){p[i*3+k]=dv.getInt16(o+k*2,true)/32767*2.5;q[i*3+k]=dv.getInt8(o+8+k)}u[i]=dv.getUint8(o+6)/255;O[i]=dv.getUint8(o+7)/255;for(let k=0;k<2;k++){t[i*2+k]=dv.getUint16(o+12+k*2,true)/65535;b[i*2+k]=dv.getUint8(o+16+k);w[i*2+k]=dv.getUint8(o+18+k)/255}}
  const s=(k,a,c,z)=>g.setAttribute(k,new T.BufferAttribute(a,c,z));s('position',p,3);s('normal',q,3,true);s('uv',t,2);s('os',b,2);s('poids',w,2);s('haut',u,1);s('pli',O,1);g.setIndex(new T.BufferAttribute(new Uint16Array(bin,r.i,r.ni),1));return g}
for(const n in D.gens){if(only&&!only.includes(n))continue;const mat=skin(new T.MeshStandardMaterial({map:await W.tex(`p_${n}.webp`,true,{full:1}),normalMap:phone||LEGER?null:await W.tex(`p_${n}_n.webp`,0,{full:1}),roughness:.88,metalness:0}));mat.normalScale.set(1,-1);kinds[n]={lod:['pres','loin'].map(l=>{const at=inst();return{at,o:mesh(body(D.gens[n][l]),mat,at),n:0}})}}
// The weapons follow the last bone.
const guns={};function gun(name,parts,grip){const L=[];for(const[p,x=0,y=0,z=0]of parts)for(const m of W.single(p,'far').children){const g=m.geometry.clone().translate(x,y-.055-grip[1],z+.083+grip[0]),n=g.attributes.position.count,one=(v,c)=>new T.BufferAttribute(new Float32Array(n*c).fill(0).map((_,i)=>c===1?v:i%c?0:v),c);g.setAttribute('os',one(GUN,2));g.setAttribute('poids',one(1,2));g.setAttribute('haut',one(1,1));g.setAttribute('pli',one(1,1));const s=m.material,at=inst();L.push({at,o:mesh(g,skin(new T.MeshStandardMaterial({map:s.map,color:s.color,roughness:s.roughness,metalness:s.metalness,metalnessMap:s.metalnessMap,roughnessMap:s.roughnessMap})),at),n:0})}guns[name]=L}
if(!only)for(const a of ARMS)gun(a.n,pieces(a),a.grip);
// Soft shadow under the feet: the big shadow of the island does not move.
const c=document.createElement('canvas');c.width=c.height=64;{const p=c.getContext('2d'),g=p.createRadialGradient(32,32,2,32,32,31);g.addColorStop(0,'rgba(0,0,0,.75)');g.addColorStop(.5,'rgba(0,0,0,.42)');g.addColorStop(1,'rgba(0,0,0,0)');p.fillStyle=g;p.fillRect(0,0,64,64)}
const blob=new T.InstancedMesh(new T.PlaneGeometry(1.25,1.25).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-5}),160);blob.frustumCulled=false;blob.renderOrder=1;blob.count=0;scene.add(blob);
const f=new T.Frustum,m4=new T.Matrix4,sp=new T.Sphere(v3(),1.4);
const push=(s,a,col)=>{if(s.n>=MAX)return;const i=s.n++*4,[A,B,C]=s.at;A.array[i]=a.x;A.array[i+1]=a.y;A.array[i+2]=a.z;A.array[i+3]=a.yaw;B.array[i]=a.f0;B.array[i+1]=a.f1;B.array[i+2]=a.mix;B.array[i+3]=a.pitch;C.array[i]=col[0];C.array[i+1]=col[1];C.array[i+2]=col[2];C.array[i+3]=a.size};
/** Draws everybody: {kind, x, y, z, yaw, pitch, clip…}. */
function draw(list,cam,zoom=1){for(const n in kinds)for(const l of kinds[n].lod)l.n=0;for(const n in guns)for(const l of guns[n])l.n=0;blob.count=0;f.setFromProjectionMatrix(m4.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));const e=cam.position,near=(phone?17:34)*zoom,far=(phone?170:320)*zoom;
  for(const a of list){if(a.hidden)continue;const d=Math.hypot(a.x-e.x,a.y-e.y,a.z-e.z);if(d>far)continue;sp.center.set(a.x,a.y+.95*a.size,a.z);sp.radius=1.5*a.size;if(!f.intersectsSphere(sp))continue;push(kinds[a.kind].lod[d<near*a.size?0:1],a,a.flash>0?[1+a.flash,.55,.5]:a.tint);if(a.gun&&d<(phone?70:140)*zoom)for(const l of guns[a.gun])push(l,a,W1);if(a.sol!==undefined&&d<90&&blob.count<160)blob.setMatrixAt(blob.count++,m4.makeScale(a.size,1,a.size).setPosition(a.x,a.sol+.03,a.z))}
  const end=l=>{l.o.visible=l.n>0;l.o.geometry.instanceCount=l.n;if(l.n)for(const a of l.at){a.clearUpdateRanges();a.addUpdateRange(0,l.n*4);a.needsUpdate=true}};for(const n in kinds)kinds[n].lod.forEach(end);for(const n in guns)guns[n].forEach(end);blob.visible=blob.count>0;blob.instanceMatrix.needsUpdate=true}
const W1=[1,1,1],CL=D.clips;
/** Where the weapon is, for somebody drawn alone and close: as a matrix. */
const HF=T.DataUtils.fromHalfFloat,bm=new T.Matrix4,by=new T.Matrix4;
function hold(a,out){const E=bm.elements,k=a.mix;for(let r=0;r<3;r++)for(let c=0;c<4;c++){const v=f=>HF(raw[((f|0)*NB*3+GUN*3+r)*4+c]);E[c*4+r]=v(a.f0)*(1-k)+v(a.f1)*k}E[3]=E[7]=E[11]=0;E[15]=1;return out.copy(by.makeRotationY(a.yaw).scale(new T.Vector3(a.size,a.size,a.size)).setPosition(a.x,a.y,a.z)).multiply(bm)}
/** Starts another movement, softly. */
function play(a,clip,speed=1,cut=false){a.speed=speed;if(cut)a.cuts=(a.cuts??0)+1&15;if(a.clip===clip&&!cut)return;a.from=a.clip&&!cut?a.f1:null;a.clip=clip;a.t=cut||!CL[clip][3]?0:a.t%1||0;a.mix=a.from===null?1:0;a.f0=a.from??0}
/** Goes on with the movement; speed: how fast compared with nature. */
function step(a,dt){const[s,n,,loop]=CL[a.clip];a.t+=dt*30*a.speed/n;if(loop)a.t-=Math.floor(a.t);else a.t=Math.min(a.t,.9999);a.f1=s+Math.floor(a.t*n);if(a.mix<1)a.mix=Math.min(1,a.mix+dt*7);if(a.flash>0)a.flash=Math.max(0,a.flash-dt*7)}
const make=(kind,o)=>Object.assign({kind,x:0,y:0,z:0,yaw:0,pitch:0,size:1,tint:[1,1,1],clip:'',t:Math.random(),f0:0,f1:0,mix:1,speed:1,flash:0,hidden:false},o);
return{hold,draw,play,step,make,clips:CL,kinds:Object.keys(kinds)}}
