// The inside of the houses: each piece of furniture is kept once; a house only says where it puts them and how much light reaches every point.
import * as T from 'three';
/** What stops neither a bullet nor an eye: lamps, books, carpets, pictures, small things. It is laid last, so that the solid of the house can leave it out. */
const LEGER=/^d_(lampe|plafonnier|lustre|lanterne|livres|tapis|cadre|bougeoir|vase|bol|horloge_mur|portemanteau)/,leger=([it,p])=>LEGER.test(it[0])||Math.max(p.sz[0]*it[5],p.sz[1]*it[6],p.sz[2]*it[7])<.5?1:0;
/** The furniture of a house as one mesh per picture. a: the house {garni:{l:[[piece,x,y,z,degrees,sx,sy,sz]…],k},bin}, piece(name) -> {parts:{near},bin}. Returns parts {m, geo}. */
export function garnir(a,piece){const by=new Map;for(const it of a.garni.l){const q=piece(it[0]);if(!q)continue;for(const p of q.parts.near)(by.get(p.m)??by.set(p.m,[]).get(p.m)).push([it,p,q.bin])}
 // Light is written piece after piece, part after part: find where each one starts.
 const at=new Map;let k=a.garni.k;if(k>=0)for(const it of a.garni.l){const q=piece(it[0]);if(!q)continue;for(const p of q.parts.near){at.set(it,(at.get(it)??new Map).set(p,k));k+=p.n*3}}
 const out=[];for(const[m,L]of by){L.sort((a,b)=>leger(a)-leger(b));let n=0,c=0,dur=0;for(const q of L){n+=q[1].n;c+=q[1].i;if(!leger(q))dur=c}const P=new Float32Array(n*3),N=new Int8Array(n*4),U=new Float32Array(n*2),E=a.garni.k>=0?new Uint8Array(n*4):null,X=n>65535?new Uint32Array(c):new Uint16Array(c);let v=0,e=0;
  for(const[it,p,bin]of L){const[,x,y,z,d,sx,sy,sz]=it,g=d*Math.PI/180,C=Math.cos(g),S=Math.sin(g),q=new Uint16Array(bin,p.p,p.n*4),r=new Int8Array(bin,p.r,p.n*4),u=new Float32Array(bin,p.u,p.n*2),ix=p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i),l=E&&new Uint8Array(a.bin,at.get(it).get(p),p.n*3);
   for(let i=0;i<p.n;i++){const X0=(q[i*4]/65535*p.sz[0]+p.mn[0])*sx,Y0=(q[i*4+1]/65535*p.sz[1]+p.mn[1])*sy,Z0=(q[i*4+2]/65535*p.sz[2]+p.mn[2])*sz,j=v+i;P[j*3]=x+X0*C-Y0*S;P[j*3+1]=z+Z0;P[j*3+2]=-(y+X0*S+Y0*C);
    let a0=r[i*4]/sx,b0=r[i*4+1]/sy,c0=r[i*4+2]/sz;const h=127/(Math.hypot(a0,b0,c0)||1);a0*=h;b0*=h;c0*=h;N[j*4]=a0*C-b0*S;N[j*4+1]=c0;N[j*4+2]=-(a0*S+b0*C);U[j*2]=u[i*2];U[j*2+1]=u[i*2+1];if(l){E[j*4]=l[i*3];E[j*4+1]=l[i*3+1];E[j*4+2]=l[i*3+2]}}
   for(let i=0;i<p.i;i++)X[e+i]=ix[i]+v;v+=p.n;e+=p.i}
  const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,4,true));g.setAttribute('uv',new T.BufferAttribute(U,2));if(E)g.setAttribute('eclat',new T.BufferAttribute(E,4,true));g.setIndex(new T.BufferAttribute(X,1));g.computeBoundingSphere();g.userData.dur=dur;out.push({m,geo:g,p:'g'+m})}
 return out}
/** The same furniture as loose triangles, for what a bullet meets. */
export const soupe=g=>{const P=g.attributes.position.array,X=g.index.array,n=g.userData.dur??X.length,f=new Float32Array(n*3);for(let i=0;i<n;i++){const j=X[i]*3;f[i*3]=P[j];f[i*3+1]=P[j+1];f[i*3+2]=P[j+2]}return f};
