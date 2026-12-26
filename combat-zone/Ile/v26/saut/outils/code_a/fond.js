// The houses of the valley seen from far away: one mesh for each skin, instead of one for each skin of each model.
// Every point carries the place and the tint of its house, under the names the instanced meshes use: the skins do not know the difference.
// A house that is shown nearer, or lost in the mist, has its triangles folded away: only these few numbers go to the card, and only when it changes.
import * as T from 'three';
const rend=function(){this.array=null};
export function fond(scene){const par=new Map,pieces=[],etats=[],M=[];let tour=0;
 /** The far shapes of one model (couches: {1: far, 2: farther}, each a list of [geometry, material, distance where it is too small to be seen]) at all its places. Answers the number of its first place. */
 function prend(couches,mats,tint,n){const h0=etats.length;for(let i=0;i<n;i++){const P={};for(const c in couches)P[c]=couches[c].map(([g,m,vu])=>{let L=par.get(m);if(!L)par.set(m,L=[]);const p={g,mats,tint,i,vu,q:null,de:0,n:g.index.count};L.push(p);return p});pieces.push(P);etats.push(0)}return h0}
 /** All the places are known: the shapes are put end to end. */
 function pret(){for(const[m,L]of par){let nv=0,ni=0;const noms=new Map;for(const p of L){nv+=p.g.attributes.position.count;ni+=p.n;for(const k in p.g.attributes){const a=p.g.attributes[k],o=noms.get(k);if(!o)noms.set(k,{t:a.array.constructor,s:a.itemSize,z:a.normalized});else if(o.t!==a.array.constructor||o.z!==a.normalized)Object.assign(o,{t:Float32Array,z:false})}}
   const g=new T.BufferGeometry,B={},lieu=new Float32Array(nv*16),teint=new Float32Array(nv*3),tout=new Uint32Array(ni);for(const[k,o]of noms)B[k]=new T.BufferAttribute(new o.t(nv*o.s),o.s,o.z);
   const q={tout,lo:1e9,hi:0,tour:-1,ix:new T.BufferAttribute(new Uint32Array(ni),1),o:null};let v=0,j=0;
   for(const p of L){const A=p.g.attributes,n=A.position.count;for(const k in B){const a=A[k],b=B[k],s=b.itemSize;if(!a){if(k==='color')for(let i=0;i<n;i++)b.setW(v+i,1);continue}if(a.array.constructor===b.array.constructor&&a.normalized===b.normalized)b.array.set(a.array.length===n*s?a.array:a.array.subarray(0,n*s),v*s);else for(let i=0;i<n;i++)for(let c=0;c<s;c++)b.setComponent(v+i,c,a.getComponent(i,c))}
    const mt=p.mats.subarray(p.i*16,p.i*16+16),ti=p.tint.subarray(p.i*3,p.i*3+3);for(let i=0;i<n;i++){lieu.set(mt,(v+i)*16);teint.set(ti,(v+i)*3)}
    const x=p.g.index.array;for(let i=0;i<p.n;i++)tout[j+i]=x[i]+v;p.q=q;p.de=j;j+=p.n;v+=n;p.g=p.mats=p.tint=null}
   for(const k in B)g.setAttribute(k,B[k].onUpload(rend));q.ix.setUsage(T.DynamicDrawUsage).onUpload(()=>{q.lo=1e9;q.hi=0});g.setIndex(q.ix);
   const o=q.o=new T.InstancedMesh(g,m,0);o.instanceMatrix=new T.BufferAttribute(lieu,16).onUpload(rend);o.instanceColor=new T.BufferAttribute(teint,3).onUpload(rend);o.count=1;o.name='fond';/* never culled as a whole; the engine asks for a sphere all the same, when the points are gone */o.boundingSphere=new T.Sphere(new T.Vector3,1e3);o.frustumCulled=o.visible=false;o.matrixAutoUpdate=o.matrixWorldAutoUpdate=false;o.receiveShadow=true;scene.add(o);M.push(q)}
  par.clear()}
 function plie(L,on){for(const p of L){const q=p.q,a=q.ix.array;if(on)a.set(q.tout.subarray(p.de,p.de+p.n),p.de);else a.fill(0,p.de,p.de+p.n);q.lo=Math.min(q.lo,p.de);q.hi=Math.max(q.hi,p.de+p.n)}}
 return{prend,pret,
  /** Place h shows nothing of itself here (0), its far shape (1) or its farther one (2). */
  etat(h,e){const v=etats[h];if(v===e)return;etats[h]=e;const P=pieces[h];if(P[v])plie(P[v],false);if(P[e])plie(P[e],true)},
  /** Place h is in front of the eye, at d metres: what it needs is drawn this time. */
  vue(h,d){const P=pieces[h][etats[h]];if(P)for(const p of P)if(!(p.vu<d))p.q.tour=tour},
  envoie(){for(const q of M){q.o.visible=q.tour===tour;if(q.hi>q.lo){q.ix.clearUpdateRanges();q.ix.addUpdateRange(q.lo,q.hi-q.lo);q.ix.needsUpdate=true}}tour++},
  cache(){for(const q of M)q.o.visible=false}}}
