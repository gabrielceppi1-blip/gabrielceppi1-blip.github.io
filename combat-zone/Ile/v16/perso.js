// People: one draw call for each kind and distance, whatever their number. The movements are read in a picture by the graphics card.
import * as T from 'three';
import {ARMS,pieces} from './fusils.js';
import {bytes,json,v3,LEGER} from './monde.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
/** Where one copy gives way to a lighter one, in metres for somebody of ordinary size. The two last ones are closed skins: no hole, however far. */
const PAS={soldat:[8,24,60],soldat2:[8,24,60],raid:[8,24,60],chien:[15],colosse:[9,20,42],gonfle:[8,18,38],behemoth:[13,30,70],mort:[6.5,15,36]};
/** Each of the dead moves in its own way: the same order gives several movements. */
const SORTES={z_marche:['z_marche','z_marche2','z_marche3','z_marche4'],z_boite:['z_boite','z_boite2'],z_court:['z_court','z_court2','z_court3'],z_sprint:['z_sprint','z_sprint2','z_sprint3'],z_frappe:['z_frappe','z_frappe2','z_frappe3'],z_repos:['z_repos','z_repos2']};
/** The two giants have a skeleton and movements of their own. */
const GEANT={behemoth:'b_',colosse:'m_'},LENT={z_marche:'marche',z_boite:'marche',z_court:'marche',z_repos:'repos',repos:'repos'};
/** Washed out, dark, dusty: the clothes of the dead, never twice the same side by side. */
const HABITS=[[1.15,1.15,1.10],[.78,.88,1.08],[1.12,.88,.72],[.84,.98,.80],[.70,.70,.73],[1.28,1.18,.96],[1.02,.78,.80],[.92,1.0,1.02]];
export async function people(scene,phone,W,only=null){
const D=json('perso.json'),bin=bytes('perso.bin'),NB=D.os,raw=new Uint16Array(bytes('anim.bin').slice().buffer);
const anim=new T.DataTexture(raw,NB*3,D.images,T.RGBAFormat,T.HalfFloatType);anim.needsUpdate=true;
const MAX=phone?40:70,kinds={},GUN=NB-1;
const HEAD=`uniform sampler2D anim;attribute vec4 iA,iB,iC,iD,iE;attribute vec2 os,poids;attribute float haut,pli,peau;varying vec3 vI;varying float vO,vM,vF;mat3 RT;
vec4 ligne(float f,float b,int r){return texelFetch(anim,ivec2(int(b)*3+r,int(f)),0);}
void lire(float f,float b,float k,inout vec4 a,inout vec4 c,inout vec4 d){a+=ligne(f,b,0)*k;c+=ligne(f,b,1)*k;d+=ligne(f,b,2)*k;}
void osse(float b,float w,inout vec4 a,inout vec4 c,inout vec4 d){if(w<.004)return;float m=iB.z;if(m<.99)lire(iB.x,b,w*(1.-m),a,c,d);if(m>.01){lire(iB.y,b,w*m*(1.-iD.y),a,c,d);if(iD.y>.01)lire(iD.x,b,w*m*iD.y,a,c,d);}}\n`;
const N0=`vec4 mA=vec4(0.),mB=vec4(0.),mC=vec4(0.);osse(os.x,poids.x,mA,mB,mC);osse(os.y,poids.y,mA,mB,mC);float cy=cos(iA.w),sy=sin(iA.w),pp=iB.w*haut+iD.w*haut*.10,cp=cos(pp),sp=sin(pp),tw=iD.z*(1.-smoothstep(0.,1.,haut)),ct=cos(tw),st=sin(tw);
 mat3 Y=mat3(cy,0.,-sy,0.,1.,0.,sy,0.,cy),X=mat3(1.,0.,0.,0.,cp,sp,0.,-sp,cp),J=mat3(ct,0.,-st,0.,1.,0.,st,0.,ct);vec3 nq=normal;vec3 objectNormal=Y*(J*(X*vec3(dot(mA.xyz,nq),dot(mB.xyz,nq),dot(mC.xyz,nq))));vI=iC.rgb;vO=pli;vM=peau;vF=iE.w;`;
const P0='vec3 transformed;{vec4 q=vec4(position,1.);vec3 p=vec3(dot(mA,q),dot(mB,q),dot(mC,q));p.y-=1.25;p=X*p;p.y+=1.25;p=J*p;p.z+=iD.w*haut*.035;float hh=clamp(p.y,0.,2.);p.x+=iE.x*hh*(.6+.4*haut);p.z+=iE.y*hh*(.6+.4*haut);p.y+=iE.z;transformed=Y*(p*iC.w)+iA.xyz;}';
/** The shade colours the cloth and hardly the skin; the relief and the shine share one picture; skin lets a little light through; blood and wounds are wet; the eyes of the dead catch the light. */
function skin(m){m.onBeforeCompile=s=>{s.uniforms.anim={value:anim};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+HEAD).replace('#include <beginnormal_vertex>',N0).replace('#include <begin_vertex>',P0);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vI;varying float vO,vM,vF;')
   .replace('#include <map_fragment>','#include <map_fragment>\n{vec3 t=min(vI,vec3(1.6));diffuseColor.rgb*=mix(t,mix(vec3(1.),t,.28),vM);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.02,.012),clamp(vF,0.,1.)*.6);}')
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=roughness;\n#ifdef USE_NORMALMAP_TANGENTSPACE\nvec3 texN=texture2D(normalMap,vNormalMapUv).xyz;roughnessFactor*=clamp(texN.z,.09,1.);\n#elif defined(USE_MAP)\nroughnessFactor=mix(roughnessFactor,.34,smoothstep(.015,.09,diffuseColor.r-diffuseColor.g*2.2));\n#endif')
   .replace('#include <normal_fragment_maps>','#ifdef USE_NORMALMAP_TANGENTSPACE\nvec3 mapN=vec3(texN.xy*2.-1.,0.);mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy)));mapN.xy*=normalScale;normal=normalize(tbn*mapN);\n#endif')
   .replace('#include <aomap_fragment>','{float o=vO*vO,e=1.-saturate(dot(normal,normalize(vViewPosition)));e*=e*e;reflectedLight.indirectDiffuse*=o*.82*(1.+e*(.25+vM*.9));reflectedLight.indirectSpecular*=o*(.45+.35*vM);reflectedLight.directDiffuse*=(.35+.65*vO)*mix(vec3(1.),vec3(1.07,.965,.93),vM);reflectedLight.directSpecular*=.3+.7*vO;}')
   .replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=vec3(.16,.012,.008)*max(vF,0.);\n#ifdef USE_MAP\nif(vF<-.5){float b=min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b));totalEmissiveRadiance+=vec3(.50,.58,.56)*smoothstep(.46,.78,b)*vM*.34;}\n#endif')};m.customProgramCacheKey=()=>'perso6';return m}
// The same movement for the shadow.
const deep=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});deep.onBeforeCompile=s=>{s.uniforms.anim={value:anim};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+HEAD.replace('varying vec3 vI;varying float vO,vM,vF;','vec3 vI;float vO,vM,vF;')).replace('#include <begin_vertex>',N0.replace('vec3 nq=normal','vec3 nq=vec3(0.,1.,0.)')+P0)};deep.customProgramCacheKey=()=>'ombre';
const NOMS=['iA','iB','iC','iD','iE'],inst=()=>NOMS.map(()=>{const a=new T.InstancedBufferAttribute(new Float32Array(MAX*4),4);a.setUsage(T.DynamicDrawUsage);return a});
function mesh(g,mat,at){const h=new T.InstancedBufferGeometry;for(const k in g.attributes)h.setAttribute(k,g.attributes[k]);h.setIndex(g.index);NOMS.forEach((k,i)=>h.setAttribute(k,at[i]));h.instanceCount=0;const o=new T.Mesh(h,mat);o.frustumCulled=false;o.visible=false;o.customDepthMaterial=deep;o.castShadow=!phone;o.receiveShadow=!phone;o.userData.vif=true;scene.add(o);return o}
/** For the light alone: the closed copy, at the places of the fine one. Costs nothing in the picture itself. */
const rien=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false});
function ombre(g,at){const o=mesh(g,rien,at),h=o.geometry;o.receiveShadow=false;o.userData.n=0;o.onBeforeShadow=()=>{h.instanceCount=o.userData.n};o.onAfterShadow=()=>{h.instanceCount=0};return o}
/** The closed copy a little thinner: it must never put the fine one in its own shade. */
function maigre(g){const h=new T.BufferGeometry,p=g.attributes.position.array.slice(),n=g.attributes.normal.array;for(let i=0;i<p.length/3;i++)for(let k=0;k<3;k++)p[i*3+k]-=n[i*4+k]/127*.022;for(const k in g.attributes)h.setAttribute(k,k==='position'?new T.BufferAttribute(p,3):g.attributes[k]);h.setIndex(g.index);return h}
const lin=c=>c<.04045?c/12.92:((c+.055)/1.055)**2.4,LIN=Uint16Array.from({length:256},(_,i)=>lin(i/255)*65535);
function body(r){const g=new T.BufferGeometry,n=r.nv,S=20,dv=new DataView(bin.buffer,bin.byteOffset+r.v,n*S),p=new Float32Array(n*3),q=new Int8Array(n*4),b=new Uint8Array(n*2),w=new Uint8Array(n*2),u=new Uint8Array(n),O=new Uint8Array(n),M=new Uint8Array(n),t=r.teint?new Uint16Array(n*4):new Uint16Array(n*2);
  for(let i=0;i<n;i++){const o=i*S;for(let k=0;k<3;k++){p[i*3+k]=dv.getInt16(o+k*2,true)/32767*2.5;q[i*4+k]=dv.getInt8(o+8+k)}u[i]=dv.getUint8(o+6);O[i]=dv.getUint8(o+7);M[i]=dv.getUint8(o+11)*2;if(r.teint){for(let k=0;k<3;k++)t[i*4+k]=LIN[dv.getUint8(o+12+k)];t[i*4+3]=65535}else for(let k=0;k<2;k++)t[i*2+k]=dv.getUint16(o+12+k*2,true);for(let k=0;k<2;k++){b[i*2+k]=dv.getUint8(o+16+k);w[i*2+k]=dv.getUint8(o+18+k)}}
  const s=(k,a,c,z)=>g.setAttribute(k,new T.BufferAttribute(a,c,z));s('position',p,3);s('normal',q,4,true);if(r.teint)s('color',t,4,true);else s('uv',t,2,true);s('os',b,2);s('poids',w,2,true);s('haut',u,1,true);s('pli',O,1,true);s('peau',M,1,true);const at=bin.byteOffset+r.i,x=bin.buffer.slice(at,at+r.ni*(r.big?4:2));g.setIndex(new T.BufferAttribute(r.big?new Uint32Array(x):new Uint16Array(x),1));return g}
