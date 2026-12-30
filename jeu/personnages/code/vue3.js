// The third person, by choice: the body of the player, whose arms follow the hands of the first person; the eye behind the shoulder; where the shots go.
import * as T from 'three';
import {v3,json} from './monde.js';
import {TEINTES,motif,vide as blanc} from './heros.js';
import {FEMMES} from './femme.js';
import {TENUES} from './vitrine.js';
import {K as MEMBRES,avec,tient} from './squelette.js';
import {VERS,mere,partage,poignetDe} from './corps.js';
import {auBras} from './montre3.js';
const PI=Math.PI,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=t=>(t=clamp(t),t*t*(3-2*t)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),mix=(a,b,k)=>a+(b-a)*k,Q=()=>new T.Quaternion;
const AX=v3(1,0,0),AY=v3(0,1,0),AZ=v3(0,0,1),R0=.28;
/** Where the eye stands behind the player, in metres: side, up, back. */
const RECUL={debout:[.52,.16,2.45],court:[.46,.14,2.85],bas:[.48,.14,2.15],vise:[.49,.08,1.30],mort:[0,.05,3.1],chute:[.25,1.1,4.6],voile:[.9,.9,6.6],tyro:[.55,-.1,3.7],eau:[.40,.45,3.1]};
/** The natural pace of each movement, in metres a second. */
const ALLURES=[['marche',1.4],['trot',2.41],['court',3.07],['vite',5.84]];
/** The skeleton of the matches at rest: head of each bone; its parent; where the fingers point and the side of the thumb. */
const OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head',...['L','R'].flatMap(s=>['Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0'].map(n=>s+' '+n))],PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20];
const TETES='0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,-0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';').map(p=>p.split(',').map(Number)),MAIN=[[-.0588,-.06904,-.03033],[.00144,.00854,-.06472]];
/** The movements of the matches that serve here, under a short name. */
const NOMS={trot:'court',court:'sprint',vite:'z_sprint'};
export function vue3(c){
const{W,PP,scene,camera,body,opt,hands,lens,GUNS,ARMS,$,phone}=c,NB=OS.length,HF=T.DataUtils.fromHalfFloat;
const H=TETES.map(p=>v3(...p)),CL={};
/** A movement of the matches, from the picture the graphics card reads: turn of each bone, place of the hips and of the ankles. The walks all start with the left foot ahead. */
function mouv(k){const n=NOMS[k]??k,[s,N,v,loop]=PP.clips[n]??PP.clips.vise,raw=PP.brut(),nb=raw.length/PP.images/12,q=new Int16Array(N*NB*4),p=new Float32Array(N*9),m=new T.Matrix4,o=new T.Quaternion,w=v3(),e=m.elements,at=[0,12,20];let k0=0;
 const lit=(i,b)=>{for(let r=0;r<3;r++)for(let x=0;x<4;x++)e[x*4+r]=HF(raw[((s+i)*nb*3+b*3+r)*4+x]);return m};if(v){let z=9;for(let i=0;i<N;i++){w.copy(H[12]).applyMatrix4(lit(i,12));if(w.z<z){z=w.z;k0=i}}}
 for(let i=0;i<N;i++){const f=(i+k0)%N;for(let b=0;b<NB;b++){o.setFromRotationMatrix(lit(f,b)).normalize();const a=(i*NB+b)*4;q[a]=o.w*32767;q[a+1]=o.x*32767;q[a+2]=o.y*32767;q[a+3]=o.z*32767;const j=at.indexOf(b);if(j>=0){w.copy(H[b]).applyMatrix4(m).sub(H[b]);p[i*9+j*3]=w.x;p[i*9+j*3+1]=w.y;p[i*9+j*3+2]=w.z}}}return CL[k]={n:N,v:Math.abs(v),loop,q,p}}
const mv=k=>CL[k]??mouv(k);
const off=H.map((p,i)=>PAR[i]<0?p.clone():p.clone().sub(H[PAR[i]])),R=H.map(Q),X=H.map(p=>p.clone()),Rs=H.map(Q),Xs=v3();
const BRAS=[6,7,8,9,14,15,16,17],Rb=H.map(Q),HAUT=[1,2,3,4,5,6,7,8,9,14,15,16,17],BAS=[0,10,11,12,13,18,19,20,21];
/** The four limbs: which bones, how long, how they lie at rest. */
const K={};for(const[s,k]of[['L',1],['R',-1]]){const i=n=>OS.indexOf(s+' '+n),u=(a,b)=>H[i(b)].clone().sub(H[i(a)]),up=u('UpperArm','Forearm'),lo=u('Forearm','Hand'),th=u('Thigh','Calf'),ca=u('Calf','Foot'),f=v3(MAIN[0][0]*k,MAIN[0][1],MAIN[0][2]),t=v3(MAIN[1][0]*k,MAIN[1][1],MAIN[1][2]),long=f.length();f.normalize();t.addScaledVector(f,-t.dot(f)).normalize();const p=f.clone().cross(t).multiplyScalar(k);
 // From this hand at rest to the one of the grips: fingers -z, thumb +y, palm +x (left) or -x (right).
 const a=new T.Matrix4().makeBasis(f,t,p),b=new T.Matrix4().makeBasis(v3(0,0,-1),v3(0,1,0),v3(k,0,0));
 K[s]={k,long,c:Q().setFromRotationMatrix(b.multiply(a.transpose())),l1:up.length(),l2:lo.length(),u0:up.clone().normalize(),l0:lo.clone().normalize(),h0:up.clone().cross(lo).normalize(),e:i('Clavicle'),a:i('UpperArm'),b:i('Forearm'),h:i('Hand'),T:i('Thigh'),C:i('Calf'),F:i('Foot'),O:i('Toe0'),t1:th.length(),t2:ca.length(),td:th.clone().normalize(),cd:ca.clone().normalize(),toe:u('Foot','Toe0')}}
const LK=[K.L,K.R];
// ---------- What one sees ----------
const M=new T.Group,epaule=new T.Group,dos=new T.Group;M.visible=false;epaule.matrixAutoUpdate=false;scene.add(M,epaule);M.add(dos);dos.matrixAutoUpdate=false;
const os=[...H,H[0],...VERS.map(i=>H[i])].map(p=>{const b=new T.Bone;b.position.copy(p);M.add(b);return b}),squelette=new T.Skeleton(os,os.map(({position:p})=>new T.Matrix4().makeTranslation(-p.x,-p.y,-p.z)));
/** The body of the menus is the same one at another rest: where each point lies there (rep; w: cloth or not) and which way it looks (ren), so that the drawing of the cloth falls at the same place. Of each body: how much higher it stands here, how much bigger it is. */
const CHEZ={soldat:[0,1.078],soldat2:[0,1.078],raid:[0,1.078]};
for(const n of FEMMES)CHEZ[n]=[0,1.136];
function repos(k,A,h){const[bas,z]=CHEZ[k]??CHEZ.soldat,D=json(`heros_${k}.json`).tete,X=H.map((_,i)=>v3(...D[i<10?i:i<14?i+34:i<18?i+11:i+30])),n=A.position.count,r=new Int16Array(n*4),m=new Int8Array(n*4),v=v3(),q=Q(),B=new T.Matrix4,N=new T.Matrix3,
 /* how each bone goes from there to here; the hands and the toes turn with the bone before them */L=H.map((p,i)=>{const o=Q(),s=v3(z,z,z);if(!i||i===5)q.identity();else if(i<5||i%4!==1){const a=X[i+1].clone().sub(X[i]),b=H[i+1].clone().sub(p);s.x=clamp(b.length()/a.length(),z*.8,z*1.3);o.setFromUnitVectors(AX,a.normalize());q.setFromUnitVectors(a,b.normalize())}return new T.Matrix4().compose(v3(p.x,p.y+bas,p.z),q.clone().multiply(o),s).multiply(new T.Matrix4().compose(X[i],o,v3(1,1,1)).invert()).elements});
 for(let i=0;i<n;i++){const J=k=>mere(A.os.array[i*4+k]),b=J(0),e=[0,1,2,3].map(k=>[L[J(k)],A.poids.array[i*4+k]/255]),x=A.uv.array[i*2]/65535;for(let j=0;j<16;j++)B.elements[j]=e.reduce((s,[m,w])=>s+m[j]*w,0);v.fromArray(A.normal.array,i*4).applyMatrix3(N.setFromMatrix4(B).transpose()).normalize().multiplyScalar(127).toArray(m,i*4);v.fromArray(A.position.array,i*3).applyMatrix4(B.invert()).multiplyScalar(32767/2.5).toArray(r,i*4);
  /* the left half of the picture is the cloth; the third body also has its gloves and its boots there */r[i*4+3]=A.peau.array[i]?0:32767}
 h.setAttribute('rep',new T.BufferAttribute(r,4,true));h.setAttribute('ren',new T.BufferAttribute(m,4,true))}
/** The body of the matches, two bones for each point, on a skeleton of our own. mince: a little thinner, for the light alone. */
const formes={};function forme(k,l,mince){return formes[k+l]??=(()=>{const g=PP.corps(k).lod[l].o.geometry,A=g.attributes,n=A.position.count,h=new T.BufferGeometry,os=new Uint8Array(n*4),w=new Uint8Array(n*4);for(let i=0;i<n;i++)for(let j=0;j<4;j++){os[i*4+j]=A.os.array[i*4+j];w[i*4+j]=A.poids.array[i*4+j]}
 h.setAttribute('skinIndex',new T.BufferAttribute(os,4));h.setAttribute('skinWeight',new T.BufferAttribute(w,4,true));h.setIndex(g.index);
 if(mince){const p=A.position.array.slice(),q=A.normal.array;for(let i=0;i<n;i++)for(let j=0;j<3;j++)p[i*3+j]-=q[i*4+j]/127*.024;h.setAttribute('position',new T.BufferAttribute(p,3))}else for(const a of['position','normal','uv','pli','peau'])if(A[a])h.setAttribute(a,A[a]);if(!mince)repos(k,A,h);return h})()}
const ton={value:v3(1,1,1)},rougi={value:0},tissus={};
/** The drawing of the cloth, as in the menus: one shader for all the outfits, only these numbers and two pictures change. A plain outfit has none (mq.x is 0): nothing moves. gris: how much of its colour the helmet keeps; eq: place of the emblem on the chest. */
const habit={mot:{value:blanc},mq:{value:new T.Vector4(0,1,1,1)},mp:{value:.5},ms:{value:1},gris:{value:1},ecu:{value:blanc},eq:{value:new T.Vector4(0,1,1,0)}};let cousu='';
function dessin(k){const z=TEINTES[c.C.a.tenue],e=z?.m&&c.C.a.embleme;motif(habit,z);habit.gris.value=z?.s??1;
 /* embroidered by the shop, once for each emblem */if(e&&e!==cousu){const t=window.cz?.MENU?.BQ?.brode(e,128,true);if(t){cousu=e;if(habit.ecu.value!==blanc)habit.ecu.value.dispose();habit.ecu.value=t}}habit.eq.value.set(-.070,1.297,.032,e&&cousu?1:0)}
/** The same cloth as the others: their own shader, on our skeleton. */
function tissu(k){return tissus[k]??=(()=>{const o=PP.corps(k).lod[0].o.material,m=new T.MeshStandardMaterial({map:o.map,normalMap:o.normalMap,roughness:o.roughness,metalness:0,side:o.side});m.normalScale.copy(o.normalScale);
 m.onBeforeCompile=s=>{const q={uniforms:{},vertexShader:'',fragmentShader:s.fragmentShader};o.onBeforeCompile(q);s.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\nvarying vec4 vR;varying vec3 vN,vE;uniform sampler2D mot,ecu;uniform vec4 mq,eq;uniform float mp,ms,gris;').replace('#include <color_fragment>','#ifdef USE_MAP\n{vec3 o=sampledDiffuseColor.rgb;float g=dot(o,vec3(.3,.59,.11));vec3 w=vN*vN;w*=w;w/=w.x+w.y+w.z+1e-6;vec3 q=vR.xyz*mq.y,t=texture2D(mot,q.zy).rgb*w.x+texture2D(mot,q.xz).rgb*w.y+texture2D(mot,q.xy).rgb*w.z;t=mix(vec3(dot(t,vec3(.3,.59,.11))),t,ms)*mq.w*clamp(pow(max(g,0.)*mq.z,mp),.32,1.7);diffuseColor.rgb=mix(diffuseColor.rgb,mix(mix(vec3(g),o,gris)*vI,min(t,vec3(.86)),vR.w),mq.x*(1.-vM));vec4 b=texture2D(ecu,vE.xy*.5+.5);diffuseColor.rgb=mix(diffuseColor.rgb,b.rgb,b.a*eq.w*vR.w*step(max(abs(vE.x),abs(vE.y)),.98)*step(vN.z,-.2)*step(vE.z,-.02));}\n#endif\n#include <color_fragment>');Object.assign(s.uniforms,{ton,rougi},habit);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 rep;attribute vec3 ren;uniform vec4 eq;varying vec4 vR;varying vec3 vN,vE;attribute float pli,peau;uniform vec3 ton;uniform float rougi;varying vec3 vI;varying float vO,vM,vF;').replace('#include <uv_vertex>','#include <uv_vertex>\nvI=ton;vO=pli;vM=peau;vF=rougi;vR=vec4(rep.xyz*2.5,rep.w);vN=ren;vE=vec3((position.xy-eq.xy)/eq.z*vec2(-1.,1.),position.z);')};
 m.customProgramCacheKey=()=>'vue3';return m})()}
const poignee=new T.Group;{const m=new T.MeshStandardMaterial({color:0x23251f,roughness:.7,metalness:.2}),b=(x,y,z,w,h,d)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.userData.vif=true;o.castShadow=!phone;poignee.add(o)};b(0,0,0,.30,.028,.028);b(0,.19,0,.075,.05,.03);const s=(k)=>{const o=new T.Mesh(new T.BoxGeometry(.016,.21,.010),m);o.position.set(k*.055,.095,0);o.rotation.z=k*.53;poignee.add(o)};s(-1);s(1);poignee.position.set(0,2.02,-.06);poignee.visible=false;M.add(poignee)}
let peau=null,ombre=null,quiQui='';const MO3=auBras(M);const rien=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false});
const relie=(g,m)=>{const o=new T.SkinnedMesh(g,m);o.frustumCulled=false;o.bind(squelette,new T.Matrix4);o.userData.vif=true;M.add(o);return o};
/** The outfit chosen in the menu. */
function habille(){const t=TENUES[c.C.a.tenue]??TENUES.ombre,k=t.g;ton.value.set(...t.c);dessin(k);{/* the pictures of a rare outfit come a little later */PP.charge(k);const o=PP.corps(k).lod[0].o.material,m=tissu(k);if(m.map!==o.map||m.normalMap!==o.normalMap){m.map=o.map;m.normalMap=o.normalMap;m.needsUpdate=true}}if(quiQui===k)return;quiQui=k;const g=forme(k,0),h=forme(k,2,true);
 if(!peau){peau=relie(g,tissu(k));peau.receiveShadow=!phone;ombre=relie(h,rien);ombre.castShadow=!phone;/* only the light knows of it: nothing to draw in the picture itself */ombre.onBeforeShadow=()=>ombre.geometry.setDrawRange(0,Infinity);ombre.onAfterShadow=()=>ombre.geometry.setDrawRange(0,0)}
 peau.geometry=g;peau.material=tissu(k);ombre.geometry=h;h.setDrawRange(0,0)}
