// The soldier of the menus: a real skeleton, movements of real people, hands that are truly on the weapon.
import * as T from 'three';
import {bytes,json,v3} from './monde.js';
import {cover} from './camos.js';
import {auBras} from './montre3.js';
import {REMPLACE} from './corps25.js';
import {la} from './avant.js';
const D=Math.PI/180,V=v3,Qn=()=>new T.Quaternion,clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ease=t=>(t=clamp(t),t*t*(3-2*t));
/** Shade of each outfit: c multiplies, s keeps the colours (1) or greys them (0). */
export const TEINTES={ombre:{g:'soldat',c:[1,1,1],s:1},sable:{g:'soldat2',c:[1,1,1],s:1},raid:{g:'raid',c:[1,1,1],s:1},...Object.fromEntries(['foret','nuit','neige','brique','acier','ocre'].map(g=>[g,{g,c:g==='nuit'?[1.4,1.4,1.45]:[1,1,1],s:1}]))};
/** The cloth of an outfit can take a pattern (camos.js), the folds stay; the helmet and the straps only take the shade. For each body: how bright its cloth is, how much of its own drawing stays. */
export const REF={soldat:[29,.32],soldat2:[7.7,.10],raid:[13,.42]},vide=(()=>{const t=new T.DataTexture(new Uint8Array([255,255,255,255]),1,1);t.needsUpdate=true;return t})(),motif=(u,w)=>{const q=w?.m,r=REF[w?.g]??REF.soldat;u.mq.value.set(q?.e?1:0,q?.e||1,r[0],q?.v??1);u.mp.value=r[1];u.ms.value=q?.s??.85;u.mot.value=q?.e?cover(q.k):vide};
/** Length in seconds of what is not a loop; the loops give the length of one turn. */
const DUREE={attente:350/30*1,verif:5.2,salut:3.4};
const FI=['Index','Middle','Ring','Pinky'];
// Fingers: bend from the back of the hand at each joint, in degrees; thumb: where its three bones point (fingers, thumb side, palm).
const MAINS={
 tir:{f:[[14,46,70],[52,128,170],[55,132,174],[58,134,176]],p:[[.55,.55,.62],[.80,.12,.58],[.86,-.10,.50]]},
 garde:{f:[[34,92,128],[36,96,134],[38,98,136],[40,98,136]],p:[[.50,.60,.62],[.74,.22,.64],[.84,.02,.56]]},
 poing:{f:[[52,128,172],[54,130,174],[56,132,176],[58,134,176]],p:[[.55,.50,.66],[.80,.05,.60],[.84,-.20,.50]]},
 charg:{f:[[26,74,104],[28,78,108],[30,80,110],[32,80,110]],p:[[.45,.55,.70],[.70,.20,.68],[.80,.02,.60]]},
 appui:{f:[[44,108,146],[46,110,150],[48,112,150],[50,112,150]],p:[[.60,.55,.58],[.84,.30,.44],[.92,.16,.36]]},
 ouvert:{f:[[8,22,34],[8,20,32],[10,24,36],[14,30,44]],p:[[.55,.76,.32],[.78,.55,.30],[.86,.42,.28]]},
 libre:{f:[[16,46,68],[22,58,84],[26,64,92],[30,68,96]],p:[[.62,.62,.46],[.84,.36,.40],[.92,.18,.34]]}};