const flat=skin(new T.MeshStandardMaterial({vertexColors:true,roughness:.86,metalness:0}));
/** A body: pictures for the two first copies, colours of its points for the closed ones. later: its pictures come while one plays. */
async function kind(n,later){const G=D.gens[n],relief=!phone&&!LEGER,mat=skin(new T.MeshStandardMaterial({roughness:relief?1:.84,metalness:0,side:n==='chien'?T.FrontSide:T.DoubleSide,color:later?0x4a3a34:0xffffff})),img=async()=>{const[c,r]=await Promise.all([W.tex(`p_${n}.webp`,true,{full:1}),relief?W.tex(`p_${n}_n.webp`,0,{full:1}):null]);mat.map=c;mat.normalMap=r;mat.color.set(0xffffff);mat.needsUpdate=true};
 if(G.trou)mat.alphaTest=.42;mat.normalScale.set(1,-1);if(!later)await img();const g=G.lod.map(body),dark=g[Math.min(2,g.length-1)],mince=phone?dark:maigre(dark);
 kinds[n]={ech:G.ech??1,pas:PAS[n]??PAS.mort,img:later?img:null,lod:g.map((h,i)=>{const at=inst(),o=mesh(h,G.lod[i].teint?flat:mat,at),fin=!phone&&h!==dark&&i<2;if(fin)o.castShadow=false;return{at,o,n:0,s:fin?ombre(mince,at):null}})}}