// ---------- Bones ----------
const a1=v3(),a2=v3(),a3=v3(),a4=v3(),a5=v3(),a6=v3(),b1=v3(),b2=v3(),b3=v3(),q1=Q(),q2=Q(),q3=Q(),q4=Q(),m1=new T.Matrix4,m2=new T.Matrix4,m3=new T.Matrix4,E=new T.Euler(0,0,0,'YXZ'),un=v3(1,1,1);
const tour=(ax,a,o=q4)=>o.setFromAxisAngle(ax,a),chaine=i=>X[i].copy(off[i]).applyQuaternion(R[PAR[i]]).add(X[PAR[i]]),tout=()=>{for(let i=1;i<NB;i++)chaine(i)};
const charniere=(d,h,o)=>{a5.copy(h).addScaledVector(d,-h.dot(d)).normalize();return o.setFromRotationMatrix(m1.makeBasis(d,a5,a6.crossVectors(d,a5)))};
/** An arm: the wrist at w, the hand turned as q, the elbow towards pole. The shoulder helps when it is far. */
function bras(L,w,q,pole,k=1){const r=a1.copy(X[L.a]).sub(X[L.e]),d=a2.copy(w).sub(X[L.a]),loin=clamp((d.length()-(L.l1+L.l2)*.72)*.9,0,.10);if(loin>0){const t=a3.copy(r).addScaledVector(d.normalize(),loin).normalize();q1.setFromUnitVectors(r.normalize(),t);R[L.e].premultiply(q2.identity().slerp(q1,k));chaine(L.a)}
 const a=X[L.a],v=a1.copy(w).sub(a),l=clamp(v.length(),.12,(L.l1+L.l2)*.9985),x=(L.l1*L.l1-L.l2*L.l2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.l1*L.l1-x*x));v.normalize();const p=a2.copy(pole).addScaledVector(v,-pole.dot(v)).normalize(),e=a3.copy(a).addScaledVector(v,x).addScaledVector(p,y),u=a4.copy(e).sub(a).normalize(),lo=b1.copy(a).addScaledVector(v,l).sub(e).normalize(),h=b2.crossVectors(u,lo);if(h.lengthSq()<1e-6)h.crossVectors(p,v);h.normalize();
 charniere(L.u0,L.h0,q1).invert();charniere(u,h,q2).multiply(q1);R[L.a].slerp(q2,k);charniere(L.l0,L.h0,q1).invert();charniere(lo,h,q2).multiply(q1);
 // The turn of the wrist runs along the forearm, bone after bone (corps.js).
 if(q){q3.copy(q2).invert().premultiply(q);const t=q3.x*lo.x+q3.y*lo.y+q3.z*lo.z,n=Math.hypot(t,q3.w)||1;q4.set(lo.x*t/n,lo.y*t/n,lo.z*t/n,q3.w/n);if(q4.w<0)q4.set(-q4.x,-q4.y,-q4.z,-q4.w);q2.premultiply(q1.identity())}R[L.b].slerp(q2,k);R[L.h].slerp(q??q2,k);chaine(L.b);chaine(L.h)}