const face=(f,u,o)=>{const z=V(-f[0],-f[1],-f[2]).normalize(),x=V(...u).cross(z).normalize(),y=z.clone().cross(x);return(o??Qn()).setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))};
// Where the weapon is, from the chest: place of the right hand, where the muzzle looks, where the top looks.
const POSES={bas:[[.135,-.235,-.245],[-.58,-.60,-.55],[-.30,.72,-.62]],marche:[[.125,-.205,-.255],[-.66,-.50,-.56],[-.25,.76,-.60]],vue:[[.105,-.120,-.300],[-.50,.30,-.82],[.52,.80,-.02]],vue2:[[.115,-.140,-.295],[-.55,.20,-.80],[.40,.88,-.05]]};
const PETIT={bas:[[.050,-.300,-.300],[-.12,-.80,-.58],[0,.58,-.80]],marche:[[.060,-.290,-.300],[-.16,-.74,-.62],[0,.62,-.76]],vue:[[.045,-.110,-.340],[-.42,.35,-.84],[.42,.86,.10]],vue2:[[.050,-.130,-.340],[-.45,.25,-.84],[.36,.92,.05]]};
const LOURD={bas:[[.20,-.36,-.16],[-.46,-.52,-.72],[-.16,.82,-.55]],marche:[[.20,-.35,-.17],[-.52,-.46,-.72],[-.16,.84,-.52]],vue:[[.19,-.30,-.20],[-.42,-.02,-.90],[.20,.98,0]],vue2:[[.19,-.31,-.20],[-.44,-.06,-.90],[.16,.98,0]]};
for(const K of[POSES,PETIT,LOURD])for(const k in K)K[k]={p:V(...K[k][0]),q:face(K[k][1],K[k][2])};
/** The portrait of an outfit, ready made. */
export const portrait=id=>{const n=`heros_buste_${id}.webp`;if(!TEINTES[id])return'';let s='';for(const c of bytes(n))s+=String.fromCharCode(c);return'data:image/webp;base64,'+btoa(s)};
export async function heros({W,gl,phone}){
const mem={},J=n=>mem[n]??=json(n);let BG=null;/** Middle of the chest patch of each body: x, height, half width. */const POCHE={...Object.fromEntries(['femme','banquise','eclipse'].map(n=>[n,[-.060,1.262,.026]])),soldat:[-.072,1.285,.031],soldat2:[-.072,1.285,.031],raid:[-.072,1.285,.031]};
/** Movements: turns of each bone from its rest, place of the pelvis and of the two ankles. */
const moves=()=>{if(BG)return BG;const d=J('heros_bouge.json'),b=bytes('perso_heros_bouge.bin').slice().buffer,o={os:d.os};for(const k in d.clips){const c=d.clips[k];o[k]={n:c.n,v:c.v,q:new Int16Array(b,c.q,c.n*d.os.length*4),p:new Float32Array(b,c.p,c.n*9)}}return BG=o};
async function image(n,color){await la(n);const fort=!phone&&!(window.CZ_PRUDENT>0)&&W.serre?.fin&&await W.serre.make(bytes(n),{fin:true,lit:()=>bytes(n),kind:color?'c':/_n\.webp$/.test(n)?'n':'d',max:!color||(navigator.deviceMemory??8)<8||gl.capabilities.maxTextureSize<8192?2048:4096});if(fort){fort.anisotropy=8;if(color)fort.colorSpace=T.SRGBColorSpace;return fort}const b=await createImageBitmap(new Blob([bytes(n)],{type:'image/webp'}),{colorSpaceConversion:'none',premultiplyAlpha:'none',...(k=>k?{resizeWidth:k,resizeHeight:k,resizeQuality:'high'}:{})(phone||window.CZ_PRUDENT>0?1024:/* the reliefs never need more than 2048: 64 MB less each on the card */!color||(navigator.deviceMemory??8)<8||gl.capabilities.maxTextureSize<8192?2048:0)}),t=new T.Texture(b);t.flipY=false;/* once the card has it, the opened picture (64 MB) is given back */t.onUpdate=()=>{t.onUpdate=null;setTimeout(()=>b.close?.(),0)};t.anisotropy=phone?4:8;if(color)t.colorSpace=T.SRGBColorSpace;t.needsUpdate=true;return t}
function shape(n){const d=J(`heros_${n}.json`),bin=bytes(`perso_heros_${d.de??n}.bin`),dv=new DataView(bin.buffer,bin.byteOffset),S=d.pas;return d.g.map(r=>{const c=r.nv,p=new Float32Array(c*3),q=new Int8Array(c*4),t=new Uint16Array(c*2),b=new Uint8Array(c*4),w=new Uint8Array(c*4),e=new Uint8Array(c*2);
 for(let i=0;i<c;i++){const o=r.v+i*S;for(let k=0;k<3;k++){p[i*3+k]=dv.getInt16(o+k*2,true)/32767*2.5;q[i*4+k]=dv.getInt8(o+10+k)}t[i*2]=dv.getUint16(o+6,true);t[i*2+1]=dv.getUint16(o+8,true);e[i*2]=dv.getUint8(o+13);for(let k=0;k<4;k++){b[i*4+k]=dv.getUint8(o+14+k);w[i*4+k]=dv.getUint8(o+18+k)}e[i*2+1]=dv.getUint8(o+22)}
 const x=r.big?new Uint32Array(r.ni):new Uint16Array(r.ni);for(let i=0;i<r.ni;i++)x[i]=r.big?dv.getUint32(r.i+i*4,true):dv.getUint16(r.i+i*2,true);
 const g=new T.BufferGeometry,s=(k,a,z,m)=>g.setAttribute(k,new T.BufferAttribute(a,z,m));s('position',p,3);s('normal',q,4,true);s('uv',t,2,true);s('skinIndex',b,4);s('skinWeight',w,4,true);s('plis',e,2,true);g.setIndex(new T.BufferAttribute(x,1));g.computeBoundingSphere();return g})}
/** Cloth: hidden places stay dark, the shade of the outfit leaves the skin alone, a soft edge of light on the fibres. */
function cloth(maps,cote){const u={ton:{value:new T.Color(1,1,1)},vif:{value:1},mot:{value:vide},mq:{value:new T.Vector4(0,1,1,1)},mp:{value:.5},ms:{value:1},ecu:{value:vide},eq:{value:new T.Vector4(0,1,1,0)}},m=new T.MeshStandardMaterial({map:maps[0],normalMap:maps[1],roughnessMap:maps[2],metalnessMap:maps[2],roughness:1,metalness:1,side:cote?T.DoubleSide:T.FrontSide});m.normalScale.set(1.15,-1.15);
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec2 plis;varying vec2 vP;varying vec3 vRp,vRn;').replace('#include <uv_vertex>','#include <uv_vertex>\nvP=plis;vRp=position;vRn=normal;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vP;varying vec3 vRp,vRn;uniform vec3 ton;uniform float vif,mp,ms;uniform sampler2D mot,ecu;uniform vec4 mq,eq;').replace('#include <map_fragment>','#include <map_fragment>\n{float g=dot(diffuseColor.rgb,vec3(.3,.59,.11));vec3 c=mix(vec3(g),diffuseColor.rgb,vif)*ton;vec3 w=pow(abs(normalize(vRn)),vec3(4.));w/=w.x+w.y+w.z;vec3 q=vRp*mq.y;vec3 t=texture2D(mot,q.zy).rgb*w.x+texture2D(mot,q.xz).rgb*w.y+texture2D(mot,q.xy).rgb*w.z;t=mix(vec3(dot(t,vec3(.3,.59,.11))),t,ms);c=mix(c,t*mq.w*clamp(pow(max(g,0.)*mq.z,mp),.32,1.7),mq.x*step(.95,vP.y));diffuseColor.rgb=mix(diffuseColor.rgb,min(c,vec3(.86)),vP.y);vec2 e=(vRp.xy-eq.xy)/eq.z*vec2(-1.,1.);vec4 b=texture2D(ecu,e*.5+.5);diffuseColor.rgb=mix(diffuseColor.rgb,b.rgb,b.a*eq.w*step(max(abs(e.x),abs(e.y)),.98)*step(vRn.z,-.2));}').replace('#include <aomap_fragment>','{float o=vP.x;reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o*o;reflectedLight.directDiffuse*=.45+.55*o;reflectedLight.directSpecular*=.3+.7*o;float f=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);reflectedLight.indirectDiffuse*=1.+f*1.1*(1.-metalnessFactor);}')};
 m.customProgramCacheKey=()=>'heros';m.userData.u=u;return m}
const bodies={};
/** A body: shape and pictures, kept while somebody uses it. */
const body=n=>{const B=bodies[n]??={n:0,p:open(n)};B.n++;return B.p};
const open=n0=>(async()=>{const n=window.FICHIERS?.[`heros_${REMPLACE[n0]}.json`]?REMPLACE[n0]:n0;/* a body nobody has chosen yet may still be on its way */await la(`heros_${n}.json`);await la(`perso_heros_${J(`heros_${n}.json`).de??n}.bin`);const g=shape(n),d=J(`heros_${n}.json`),L=[];for(const p of'ab')for(const c of'cnr')L.push(image(`heros_${c==='c'?n:d.relief?.[p]??(typeof d.relief==='string'?d.relief:n)}_${p}_${c}.webp`,c==='c'));const t=await Promise.all(L);return{g,d,t,H:d.tete.map(p=>V(...p))}})();
async function make(tenue='ombre'){moves();const ecu=(m,g)=>{const u=m.material.userData.u,t=S.ec;u.ecu.value=t??vide;u.eq.value.set(...(B?.d.poche??POCHE[g]??POCHE.soldat),t&&m===S.m[B?.d.base==='femme'&&!B.d.poche?1:0]?1:0)};
const o=new T.Group,S={};let B=null,cur=null,busy=0,gone=false,want='';
const NM=J('heros_soldat.json').os,PAR=J('heros_soldat.json').par,NB=NM.length,I=Object.fromEntries(NM.map((n,i)=>[n,i])),AN=moves().os.map(n=>I[n]);
const bones=NM.map(n=>{const b=new T.Bone;b.name=n;return b});PAR.forEach((p,i)=>p<0?o.add(bones[i]):bones[p].add(bones[i]));
const off=NM.map(()=>V()),X=NM.map(()=>V()),R=NM.map(Qn);let H,K={},M=null,gunK=null;
const mk=()=>({q:NM.map(Qn),pel:V(),pied:[V(),V()],gp:V(),gq:Qn(),wr:0,wl:0,tete:V(),L:'garde',R:'tir',mag:0,pente:0,allure:0});
let A=mk(),Z=mk(),G=mk();const T1=V(),T2=V(),T3=V(),T4=V(),T5=V(),q1=Qn(),q2=Qn(),q3=Qn(),m1=new T.Matrix4;
const basis=(f,t,out)=>{const F=T1.copy(f).normalize(),U=T2.copy(t).addScaledVector(F,-t.dot(F)).normalize(),P=T3.crossVectors(F,U);return out.setFromRotationMatrix(m1.makeBasis(F,U,P))};
/** What depends on the proportions of the body. */
function measure(){for(let i=0;i<NB;i++){off[i].copy(H[i]);if(PAR[i]>=0)off[i].sub(H[PAR[i]]);bones[i].position.copy(off[i])}
 const u=(a,b)=>H[I[b]].clone().sub(H[I[a]]);for(const s of['Left','Right']){const k=s==='Left'?1:-1,f=u(s+'Hand',s+'HandMiddle1').normalize(),t=u(s+'HandPinky1',s+'HandIndex1');t.addScaledVector(f,-t.dot(f)).normalize();const p=f.clone().cross(t).multiplyScalar(k);
  // From the rest of this hand to the one of the grips: fingers -z, thumb +y, palm +x (left) or -x (right).
  const a=new T.Matrix4().makeBasis(f,t,p),b=new T.Matrix4().makeBasis(V(0,0,-1),V(0,1,0),V(k,0,0));const c=Qn().setFromRotationMatrix(b.multiply(a.transpose()));
  const up=u(s+'Arm',s+'ForeArm'),lo=u(s+'ForeArm',s+'Hand'),h=up.clone().cross(lo).normalize();
  K[s]={k,f,t,p,c,l1:up.length(),l2:lo.length(),u0:up.clone().normalize(),l0:lo.clone().normalize(),h0:h,a:I[s+'Arm'],b:I[s+'ForeArm'],h:I[s+'Hand'],long:u(s+'Hand',s+'HandMiddle1').length(),
   doigts:FI.map(n=>[1,2,3].map(j=>I[s+'Hand'+n+j])),pouce:[1,2,3].map(j=>I[s+'HandThumb'+j]),
   T:I[s+'UpLeg'],C:I[s+'Leg'],F:I[s+'Foot'],O:I[s+'ToeBase'],t1:u(s+'UpLeg',s+'Leg').length(),t2:u(s+'Leg',s+'Foot').length(),td:u(s+'UpLeg',s+'Leg').normalize(),cd:u(s+'Leg',s+'Foot').normalize(),toe:u(s+'Foot',s+'ToeBase')};
  for(const L of[...K[s].doigts,K[s].pouce])for(let j=0;j<3;j++){const d=j<2?H[L[j+1]].clone().sub(H[L[j]]):H[L[2]].clone().sub(H[L[1]]);L['d'+j]=d.normalize()}}
 K.jambe=H[I.Hips].y/J('heros_soldat.json').tete[I.Hips][1]}
// ---------- Movements ----------
function read(c,t,P){const C=moves()[c],n=C.n,f=(t%1+1)%1*n,i=Math.floor(f)%n,k=f-Math.floor(f),N=AN.length,I4=[(i+n-1)%n,i,(i+1)%n,(i+2)%n],k2=k*k,k3=k2*k,w=[(-k3+2*k2-k)/2,(3*k3-5*k2+2)/2,(-3*k3+4*k2+k)/2,(k3-k2)/2];
 for(let b=0;b<N;b++){let x=0,y=0,z=0,o=0;const r=(i*N+b)*4;for(let j=0;j<4;j++){const e=(I4[j]*N+b)*4,q=C.q,g=q[e]*q[r]+q[e+1]*q[r+1]+q[e+2]*q[r+2]+q[e+3]*q[r+3]<0?-w[j]:w[j];o+=q[e]*g;x+=q[e+1]*g;y+=q[e+2]*g;z+=q[e+3]*g}P.q[AN[b]].set(x,y,z,o).normalize()}
 const v=(m,o)=>o.set(...[0,1,2].map(x=>I4.reduce((s,e,j)=>s+C.p[(e*3+m)*3+x]*w[j],0)));v(0,P.pel);v(1,P.pied[0]);v(2,P.pied[1])}
/** Something that moves along marked points: [[time, value]…], softly. */
const way=(L,t)=>{if(t<=L[0][0])return L[0][1];for(let i=1;i<L.length;i++)if(t<L[i][0]){const a=L[i-1],b=L[i];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]))}return L[L.length-1][1]};
const pose=n=>(!M?POSES:M.a.small?PETIT:M.a.spin||M.a.size>=100&&M.a.hipz?LOURD:POSES)[n];
const turn=(P,b,x,y,z=0)=>{q3.setFromEuler(new T.Euler(x,y,z,'YXZ'));P.q[b].premultiply(q3)};
/** Turns the head (y left, x up), the neck and the chest take their share. */
const look=(P,x,y)=>P.tete.set(x,y,0);
const LOOK=[[0,0],[1.6,0],[2.5,24],[4.1,27],[5.1,4],[6.3,-2],[7.2,-26],[8.8,-22],[9.9,-3],[11.67,0]],LOOKX=[[0,-3],[2.6,2],[4.8,-6],[7.2,3],[9.6,-4],[11.67,-3]],POIDS=[[0,-1],[4.6,-.8],[6.2,1],[10,.85],[11.67,-1]];
const GENOU={p:V(.150,-.215,-.250),q:face([-.90,-.16,-.40],[-.10,.95,-.30])};
const CLIPS={
 assis:{loop:1,T:()=>DUREE.attente,f(P,t,s){read('idle_neutral_01',t,P);const b=Math.sin(s*Math.PI*2/3.89);P.pel.set(0,0,0);P.pied[0].set(-.055,.375+.010*Math.sin(s*1.7),-.475+.030*Math.sin(s*1.26));P.pied[1].set(.045,.400+.010*Math.sin(s*1.5+2),-.455+.030*Math.sin(s*1.08+1.9));
   turn(P,I.Hips,.10,0);turn(P,I.Spine1,-.05,0);turn(P,I.Spine2,-.10+.014*b,0);for(const n of['LeftFoot','RightFoot'])turn(P,I[n],-.30+.05*Math.sin(s*1.2+(n[0]==='L'?0:2)),n[0]==='L'?.10:-.10);
   P.gp.copy(GENOU.p);P.gq.copy(GENOU.q);P.gp.y+=.005*b;P.wr=P.wl=1;look(P,way([[0,-9],[1.5,-13],[3.4,-3],[7.4,-1],[9.5,-6],[11.67,-9]],s)*D,way([[0,14],[1.4,10],[3.2,24],[7.6,27],[9.4,8],[11.67,14]],s)*D)}},
 attente:{loop:1,T:()=>DUREE.attente,f(P,t,s){read('idle_neutral_01',t,P);const w=way(POIDS,s)*.5,b=Math.sin(s*Math.PI*2/3.89);P.pel.x+=w*.050;P.pel.y+=.024;turn(P,I.Hips,0,w*.06,w*.075);
   turn(P,I.Spine2,.016*b,0);const g=pose('bas');P.gp.copy(g.p);P.gq.copy(g.q);P.gp.y+=.006*b;P.gq.premultiply(q3.setFromEuler(new T.Euler(.02*b+.03*Math.sin(s*Math.PI*2/11.67+1),.03*Math.sin(s*Math.PI*4/11.67),0)));P.wr=P.wl=1;look(P,way(LOOKX,s)*D,way(LOOK,s)*D);ecart(P,.022)}},
 verif:{T:()=>DUREE.verif,f(P,t,s){read('idle_neutral_01',.02+s/40,P);P.pel.y+=.024;const a=pose('bas'),b=pose('vue'),c=pose('vue2'),k=way([[0,0],[.62,1],[4.25,1],[5.1,0]],s),j=way([[1.0,0],[1.5,1],[2.7,1],[3.1,0]],s);
   const x=b.p.clone().lerp(c.p,j),y=b.q.clone().slerp(c.q,j);P.gp.copy(a.p).lerp(x,k);P.gq.copy(a.q).slerp(y,k);const bump=!M?.mo?0:way([[2.98,0],[3.06,1],[3.2,0]],s)*.6+way([[3.62,0],[3.69,1],[3.9,0]],s);P.gp.y+=bump*.022;P.gq.premultiply(q3.setFromEuler(new T.Euler(bump*.05,0,0)));P.wr=P.wl=1;P.mag=s;
   look(P,way([[0,-2],[.5,-26],[1.35,-28],[1.8,-20],[2.4,-19],[2.9,-29],[4.0,-24],[4.7,-3],[5.2,-3]],s)*D,way([[0,0],[.5,10],[1.4,12],[1.9,20],[2.4,20],[2.9,11],[4.0,8],[4.6,0]],s)*D);ecart(P,.022)}},
 marche:{loop:1,pas:1,T:()=>C1('walk_neutral').n/30/K.jambe,v:()=>C1('walk_neutral').v*K.jambe,f(P,t,s){read('walk_neutral',t,P);P.wr=P.wl=0;const g=pose('marche');P.gp.copy(g.p);P.gq.copy(g.q);look(P,1*D,0);turn(P,I.Spine,.030,0);turn(P,I.Spine1,.035,0);turn(P,I.Spine2,.03,0)}},
 marche_arme:{loop:1,pas:1,T:()=>C1('walk_neutral').n/30/K.jambe,v:()=>C1('walk_neutral').v*K.jambe,f(P,t){read('walk_neutral',t,P);const g=pose('marche'),a=t*Math.PI*2;P.gp.copy(g.p);P.gq.copy(g.q);P.gp.y+=.010*Math.sin(a*2+.6);P.gp.x+=.010*Math.sin(a);P.gq.premultiply(q3.setFromEuler(new T.Euler(.022*Math.sin(a*2+1.2),.035*Math.sin(a+.4),0)));P.wr=P.wl=1;look(P,-2*D,0)}},
 rampe:{loop:1,pas:1,T:()=>C1('walk_neutral').n/30/K.jambe,v:()=>C1('walk_neutral').v*K.jambe*.82,f(P,t,s){CLIPS.marche_arme.f(P,t,s);P.pente=S.pente;P.pied[0].z*=.82;P.pied[1].z*=.82;P.pel.y-=.012;turn(P,I.Spine,-.05,0);turn(P,I.Spine1,-.05,0);turn(P,I.Spine2,-.04,0);look(P,4*D,0)}},
 salut:{T:()=>DUREE.salut,f(P,t,s){CLIPS.attente.f(P,.02+s/60,s*.2);const n=way([[0,0],[.45,3],[.95,-17],[1.35,-13],[1.8,2],[2.4,0]],s);look(P,n*D,way([[0,0],[.5,4],[2.2,4],[3.2,0]],s)*D);turn(P,I.Spine2,way([[.3,0],[1.0,-.055],[1.9,0]],s),0);P.gp.y+=way([[.3,0],[1.0,.03],[1.9,0]],s)}}};
