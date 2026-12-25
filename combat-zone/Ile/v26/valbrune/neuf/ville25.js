// The new look of a map, from the placements written by the program (pose_data.js). A map that is not there is untouched.
import * as T from 'three';import POSE from './pose_data.js';import {maisons} from './rue.js';
/** The plan of the map with its new houses, streets and light. */
export function refait(K){const P=K&&POSE[K.id];return P?{...K,o:P.o,loin:P.loin,dalles:P.sols.voies.length?P.dalles:[...(K.dalles??[]),...P.dalles],sols:P.sols.voies.length?P.sols:undefined,etats:P.boucher,air:{...K.air,...P.air}}:K}
/** The list of small things of the decoration, without those a house now stands on. */
export const decorRefait=(id,o)=>POSE[id]?.decor??o;
const monde=(q,x,y)=>{const a=q[3]*Math.PI/180,c=Math.cos(a),s=Math.sin(a);return[q[0]+(x*c-y*s)*q[4],q[1]+(x*s+y*c)*q[4]]};
/** Boards nailed across some windows of the damaged houses: one drawing for all of them. Only what one sees. */
export function planches(m,A,groupe,bois){const L=[];let g=11;const r=()=>(g=(g*16807)%2147483647)/2147483647;
 for(const{k,q,F}of maisons(m,A,1e9)){const e=m.K.etats?.find(e=>e[0]===k&&Math.hypot(e[1]-q[0],e[2]-q[1])<.1);if(!e||e[3]==='intacte')continue;const part=e[3]==='ruine'?.8:.45;
  for(const v of F.V){if(v.g>=30||Math.abs(v.n[2])>.3||v.w<.7||v.w>1.9||v.h<.8||v.z>7.5||r()>part)continue;const d=q[3]*Math.PI/180+Math.atan2(v.n[1],v.n[0])+Math.PI/2,[x,y]=monde(q,v.x+v.n[0]*.09,v.y+v.n[1]*.09);
   for(const h of[.22,.52,.80])L.push([x,q[2]+v.z+v.h*h+(r()-.5)*.08,-y,d,(r()-.5)*.26,v.w+.22+r()*.12,.7+r()*.3])}}
 if(!L.length)return 0;const geo=new T.BoxGeometry(1,.15,.035),mat=bois?.map?new T.MeshStandardMaterial({map:bois.map,normalMap:bois.normalMap??null,roughness:.9}):new T.MeshStandardMaterial({color:0x8a6a48,roughness:.92});
 const I=new T.InstancedMesh(geo,mat,L.length),M=new T.Matrix4,Q=new T.Quaternion,E=new T.Euler(0,0,0,'YXZ'),C=new T.Color;
 L.forEach(([x,y,z,d,t,w,ton],i)=>{E.set(0,d,t);I.setMatrixAt(i,M.compose(new T.Vector3(x,y,z),Q.setFromEuler(E),new T.Vector3(w,1,1)));I.setColorAt(i,C.setRGB(ton,ton*.93,ton*.84))});I.receiveShadow=true;I.computeBoundingSphere();groupe.add(I);return L.length}
