// MONTAMBRE 2: where the island is. Its edge, the circles that may close, the ways of the plane. Pure sums: the same code runs in the page and in the checks (node).
import {M2,DEPART,ECH,GRANDE,DEMI,JEU,regle} from './m2j_base.js';
const hyp=Math.hypot,min=Math.min,max=Math.max,/* half of the longest line across the square */LM=GRANDE?Math.ceil(DEMI*.146)*10:1100;
/** Shared by the page: {bord, dans, repousse, part, sur, …} once the map is read. */
export let TERRE=null;
/** Z: {bord:[[x,y]…], etapes:[{rayon, part_de_terre_mini, centres}]} (y to the north); sol(x,z): height of the ground, eau(x,z): height of the water there; rail: [[x,y,z]…]. */
export function terre(Z,sol,eau=()=>0,rail=[]){const B=Z.bord.map(([x,y])=>[x,-y]),n=B.length,E=Z.etapes??[];
 const dans=(x,z)=>{let k=false;for(let i=0,j=n-1;i<n;j=i++){const[a,b]=B[i],[c,d]=B[j];if(b>z!==d>z&&x<(c-a)*(z-b)/(d-b)+a)k=!k}return k};
 /** Inside the edge and on the ground of the match. */const joue=(x,z)=>dans(x,z)&&(!GRANDE||hyp(x-JEU.x,z-JEU.z)<JEU.r);
 /** The nearest point of the edge. */const pres=(x,z)=>{let D=1e9,X=0,Y=0;for(let i=0,j=n-1;i<n;j=i++){const[a,b]=B[j],[c,d]=B[i],u=c-a,v=d-b,t=max(0,min(1,((x-a)*u+(z-b)*v)/(u*u+v*v||1))),p=a+u*t,q=b+v*t,e=hyp(p-x,q-z);if(e<D){D=e;X=p;Y=q}}return[X,Y,D]};
 /** Where one is brought back to, or null: one swims as far as the edge, no farther. */const repousse=(x,z)=>{if(dans(x,z))return null;const[X,Y,D]=pres(x,z);return[X-x,Y-z,D]};
 const sec=(x,z)=>sol(x,z)>max(1.2,eau(x,z)+.4);
 /** How much of a circle is dry land, 0 to 1. */const part=(x,z,r)=>{let a=0,N=0;const m=max(2,min(9,Math.ceil(r/14)));for(let i=1;i<=m;i++){const q=r*(i-.35)/m,c=i*6;for(let k=0;k<c;k++){const g=k/c*6.2832+i;N++;if(sec(x+Math.cos(g)*q,z+Math.sin(g)*q))a++}}return a/N};
 /** The land a circle of this radius must hold (the plan says it for six of them). */const faut=r=>{if(!E.length)return .7;let a=E[0],b=E.at(-1);if(r>=a.rayon)return a.part_de_terre_mini;if(r<=b.rayon)return b.part_de_terre_mini;for(let i=1;i<E.length;i++)if(r>=E[i].rayon){const p=E[i-1],q=E[i],k=(r-q.rayon)/(p.rayon-q.rayon);return q.part_de_terre_mini+(p.part_de_terre_mini-q.part_de_terre_mini)*k}return .9};
 const C6=(E.at(-1)?.centres??[]).map(([x,y])=>[x,-y]);
 /** A place where a match may end: dry all around, no cliff, not on the rails, near a centre that the plan allows. */
 const fin=(x,z)=>{if(!joue(x,z)||C6.length&&!C6.some(c=>hyp(c[0]-x,c[1]-z)<46))return false;const y=sol(x,z);if(!sec(x,z))return false;for(const r of[6,12,20,26])for(let i=0;i<12;i++){const g=i*.5236,X=x+Math.cos(g)*r,Q=z+Math.sin(g)*r;if(!sec(X,Q)||Math.abs(sol(X,Q)-y)>(r<7?2.6:r<13?5:r<21?8:11))return false}for(let i=0;i<rail.length;i+=6)if(hyp(rail[i][0]-x,-rail[i][1]-z)<13)return false;return part(x,z,46)>.84};
 /** The next circle: inside the one of now, the end in it, its middle on dry land, enough land in it. */
 const cercle=(z,r,F,dernier,rnd=Math.random)=>{const room=max(0,z.r-r);if(dernier&&hyp(F[0]-z.x,F[1]-z.z)<=room+.01)return{x:F[0],z:F[1],r};const near=r*.72;let best=null,b=-1e9;for(let i=0;i<170;i++){const a=rnd()*6.283,d=Math.sqrt(rnd())*near,x=F[0]+Math.cos(a)*d,q=F[1]+Math.sin(a)*d,o=hyp(x-z.x,q-z.z)-room;if(o>0||!sec(x,q))continue;const p=part(x,q,r)-faut(r);if(p>=0)return{x,z:q,r};if(p>b){b=p;best=[x,q]}}
  if(best)return{x:best[0],z:best[1],r};{/* the end is far: the dry place nearest to it that one may reach */let q=null,d=1e9;for(let i=0;i<400;i++){const g=i*2.39996,e=room*Math.sqrt((i+.5)/400),x=z.x+Math.cos(g)*e,y=z.z+Math.sin(g)*e,h=hyp(x-F[0],y-F[1]);if(h<d&&sec(x,y)){/* the great map has wide bays: a dry point alone in the water is no place for a circle */const w=GRANDE?h+r*5*max(0,.6-part(x,y,r)):h;if(w<d){d=w;q=[x,y]}}}if(q)return{x:q[0],z:q[1],r}}const D=hyp(F[0]-z.x,F[1]-z.z)||1,k=min(1,room/D);return{x:z.x+(F[0]-z.x)*k,z:z.z+(F[1]-z.z)*k,r}};
 /** Where a straight line enters the island for the first time and leaves it for the last, in metres along d; o: how far aside of the origin. */
 const coupe=(p,d)=>{const s0=p.x*d.x+p.z*d.z,bx=p.x-d.x*s0,bz=p.z-d.z*s0;let a=1e9,b=-1e9,m=0;for(let s=-LM;s<=LM;s+=10)if(joue(bx+d.x*s,bz+d.z*s)){a=min(a,s);b=max(b,s);m+=10}return{a,b,m}};
 /** The way of the plane: never far from the middle, 900 m above the island at least. */
 const avion=(rnd=Math.random)=>{let o;for(let i=0;i<60;i++){const g=rnd()*6.2832,d={x:Math.cos(g),z:Math.sin(g)},k=(rnd()-.5)*(i<40?420:120)*ECH,p={x:DEPART.x-d.z*k,z:DEPART.z+d.x*k},c=coupe(p,d);o={p,d,...c};if(c.m>=(GRANDE?JEU.r*1.5:900*ECH))break}const s=o.p.x*o.d.x+o.p.z*o.d.z,q=o.a-90-s;return{d:o.d,p:{x:o.p.x+o.d.x*q,z:o.p.z+o.d.z*q},a:o.a,b:o.b,m:o.m}};
 return{bord:B,dans,joue,pres,repousse,part,faut,fin,cercle,coupe,avion,sec}}