const C1=n=>moves()[n];
/** Feet a little apart, toes out: a man who stands well. */
function ecart(P,k){P.pied[0].x-=k;P.pied[1].x+=k;P.pied[0].z-=.035;P.pied[1].z+=.03}
function blend(P,Q,k,o){for(const i of AN){q1.copy(Q.q[i]);o.q[i].copy(P.q[i]).slerp(q1,k)}for(const n of['pel','gp','tete'])o[n].copy(P[n]).lerp(Q[n],k);o.pied[0].copy(P.pied[0]).lerp(Q.pied[0],k);o.pied[1].copy(P.pied[1]).lerp(Q.pied[1],k);o.gq.copy(P.gq).slerp(Q.gq,k);for(const n of['wr','wl','pente','allure'])o[n]=P[n]+(Q[n]-P[n])*k;o.mag=Q.mag||P.mag;return o}
// ---------- The skeleton ----------
function chain(i){const p=PAR[i];X[i].copy(off[i]).applyQuaternion(R[p]).add(X[p])}
const E1=V(),E2=V(),E3=V(),E4=V(),E5=V(),Bq=Qn(),Cq=Qn(),Dq=Qn();
const hinge=(d,h,out)=>{const a=E5.copy(h).addScaledVector(d,-h.dot(d)).normalize();return out.setFromRotationMatrix(m1.makeBasis(d,a,T5.crossVectors(d,a)))};
/** Two-bone arm: wrist at w, hand turned as q, elbow towards pole. k: how much. */
function arm(s,w,q,pole,k){const L=K[s],a=X[L.a],v=E1.copy(w).sub(a),l=clamp(v.length(),.12,(L.l1+L.l2)*.9985),x=(L.l1*L.l1-L.l2*L.l2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.l1*L.l1-x*x));v.normalize();const p=E2.copy(pole).addScaledVector(v,-pole.dot(v)).normalize(),e=E3.copy(a).addScaledVector(v,x).addScaledVector(p,y),u=E4.copy(e).sub(a).normalize(),h=V().crossVectors(p,v).normalize().multiplyScalar(Math.sign(V().crossVectors(L.u0,L.l0).dot(L.h0))),lo=V().copy(a).addScaledVector(v,l).sub(e).normalize();
 // The elbow bends the way it was built.
 h.crossVectors(u,lo).normalize();hinge(L.u0,L.h0,Bq).invert();hinge(u,h,Cq).multiply(Bq);R[L.a].slerp(Cq,k);hinge(L.l0,L.h0,Bq).invert();hinge(lo,h,Cq).multiply(Bq);
 // Half of the turn of the wrist is made by the forearm.
 Dq.copy(Cq).invert().premultiply(q);const d=Dq.x*lo.x+Dq.y*lo.y+Dq.z*lo.z,n=Math.hypot(d,Dq.w)||1;q3.set(lo.x*d/n,lo.y*d/n,lo.z*d/n,Dq.w/n);if(q3.w<0)q3.set(-q3.x,-q3.y,-q3.z,-q3.w);Bq.identity().slerp(q3,.5);Cq.premultiply(Bq);R[L.b].slerp(Cq,k);R[L.h].slerp(q,k);chain(L.b);chain(L.h)}