/** A leg: the ankle at w, the knee on its side. */
function jambe(L,w){const a=X[L.T],k0=a2.copy(L.td).applyQuaternion(R[L.T]).multiplyScalar(L.t1),e0=a3.copy(L.cd).applyQuaternion(R[L.C]).multiplyScalar(L.t2).add(k0).normalize(),v=a1.copy(w).sub(a),l=clamp(v.length(),.16,(L.t1+L.t2)*.9992);v.normalize();
 const p=a4.copy(k0).addScaledVector(e0,-k0.dot(e0)).add(b1.set(0,0,-.05).applyQuaternion(R[L.T]));p.addScaledVector(v,-p.dot(v)).normalize();const x=(L.t1*L.t1-L.t2*L.t2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.t1*L.t1-x*x)),u=b1.copy(v).multiplyScalar(x).addScaledVector(p,y),lo=b2.copy(v).multiplyScalar(l).sub(u).normalize();u.normalize();
 q1.setFromUnitVectors(k0.normalize(),u);R[L.T].premultiply(q1);q1.setFromUnitVectors(a5.copy(L.cd).applyQuaternion(R[L.C]),lo);R[L.C].premultiply(q1);chaine(L.C);chaine(L.F);chaine(L.O)}
// ---------- Movements ----------
const aq=new Float64Array(NB*4),ap=new Float64Array(9),vide=()=>{aq.fill(0);ap.fill(0)};
/** Adds a movement at a moment t (0..1) with a weight, for some bones. */
function ajoute(n,t,w,L){if(w<=.002)return;const C=mv(n),N=C.n,q=C.q,f=C.loop?(t-Math.floor(t))*N:clamp(t)*(N-1),i=Math.min(N-1,f|0),j=C.loop?(i+1)%N:Math.min(N-1,i+1),k=f-i;
 for(const b of L){const a=(i*NB+b)*4,e=(j*NB+b)*4,o=b*4,s=(q[a]*q[e]+q[a+1]*q[e+1]+q[a+2]*q[e+2]+q[a+3]*q[e+3]<0?-k:k)/32767,r=(1-k)/32767,W=q[a]*r+q[e]*s,x=q[a+1]*r+q[e+1]*s,y=q[a+2]*r+q[e+2]*s,z=q[a+3]*r+q[e+3]*s,g=aq[o]*W+aq[o+1]*x+aq[o+2]*y+aq[o+3]*z<0?-w:w;aq[o]+=W*g;aq[o+1]+=x*g;aq[o+2]+=y*g;aq[o+3]+=z*g}
 if(L!==HAUT)for(let m=0;m<9;m++)ap[m]+=(C.p[i*9+m]*(1-k)+C.p[j*9+m]*k)*w}
