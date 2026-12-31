// The grounds of the valley: streets of the villages with kerbs, gutters and pavements, squares, country roads whose tar crumbles into gravel, quays and yards. The ways, the slopes and the heights stay those of the map: in the villages the street alone goes down by a hand, so that the pavements are level with the doors.

import {dessin,trame,sol2} from './sols2.js';
import {images} from './murs2.js';
const lisse=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
/** The villages: circles [x, y, radius] where the roads become streets; l: width between the kerbs; t: widest pavement; sol, places: [number of the slab in PL.dalles] paved as a square. */
const VILLES={
 CLERVALLON:{r:[[160,80,72],[214,82,40]],l:4.7,t:1.55,sol:'sol_paves',parvis:[5],eau:.42,mousse:.6,feuilles:.7,herbe:.45,graine:11},
 RIVEVERTE:{r:[[-184,84,46]],l:4.6,t:1.35,sol:'sol_paves',parvis:[],eau:.46,mousse:.85,feuilles:.7,herbe:.6,graine:23},
 BLANCHECOMBE:{r:[[-26,342,66]],l:4.7,t:1.45,sol:'sol_paves',parvis:[11],eau:.34,mousse:.3,feuilles:.12,herbe:.15,graine:31},
 'PORT-MÉRAL':{r:[[158,-262,66]],l:5.0,t:1.4,sol:'sol_asphalte',parvis:[],eau:.5,mousse:.4,feuilles:.25,herbe:.3,graine:41},
 'L’ANSE-GRISE':{r:[[-74,-292,44]],l:4.4,t:1.15,sol:'sol_paves',parvis:[],eau:.48,mousse:.7,feuilles:.4,herbe:.7,graine:53}};
const BATI=/^(hall_acier|poste_radar|citerne|gare_[hb]|chalet|isba|manoir|villa|ferme_|longere|mairie|grange|auvent|bricole|chapelle|serre|kiosque|shop|centre|depot|garage|commerce|controle|cabanon|epicerie|guet|manufacture|halle|minoterie|vieille|immeuble|residence|prefa|station|eglise|usine|silo|cabane|maison|etage|baraque|caserne|entrepot|hangar|tour|atelier)/;
const JEU=.22;/* how far the street goes down; how far the earth is dug under it */
/** Rectangles on the ground of what is built, to keep the pavements out of the walls: {near(x,y,r)}. */
function pieds(PL,A,HOUSE){const G=new Map,k=(x,y)=>Math.floor(x/12)*4096+Math.floor(y/12);for(const n in PL.inst){const a=A[n];if(!a||!HOUSE.test(n)||/^(pont|digue|viaduc|tunnel|quai)/.test(n))continue;let b=a.pied;if(!b){const P=a.parts.near??a.parts.far;if(!P)continue;b=[1e9,1e9,-1e9,-1e9];for(const p of P){b[0]=Math.min(b[0],p.mn[0]);b[1]=Math.min(b[1],p.mn[1]);b[2]=Math.max(b[2],p.mn[0]+p.sz[0]);b[3]=Math.max(b[3],p.mn[1]+p.sz[1])}/* the roofs stand out */const m=.45;b=[b[0]+m,b[1]+m,b[2]-m,b[3]-m]}
  for(const[x,y,,d=0,s=1]of PL.inst[n]){const g=d*Math.PI/180,e={x,y,c:Math.cos(g),s:Math.sin(g),b:b.map(v=>v*s)},r=Math.hypot(Math.max(-e.b[0],e.b[2]),Math.max(-e.b[1],e.b[3]));for(let i=Math.floor((x-r-3)/12);i<=Math.floor((x+r+3)/12);i++)for(let j=Math.floor((y-r-3)/12);j<=Math.floor((y+r+3)/12);j++){const q=i*4096+j;(G.get(q)??G.set(q,[]).get(q)).push(e)}}}
 return(x,y)=>{let m=9;for(const e of G.get(k(x,y))??[]){const X=x-e.x,Y=y-e.y,u=X*e.c+Y*e.s,v=-X*e.s+Y*e.c,dx=Math.max(e.b[0]-u,u-e.b[2],0),dy=Math.max(e.b[1]-v,v-e.b[3],0);m=Math.min(m,Math.hypot(dx,dy))}return m}}
/**
 * First part, before the ground is made. PL: placements, H: heights (changed here), N: points a side, A: the objects. Gives the villages, ready to be laid, and hauteur(x,z).
 */