/** Leg: the ankle at w; the knee stays on its side. */
function leg(s,w){const L=K[s],a=X[L.T],k0=E2.copy(L.td).applyQuaternion(R[L.T]).multiplyScalar(L.t1),e0=E3.copy(L.cd).applyQuaternion(R[L.C]).multiplyScalar(L.t2).add(k0),v=E1.copy(w).sub(a),l=clamp(v.length(),.2,(L.t1+L.t2)*.9992);v.normalize();const d0=e0.clone().normalize(),p=k0.clone().addScaledVector(d0,-k0.dot(d0)),fw=V(0,0,-.05).applyQuaternion(R[L.T]);p.add(fw);p.addScaledVector(v,-p.dot(v)).normalize();
 const x=(L.t1*L.t1-L.t2*L.t2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.t1*L.t1-x*x)),u=v.clone().multiplyScalar(x).addScaledVector(p,y),lo=v.clone().multiplyScalar(l).sub(u).normalize();u.normalize();
 q1.setFromUnitVectors(k0.normalize(),u);R[L.T].premultiply(q1);q1.setFromUnitVectors(E4.copy(L.cd).applyQuaternion(R[L.C]),lo);R[L.C].premultiply(q1);chain(L.C);chain(L.F)}
/** The fingers take the shape of what they hold. */
function fingers(s,name,name2,k){const L=K[s],c=MAINS[name],e=MAINS[name2]??c,h=R[L.h],f=T1.copy(L.f).applyQuaternion(h),t=T2.copy(L.t).applyQuaternion(h),p=T3.copy(L.p).applyQuaternion(h),d=T4;let pr=h;
 L.doigts.forEach((g,i)=>{pr=h;for(let j=0;j<3;j++){const a=(c.f[i][j]*(1-k)+e.f[i][j]*k)*D;d.copy(f).multiplyScalar(Math.cos(a)).addScaledVector(p,Math.sin(a)).addScaledVector(t,(1-j)*.05*(1.5-i)*(1-Math.min(1,a))).normalize();T5.copy(g['d'+j]).applyQuaternion(pr);q1.setFromUnitVectors(T5,d);R[g[j]].copy(pr).premultiply(q1);pr=R[g[j]]}});
 pr=h;L.pouce.forEach((b,j)=>{const a=c.p[j],z=e.p[j],m=i=>a[i]*(1-k)+z[i]*k;d.copy(f).multiplyScalar(m(0)).addScaledVector(t,m(1)).addScaledVector(p,m(2)).normalize();T5.copy(L.pouce['d'+j]).applyQuaternion(pr);q1.setFromUnitVectors(T5,d);R[b].copy(pr).premultiply(q1);pr=R[b]})}