const pris=(b,o)=>o.set(aq[b*4+1],aq[b*4+2],aq[b*4+3],aq[b*4]).normalize();
/** Two sets of legs, standing and moving, that melt into each other. */
const J1={q:BAS.map(Q),y:0,x:0,z:0,f:[v3(),v3()]},J2={q:BAS.map(Q),y:0,x:0,z:0,f:[v3(),v3()]};
const st={fb:1,quel:null,ux:0,uz:1,mid:0,phase:0,dos:false,psi:0,mv:0,bas:0,air:0,airT:0,choc:0,vy:0,t:0,calme:0,repos:0,pen:0,roul:0,ax:0,az:0,sol:[0,0],pasT:1,pasD:[0,0],pas1:0,pl:[0,0],pitch:0,arme:0,etat:'',fondu:1,mort:0,mortYaw:0,mortN:1};
const S={k:0,d:0,on:false,vu:false,cote:opt.epaule===-1?-1:1,l:2.4,f:1,o:[.52,.16,2.45],croix:1};let ici=false;
/** Legs: standing (the feet stay on their marks and step when the chest has turned too far), walking and running in every direction, crouched, in the air. */
function jambes(dt,s,mx,mz,v){const go=v>.35&&s.ground!==null,k=1-Math.exp(-dt*11);st.mv+=((go?1:0)-st.mv)*k;if(st.mv<.004)st.mv=0;if(st.mv>.996)st.mv=1;const low=st.bas;
 if(go){const th=Math.atan2(mx,-mz),A=Math.abs(th);if(!st.dos&&A>1.95)st.dos=true;else if(st.dos&&A<1.72)st.dos=false;const t2=st.dos?ang(th-PI):th;st.th=t2;const w=clamp(t2*.60,-.95,.95),ku=st.mv<.1?1:1-Math.exp(-dt*13);st.ux+=(Math.sin(t2)-st.ux)*ku;st.uz+=(Math.cos(t2)-st.uz)*ku;if(st.mv<.1)st.psi=w;else st.psi+=ang(w-st.psi)*(1-Math.exp(-dt*11));
  const va=low>.5?Math.min(v,2.6):v;let i=0;while(i<ALLURES.length-2&&va>ALLURES[i+1][1])i++;const[n1,v1]=ALLURES[i],[n2,v2]=ALLURES[i+1],w2=clamp((va-v1)/(v2-v1)),d=v1*mv(n1).n/30*(1-w2)+v2*mv(n2).n/30*w2;st.phase+=dt*v/d*(st.dos?-1:1);st.phase-=Math.floor(st.phase);st.mel=[n1,n2,w2]}
 if(st.mv>0){const[n1,n2,w2]=st.mel??['marche','trot',0];vide();ajoute(n1,st.phase,1-w2,BAS);ajoute(n2,st.phase,w2,BAS);const th=st.th??0,re=ang(th-st.psi),J=J2;tour(AY,-st.psi,q1);tour(AY,-st.psi-re*.5,q2);BAS.forEach((b,i)=>pris(b,J.q[i]).premultiply(i===3||i===4||i===7||i===8?q2:q1));J.x=ap[0];J.y=ap[1]-low*.27;J.z=ap[2];
  LK.forEach((L,i)=>{const r=H[L.F],f=J.f[i].set(r.x*(1+.45*low)+ap[3+i*3],0,r.z).applyAxisAngle(AY,-st.psi),dz=ap[5+i*3];f.x-=st.ux*dz;f.z+=st.uz*dz;f.y=r.y+ap[4+i*3]*(1-.25*low)})}
 if(st.mv<1){const I=st.t/2.7;vide();ajoute('vise',I,1-low,BAS);ajoute('accroupi',I*.7,low,BAS);const J=J1;
  // The marks of the feet, in the world.
  if(st.mv>.6){st.pl[0]=st.pl[1]=s.yaw;st.pasT=1}const o=[ang(st.pl[0]-s.yaw),ang(st.pl[1]-s.yaw)],m=Math.max(Math.abs(o[0]),Math.abs(o[1]));st.calme=m>.35?st.calme+dt:0;
  if(st.pasT>=1&&(m>.95||st.calme>.55)){st.pasT=0;st.calme=0;st.pasD=[...st.pl];st.pas1=o[0]<0?0:1}const lev=[0,0];
  if(st.pasT<1){st.pasT=Math.min(1,st.pasT+dt/(m>1.4?.26:.42));for(const i of[0,1]){const u=clamp(i===st.pas1?st.pasT/.55:(st.pasT-.45)/.55);st.pl[i]=st.pasD[i]+ang(s.yaw-st.pasD[i])*ease(u);o[i]=ang(st.pl[i]-s.yaw);lev[i]=Math.sin(PI*u)*.075}}
  const mid=clamp((o[0]+o[1])*.42,-1,1);tour(AY,mid,q1);BAS.forEach((b,i)=>{pris(b,J.q[i]);J.q[i].premultiply(i===3||i===4?tour(AY,o[0],q2):i===7||i===8?tour(AY,o[1],q2):q1)});const pose=1-low;J.x=ap[0];J.y=ap[1]-.022*pose;J.z=ap[2];LK.forEach((L,i)=>{const r=H[L.F];J.f[i].set(r.x*(1.12+.22*pose)+ap[3+i*3],0,r.z+ap[5+i*3]+(i?.105:-.125)*pose).applyAxisAngle(AY,o[i]);J.f[i].y=r.y+ap[4+i*3]+lev[i]});st.mid=mid}
 const A=st.mv>=1?J2:J1,k2=st.mv>0&&st.mv<1?ease(st.mv):0;BAS.forEach((b,i)=>{R[b].copy(A.q[i]);if(k2)R[b].slerp(J2.q[i],k2)});const g=n=>A[n]+(J2[n]-A[n])*k2;X[0].set(g('x'),H[0].y+g('y'),g('z'));const F=[b3.copy(A.f[0]),pd];pd.copy(A.f[1]);if(k2){F[0].lerp(J2.f[0],k2);F[1].lerp(J2.f[1],k2)}
 // In the air the knees come up, then the legs reach for the ground.
 if(st.air>0){const u=clamp((s.vy+3)/8),a=st.air,y=X[0].y-H[0].y;F[0].lerp(a1.set(-.12,mix(.17,.42,u)+y*.5,mix(-.10,-.26,u)),a);F[1].lerp(a1.set(.13,mix(.12,.22,u)+y*.5,mix(.14,.22,u)),a);for(const L of LK)R[L.F].premultiply(tour(AX,-.35*a))}
 if(st.choc>0)X[0].y-=.20*Math.sin(Math.min(1,st.choc)*PI)*st.force;
 // Each foot on its own ground: stairs, slopes, kerbs.
 let bas_=0;for(const i of[0,1]){let g=0;if(!st.air&&s.ground&&v<4.4){const x=F[i].x,z=F[i].z,cs=Math.cos(s.yaw),n=Math.sin(s.yaw),wx=s.x+x*cs+z*n,wz=s.z-x*n+z*cs;g=W.under(wx,s.y+.42,wz,.9)-s.y+s.eyeFix;if(g<-.34||g>.42)g=0}st.sol[i]+=(g-st.sol[i])*(1-Math.exp(-dt*16));F[i].y+=st.sol[i];bas_=Math.min(bas_,st.sol[i])}X[0].y+=bas_;return F}
const pd=v3();
/** The pelvis comes down when a leg is too short. */
function assied(F){let bas=0;LK.forEach((L,i)=>{const a=a1.copy(off[L.T]).applyQuaternion(R[0]).add(X[0]),dx=a.x-F[i].x,dz=a.z-F[i].z,r=(L.t1+L.t2)*.996,m=Math.sqrt(Math.max(0,r*r-dx*dx-dz*dz));bas=Math.max(bas,a.y-F[i].y-m)});X[0].y-=bas}
/** The chest between the hips and the look. pit: up, pen: leaning forward, bal: shoulders against the legs. */
const PART={1:[.10,.45,.62],2:[.26,.75,.30],3:[.46,1,0],4:[.66,.62,0],5:[.92,.20,0]};
function buste(pit,pen,yb,bal,roul){for(const b of HAUT){const p=PART[b]??PART[3];pris(b,R[b]);R[b].premultiply(tour(AX,pit*p[0]-pen*p[1]));if(b<4)R[b].premultiply(tour(AY,yb*p[2]+bal*(b===1?.3:b===2?.7:1)));else if(b>5)R[b].premultiply(tour(AY,bal));if(roul)R[b].premultiply(tour(AZ,roul*(b>3&&b<6?.35:1)))}}
// ---------- Hands ----------
const mainG=(g,L,w,q)=>{/* the wrist of the glove, in the axes of the body */q.copy(g.o.quaternion).premultiply(hQ);w.copy(g.o.position).applyMatrix4(hM);w.addScaledVector(a1.set(0,0,1).applyQuaternion(q),Math.max(0,L.long-.098));q.multiply(L.c)},hM=new T.Matrix4,hQ=Q(),wR=v3(),wL=v3(),gR=Q(),gL=Q(),pole=v3(),oeil_=v3();
/** How far behind its grip a weapon goes: its stock must stop at the shoulder, not come out of the back. */
const talon=a=>a.talon_??=(()=>{const b=new T.Box3,q=new T.Box3;for(const o of[a.core,a.st])o?.traverse(m=>{if(m.isMesh){m.geometry.boundingBox??m.geometry.computeBoundingBox();b.union(q.copy(m.geometry.boundingBox).applyMatrix4(m.matrix))}});return b.isEmpty()?0:b.max.z})();
/** The weapon lies on the shoulder: the first person holds it from the eye, the body from the chest. It hangs low when nothing happens. */
function porte(s,dt){const calme=s.aim<.05&&!s.fire&&s.reload<=0&&s.swap<=0&&!s.geste&&s.armed&&!s.spin;st.repos=calme?st.repos+dt:0;const v=st.repos>2.2&&s.run<.2?1:0;st.arme+=(v-st.arme)*(1-Math.exp(-dt*(v?3.2:13)));const b=st.arme;
 oeil_.set(0,.092,-.085).applyQuaternion(R[5]).add(X[5]);const fr=1-s.aim,o=a1.set(oeil_.x*.4+.086+.010*fr,oeil_.y-.015-(s.arm.small?.05:.085)*fr-.03*st.bas*fr,oeil_.z+.045-.02*fr);{const g=s.geste&&s.occupe;st.pres=(st.pres??0)+((g==='plaque'?1:g==='soin'?.55:g?.3:0)-(st.pres??0))*(1-Math.exp(-dt*12));o.z+=.23*st.pres;o.y-=.03*st.pres;o.x-=.05*st.pres}
 m2.makeRotationX(st.pitch*(1-.45*b)).setPosition(o);hands.updateMatrix();m3.copy(hands.matrix);if(s.armed&&!s.spin&&s.arm.obus!=='r'){const g=st.pitch*(1-.45*b),z=hands.position.z+talon(s.arm)-((X[15].z-.045-o.z)*Math.cos(g)-(X[15].y-.02-o.y)*Math.sin(g));if(z>0)m3.elements[14]-=z}
 if(b>.002){const g=s.arm.grip??[0,0],P=a2.set(0,g[1],-g[0]).applyMatrix4(hands.matrix);m1.compose(a3.set(-.045*b,-.115*b,.035*b),q1.setFromEuler(E.set(-.62*b,.62*b,-.10*b,'YXZ')),un);m3.premultiply(m1.multiply(new T.Matrix4().makeTranslation(-P.x,-P.y,-P.z)).premultiply(new T.Matrix4().makeTranslation(P.x,P.y,P.z)))}
 hM.multiplyMatrices(m2,m3);hQ.setFromRotationMatrix(hM);/* what the group itself must be, so that its child lands there */epaule.matrix.multiplyMatrices(M.matrixWorld,m2.multiplyMatrices(hM,m1.copy(hands.matrix).invert()));epaule.matrixWorldNeedsUpdate=true}