/** Once the map is read (jeu.js). */
export function pose(PL,W){if(M2)regle(PL.zone?.bord?.map(([x,y])=>[x,-y]),PL.depart);if(M2&&PL.zone)TERRE=terre(PL.zone,(x,z)=>W.terrain(x,z),(x,z)=>W.niveau(x,z),PL.rail?.voie??[]);return TERRE}
/** Where the zone of a match may end: 140 places, dry, flat, reached on foot, spread over the whole island like the bag of the first map (fins.js). */
export function fins2(W,AI,n=140,step=Math.round(20*ECH)){const C=[],B=TERRE.bord;let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const[x,z]of B){a=min(a,x);b=max(b,x);c=min(c,z);d=max(d,z)}for(let x=a;x<=b;x+=step)for(let z=c;z<=d;z+=step){if(!TERRE.dans(x,z)||W.terrain(x,z)<1.2)continue;const j=AI.nearFree(x,z);if(j<0||!AI.linked(j))continue;const X=AI.X(j),Z=AI.Z(j);if(hyp(X-x,Z-z)>step*.7||hyp(X-DEPART.x,Z-DEPART.z)>(GRANDE?DEPART.r*.82:680)||!TERRE.fin(X,Z))continue;C.push([X,Z,1e9])}
 if(!C.length)return[];const O=[];let k=C.reduce((q,p,i)=>hyp(p[0]-DEPART.x,p[1]-DEPART.z)<hyp(C[q][0]-DEPART.x,C[q][1]-DEPART.z)?i:q,0);while(O.length<n){const[x,z]=C[k];O.push([Math.round(x),Math.round(z)]);let f=-1;C.forEach((p,i)=>{p[2]=min(p[2],hyp(p[0]-x,p[1]-z));if(f<0||p[2]>C[f][2])f=i});if(C[f][2]<14)break;k=f}return O}
/** What the plane does with a way: the last moment to jump and the one where it is gone, along its direction. Kept with the direction it was made for (a guest is given the way by the host). */
let cle='',lim=null;export const vol=P=>{if(!TERRE)return{saut:330,loin:620,a:-392,b:388};const k=P.d.x+'/'+P.d.z;if(k!==cle){cle=k;const c=TERRE.coupe(P.p,P.d);lim={saut:c.b-40,loin:c.b+420,a:c.a+12,b:c.b-40}}return lim};
/** Sets the plane at the start of its way. */
export const decolle=P=>{if(!TERRE)return;const w=TERRE.avion();P.d.x=w.d.x;P.d.z=w.d.z;P.p.x=w.p.x;P.p.z=w.p.z};
/** A visit without a zone: past the edge of the ground of the match by more than JEU.marge metres, 'dit' (say it) at once and every four seconds, then after JEU.delai seconds the place on the edge where one is put back, {x,z}; null: nothing to do. libre(x,z): may one stand there? on: false when it does not count (flying, in the air, dead). */
let hors=0;export function rappel(p,dt,on=true,libre=()=>true){const dx=p.x-DEPART.x,dz=p.z-DEPART.z,d=hyp(dx,dz);if(!on||d<=DEPART.r+JEU.marge){hors=0;return null}const a=hors;hors+=dt;if(hors<JEU.delai)return a===0||(a/4|0)!==(hors/4|0)?'dit':null;hors=0;const u=dx/d,v=dz/d;/* towards the middle, a little to each side, until a place is good */for(let r=DEPART.r-8;r>DEPART.r*.5;r-=6)for(const c of[0,8,-8,18,-18,32,-32]){const x=DEPART.x+u*r-v*c,z=DEPART.z+v*r+u*c;if((!TERRE||TERRE.joue(x,z))&&libre(x,z))return{x,z}}return{x:DEPART.x+u*(DEPART.r-8),z:DEPART.z+v*(DEPART.r-8)}}
/** Nobody swims past the edge: what the body (or the machine) must be moved by. */
export const limite=q=>TERRE?.repousse(q.x,q.z)??null;