const gunP=V(),gunQ=Qn(),wL=V(),qL=Qn(),wR=V(),qR=Qn(),chest=Qn();
const held=(g,w,q,s)=>{q.copy(gunQ).multiply(g.q);w.copy(g.w).applyQuaternion(gunQ).add(gunP);
 // The palm of this glove is a little deeper than the one of the game.
 E1.set(0,0,1).applyQuaternion(q);w.addScaledVector(E1,Math.max(0,K[s].long-.098));q.multiply(K[s].c)};
function finish(P){for(let i=0;i<NB;i++)R[i].copy(P.q[i]);
 const h=P.tete;for(const[b,x,y]of[['Spine1',.04,.10],['Spine2',.06,.12],['Neck',.30,.28],['Head',.60,.50]]){q3.setFromEuler(new T.Euler(h.x*x,h.y*y,0,'YXZ'));
  if(b[0]==='S'){const i=I[b];R[i].premultiply(q3);for(const n of['Spine2','Neck','Head','LeftShoulder','RightShoulder','LeftArm','RightArm','LeftForeArm','RightForeArm','LeftHand','RightHand'])if(n!==b)R[I[n]].premultiply(q3)}else{R[I[b]].premultiply(q3);if(b==='Neck')R[I.Head].premultiply(q3)}}
 X[I.Hips].copy(P.pel).multiplyScalar(K.jambe).add(H[I.Hips]);
 // Feet: where they were put, on the slope too; the pelvis comes down when a leg is too short.
 const g=Math.tan(P.pente*D),F=['Left','Right'].map((s,i)=>{const L=K[s],w=P.pied[i].clone().multiplyScalar(K.jambe).add(H[L.F]);w.y+=-w.z*g;if(P.pente){const sole=clamp(1-(w.y+w.z*g-H[L.F].y)/.10);q3.setFromEuler(new T.Euler(P.pente*D*(.35+.65*sole),0,0));R[L.F].premultiply(q3);R[L.O].premultiply(q3)}return w});
 if(P.pente)X[I.Hips].y+=-X[I.Hips].z*g-.012;let low=0;const mou=.005+Math.abs(P.pente)*.0010;for(const[i,s]of['Left','Right'].entries()){const L=K[s],a=E1.copy(off[L.T]).applyQuaternion(R[I.Hips]).add(X[I.Hips]),dx=a.x-F[i].x,dz=a.z-F[i].z,r=(L.t1+L.t2)*(P.pente?.992:.9965),m=Math.sqrt(Math.max(0,r*r-dx*dx-dz*dz));low+=Math.exp((a.y-F[i].y-m)/mou)}X[I.Hips].y-=mou*Math.log(1+low);
 for(let i=1;i<NB;i++)if(!/Hand.*\d|Arm|Hand$/.test(NM[i])||/Arm$/.test(NM[i]))chain(i);for(const[i,s]of['Left','Right'].entries()){leg(s,F[i]);chain(K[s].O)}
 for(const s of['Left','Right']){chain(K[s].a);chain(K[s].b);chain(K[s].h)}
 let cl='libre',cr='libre',kl=0,kr=0,cl2='libre';
 if(M&&(P.wr>.001||P.wl>.001)){const a=M.a;chest.copy(R[I.Hips]).slerp(R[I.Spine2],.8);gunQ.copy(chest).multiply(P.gq);gunP.copy(P.gp).applyQuaternion(chest).add(X[I.Spine2]);E1.set(0,a.grip[1],-a.grip[0]).applyQuaternion(gunQ);gunP.sub(E1);
  // The shoulders follow the weapon.
  if(P.mag>0&&M.mo){const k=way([[0,0],[.62,1],[4.25,1],[5.1,0]],P.mag);let z=0,x=0;Bq.copy(chest).invert();const mou=(v,m)=>m*Math.log(1+Math.exp(v/m));for(const w of[a.atMag.w,a.left.w]){E1.copy(w).applyQuaternion(gunQ).add(gunP).sub(X[I.Spine2]).applyQuaternion(Bq);z+=Math.exp((E1.z+.285)/.03);if(w===a.atMag.w)x=mou(E1.x-.045,.03)}gunP.add(E1.set(-x*k,0,-.03*Math.log(1+z)*k).applyQuaternion(chest))}
  held(a.right,wR,qR,'Right');const V2=magazine(P,a);for(const[s,w]of[['Right',wR],['Left',wL]]){const L=K[s],i=I[s+'Shoulder'],c=X[i],r=E1.copy(X[L.a]).sub(c),d=E2.copy(w).sub(X[L.a]),x=clamp((d.length()-(L.l1+L.l2)*.72)*.9,0,.10);d.normalize();const t=E3.copy(r).addScaledVector(d,x).normalize();q1.setFromUnitVectors(r.normalize(),t);R[i].premultiply(q3.identity().slerp(q1,(s==='Right'?P.wr:P.wl)));chain(L.a)}
  arm('Right',wR,qR,T4.set(.62,-.70,.42).applyQuaternion(chest),P.wr);arm('Left',wL,qL,T4.set(-.62,-.80,.10).lerp(E5.set(-.95,-.42,-.42),P.mag>0&&M.mo?way([[.3,0],[.9,1],[3.7,1],[4.6,0]],P.mag):0).applyQuaternion(chest),P.wl);kr=P.wr;kl=P.wl;cr=a.right.c in MAINS?a.right.c:'tir';if(a.gros)cr='poing';[cl,cl2]=V2;fingers('Right','libre',cr,kr);if(P.mag>0&&V2[2]!==undefined)fingers('Left',cl,cl2,V2[2]);else fingers('Left','libre',cl,kl)}
 else{fingers('Right','libre','libre',0);fingers('Left','libre','libre',0);if(M?.mo)rest(M.mo)}
 bones[0].position.copy(X[0]);for(let i=0;i<NB;i++){const p=PAR[i];if(p<0)bones[i].quaternion.copy(R[i]);else bones[i].quaternion.copy(R[p]).invert().multiply(R[i])}
 if(M){const on=P.wr>.5;M.o.visible=on&&!S.sansArme;if(on){M.o.quaternion.copy(gunQ);M.o.position.copy(gunP)}}}
