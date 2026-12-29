// GARNIR27 : les meubles des maisons de MONTAMBRE 2, en deux versions sur les memes points (meme lumiere cuite). De pres : une liste de triangles allegee (environ 40 %) ; de loin : les grands meubles seulement, tres legers ; les petits objets n'y sont plus.
import * as T from 'three';
import {F,D,C as COUL} from './meubles27.js';
/** Ce qui disparait de loin : ce qui tient dans la main ou sur une table, et tout ce qui fait moins de 55 cm. */
const petit=(n,q)=>{if(/tapis/.test(n))return false;let h=0;for(const p of q.parts.near)for(let i=0;i<3;i++)h=Math.max(h,p.sz[i]);return h<.55||/plante_c|vase|lampe|livres|bol|cruche|radio|cadre|horloge_mur|reveil|bouge|coussins|service|marmite|bouilloire|micro/.test(n)};
/* les listes d'avant (28 dec.) trouaient les meubles : 9 % de leur surface de pres, 26 % de loin. e[4] : la liste entiere, plus le dos des planches minces */
const liste=(n,j,p,bin,v)=>{const e=F[n]?.[j],plein=()=>p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i);if(!e||!e[v*2+1]&&!(e[4]&&!v))return plein();const l=D.subarray(e[v*2],e[v*2]+e[v*2+1]);if(!e[4]||v)return l;const a=plein(),b=new Uint32Array(a.length+l.length);b.set(a);b.set(l,a.length);return b};
/** La couleur de chaque point (voir couleurs27 dans dedans27.js) : morceaux [combien, couleur*16+clarte]. */
const teinte=(n,j,E,v,m)=>{const c=COUL[n]?.[j];if(!c)return;let i=v*4+3;for(let k=0;k<c.length&&m>0;k+=2)for(let q=Math.min(c[k],m),w=(m-=q,q);w--;i+=4)E[i]=c[k+1]};
/** a : la maison (garni.l : [nom, x, y, z, angle, ex, ey, ez], garni.k : debut de la lumiere) ; piece : nom -> fiche. Rend [{m, geo, loin}] ; loin manque quand il ne reste rien. */
/* les tapis rouge sombre et noir viraient au violet sous la lumiere du ciel : les clairs de meme taille (memes points, la lumiere cuite reste juste) */
const CLAIRS={0:9,3:6,15:12,4:14,1:2,16:5,17:8,11:13},clair=n=>n.replace(/^(d_tapis_)(\d+)$/,(_,t,k)=>t+(CLAIRS[k]??k));
export function garnir27(a,piece){const by=new Map,at=new Map;let k=a.garni.k;for(const it of a.garni.l){const q=piece(clair(it[0]))??piece(it[0]);if(!q)continue;q.parts.near.forEach((p,j)=>{(by.get(p.m)??by.set(p.m,[]).get(p.m)).push([it,p,q,j,k]);k+=p.n*3})}
 const out=[];for(const[m,L]of by){let n=0;const I=L.map(([it,p,q,j])=>[liste(it[0],j,p,q.bin,0),petit(it[0],q)?null:liste(it[0],j,p,q.bin,1)]);for(const q of L)n+=q[1].n;const lum=a.garni.k>=0,P=new Float32Array(n*3),N=new Int8Array(n*4),U=new Float32Array(n*2),E=lum?new Uint8Array(n*4):null,X=[0,1].map(v=>{const c=I.reduce((s,i)=>s+(i[v]?.length??0),0);return n>65535?new Uint32Array(c):new Uint16Array(c)}),e=[0,0];let v=0;
  L.forEach(([it,p,q0,j,k0],z0)=>{const[,x,y,z,d,sx,sy,sz]=it,g=d*Math.PI/180,C=Math.cos(g),S=Math.sin(g),bin=q0.bin,q=new Uint16Array(bin,p.p,p.n*4),r=new Int8Array(bin,p.r,p.n*4),u=new Float32Array(bin,p.u,p.n*2),l=E&&new Uint8Array(a.bin,k0,p.n*3);
   for(let i=0;i<p.n;i++){const X0=(q[i*4]/65535*p.sz[0]+p.mn[0])*sx,Y0=(q[i*4+1]/65535*p.sz[1]+p.mn[1])*sy,Z0=(q[i*4+2]/65535*p.sz[2]+p.mn[2])*sz,o=v+i;P[o*3]=x+X0*C-Y0*S;P[o*3+1]=z+Z0;P[o*3+2]=-(y+X0*S+Y0*C);
    let a0=r[i*4]/sx,b0=r[i*4+1]/sy,c0=r[i*4+2]/sz;const h=127/(Math.hypot(a0,b0,c0)||1);a0*=h;b0*=h;c0*=h;N[o*4]=a0*C-b0*S;N[o*4+1]=c0;N[o*4+2]=-(a0*S+b0*C);U[o*2]=u[i*2];U[o*2+1]=u[i*2+1];if(l){E[o*4]=l[i*3];E[o*4+1]=l[i*3+1];E[o*4+2]=l[i*3+2]}}
   if(E)teinte(it[0],q0.parts.near.indexOf(p),E,v,p.n);for(const w of[0,1]){const ix=I[z0][w];if(!ix)continue;for(let i=0;i<ix.length;i++)X[w][e[w]+i]=ix[i]+v;e[w]+=ix.length}v+=p.n});
  const A={position:new T.BufferAttribute(P,3),normal:new T.BufferAttribute(N,4,true),uv:new T.BufferAttribute(U,2)};if(E)A.eclat=new T.BufferAttribute(E,4,true);
  const geo=w=>{const g=new T.BufferGeometry;for(const c in A)g.setAttribute(c,A[c]);g.setIndex(new T.BufferAttribute(X[w],1));g.computeBoundingSphere();g.userData.dur=X[w].length;return g};out.push({m,geo:geo(0),loin:e[1]?geo(1):null,p:'g'+m})}
 return out}
/** Metres ou finissent les deux versions, selon le reglage : [de pres, de loin]. La mesure du jeu part du bord de la maison (6 m au plus) : 25 et 45 m au plus depuis son milieu. */
export const seuils27=m=>[Math.min(19,m*.62),Math.min(39,m*1.5)];