export function creuse(PL,H,N,A,HOUSE=BATI){const O=Float32Array.from(H),h0=(x,z)=>{const c=Math.min(Math.max(x+448,0),895.99),r=Math.min(Math.max(z+448,0),895.99),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(O[k]*(1-b)+O[k+1]*b)*(1-a)+(O[k+N]*(1-b)+O[k+N+1]*b)*a},libre=pieds(PL,A,HOUSE),rail=PL.rail?.voie??[],L=[],pris=PL.routes.map(r=>new Uint8Array(r.length));
 for(const n in VILLES){const V=VILLES[n],voies=[];PL.routes.forEach((r,ri)=>{const f=PL.ponts?.[ri]??[];let run=null;const fin=()=>{if(run&&run.length>5)voies.push(run);run=null};
   r.forEach((p,i)=>{const ok=V.r.some(([x,y,R])=>Math.hypot(p[0]-x,p[1]-y)<R)&&![f[i-2],f[i-1],f[i],f[i+1],f[i+2]].some(Boolean)&&!rail.some(q=>Math.abs(q[0]-p[0])<11&&Math.abs(q[1]-p[1])<11);if(!ok)return fin();(run??=[]).push([p[0],p[1],p[2],ri,i])});fin()});
  if(!voies.length)continue;for(const v of voies)for(const p of v)pris[p[3]][p[4]]=1;
  // How wide the pavement can be, on each side, at each point: the bank, the walls.
  const W=voies.map(v=>[-1,1].map(s=>{const w=v.map((p,i)=>{const a=v[Math.max(0,i-1)],b=v[Math.min(v.length-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=(b[1]-a[1])/m*s,ny=-(b[0]-a[0])/m*s;let t=.25;for(let o=.4;o<=V.t+.01;o+=.15){const x=p[0]+nx*(V.l/2+.18+o),y=p[1]+ny*(V.l/2+.18+o);if(libre(x,y)<.10||Math.abs(h0(x,-y)-p[2]+.06)>.24)break;t=o}return t}),q=w.map((_,i)=>Math.min(...w.slice(Math.max(0,i-1),i+2)));return q.map((_,i)=>{let a=0,n=0;for(let j=Math.max(0,i-2);j<=Math.min(q.length-1,i+2);j++){a+=q[j];n++}return Math.max(.42,Math.min(a/n,q[i]+.12))})}));
  const D=dessin({voies:voies.map((v,i)=>({pts:v,l:V.l,brut:1,t:[1,1],tg:W[i][0],td:W[i][1]})),rayon:V.rayon??2.4}),TR=trame(D,.5),{vl}=TR,B=D.boite;
  const creux=(x,z)=>lisse(.2,4.6,vl(x,z).fin),niv=(x,z)=>vl(x,z).h,parvis=V.parvis.map(i=>{const[,x,y,w,h,d=0]=PL.dalles[i],a=d*Math.PI/180;return{i,f:(X,Z)=>{const u=X-x,v=-Z-y;return Math.min(w/2-Math.abs(u*Math.cos(a)+v*Math.sin(a)),h/2-Math.abs(-u*Math.sin(a)+v*Math.cos(a)))}}});
  // The earth goes down under the street and the pavement; it comes back to its place in a metre and a half.
  for(let i=Math.max(0,B[1]+448|0);i<=Math.min(N-1,B[3]+449|0);i++)for(let j=Math.max(0,B[0]+448|0);j<=Math.min(N-1,B[2]+449|0);j++){const r=vl(j-448,i-448);if(r.e<-1.7||!r.h)continue;const k=i*N+j,c=lisse(.0,3.6,r.fin);if(!c)continue;const m=r.e>-.12?1:lisse(-1.7,-.12,r.e);H[k]+=(r.h-JEU-O[k])*m*c}
  L.push({n,V,D,TR,creux,niv,parvis,voies,B})}
 const terre=(x,z)=>{const c=Math.min(Math.max(x+448,0),895.99),r=Math.min(Math.max(z+448,0),895.99),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(H[k]*(1-b)+H[k+1]*b)*(1-a)+(H[k+N]*(1-b)+H[k+N+1]*b)*a};
 for(const v of L){const{vl}=v.TR;v.fond=(x,z)=>v.niv(x,z)+.035-.165*v.creux(x,z);
  /* a pavement: level with the old road, a little higher towards the walls */v.dessus=(x,z,d)=>{const r=vl(x,z),y=r.h+.035*(1-v.creux(x,z))+.004*v.creux(x,z)+Math.min(.03,Math.max(0,-d-.18)*.016);let k=0,p=0;for(const q of v.parvis){const f=q.f(x,z);if(f>-.3){k=lisse(.2,2.4,-r.e);p=h0(x,z)+.045}}return k?y+(p-y)*k:y};
  v.haut=(x,z,d)=>v.fond(x,z)+.055*lisse(0,1.6,d);
  /* what one stands on, every 25 cm */const g=.25,[x0,z0,x1,z1]=v.B,w=Math.ceil((x1-x0)/g)+1,h=Math.ceil((z1-z0)/g)+1,F=new Float32Array(w*h).fill(NaN);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const x=x0+i*g,z=z0+j*g,r=vl(x,z);if(r.fin<=.02||!r.h)continue;let y;if(r.d>0)y=v.haut(x,z,r.d);else{const b=v.haut(x,z,0),t=v.dessus(x,z,r.d);if(r.d>-.2)y=b+(t-b)*lisse(.02,-.18,r.d);else if(r.e>0||v.parvis.some(q=>q.f(x,z)>0))y=t;else if(r.e>-1.7)y=t+(terre(x,z)-t)*lisse(0,-1.7,r.e);else continue}F[j*w+i]=Math.max(y,terre(x,z))}
  Object.assign(v,{F,g,w,h})}
 /** What a foot meets in a village, or null: read by everybody, so nothing is computed here. */
 const hauteur=(x,z)=>{for(const v of L){const[x0,z0,x1,z1]=v.B;if(x<x0||x>=x1||z<z0||z>=z1)continue;const u=(x-x0)/v.g,q=(z-z0)/v.g,i=u|0,j=q|0,a=u-i,b=q-j,k=j*v.w+i,F=v.F,y=(F[k]*(1-a)+F[k+1]*a)*(1-b)+(F[k+v.w]*(1-a)+F[k+v.w+1]*a)*b;if(y===y)return y}return null};
 const dans=(x,z,m=0)=>{for(const v of L){const[x0,z0,x1,z1]=v.B;if(x<x0||x>=x1||z<z0||z>=z1)continue;const r=v.TR.vl(x,z);if(r.fin>.6&&(r.d>m||r.e>m||v.parvis.some(q=>q.f(x,z)>m)))return true}return false};
 /** Lamps, benches, bins, parked cars: they go up or down with the ground under them. Poles stay where their wires are. */
 let bouge=0;for(const n in PL.inst){if(BATI.test(n)||/^(poteau|pylone|pont|voie|passage|viaduc|digue|sapin|arbre|quai|parapet|rail|train)/.test(n))continue;for(const q of PL.inst[n]){const y=hauteur(q[0],-q[1]);if(y===null)continue;const a=h0(q[0],-q[1]),r=PL.routes.some(R=>R.some(p=>Math.hypot(p[0]-q[0],p[1]-q[1])<2.6))?.09:0;if(Math.abs(q[2]-a)>.5)continue;q[2]+=y-a-r;bouge++}}
 /** No grass in the streets; the earth is trodden along them. M: the picture of nature.js, four numbers a metre. */
 const cour=[];for(const n in PL.inst)if(/^(grange|ferme|vieille_ferme|longere|silo|tracteur|halle_scierie|abreuvoir)/.test(n))for(const q of PL.inst[n])cour.push([q[0],-q[1],/tracteur|silo|abreuvoir/.test(n)?7:13]);
 const masque=(M,N)=>{/* farmyards: the grass is worn away by hooves and wheels, water stays in the hollows */for(const[x,z,R]of cour)for(let i=Math.max(0,z-R+448|0);i<=Math.min(N-1,z+R+449|0);i++)for(let j=Math.max(0,x-R+448|0);j<=Math.min(N-1,x+R+449|0);j++){const d=Math.hypot(j-448-x,i-448-z)/R+.28*Math.sin(j*.71+1.7*Math.sin(i*.37))*Math.cos(i*.59);if(d>1)continue;const k=(i*N+j)*4,f=lisse(1,.45,d);M[k]*=1-.75*f;M[k+1]=Math.max(M[k+1],215*f);M[k+3]=Math.max(M[k+3],120*f)}
  for(const v of L){const B=v.B;for(let i=Math.max(0,B[1]+448|0);i<=Math.min(N-1,B[3]+449|0);i++)for(let j=Math.max(0,B[0]+448|0);j<=Math.min(N-1,B[2]+449|0);j++){const x=j-448,z=i-448,r=v.TR.vl(x,z);if(r.fin<.3)continue;const e=Math.max(r.e,r.d,...v.parvis.map(q=>q.f(x,z)));if(e>-.9){const k=(i*N+j)*4;M[k]=Math.min(M[k],255*lisse(-.1,-.9,e));M[k+3]=Math.min(M[k+3],90)}}}};
 return{bouge,L,pris,hauteur,dans,terre,h0,masque,paves:new Set(L.flatMap(v=>v.V.parvis))}}
/** The top of the quays and of the landing pads: slabs of true concrete, laid in the axes of the world. */
export async function peauQuai(c){const[m,b]=await Promise.all(['sol_beton','sol_boue'].map(q=>images(q,c.tex)));m.name='quai';return sol2(m,'sol_beton','CHAUSSEE',{angle:0,eau:.46,boue:.22,mousse:.35,boueT:b.map,monts:c.ombre,fixe:1})}