const rest=m=>{if(m.userData.h0){m.position.copy(m.userData.h0.p);m.quaternion.copy(m.userData.h0.q)}};
const gA={w:V(),q:Qn()},MK=(p,q)=>({w:p,q});
/** The left hand: on the fore-end, or busy with the magazine. Returns the shape of the fingers. */
function magazine(P,a){const s=P.mag,m=M.mo;if(!(s>0)){if(m)rest(m);held(a.left,wL,qL,'Left');return[a.left.c in MAINS?a.left.c:'garde']}
 if(!m){held(a.left,wL,qL,'Left');return[a.left.c in MAINS?a.left.c:'garde']}
 const at=a.atMag,g=a.left;
 const U=V(...M.sort),hors=at.w.clone().addScaledVector(U,a.size>=100?.09:.16),vu=V(-.115,-.215,-.375).applyQuaternion(chest).add(X[I.Spine2]).sub(gunP).applyQuaternion(Bq.copy(gunQ).invert()),qv=Qn().setFromEuler(new T.Euler(.25,.35,-.95)).multiply(at.q),sous=at.w.clone().addScaledVector(U,.10),tape=at.w.clone().addScaledVector(U,.012);
 const N=[[.55,g.w,g.q],[1.05,at.w,at.q],[1.18,at.w,at.q],[1.50,hors,at.q],[1.90,vu,qv],[2.40,vu,qv],[2.78,hors,at.q],[3.02,at.w,at.q],[3.12,at.w,at.q],[3.44,sous,at.q],[3.63,tape,at.q],[3.78,tape,at.q],[4.45,g.w,g.q]];
 let i=1;while(i<N.length-1&&s>N[i][0])i++;const A0=N[i-1],B0=N[i],k=ease((s-A0[0])/(B0[0]-A0[0]));gA.w.copy(A0[1]).lerp(B0[1],k);gA.q.copy(A0[2]).slerp(B0[2],k);if(i===1||i===N.length-1){gA.w.addScaledVector(U,Math.sin(k*Math.PI)*.07);gA.w.x-=Math.sin(k*Math.PI)*.05}
 if(m){rest(m);if(s>1.18&&s<3.02){const h=m.userData.h0,dq=gA.q.clone().multiply(at.q.clone().invert());m.quaternion.copy(dq).multiply(h.q);m.position.copy(h.p).sub(at.w).applyQuaternion(dq).add(gA.w)}}
 held(gA,wL,qL,'Left');const c=g.c in MAINS?g.c:'garde';if(s<1.05)return[c,'charg',ease((s-.5)/.5)];if(s<3.12)return['charg','charg',0];if(s<3.44)return['charg','ouvert',ease((s-3.12)/.25)];if(s<3.8)return['ouvert','ouvert',0];return['ouvert',c,ease((s-3.8)/.6)]}