for(const n in D.gens)if(!only||only.includes(n))await kind(n,n==='behemoth');
/** The giant is only needed once in a match: his pictures are opened a little before. */
function charge(n){const k=kinds[n];if(k?.img){const f=k.img;k.img=null;f().catch(()=>{k.img=f})}}
// The weapons follow the last bone.
const guns={};function gun(name,parts,grip){const L=[];for(const[p,x=0,y=0,z=0]of parts)for(const m of W.single(p,'far').children){const g=m.geometry.clone().translate(x,y-.055-grip[1],z+.083+grip[0]),n=g.attributes.position.count,one=(v,c)=>new T.BufferAttribute(new Float32Array(n*c).fill(0).map((_,i)=>c===1?v:i%c?0:v),c);g.setAttribute('os',one(GUN,2));g.setAttribute('poids',one(1,2));g.setAttribute('haut',one(1,1));g.setAttribute('pli',one(1,1));g.setAttribute('peau',one(0,1));const s=m.material,at=inst();L.push({at,o:mesh(g,skin(new T.MeshStandardMaterial({map:s.map,color:s.color,roughness:s.roughness,metalness:s.metalness,metalnessMap:s.metalnessMap})),at),n:0})}guns[name]=L}
if(!only)for(const a of ARMS)gun(a.n,pieces(a),a.grip);
// Soft shadow under the feet: the big shadow of the island does not move.
const c=document.createElement('canvas');c.width=c.height=64;{const p=c.getContext('2d'),g=p.createRadialGradient(32,32,2,32,32,31);g.addColorStop(0,'rgba(0,0,0,.75)');g.addColorStop(.5,'rgba(0,0,0,.42)');g.addColorStop(1,'rgba(0,0,0,0)');p.fillStyle=g;p.fillRect(0,0,64,64)}
const blob=new T.InstancedMesh(new T.PlaneGeometry(1.25,1.25).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-5}),160);blob.frustumCulled=false;blob.renderOrder=1;blob.count=0;scene.add(blob);
const f=new T.Frustum,m4=new T.Matrix4,sp=new T.Sphere(v3(),1.4);let fine=1;
const push=(s,a,col,z=1)=>{if(s.n>=MAX)return;const i=s.n++*4,[A,B,C,D,E]=s.at;A.array[i]=a.x;A.array[i+1]=a.y;A.array[i+2]=a.z;A.array[i+3]=a.yaw;B.array[i]=a.f0;B.array[i+1]=a.f1;B.array[i+2]=a.mix;B.array[i+3]=a.pitch;C.array[i]=col[0];C.array[i+1]=col[1];C.array[i+2]=col[2];C.array[i+3]=a.size*z;D.array[i]=a.f2??a.f1;D.array[i+1]=a.fr??0;D.array[i+2]=a.jambes??0;D.array[i+3]=a.recul??0;E.array[i]=a.penX??0;E.array[i+1]=a.penZ??0;E.array[i+2]=a.bas??0;E.array[i+3]=a.flash>0?a.flash:a.team==='z'?-1:0};
/** Draws everybody: {kind, x, y, z, yaw, pitch, clip…}. */
function draw(list,cam,zoom=1){for(const n in kinds)for(const l of kinds[n].lod)l.n=0;for(const n in guns)for(const l of guns[n])l.n=0;blob.count=0;f.setFromProjectionMatrix(m4.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));const e=cam.position,q=(phone?.5:1)*zoom*fine,far=(phone?170:320)*zoom;
  for(const a of list){if(a.hidden)continue;const d=Math.hypot(a.x-e.x,a.y-e.y,a.z-e.z);if(d>far)continue;sp.center.set(a.x,a.y+.95*a.size,a.z);sp.radius=1.5*a.size;if(!f.intersectsSphere(sp))continue;const K=kinds[a.kind]??kinds.zombie1??kinds.soldat2;if(K.img)charge(a.kind);const P=K.pas,m=d/(q*a.size);let i=0;while(i<K.lod.length-1&&m>P[i])i++;push(K.lod[i],a,a.tint,K.ech);if(a.gun&&d<(phone?70:140)*zoom)for(const l of guns[a.gun])push(l,a,W1);if(a.sol!==undefined&&d<90&&blob.count<160)blob.setMatrixAt(blob.count++,m4.makeScale(a.size,1,a.size).setPosition(a.x,a.sol+.03,a.z))}
  const end=l=>{l.o.visible=l.n>0;l.o.geometry.instanceCount=l.n;if(l.s){l.s.visible=l.n>0;l.s.userData.n=l.n}if(l.n)for(const a of l.at){a.clearUpdateRanges();a.addUpdateRange(0,l.n*4);a.needsUpdate=true}};for(const n in kinds)kinds[n].lod.forEach(end);for(const n in guns)guns[n].forEach(end);blob.visible=blob.count>0;blob.instanceMatrix.needsUpdate=true}
