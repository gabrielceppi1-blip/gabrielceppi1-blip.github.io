// Fewer draws: what is far away is gathered, what is too thin to be seen is left out, vehicles of one kind are drawn together.
import * as T from 'three';
/** Meshes of a group made of the same matter become one: all the roads, all the bridges, all the cables. */
export function fusion(group){const by=new Map,plain=m=>!m.map&&!m.name&&!m.transparent&&m.color?[m.type,m.color.getHexString(),m.roughness,m.metalness,m.side].join():m.uuid;
 for(const o of group.children)if(o.isMesh&&!o.isInstancedMesh&&!Array.isArray(o.material)&&!o.children.length){const k=o.userData.pont?'pont':plain(o.material)+o.castShadow+o.receiveShadow+o.renderOrder+Object.keys(o.geometry.attributes);(by.get(k)??by.set(k,[]).get(k)).push(o)}
 for(const L of by.values())if(L.length>1){const m=unis(L.map(o=>{o.updateMatrix();return o.matrix.equals(ID)?o.geometry:o.geometry.clone().applyMatrix4(o.matrix)}),L[0]);if(m){for(const o of L){group.remove(o);o.geometry.dispose()}group.add(m)}}}
const ID=new T.Matrix4;
function unis(L,like){const names=Object.keys(L[0].attributes);if(L.some(g=>names.some(n=>!g.attributes[n])))return null;const g=new T.BufferGeometry,X=[];let n=0;for(const q of L){const c=q.attributes.position.count;if(q.index)for(const i of q.index.array)X.push(i+n);else for(let i=0;i<c;i++)X.push(i+n);n+=c}
 for(const a of names){const s=L[0].attributes[a],A=new s.array.constructor(n*s.itemSize);let p=0;for(const q of L){A.set(q.attributes[a].array,p);p+=q.attributes[a].array.length}g.setAttribute(a,new T.BufferAttribute(A,s.itemSize,s.normalized))}g.setIndex(X);g.computeBoundingSphere();
 const m=new T.Mesh(g,like.material);m.name=like.name;m.renderOrder=like.renderOrder;m.receiveShadow=like.receiveShadow;m.castShadow=like.castShadow;Object.assign(m.userData,like.userData);return m}
/** The ground far away: four squares in one draw. The function that is returned must be called after each choice of the squares. */
export function carreaux(chunks,into){const at=new Map,G=[],id=(a,b)=>a*64+b;for(const c of chunks)at.set(id(Math.round((c.userData.c.x+416)/64),Math.round((c.userData.c.z+416)/64)),c);
 for(let a=0;a<14;a+=2)for(let b=0;b<14;b+=2){const L=[[0,0],[1,0],[0,1],[1,1]].map(([i,j])=>at.get(id(a+i,b+j))).filter(Boolean);if(L.length<2)continue;const F=L.map(c=>c.levels.at(-1).object),m=unis(F.map(o=>o.geometry),F[0]);if(!m)continue;m.castShadow=false;m.visible=false;into.add(m);G.push([F,m])}
 return()=>{for(const[F,m]of G){m.visible=F.every(o=>o.visible);if(m.visible)for(const o of F)o.visible=false}}}
/** How far a part of an object can be seen: beyond, all of it together is thinner than a few points of the screen. */
export function portee(p,bin){if(p.vu)return p.vu;const q=new Uint16Array(bin,p.p,p.n*4),X=p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i),s=p.sz.map(v=>v/65535);let A=0;
 for(let i=0;i<p.i;i+=3){const a=X[i]*4,b=X[i+1]*4,c=X[i+2]*4,x=(q[b]-q[a])*s[0],y=(q[b+1]-q[a+1])*s[1],z=(q[b+2]-q[a+2])*s[2],u=(q[c]-q[a])*s[0],v=(q[c+1]-q[a+1])*s[1],w=(q[c+2]-q[a+2])*s[2];A+=Math.hypot(y*w-z*v,z*u-x*w,x*v-y*u)/2}return p.vu=Math.max(70,Math.sqrt(A)*130)}
/** Vehicles far from the eye: all those of a kind in a few draws, their wheels too. debut(), then prend(c) for each one, then fin(). */
export function flotte(scene,cars,max=40){const K={},visible=(o,L=[])=>{if(!o.visible)return L;if(o.isMesh)L.push(o);for(const c of o.children)visible(c,L);return L},key=m=>m.material.uuid+(m.geometry.index?.count??m.geometry.attributes.position.count);
 for(const c of cars){if(K[c.kind]||!c.far?.children.length)continue;const n=c.near.visible,f=c.far.visible;c.near.visible=false;c.far.visible=true;const L=visible(c.o),P=new Map;for(const m of L){const k=key(m);P.has(k)?P.get(k).max+=max:P.set(k,{m,max,n:0})}c.near.visible=n;c.far.visible=f;
  for(const p of P.values()){const o=p.o=new T.InstancedMesh(p.m.geometry,p.m.material,p.max);o.name='flotte';o.frustumCulled=false;o.castShadow=false;o.receiveShadow=p.m.receiveShadow;o.count=0;o.visible=false;o.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(o)}K[c.kind]={P,sorte:L.map(key).join()}}
 return{debut(){for(const k in K)for(const p of K[k].P.values())p.n=0},
  /** False when it must draw itself: burnt, or not made like the others of its kind. */
  prend(c){const k=K[c.kind];if(!k||c.dead)return false;const L=visible(c.o),S=L.map(key);if(S.join()!==k.sorte||S.some(s=>{const p=k.P.get(s);return p.n+4>p.max}))return false;c.o.updateWorldMatrix(true,true);L.forEach((m,i)=>{const p=k.P.get(S[i]);p.o.setMatrixAt(p.n++,m.matrixWorld)});return true},
  fin(){for(const k in K)for(const p of K[k].P.values()){const o=p.o;o.count=p.n;o.visible=p.n>0;if(p.n){o.instanceMatrix.clearUpdateRanges();o.instanceMatrix.addUpdateRange(0,p.n*16);o.instanceMatrix.needsUpdate=true}}}}}
