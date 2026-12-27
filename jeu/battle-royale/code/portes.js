// The doors of the houses: E opens and closes them. Closed, they stop people, bullets and eyes. Battle Royale; on the small maps they stay as they were.
import * as T from 'three';
import {v3} from './monde.js';
export function portes({W,scene,body,at,play,net,say}){
const M=new T.Matrix4,Q=new T.Quaternion,UP=v3(0,1,0),P=v3(),S=v3(),MAX=48,FAST=2.9,CELL=8,meshes={};let map=null,combien=0,cells=new Map,moving=new Set,wait=0,hint='';
/** One set of meshes for each leaf, made at the start: nothing is built while one plays. */
function mesh(n){return meshes[n]??=W.single(n).children.map(m=>{const o=new T.InstancedMesh(m.geometry,m.material,MAX);o.instanceColor=new T.InstancedBufferAttribute(new Float32Array(MAX*3).fill(1),3);o.count=0;o.visible=false;o.frustumCulled=false;o.matrixAutoUpdate=o.matrixWorldAutoUpdate=false;o.castShadow=o.receiveShadow=true;scene.add(o);return o})}
const key=(x,z)=>Math.floor(x/CELL)*4096+Math.floor(z/CELL);
/** The doors of the map one enters. On a small map a house that was shut stays shut, one that was open stays open. */
function arrive(){if(map===W.doors&&map.length===combien)return;map=W.doors;combien=map.length;/* the shapes of a door may not be there yet (the houses of the great map come with the eye): made when one sees it (draw). One that failed here left every door of the map out of the squares: none opened */for(const d of map)if(W.A[d.q.m])try{mesh(d.q.m)}catch{}cells=new Map;moving.clear();for(const d of map){const k=key(d.cx,d.cz);(cells.get(k)??cells.set(k,[]).get(k)).push(d);d.lock=W.here&&W.A[d.house].ferme?1:0;pose(d,W.here&&!d.lock?1:0,true)}}
function pose(d,o,now){d.open=o;W.nail(d.e,!o);if(now){d.k=o;moving.delete(d)}else moving.add(d)}
/** Every door shut again for a new match. */
function neuf(){arrive();if(!W.here)for(const d of map)pose(d,0,true)}
function* near(x,z,r=1){const a=Math.floor(x/CELL),b=Math.floor(z/CELL);for(let i=a-r;i<=a+r;i++)for(let j=b-r;j<=b+r;j++){const L=cells.get(i*4096+j);if(L)yield*L}}
const son=(d,o)=>{P.set(d.cx,d.y+1.1,d.cz);at?.(d.q.t==='metal'?o?'porte_fer':'porte_fer2':o?'porte_ouvre':'porte_ferme',P,.9,.94+Math.random()*.12)};
/** The other leaf of a double door goes with it. */
const paire=d=>map.filter(q=>q!==d&&q.inst===d.inst&&Math.hypot(q.cx-d.cx,q.cz-d.cz)<.1&&Math.abs(q.y-d.y)<.3);
function toggle(d,o=d.open?0:1,quiet){if(d.lock||d.open===o)return;for(const q of[d,...paire(d)])if(q.open!==o)pose(q,o);if(!quiet)son(d,o)}
/** What the key E does here. */
function offer(yaw,q,pitch=0){arrive();if(W.here)return null;const p=body.start,y=p.y-.35;let b=null,B=2.15;for(const d of near(p.x,p.z)){if(d.lock||d.q.auto||Math.abs(d.y-y)>1.3)continue;const dx=d.cx-p.x,dz=d.cz-p.z,D=Math.hypot(dx,dz);if(D>=B)continue;if(D>.7&&(-Math.sin(yaw)*dx-Math.cos(yaw)*dz)/D<.35)continue;b=d;B=D}
 // A weapon, a chest or a parcel within reach too: the door only when one looks at it, and what lies in front of it first.
 if(b&&q){const k=(x,z)=>{const X=x-p.x,Z=z-p.z,l=Math.hypot(X,Z);return l<.4?-1:(-Math.sin(yaw)*X-Math.cos(yaw)*Z)/l},u=k(b.cx,b.cz),v=k(q.x,q.z);if(pitch<-.6||u<.7||(b.open?v>u-.4:v>u+.06&&(Math.hypot(q.x-p.x,q.z-p.z)<B||W.sight(v3(p.x,p.y+.9,p.z),v3(q.x,(q.y??q.f)+.9,q.z)))))return null}
 return b&&{t:b.open?'Fermer la porte':'Ouvrir la porte',porte:1,f:()=>{const o=b.open?0:1;if(!o&&blocked(b)){say?.('Quelqu’un est dans la porte');return}toggle(b,o);net?.()?.porte?.(b.id,o)}}}
/** Nobody gets shut in a leaf. */
let people=()=>[];const blocked=d=>{const C=Math.cos(d.yaw),S=Math.sin(d.yaw),w=d.q.w*d.s*(paire(d).length?1:.5)+.12,h=q=>{const x=q.x-d.cx,z=q.z-d.cz;return Math.abs(x*S+z*C)<.42&&Math.abs(x*C-z*S)<w&&Math.abs(q.y-d.y)<1.6};return h({x:body.start.x,y:body.start.y-.35,z:body.start.z})||people().some(h)||autos.some(c=>Math.hypot(c.p.x-d.cx,c.p.z-d.cz)<w+1.3&&Math.abs(c.p.y-d.y)<1.8)};let autos=[];
/** From another page. */
const from=(i,o)=>{const d=(map??[])[i];if(d)toggle(d,o)};
/** Those who walk push the doors in front of them. */
function push(a){for(const d of near(a.x,a.z,1))if(!d.open&&!d.lock&&Math.abs(d.y-a.y)<1.4&&Math.hypot(d.cx-a.x,d.cz-a.z)<1.35){toggle(d,1);return d}}
/** A blast throws them open. */
function souffle(p,r){if(!map||W.here)return;for(const d of near(p.x,p.z,2))if(!d.open&&Math.hypot(d.cx-p.x,d.cz-p.z,d.y+1-p.y)<r)toggle(d,1,true)}
function tick(dt,L,C=[]){arrive();people=()=>L;autos=C;if(!W.here)for(const c of C)if(Math.abs(c.v)>.4)for(const d of near(c.p.x,c.p.z))if(!d.open&&Math.abs(d.y-c.p.y)<1.7&&Math.hypot(d.cx-c.p.x,d.cz-c.p.z)<3+Math.abs(c.v)*.06){toggle(d,1);net?.()?.porte?.(d.id,1)}if((wait-=dt)<0&&!W.here){wait=.12;{const p=body.start;for(const d of map){if(!d.q.auto||d.lock)continue;const h=q=>Math.hypot(q.x-d.cx,q.z-d.cz)<3&&Math.abs((q.y??d.y)-d.y)<2.2,l=h({x:p.x,y:p.y-.35,z:p.z})||L.some(h);if(l){d.seul=0;if(!d.open)toggle(d,1)}else if(d.open&&(d.seul=(d.seul??0)+.12)>2.5&&!blocked(d)){d.seul=0;toggle(d,0)}}}for(const a of L){const d=push(a);if(d)net?.()?.porte?.(d.id,1)}}for(const d of moving){d.k+=Math.sign(d.open-d.k)*dt*FAST;if(d.open?d.k>=1:d.k<=0){d.k=d.open;moving.delete(d)}}}
const ease=k=>k*k*(3-2*k),attente={},tard=n=>{const t=performance.now();if(!W.A[n]||t<(attente[n]??0))return null;attente[n]=t+700;try{return mesh(n)}catch{return null}};
/** Draws the leaves of the houses one sees. */
function draw(){arrive();const n={};for(const d of W.leaves){const L=meshes[d.q.m]??tard(d.q.m);if(!L)continue;const c=n[d.q.m]??0;if(c>=MAX)continue;n[d.q.m]=c+1;{const g=(d.q.gl??0)*ease(d.k)*d.s;Q.setFromAxisAngle(UP,d.yaw+(d.q.gl?0:d.q.s*d.q.o*Math.PI/180*ease(d.k)));M.compose(P.set(d.x+g*Math.cos(d.yaw),d.y,d.z-g*Math.sin(d.yaw)),Q,S.setScalar(d.s));}for(const o of L)o.setMatrixAt(c,M)}
 for(const k in meshes){const c=n[k]??0;for(const o of meshes[k]){if(o.count===c&&!c)continue;o.count=c;o.visible=c>0;if(c)o.instanceMatrix.needsUpdate=true}}}
return{offer,tick,draw,neuf,from,souffle,push,arrive,toggle,get all(){return map??[]},near,matieres:()=>{arrive();return Object.values(meshes).flat()}}}