/** A wrist goes fast, but it goes: never from one place to another between two pictures. */
const suit=(o,w,dt)=>{if(!o.la){o.la=1;o.p.copy(w);return w}const d=a1.copy(w).sub(o.p),l=d.length(),m=.13*Math.max(.3,dt*60);if(l>m)o.p.addScaledVector(d,m/l);else o.p.copy(w);return w.copy(o.p)},mR={p:v3()},mL={p:v3()};
function mains(s,dt,k=1){const G=GUNS.G;if(!G)return;mainG(G[1],K.R,wR,gR);mainG(G[-1],K.L,wL,gL);suit(mR,wR,dt);suit(mL,wL,dt);if(s.arm!==st.quel){if(st.quel)st.fb=0;st.quel=s.arm;for(const b of BRAS)Rs[b].copy(Rb[b])}const ch=R[3];avec(R,X);st.neuf=0;tient(MEMBRES.R,wR,gR,pole.set(.60,-.90,.14).applyQuaternion(ch),st,dt,st.sr??=[0,0],.36,.18,k);tient(MEMBRES.L,wL,gL,pole.set(-.56,-.80,.06).applyQuaternion(ch),st,dt,st.sl??=[0,0],.36,.18,k)}
/** A wrist put by hand: fingers towards f, palm towards n. */
const paume=(L,f,n,o)=>{const F=a1.set(...f).normalize(),N=a2.set(...n).addScaledVector(F,-(n[0]*F.x+n[1]*F.y+n[2]*F.z)).normalize(),t=a3.crossVectors(N,F).multiplyScalar(L.k);m1.makeBasis(a4.copy(F).negate(),t,N);m2.makeBasis(a4.set(0,0,1),a5.set(0,1,0),a6.set(L.k,0,0)).transpose();return o.setFromRotationMatrix(m1.multiply(m2)).multiply(L.c)};
// ---------- The other weapon, on the back or at the hip ----------
let porteA=null;const facer=(d,u)=>{const z=d.clone().negate().normalize(),x=u.clone().cross(z).normalize();return Q().setFromRotationMatrix(new T.Matrix4().makeBasis(x,z.clone().cross(x),z))},DOS=facer(v3(-.66,-.74,.17),v3(.74,-.66,0)),HANCHE=facer(v3(.03,-.99,-.10),v3(0,.10,-.99));
function rends(){if(!porteA)return;const o=porteA.o;hands.add(o);o.position.set(0,0,0);o.quaternion.identity();o.visible=false;porteA=null}
function second(arm){const G=c.BR.G,s=G.on&&!G.dead?G.slots[1-G.cur]:null,a=s?ARMS[s.a]:null;if(porteA&&(porteA!==a||porteA===arm))rends();if(!a||a===arm||!ici)return;if(!porteA){if(s.set&&JSON.stringify({optique:a.opt,...s.set})!==JSON.stringify(a.set))GUNS.fitOut(a,s.set);porteA=a;dos.add(a.o)}const o=a.o;o.visible=true;o.position.set(0,0,0);o.quaternion.identity();o.rotation.set(0,0,0);if(a.mo)a.mo.visible=true;if(a.twin)a.twin.visible=false;
 const lg=(talon(a)+a.tip[0])/2,b=a.small?K.R.T:3,q=a.small?HANCHE:DOS,p=a.small?a1.set(.122,-.17,-.01):a1.set(.015,-.055-Math.max(0,lg-.46)*1.1,.203);/* the middle of the weapon there, a long one hangs lower */const mid=a2.set(0,0,a.small?-.03:(talon(a)-a.tip[0])/2);m1.compose(p,q,un).multiply(m3.makeTranslation(-mid.x,-mid.y,-mid.z));dos.matrix.compose(X[b],R[b],un).multiply(m1);dos.matrixWorldNeedsUpdate=true}