/** The shadow of the player, who has no body to see: only the light knows of it. */
const mine={};let shown=[];
function shade(a){for(const o of shown)o.visible=false;shown=[];if(!a||phone||!kinds.soldat)return;const get=(k,L)=>mine[k]??=L.map(l=>{const at=inst(),o=mesh(l.o.geometry,rien,at);o.receiveShadow=false;return{at,o,n:0}});for(const l of[...get('corps',[kinds.soldat.lod[2]]),...(guns[a.gun]?get(a.gun,guns[a.gun]):[])]){l.n=0;push(l,a,W1);l.o.geometry.instanceCount=1;l.o.visible=true;shown.push(l.o);for(const q of l.at){q.clearUpdateRanges();q.addUpdateRange(0,4);q.needsUpdate=true}}}
const W1=[1,1,1],CL=D.clips;
/** Where the weapon is, for somebody drawn alone and close: as a matrix. */
const HF=T.DataUtils.fromHalfFloat,bm=new T.Matrix4,by=new T.Matrix4;
function hold(a,out,bone=GUN){const E=bm.elements,k=a.mix;for(let r=0;r<3;r++)for(let c=0;c<4;c++){const v=f=>HF(raw[((f|0)*NB*3+bone*3+r)*4+c]),q=a.fr??0;E[c*4+r]=v(a.f0)*(1-k)+(v(a.f1)*(1-q)+v(a.f2??a.f1)*q)*k}E[3]=E[7]=E[11]=0;E[15]=1;const s=a.size*(kinds[a.kind]?.ech??1);return out.copy(by.makeRotationY(a.yaw).scale(new T.Vector3(s,s,s)).setPosition(a.x,a.y,a.z)).multiply(bm)}
/** The space taken at rest by what follows a bone: [x0,y0,z0,x1,y1,z1]. */
function box(bone,k='raid'){const g=kinds[k].lod[1].o.geometry,P=g.attributes.position.array,O=g.attributes.os.array,w=g.attributes.poids.array,b=[9,9,9,-9,-9,-9];for(let i=0;i<O.length/2;i++)if(O[i*2]===bone&&w[i*2]>153)for(let c=0;c<3;c++){b[c]=Math.min(b[c],P[i*3+c]);b[c+3]=Math.max(b[c+3],P[i*3+c])}return b}
/** The movement this one makes of an order: its own walk, its own blow. */
function own(a,clip){if(a.puppet&&!a.remote)return clip;const g=GEANT[a.kind];if(g){if(clip.startsWith(g))return clip;if(clip==='z_frappe')return g+(a.frappe>0?a.coup==='jet'?'jet':'sol':a.hit>0?(a.cuts??0)&1?'sol':'frappe':'cri');if(clip==='z_sprint'||clip==='z_court')return g+((a.v??0)>1.72*a.size?'court':'marche');return g+(/mort/.test(clip)?'mort':LENT[clip]??'repos')}
 const L=SORTES[clip];return L?L[(a.allure??=Math.random()*12|0)%L.length]:clip}