// ---------- What the others use ----------
let clip='',t=0,sp=1,loop=true,fade=1,fdur=.35,avant=null;
const len=n=>CLIPS[n].T();
function play(n,{fondu=.35,vitesse=1,boucle}={}){if(!CLIPS[n])throw Error('mouvement '+n);if(clip===n){sp=vitesse;loop=boucle??!!CLIPS[n].loop;if(!loop&&t>=1)t=0;return}
 const walk=CLIPS[n].pas&&CLIPS[clip]?.pas;if(clip&&fondu>0){avant=fade>=1?{clip,t,sp}:null;blend(G,G,0,Z);fade=0;fdur=fondu;S.a=S.allure}else{fade=1;S.a=0}clip=n;if(!walk)t=0;sp=vitesse;loop=boucle??!!CLIPS[n].loop;if(!B)return;S.allure=CLIPS[n].v?CLIPS[n].v()*sp*(fade<1?0:1):0}
function step(dt){if(!H||!clip)return;const C=CLIPS[clip],L=len(clip);const n=t+dt*sp/L;S.fini=!loop&&n>=1;t=loop?n%1:Math.min(1,n);for(const k of['mag','pente','allure'])A[k]=0;C.f(A,t,t*L);A.allure=C.v?C.v()*sp:0;
 if(fade<1){fade=Math.min(1,fade+dt/fdur);if(avant){const O=CLIPS[avant.clip],l=O.T();avant.t+=dt*avant.sp/l;const u=O.loop?avant.t%1:Math.min(1,avant.t);for(const k of['mag','pente','allure'])Z[k]=0;O.f(Z,O.pas&&C.pas?t:u,u*l)}blend(Z,A,ease(fade),G);S.allure=S.a+(A.allure-S.a)*ease(fade)}else{blend(A,A,0,G);S.allure=A.allure}finish(G)}