/** The slide: on the hip, a leg stretched ahead, the other knee up. The feet go where he goes, not where he looks. */
function glisse_(F){const k=ease(st.gl),th=st.th??0;X[0].lerp(a1.set(.02,.27,.10).applyAxisAngle(AY,-th),k);R[0].premultiply(tour(a2.set(1,0,0).applyAxisAngle(AY,-th),.50*k));F[0].lerp(a1.set(-.09,.13,-.66).applyAxisAngle(AY,-th),k);F[1].lerp(a1.set(.19,.10,-.13).applyAxisAngle(AY,-th),k);R[K.L.F].premultiply(tour(a2.set(1,0,0).applyAxisAngle(AY,-th),.95*k))}
// ---------- Whole poses ----------
/** Turns everything that is above the feet around the hips. */
const base=(n,t,L=null)=>{vide();ajoute(n,t,1,L??HAUT);for(const b of HAUT)pris(b,R[b])};
const penche=q=>{for(let i=0;i<NB;i++)R[i].premultiply(q)};
/** The whole body as it is in a movement. */
const entier=(n,t)=>{vide();ajoute(n,t,1,HAUT);ajoute(n,t,1,BAS);for(let b=0;b<NB;b++)pris(b,R[b]);X[0].set(ap[0],H[0].y+ap[1],ap[2])},nageur=(s,v)=>s.eau>2?s.eau===3?'brasse_bas':'brasse_haut':s.eau===2?'brasse':v>.45?'nage':'nage_place';
const POSES={
 /** A finisher (executions.js). */
 exe(){c.EXE.corps(R,X)},
 /** Falls and stays down, away from the look: the ground is his. */
 mort(s,dt){const C=mv('mort'+st.mortN);st.mort+=dt/(C.n/30);const t=Math.min(1,st.mort);entier('mort'+st.mortN,t);tout();let m=1;for(const b of[4,5,8,9,16,17,11,12,19,20])m=Math.min(m,X[b].y-(b===5?.05:.075));if(m<0){X[0].y-=m*ease(t*1.4);tout()}},
 /** Free fall: flat on the wind, arms and knees open; the dive closes them. */
 chute(s,dt){const t=st.t,plonge=clamp(-s.pitch/1.2)*Math.max(0,s.f),w=(a,b,c=0)=>Math.sin(t*a+c)*b;base('vise',.1);for(const b of BAS)R[b].identity();for(const b of HAUT)R[b].slerp(q1.identity(),.72);const inc=-1.36-.62*plonge+w(1.7,.03),B=tour(AX,inc,Q()).premultiply(tour(AZ,-s.s*.34+w(1.3,.03,1),q3));R[4].premultiply(tour(AX,.42));R[5].premultiply(tour(AX,.62));for(const b of[1,2,3])R[b].premultiply(tour(AX,.10*b));
  penche(B);X[0].set(0,1.0,.10);tout();const at=(x,y,z)=>v3(x,y,z).applyQuaternion(B).add(X[0]),o=1-.75*plonge;for(const L of LK){const k=-L.k;bras(L,at(k*mix(.24,.66+w(9,.010,k),o),mix(.05,.78+w(11,.012,k*2)-s.s*k*.06,o),mix(.10,-.14+w(7,.014,k),o)),paume(L,[k*.45,.8,-.2],[0,-.1,-1],Q()).premultiply(B),v3(k*.6,-.35,.4).applyQuaternion(B))}
  LK.forEach((L,i)=>{const k=-L.k;jambe(L,at(k*mix(.13,.27+w(8,.010,i),o),-mix(.76,.56,o),mix(.10,.44+w(9,.02,i*2),o)));R[L.F].copy(R[L.C]).premultiply(tour(AX,-.5));chaine(L.O)})},
 /** Under the canopy: a hand on each handle, the legs hang and swing. */
 voile(s,dt){const t=st.t,w=(a,b,c=0)=>Math.sin(t*a+c)*b,ouvre=clamp((s.veilT-.15)/.9);base('vise',.1);for(const b of BAS)R[b].identity();for(const b of HAUT)R[b].slerp(q1.identity(),.8);const inc=mix(-1.1,.10+.10*s.f,ease(ouvre))+w(1.3,.04)+Math.exp(-3*Math.max(0,s.veilT-.7))*Math.sin(s.veilT*7)*.12,B=tour(AX,inc,Q()).premultiply(tour(AZ,-s.s*.16+w(.9,.03),q3));penche(B);X[0].set(0,H[0].y+.06,0);tout();
  st.tL=mix(st.tL??0,Math.max(0,-s.s)+Math.max(0,-s.f)*.8,1-Math.exp(-dt*7));st.tR=mix(st.tR??0,Math.max(0,s.s)+Math.max(0,-s.f)*.8,1-Math.exp(-dt*7));for(const L of LK){const k=-L.k,tire=k<0?st.tL:st.tR,p=v3(k*(.27+.03*tire),mix(1.2,1.95-.30*tire+w(5,.006,k),ease(ouvre)),-.05);bras(L,p,paume(L,[k*-.05,.98,.05],[-k*.2,.1,-1],Q()),v3(k*.8,-.4,.15))}
  LK.forEach((L,i)=>{const k=-L.k;const p=v3(k*.13+w(1.1,.02,i),.23+(i?.05:0)+w(1.6,.03,i*1.6),-.06-(i?.14:-.02)+w(1.35,.06,i*1.9)+.16*s.f).sub(X[0]).applyQuaternion(tour(AX,inc*.8)).add(X[0]);jambe(L,p);R[L.F].copy(R[L.C]).premultiply(tour(AX,-.45));chaine(L.O)})},
 /** Hung on the line, or hand over hand along the rope. */
 tyro(s,dt){const t=st.t,w=(a,b,c=0)=>Math.sin(t*a+c)*b,L_=s.corde||s.echelle;base('vise',.1);for(const b of BAS)R[b].identity();for(const b of HAUT)R[b].slerp(q1.identity(),.8);const inc=L_?-.06:-.20+w(2.1,.05),B=tour(AX,inc,Q()).premultiply(tour(AZ,w(1.7,.05),q3));penche(B);X[0].set(0,H[0].y+(L_?0:.05),L_?.16:.05);tout();
  if(L_){const m=s.echelle?s.monteE:(s.monte??0)*2.2;for(const L of LK){const k=-L.k,u=((m+(k>0?.5:0))%1+1)%1,p=v3(k*.035,1.42+.52*(u<.5?1-u*2:u*2-1),-.22-.05*Math.sin(u*PI*2));bras(L,p,paume(L,[-k*.55,.35,-.75],[-k,0,-.2],Q()),v3(k*.8,-.7,.1))}LK.forEach((L,i)=>{const k=-L.k,u=((m+(i?.5:0))%1+1)%1;jambe(L,v3(k*.06,.30+.24*Math.abs(u*2-1),-.10));R[L.F].copy(R[L.C]).premultiply(tour(AX,-.6));chaine(L.O)})}
  else{for(const L of LK){const k=-L.k;bras(L,v3(k*.085,2.03,-.05),paume(L,[-k*.15,.75,-.60],[0,-.55,-.8],Q()),v3(k*.8,-.3,-.35))}LK.forEach((L,i)=>{const k=-L.k;jambe(L,v3(k*.10,.26+(i?.11:0)+w(2.3,.02,i),.24+(i?.10:0)+w(1.9,.05,i)));R[L.F].copy(R[L.C]).premultiply(tour(AX,-.6));chaine(L.O)})}},
 /** In deep water: upright and treading, or flat on the water arm after arm. */
 nage(s,dt,v){if(s.eau&&PP.clips.nage){/* the strokes of the others (nage.js) */const n=nageur(s,v),C=mv(n);st.brasse=(st.brasse??0)+dt*30/C.n*(s.eau>1&&v<.4?.55:n==='nage'?clamp(v/2.2,.6,1.6):1);entier(n,st.brasse);tout();return}
  const t=st.t,go=clamp((v-.5)/1.6);st.nageK=mix(st.nageK??0,go,1-Math.exp(-dt*4));const k_=st.nageK;st.bat=(st.bat??0)+dt*(4+5*k_);st.brasse=(st.brasse??0)+dt*(.55+.35*go);const u=st.brasse,w=(a,b,c=0)=>Math.sin(t*a+c)*b;base('vise',.1);for(const b of BAS)R[b].identity();for(const b of HAUT)R[b].slerp(q1.identity(),.8);const th=st.th2=mix(st.th2??0,v>.5?Math.atan2(s.mx,-s.mz):0,1-Math.exp(-dt*6));
  const B=tour(AX,mix(-.22,-1.30,k_)+(s.plonge??0),Q()).premultiply(tour(AY,-th*.8,q3)).multiply(tour(AY,k_*.38*Math.sin(u*PI*2),q2));R[4].premultiply(tour(AX,.40*k_));R[5].premultiply(tour(AX,.50*k_));penche(B);X[0].set(0,mix(.98,1.17,k_)+w(1.9,.03),mix(0,.35,k_));tout();const at=(x,y,z)=>v3(x,y,z).applyQuaternion(B).add(X[0]);
  LK.forEach((L,i)=>{const k=-L.k,p=(u+i*.5)*PI*2,cy=Math.cos(p),sy=Math.sin(p),crawl=at(k*.20,.55+.50*cy,-.10+.44*sy*(sy>0?-1:-.75)),sur=at(k*(.42+.12*Math.sin(t*3.2+i)),.30+.06*Math.sin(t*3.2),-.34);bras(L,sur.lerp(crawl,k_),paume(L,[k*.1,.9*cy,-.5],[-k*.1,-.2,-1],Q()).premultiply(B),v3(k*.9,.1,.5).applyQuaternion(B));const f=st.bat+i*PI;jambe(L,at(k*.10,-.78+.03*Math.cos(f),mix(-.08+.20*Math.sin(f*.7),.02+.13*Math.sin(f),k_)));R[L.F].copy(R[L.C]).premultiply(tour(AX,-.7*k_-.3));chaine(L.O)})}};