/** Starts another movement, softly. Somebody who walks puts his feet down where the ground is: the pace comes from the real speed. */
function play(a,clip,speed=1,cut=false){clip=own(a,clip);const V=Math.abs(CL[clip][2]);if(V&&a.v>.35&&!(a.puppet&&!a.remote))speed=clamp(a.v/(V*a.size*(kinds[a.kind]?.ech??1)),.45,2);a.speed=speed;if(cut)a.cuts=(a.cuts??0)+1&15;if(a.clip===clip&&!cut)return;a.from=a.clip&&!cut?a.f1:null;a.clip=clip;a.t=cut||!CL[clip][3]?0:a.t%1||0;a.mix=a.from===null?1:0;a.f0=a.from??0}
/** How somebody falls: by where the shot came from, the head, the legs, an explosion. */
function chute(a,by,head,boum){const z=/^[zbm]_/.test(a.clip)||a.team==='z',n=z?['z_mort1','z_mort2','z_mort3','z_mort4','z_mort5','z_mort6','z_mort7']:['mort1','mort2','mort4','mort3','mort1','mort5','mort6'];if(a.kind==='gonfle')return boum||Math.random()<.5?'z_mort7':'z_mort1';if(boum)return n[6];if(a.touche<.40&&Math.random()<.8)return n[5];if(head&&Math.random()<.7)return n[4];if(by?.x===undefined)return n[Math.random()*6|0];
 const g=Math.atan2(-(a.x-by.x),-(a.z-by.z))-a.yaw,k=Math.cos(g),s=Math.sin(g);if(Math.random()<.18)return n[5];return k>.6?n[1]:k<-.6?n[0]:s>0?n[2]:n[3]}