/** The watch of the player, at the end of his left sleeve. */
const BM=auBras(bones[I.LeftForeArm]),cale=()=>{const L=K.Left,x=L.l0.clone(),y=L.p.clone().negate();y.addScaledVector(x,-y.dot(x)).normalize();const z=x.clone().cross(y);BM.nid.matrix.makeBasis(x.clone().multiplyScalar(.93),y.clone().multiplyScalar(.915),z.clone().multiplyScalar(.95)).setPosition(x.multiplyScalar(L.l2*.93).addScaledVector(y,.002).addScaledVector(z,.003));BM.nid.matrixWorldNeedsUpdate=true};S.montre=id=>{BM.met(id);BM.tick(null)};
/** Puts on an outfit; the old one stays until the new one is ready. */
async function wear(id){want=id;const w=TEINTES[id]??TEINTES[Object.keys(TEINTES).find(k=>TEINTES[k].g===id)]??TEINTES.ombre;if(cur!==w.g){const b=await body(w.g);if(gone||want!==id){drop(w.g);return}
 const old=B;for(const m of S.m??[]){o.remove(m);m.material.dispose();m.skeleton.dispose()}H=b.H;measure();cale();for(let i=0;i<NB;i++)bones[i].quaternion.identity();bones[0].position.copy(H[0]);const inv=H.map(p=>new T.Matrix4().makeTranslation(-p.x,-p.y,-p.z));S.m=b.g.map((g,i)=>{const m=new T.SkinnedMesh(g,cloth(b.t.slice(i*3,i*3+3),w.g!=='raid'||1));m.frustumCulled=false;m.castShadow=m.receiveShadow=true;if(b.d.eclat)m.material.color.setScalar(b.d.eclat[i]);/* the woman: nothing of metal on her, holes in the picture of her hair */if(b.d.base==='femme'){m.material.metalness=0;if(i)m.material.alphaTest=.4}m.bind(new T.Skeleton(bones,inv),new T.Matrix4);o.add(m);return m});if(old)drop(cur);cur=w.g;B=b;/* her sleeve is thinner: so is the strap of the watch (corps: BM) */if(typeof BM!=='undefined'&&b.d.base==='femme')BM.nid.matrix.scale(new T.Vector3(.79,.79,.79))}
 for(const m of S.m){m.material.userData.u.ton.value.setRGB(...w.c);m.material.userData.u.vif.value=w.s;motif(m.material.userData.u,m===S.m[0]?w:{g:w.g});ecu(m,w.g)}if(clip)step(0)}
/** The weapon in his hands: the record of an arsenal (after fitOut), or nothing. */
function arme(a){if(M){if(M.mo)rest(M.mo);M.o.position.set(0,0,0);M.o.quaternion.identity();M.o.visible=false;M.chez?.add(M.o)}M=null;if(!a)return;a=a.o?a:a.userData?.arme;if(!a?.right)return;const mo=a.obus?null:a.mo??null;if(mo)mo.userData.h0={p:mo.position.clone(),q:mo.quaternion.clone()};const chez=a.o.parent===o?null:a.o.parent;o.add(a.o);a.o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});M={a,o:a.o,mo,chez,sort:a.n==='AK-47'||a.n==='M249'?[0,-.94,-.34]:a.small?[0,-.97,.22]:[0,-1,.02]};if(clip)step(0)}
await wear(tenue);
/** The emblem of the player, sewn on the vest. */
S.ecusson=t=>{S.ec=t;for(const m of S.m??[])ecu(m,cur)};
S.pente=13.5;S.allure??=0;return Object.defineProperties(S,Object.getOwnPropertyDescriptors({o,play,step,tenue:wear,arme,bones:Object.fromEntries(NM.map((n,i)=>[n,bones[i]])),duree:n=>len(n),get clip(){return clip},get t(){return clip?t*len(clip):0},set t(v){t=v/len(clip)},clips:Object.keys(CLIPS),dispose(){gone=true;arme(null);for(const m of S.m??[]){m.material.dispose();m.skeleton.dispose()}o.removeFromParent();if(cur)drop(cur);cur=null;S.m=null}}))}
/** Nobody wears it any more: the memory comes back. */
function drop(n){const B=bodies[n];if(!B||--B.n>0)return;delete bodies[n];B.p.then(b=>{for(const g of b.g)g.dispose();for(const t of b.t){t.userData.oublie?.();t.dispose();t.image?.close?.()}})}
return{make,teintes:TEINTES}}