// ---------- Each picture ----------
/** What the body does in each state of the player. In the pick-up and in the helicopter he sits behind dark glass: nothing to draw. */
const POSE_ETAT={sol:'sol',missile:'sol',mort:'mort',chute:'chute',voile:'voile',tyro:'tyro'};
let chaud=1,gants=0;
/** Nothing of the third person in the picture: the weapon goes back in front of the eye. */
function cache(){if(ici){ici=false;M.visible=false;if(hands.parent!==lens)lens.add(hands);rends();lumiere(false);degage(false);st.etat='';mq.style.display=mire.style.display='none'}S.vu=false}
/** Whoever stands between the eye and the player (the dead crowd around him) is not drawn: one must see. */
function degage(y){const p=camera.position,d=a1.copy(P0).sub(p),L=d.length();d.divideScalar(L||1);for(const a of c.AI.actors){let g=false;if(y&&a.alive&&!a.hidden&&!a.exe){const x=a.x-p.x,z=a.z-p.z,q=a.size??1;if(Math.abs(x)<4&&Math.abs(z)<4){const h=a.y+.95*q-p.y,t=clamp(x*d.x+h*d.y+z*d.z,0,Math.max(0,L-.7));g=Math.hypot(x-d.x*t,z-d.z*t)<.42*q+(a.gene?.08:0)&&Math.abs(h-d.y*t)<1.1*q}}a.gene=g}}
/** In the hands of a body the weapon stands in the light of the place, and makes a shade. */
function lumiere(y){for(const a of ARMS)a.o.traverse(m=>{if(m.isMesh){m.receiveShadow=y;m.castShadow=y&&!m.material.transparent;m.userData.vif=true}})}
function corps(dt,now){const s=c.etat(),nom=POSE_ETAT[s.mode];
 if(chaud&&!S.on){/* once, behind the loading screen: its shadow too is built */chaud=0;habille();M.visible=true;M.position.set(s.x,s.y-80,s.z);M.updateMatrixWorld();S.essai=1;return}if(S.essai){S.essai=0;if(!ici)M.visible=false}
 const vu=S.on&&!s.film&&nom&&S.d>.43;if(!vu){cache();return}if(!ici){ici=true;chaud=0;epaule.add(hands);M.visible=true;lumiere(true);habille();st.pl=[s.yaw,s.yaw];st.fondu=1;st.etat='';st.repos=0}S.vu=true;if(!(++gants%40))habille();
 dt=Math.min(dt,.05);st.t+=dt;const cy=Math.cos(s.yaw),sy=Math.sin(s.yaw),mx=s.vx*cy-s.vz*sy,mz=s.vx*sy+s.vz*cy,v=Math.hypot(mx,mz);s.mx=mx;s.mz=mz;let etat=nom;if(etat==='sol'&&(s.wet||s.eau))etat=s.eau&&PP.clips.nage&&!s.echelle?'nage:'+nageur(s,v):s.echelle?'tyro':'nage';if(etat==='sol'&&s.climb)etat='grimpe';if(etat==='sol'&&s.exe)etat='exe';
 if(etat!==st.etat){if(st.etat){for(let i=0;i<NB;i++)Rs[i].copy(R[i]);Xs.copy(X[0]);st.fondu=0;st.fT=etat==='mort'?.10:etat==='voile'?.5:etat[0]==='n'||st.etat[0]==='n'||etat==='chute'?.4:.24}if(etat==='mort'){st.mort=0;st.mortYaw=s.yaw;st.mortN=[1,2,3,5,6][Math.random()*5|0]}if(st.etat==='mort')st.fondu=1;st.etat=etat;st.pl=[s.yaw,s.yaw]}
 // Where he is and which way he looks.
 poignee.visible=etat==='tyro'&&!s.corde&&!s.echelle&&!s.filin/* the trolley of the line has its own */;M.position.set(s.x,s.y-(etat==='sol'?s.eyeFix:0)+(poignee.visible?.02:0),s.z);M.rotation.set(0,etat==='mort'?st.mortYaw:s.yaw,0);M.updateMatrixWorld();
 st.pitch+=(clamp(s.pitch,-1.35,1.35)-st.pitch)*(1-Math.exp(-dt*28));const low=clamp((1.8-s.tall)/.65);st.bas=etat==='sol'?low:0;
 const enAir=!s.ground&&!s.climb&&!s.wet;st.airT=enAir?st.airT+dt:0;if(enAir)st.vy=s.vy;st.air+=((st.airT>.07?1:0)-st.air)*(1-Math.exp(-dt*(enAir?11:16)));if(st.air<.01)st.air=0;if(!enAir&&st.vy<-2.4){st.choc=1;st.force=clamp(-st.vy/9,.25,1.1);st.vy=0}else if(!enAir)st.vy=0;st.choc=Math.max(0,st.choc-dt/.30);
 let arme=false;
 if(etat==='sol'||etat==='grimpe'){const F=jambes(dt,s,mx,mz,v);
  // Leaning into the run, back when it stops, on the side when it turns.
  const kx=1-Math.exp(-dt*7);st.ax+=(mx-st.ax)*kx;st.az+=(mz-st.az)*kx;const pousse=clamp((st.az-mz)*.035,-.16,.16),pen=.03+clamp(-mz,0,9)*.026-clamp(mz,0,5)*.012+pousse+low*(.30+.10*st.mv)+st.air*.12+(st.choc>0?.22*Math.sin(st.choc*PI)*st.force:0);st.gl=(st.gl??0)+((s.glisse?1:0)-(st.gl??0))*(1-Math.exp(-dt*(s.glisse?17:10)));if(st.gl<.01)st.gl=0;st.pen+=(pen*(1-st.gl)-.50*st.gl-st.pen)*(1-Math.exp(-dt*(st.gl?16:9)));st.roul+=(clamp((mx-st.ax)*-.03-mx*.010,-.13,.13)-st.roul)*(1-Math.exp(-dt*8));
  if(etat==='grimpe'){const u=clamp(s.climb.t),h=s.climb.b.y-R0-s.y;F[0].lerp(a1.set(-.12,.05+.35*u,.16),.8);F[1].lerp(a1.set(.13,Math.max(.10,h*.5)+.10,-.24),Math.sin(PI*Math.min(1,u*1.2)));st.pen=mix(st.pen,.5,.3)}
  vide();const nu=!s.armed&&!s.geste;if(nu){const r=clamp((v-2)/1.4);ajoute('marche_libre',st.phase,st.mv*(1-r),HAUT);ajoute('court_libre',st.phase,st.mv*r,HAUT);ajoute('vise',st.t/2.7,1-st.mv,HAUT)}else ajoute('vise',st.t/2.7,1,HAUT);
  const yb=mix(st.mid??0,-st.psi,ease(st.mv)),bal=(nu?.03:.085)*st.mv*clamp(v/5)*Math.cos(st.phase*PI*2)*(1-.7*s.aim),v_=clamp(v/6)*st.mv*.02*Math.sin(st.phase*PI*4);buste(st.pitch+v_,st.pen,yb,bal,st.roul);
  /* the cheek on the stock */if(s.aim>.02&&s.armed){R[4].premultiply(tour(AZ,-.13*s.aim));R[5].premultiply(tour(AZ,-.20*s.aim))}
  if(s.recul>0){for(const b of[2,3,6,7,8,9,14,15,16,17,4,5])R[b].premultiply(tour(AX,.030*s.recul*(b===5?.4:1)))}
  if(st.gl)glisse_(F);assied(F);tout();LK.forEach((L,i)=>jambe(L,F[i]));arme=hands.visible;if(arme){porte(s,dt);mains(s,dt);if(st.fb<1){st.fb=Math.min(1,st.fb+dt/.20);const k=ease(st.fb);for(const b of BRAS){q1.copy(R[b]);R[b].copy(Rs[b]).slerp(q1,k)}tout()}}
  else if(nu){mR.la=mL.la=0;/* arms that hang */const k=1-st.mv;if(k>.01)for(const L of LK){const q=-L.k;bras(L,v3(q*.255,.80-low*.30,-.04-low*.22).applyQuaternion(tour(AY,yb,q3)),paume(L,[q*.05,-1,-.22],[-q,0,-.25],Q()),v3(q*.6,-.1,.8),k)}st.arme=0}
  if(etat==='grimpe'&&s.climb.t<.75){const h=s.climb.b.y-R0-s.y;bras(K.L,v3(-.24,clamp(h+.06,.4,2.2),-.42),paume(K.L,[.1,.1,-1],[0,-1,-.1],Q()),v3(-.8,-.5,.3),.9*(1-ease((s.climb.t-.5)*4)))}}
 else{POSES[etat.split(':')[0]](s,dt,v);hands.visible=false;st.mv=0;mR.la=mL.la=0;st.quel=null}
 if(st.fondu<1){st.fondu=Math.min(1,st.fondu+dt/st.fT);const k=ease(st.fondu);for(let i=0;i<NB;i++){q1.copy(R[i]);R[i].copy(Rs[i]).slerp(q1,k)}X[0].lerpVectors(Xs,X[0],k);tout()}
 for(let i=0;i<NB;i++){os[i].position.copy(X[i]);os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}partage(R,X,os);/* his watch, on his sleeve */MO3.met(c.C.a.montre);MO3.nid.matrix.compose(os[24].position,os[24].quaternion,un).multiply(m1.makeTranslation(-H[8].x,-H[8].y,-H[8].z)).multiply(poignetDe(PP.base(quiQui)));MO3.nid.matrixWorldNeedsUpdate=true;MO3.tick(c.BR.G.on?c.BR.G.t:null);
 second(s.arm);if(arme){epaule.updateMatrixWorld(true);const G=GUNS.G;G[1].o.visible=G[-1].o.visible=false}rougi.value=0;
 if(s.mode!=='mort'){/* the look of the reload is for the eye, not for the one behind */camera.rotation.set(S.rx,S.ry,S.rz)}degage(true);repere(dt,s)}