/** Goes on with the movement; speed: how fast compared with nature. */
function step(a,dt){const[s,n,,loop]=CL[a.clip];a.t+=dt*30*a.speed/n;if(loop)a.t-=Math.floor(a.t);else a.t=Math.min(a.t,.9999);const q=a.t*n,k=Math.min(n-1,Math.floor(q));a.f1=s+k;a.fr=q-k;a.f2=s+(loop?(k+1)%n:Math.min(n-1,k+1));if(a.mix<1)a.mix=Math.min(1,a.mix+dt*5.5);if(a.flash>0)a.flash=Math.max(0,a.flash-dt*7);weight(a,dt)}
/** The weight of the body: leans when it starts, stops, turns or is hit; the shoulder takes the shot. */
function weight(a,dt){if(!(dt>0))return;const e=Math.exp(-dt*6),vx=a.alive===false?0:a.vx??0,vz=a.alive===false?0:a.vz??0;a.avx=(a.avx??vx)*e+vx*(1-e);a.avz=(a.avz??vz)*e+vz*(1-e);const c=Math.cos(a.yaw),n=Math.sin(a.yaw),dx=(vx-a.avx)*.045+vx*.008,dz=(vz-a.avz)*.045+vz*.008;let lx=dx*c-dz*n,lz=dx*n+dz*c;const l=Math.hypot(lx,lz);if(l>.17){lx*=.17/l;lz*=.17/l}
  const k=Math.min(1,dt*9);a.cx=(a.cx??0)*Math.exp(-dt*5.5);a.cz2=(a.cz2??0)*Math.exp(-dt*5.5);a.penX=(a.penX??0)+(lx+a.cx*c-a.cz2*n-(a.penX??0))*k;a.penZ=(a.penZ??0)+(lz+a.cx*n+a.cz2*c-(a.penZ??0))*k;a.recul=(a.recul??0)*Math.exp(-dt*13);const w=a.pas??0,j=a.jambes??0;a.jambes=j+(w-j)*Math.min(1,dt*7);if(/^([zcbm]_)?mort/.test(a.clip)){a.pas=0;a.penX*=.8;a.penZ*=.8}}
function make(kind,o){const a=Object.assign({kind,x:0,y:0,z:0,yaw:0,pitch:0,size:1,tint:[1,1,1],clip:'',t:Math.random(),f0:0,f1:0,mix:1,speed:1,flash:0,hidden:false},o);if(/^zombie/.test(kind)&&!a.puppet){const h=HABITS[Math.random()*HABITS.length|0];a.tint=a.tint.map((v,i)=>+(v*h[i]).toFixed(3))}return a}
return{hold,box,draw,play,step,make,shade,chute,charge,own,clips:CL,kinds:Object.keys(kinds),set fine(v){fine=v},get fine(){return fine}}}
