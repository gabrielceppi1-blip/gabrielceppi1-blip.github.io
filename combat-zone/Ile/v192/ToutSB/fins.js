// Where the zone of a Battle Royale ends: more than a hundred places, spread all over the island, drawn like cards from a bag. None comes back before all have been used; the bag stays in the player's account.
export const COMBIEN=120;
import {SOL} from './iles.js';
/** The places: dry, rather flat, reachable on foot; each new one is the farthest from those already kept. The same map always gives the same list. */
export function lieux(W,AI,R=520,n=COMBIEN,step=17){const C=[];for(let x=-R;x<=R;x+=step)for(let z=-R;z<=R;z+=step){if(Math.hypot(x,z)>R-12)continue;const j=AI.nearFree(x,z);if(j<0||!AI.linked(j))continue;const X=AI.X(j),Z=AI.Z(j);if(Math.hypot(X-x,Z-z)>step*.7)continue;const y=W.terrain(X,Z);if(y<1.8||SOL.bord&&Math.max(Math.abs(X),Math.abs(Z))>SOL.bord-34)continue;let s=0;for(let i=0;i<8;i++){const a=i*Math.PI/4;s=Math.max(s,Math.abs(W.terrain(X+Math.cos(a)*9,Z+Math.sin(a)*9)-y))}if(s<3.4)C.push([X,Z,1e9])}
 if(!C.length)return[];const O=[];let k=C.reduce((b,c,i)=>Math.hypot(c[0],c[1])<Math.hypot(C[b][0],C[b][1])?i:b,0);while(O.length<n){const[x,z]=C[k];O.push([Math.round(x),Math.round(z)]);let f=-1;C.forEach((c,i)=>{c[2]=Math.min(c[2],Math.hypot(c[0]-x,c[1]-z));if(f<0||c[2]>C[f][2])f=i});if(C[f][2]<12)break;k=f}return O}
/** The next one from the bag. box: {sac, der} kept in the account. */
export function tire(L,box,rnd=Math.random){box.sac=(box.sac??[]).filter(i=>i<L.length);if(!box.sac.length){box.sac=L.map((_,i)=>i);for(let i=box.sac.length-1;i>0;i--){const j=rnd()*(i+1)|0;[box.sac[i],box.sac[j]]=[box.sac[j],box.sac[i]]}if(box.sac.at(-1)===box.der&&box.sac.length>1)box.sac.unshift(box.sac.pop())}box.der=box.sac.pop();return L[box.der]}
/** The next circle of radius r: inside the one of now, with the end in it, never always centred on it. */
export function cercle(z,r,F,dernier,ok=()=>true,rnd=Math.random){const room=Math.max(0,z.r-r);if(dernier&&Math.hypot(F[0]-z.x,F[1]-z.z)<=room+.01)return{x:F[0],z:F[1],r};const near=r*.82;let best=null,b=1e9;for(let i=0;i<160;i++){const a=rnd()*6.283,d=Math.sqrt(rnd())*near,x=F[0]+Math.cos(a)*d,q=F[1]+Math.sin(a)*d,o=Math.hypot(x-z.x,q-z.z)-room;if(o<=0&&ok(x,q))return{x,z:q,r};if(o<b){b=o;best=[x,q]}}
 // Nothing at random: on the line from the end to the middle of the zone, as far as needed.
 const D=Math.hypot(F[0]-z.x,F[1]-z.z)||1,k=Math.min(1,room/D);return{x:z.x+(F[0]-z.x)*k,z:z.z+(F[1]-z.z)*k,r}}