// ---------- The eye ----------
const ray=new T.Ray(v3(),v3()),P0=v3(),cap={start:v3(),end:v3(),radius:.17};
/** The way is free from the player to there? The length one can go. */
function libre(o,d,l,m){ray.origin.copy(o);ray.direction.copy(d);/* what stops the feet, then what one sees: a wall may be in only one of the two */const loin=l>3.3,h=W.shot(ray,l+m,null,true),g=W.shot(ray,h?h.distance:l+m,null,loin?undefined:2),k=g&&!g.wet?g.distance:h?.distance;return k===undefined?l:Math.max(.02,k-m)}
/** From the eye of the first person, already in place, to the one behind the shoulder. */
function oeil(dt){const s=c.etat(),p=camera.position,lun=s.arm.scope&&s.armed&&(s.aimIn||s.aim>.35),ok=!!opt.vue3&&!s.film&&!s.pin&&POSE_ETAT[s.mode]&&s.mode!=='missile';S.on=!!opt.vue3&&!s.film&&!!POSE_ETAT[s.mode];
 const veut=ok&&!lun?1:0;S.k+=(veut-S.k)*(1-Math.exp(-dt*(lun?20:s.mode==='voile'||s.mode==='chute'?5:10)));if(veut&&S.k>.997)S.k=1;if(!veut&&S.k<.012)S.k=0;if(s.film||!POSE_ETAT[s.mode]||s.mode==='missile')S.k=0;S.croix=1-S.k;if(!S.k){S.d=0;return}
 const k=S.k,V=RECUL,a=s.aim*(s.armed?1:0),t=s.mode==='mort'?V.mort:s.mode==='chute'?V.chute:s.mode==='voile'?V.voile:s.mode==='tyro'?V.tyro:s.eau||s.wet?V.eau:V.debout,o=S.o,e=1-Math.exp(-dt*7),lo=clamp((1.8-s.tall)/.65),cib=i=>{let x=t[i];if(t===V.debout){x=mix(x,V.court[i],s.run);x=mix(x,V.bas[i],lo);x=mix(x,V.vise[i],a)}return x};
 for(let i=0;i<3;i++)o[i]+=(cib(i)-o[i])*(a>.02&&a<.98?1-Math.exp(-dt*16):e);S.ci=(S.ci??S.cote)+(S.cote-(S.ci??S.cote))*(1-Math.exp(-dt*9));
 if(s.mode==='mort'){/* he lies there: one sees him from above */camera.rotation.z*=1-k;camera.rotation.x=mix(camera.rotation.x,Math.min(-.72,s.pitch),k)}
 P0.copy(p);camera.updateMatrixWorld();const d=b1.set(o[0]*S.ci,0,0).applyQuaternion(camera.quaternion);d.y+=o[1];let l=d.length();d.divideScalar(l||1);const lx=libre(P0,d,l,.20);S.x=lx<(S.x??0)?lx:mix(S.x??lx,lx,1-Math.exp(-dt*8));p.addScaledVector(d,S.x*k);
 // Behind: at once when something comes between, softly when the place is free again.
 const b=b2.set(0,0,1).applyQuaternion(camera.quaternion),lb=libre(p,b,o[2],.24);S.l=lb<S.l?lb:S.l+(lb-S.l)*(1-Math.exp(-dt*5));p.addScaledVector(b,S.l*k);
 for(let i=0;i<2;i++){cap.start.copy(p);cap.end.copy(p);let n=0;W.touch(cap,(q,h)=>{p.addScaledVector(q,h);n++});if(!n)break}
 {/* and nothing may hide the head: the frame of a door, a corner */const q=b1.copy(p).sub(P0),l=q.length();if(l>.3){q.divideScalar(l);const f=libre(P0,q,l,.10)/l;S.f=f<S.f?f:S.f+(f-S.f)*(1-Math.exp(-dt*6));p.copy(P0).addScaledVector(q,l*S.f)}}const g=(P0.y<-.05?W.terrain(p.x,p.z):Math.max(W.terrain(p.x,p.z),-.1))+.24;if(p.y<g)p.y=g;
 /* no room at all: the eye goes back into the head */S.d=p.distanceTo(P0);if(S.d<.45){S.serre=true;S.sT=.4}else if(S.d<.66)S.sT=.4;else if((S.sT-=dt)<0)S.serre=false;if(S.serre&&k>.6&&s.mode!=='mort'){p.copy(P0);S.d=0}S.rx=camera.rotation.x;S.ry=camera.rotation.y;S.rz=camera.rotation.z}
// ---------- The shots ----------
const garde={n:0,p:v3(),x:0,y:0,z:0},but=v3(),epl=v3(),dir=v3();
/** The point under the cross, from the eye; what is behind the player or beside him does not count. */
function cible(){dir.set(0,0,-1).applyQuaternion(camera.quaternion);const p=body.start,s=c.etat(),h=s.y+s.tall-.12;P0.set(p.x,h,p.z);epl.set(Math.cos(s.yaw)*.12*(S.ci??1),-.15,-Math.sin(s.yaw)*.12*(S.ci??1)).add(P0);const t0=Math.max(0,a1.copy(P0).sub(camera.position).dot(dir)+.10);ray.origin.copy(camera.position).addScaledVector(dir,t0);ray.direction.copy(dir);
 const w=W.shot(ray,500),f=w?w.distance:500,a=c.AI.hit(ray,f),q=c.BR.G.survie&&c.BR.SV.shot(ray,a?a.d:f);but.copy(ray.origin).addScaledVector(dir,Math.min(f,a?.d??f,q?.d??f));const d=a2.copy(but).sub(epl);if(d.length()<.9||d.dot(dir)<.35)but.copy(epl).addScaledVector(dir,4);return but}
/** While the player shoots or throws, the eye is at his shoulder and looks at that point: everything else is the same as in the first person. */
function vise(y){if(y){if(garde.n++||!S.vu&&S.k<.3||S.k<.02||c.mode!=='sol')return;garde.on=1;cible();const e=camera;garde.p.copy(e.position);garde.x=e.rotation.x;garde.y=e.rotation.y;garde.z=e.rotation.z;const d=a1.copy(but).sub(epl).normalize();e.position.copy(epl);e.rotation.set(Math.asin(clamp(d.y,-1,1)),Math.atan2(-d.x,-d.z),0)}
 else if(garde.n&&!--garde.n&&garde.on){garde.on=0;camera.position.copy(garde.p);camera.rotation.set(garde.x,garde.y,garde.z)}}
// A small mark where the bullet would really stop, when something hides the muzzle.
const mq=document.createElement('div'),mire=document.createElement('div');mq.id='obstacle';mq.style.cssText='position:absolute;width:15px;height:15px;margin:-8px 0 0 -8px;display:none;background:linear-gradient(45deg,transparent 43%,#ff4a36 43% 57%,transparent 57%),linear-gradient(-45deg,transparent 43%,#ff4a36 43% 57%,transparent 57%);filter:drop-shadow(0 0 1px #000)';mire.style.cssText='position:absolute;left:50%;top:50%;width:4px;height:4px;margin:-2px;border-radius:50%;background:#fff;box-shadow:0 0 2px #000;display:none';$('ath').append(mq,mire);let mqT=0;
function repere(dt,s){const oui=S.k>.6&&s.armed&&s.mode==='sol'&&!s.shop;mire.style.display=oui&&c.dur()&&s.aim>.5?'block':'none';if(!oui){if(mq.style.display!=='none')mq.style.display='none';return}if((mqT-=dt)>0)return;mqT=.066;cible();const d=dir.copy(but).sub(epl),L=d.length();d.divideScalar(L);ray.origin.copy(epl);ray.direction.copy(d);const h=W.shot(ray,L);if(!h||h.distance>L-.5||h.wet){mq.style.display='none';return}const q=a1.copy(epl).addScaledVector(d,h.distance);camera.updateMatrixWorld();q.project(camera);if(q.z>1||Math.hypot(q.x,q.y)<.02){mq.style.display=q.z>1?'none':'block'}else mq.style.display='block';mq.style.left=(q.x*50+50)+'%';mq.style.top=(50-q.y*50)+'%'}
/* dressed at once: his cloth is built with everything else, while the game loads */habille();
return Object.assign(S,{oeil,corps,vise,cache,M,epaule,st,X,R,get peau(){return peau},
 change(){opt.vue3=opt.vue3?0:1;c.C.save();S.ditH=(S.ditH??0)+1;if(S.ditH<3)c.BR.log(opt.vue3?'Vue à la troisième personne':'Vue à la première personne')},cotes(){S.cote=opt.epaule=-S.cote;c.C.save()},regle(){S.cote=opt.epaule===-1?-1:1},
 /** What must be built before the match: the cloth, and its shadow with the first picture. */
 matieres(L){habille();cache();chaud=1;L.push(peau,ombre,poignee.children[0])},
 /** The gamepad: « select » held changes the view, let go at once it opens the map; the left stick pressed while aiming changes the shoulder. */
 manette(B,was,dt,press){if(B[8]?.pressed){S.pT=(was[8]?S.pT??0:0)+dt;if(S.pT>.40&&!S.pF){S.pF=1;press('KeyH')}}else if(was[8]){if(!S.pF)press('KeyM');S.pF=S.pT=0}if(B[10]?.pressed&&!was[10]&&S.vu&&B[6]?.value>.3)press('KeyJ')}})}
