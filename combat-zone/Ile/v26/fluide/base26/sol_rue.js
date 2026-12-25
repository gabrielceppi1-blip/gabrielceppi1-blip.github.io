// The ground of the village: the curve of the street, the flat heights under it, and the finished grounds of sols2.js laid along the plan of the map.
import * as T from 'three';import {images} from './murs2.js';import {rue as sols} from './sols2.js';
/** A curve through the points, one point every « pas »: [x, y, dx, dy, s]. */
export function courbe(P,pas=.5){const o=[];let s=0;for(let i=1;i<P.length;i++){const a=P[i-1],p=P[i],b=P[i-2]??a,c=P[i+1]??p,m=Math.max(2,Math.ceil(Math.hypot(p[0]-a[0],p[1]-a[1])/pas));for(let j=i===1?0:1;j<=m;j++){const t=j/m,f=q=>.5*(2*a[q]+(p[q]-b[q])*t+(2*b[q]-5*a[q]+4*p[q]-c[q])*t*t+(3*a[q]-b[q]-3*p[q]+c[q])*t*t*t);const q=[f(0),f(1)];if(o.length)s+=Math.hypot(q[0]-o.at(-1)[0],q[1]-o.at(-1)[1]);o.push([...q,0,0,s])}}o.forEach((q,i)=>{const a=o[Math.max(0,i-1)],b=o[Math.min(o.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;q[2]=(b[0]-a[0])/l;q[3]=(b[1]-a[1])/l});return o}
/** Lays the street and the square of the plan. Gives { groupe, solide, hauteur(x,z), dans(x,z) }. */
export async function solRue({m,terrain,extra,tex}){const K=m.K.rue,L=courbe(K.axe,2).map(q=>[q[0],q[1]]),R=await sols({terrain,tex,images,phone:false},{voies:[{pts:L,l:(K.demi??2.6)*2,t:[K.trottoir??1.9,K.trottoir??1.9]},...(K.ruelles??[])],places:[{pts:K.place,t:K.bordPlace??1.7}],sol:'sol_paves',solPlace:'sol_paves_place',eau:K.eau??.2,boue:.35,mousse:.6,feuilles:.6,herbe:.45,regards:K.regards??[],grilles:22,bateaux:K.bateaux??[]});extra.add(R.groupe);return R}
/** What stands on the street stands on its slabs: every object of the map goes up with the ground, the houses by one step. */
export function pose(m,A,R,terrain){for(const n in m.inst)for(const q of m.inst[n]){if(A[n]?.pied&&Math.hypot(q[0],q[1])<60){q[2]+=.17;continue}const h=R.hauteur(q[0],-q[1]);if(h!==null)q[2]+=h-terrain(q[0],-q[1])}}
const axes=new Map;/** Distance to the middle of the street, and how far along. */
function pres(R,x,y){let L=axes.get(R);if(!L)axes.set(R,L=courbe(R.axe,1));let d=1e9,s=0;for(const q of L){const e=(q[0]-x)**2+(q[1]-y)**2;if(e<d){d=e;s=q[4]}}const q=L.find(q=>q[4]===s);const u=(x-q[0])*q[2]+(y-q[1])*q[3];return[Math.sqrt(Math.max(0,d-u*u)),L.at(-1)[4]-s-u,Math.sqrt(d)]}
const lisse=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
/** The heights of the village: flat under the houses, a trench where the road runs. For cartes.js. */
export function creux(R,x,y,h){const[d,s,e]=pres(R,x,y),c=Math.max(Math.abs(x)-18,Math.abs(y-1.5)-15,0),w=1-lisse(12,21,Math.min(e,c));h+=((R.niveau??5)-h)*w;return h}
