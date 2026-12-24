// Things to pick up: they float, turn on themselves and glow in the colour of their rarity. A weapon shows its real attachments. Out of a chest they fly, then settle.
import * as T from 'three';
import {v3} from './monde.js';
import {arsenal,spare,pieces} from './fusils.js';
import {gear} from './equipement.js';
import {dress as peint} from './camos.js';
export function loot({W,scene,camera,phone,ARMS,PLATE,TINT,puff,tone}){
const MAX=phone?24:48,NEAR=phone?6:14,M=new T.Matrix4,O=new T.Matrix4,Q=new T.Quaternion,E=new T.Euler,P=v3(),S=v3(),col=new T.Color,UP=v3(0,1,0);
// ---------- Far away: one simple instanced mesh for each kind ----------
const FAR={};function far(k,list){FAR[k]=[];for(const[n,p]of list){const g=W.single(n,'far');for(const m of g.children){const o=new T.InstancedMesh(m.geometry,m.material,MAX);o.count=0;o.frustumCulled=false;scene.add(o);FAR[k].push({o,p})}}}
for(const a of ARMS)far(a.n,pieces(a).map(([n,x=0,y=0,z=0])=>[n,x||y||z?v3(x,y,z):null]));
for(const k of['munitions_556','munitions_762','munitions_9'])far(k,[[k]]);far('munitions_12',[['munitions_9'],...[0,1,2,3,4,5].map(i=>['douille_12',v3(-.10-.024*(i%3),.012,-.035+.07*(i/3|0))])]);far('soin',[['trousse']]);far('argent',[['argent']]);
{const o=new T.InstancedMesh(PLATE.g,PLATE.m,MAX);o.count=0;o.frustumCulled=false;scene.add(o);FAR.plaque=[{o}]}
{const q=gear();for(const k in q){FAR[k]=q[k].map(({g,m})=>{const o=new T.InstancedMesh(g,m,MAX);o.count=0;o.frustumCulled=false;scene.add(o);return{o}})}}
// ---------- Close: the weapon itself, every piece and every attachment ----------
const bench=new T.Group,own=spare(),AR=arsenal({single:n=>W.single(n),group:bench,arms:own,reticle:false}),keep=new Map,shown=[];const box=new T.Box3,b2=new T.Box3;
/** One picture of a weapon with its attachments, kept: the pieces share their shapes. */
function build(i){const n=ARMS[i.a].n,k=n+JSON.stringify(i.set??{})+(i.fo?'*'+i.fo:i.camo??i.ca??'');let g=keep.get(k);if(g)return g;const a=own.find(a=>a.n===n);AR.fitOut(a,i.set);peint(a.o,i.fo?'*'+i.fo:i.camo??i.ca??'usine');a.o.visible=true;a.o.updateMatrixWorld(true);const L=[];box.makeEmpty();a.o.traverseVisible(m=>{if(!m.isMesh||m.material.blending===T.AdditiveBlending)return;m.geometry.boundingBox??m.geometry.computeBoundingBox();box.union(b2.copy(m.geometry.boundingBox).applyMatrix4(m.matrixWorld));L.push([m.geometry,m.material,m.matrixWorld.clone()])});a.o.visible=false;const c=box.getCenter(v3());for(const l of L)l[2].premultiply(O.makeTranslation(-c.x,-c.y,-c.z));g={L,h:box.max.y-box.min.y,l:box.max.z-box.min.z};if(keep.size>60)keep.clear();keep.set(k,g);return g}
const pool=[];function slot(j){return pool[j]??=(()=>{const g=new T.Group;g.matrixAutoUpdate=false;g.visible=false;scene.add(g);return{g,k:null}})()}
function dress(s,i){const t=build(i);if(s.k===t)return;s.k=t;t.L.forEach(([g,m,x],j)=>{let o=s.g.children[j];if(!o){o=new T.Mesh(g,m);o.matrixAutoUpdate=false;o.frustumCulled=false;o.castShadow=false;s.g.add(o)}o.geometry=g;o.material=m;o.matrix.copy(x);o.visible=true});for(let j=t.L.length;j<s.g.children.length;j++)s.g.children[j].visible=false}
// ---------- The glow ----------
const inst=(g,m,o)=>{const q=new T.InstancedMesh(g,m,200);q.setColorAt(0,new T.Color(1,1,1));q.count=0;q.frustumCulled=false;q.renderOrder=o;scene.add(q);return q},t={value:0};
const cross=(()=>{const g=new T.PlaneGeometry(1,1).translate(0,.5,0),h=g.clone().rotateY(Math.PI/2),n=new T.BufferGeometry;for(const k of['position','uv','normal'])n.setAttribute(k,new T.Float32BufferAttribute([...g.attributes[k].array,...h.attributes[k].array],g.attributes[k].itemSize));n.setIndex([...g.index.array,...[...h.index.array].map(i=>i+4)]);return n})();
const add={transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,uniforms:{t}},VS=body=>`varying vec2 u;varying vec3 c;varying float d,s;void main(){u=uv;c=instanceColor;s=instanceMatrix[3].x*1.7+instanceMatrix[3].z*2.3;${body}d=-p.z;gl_Position=projectionMatrix*p;}`,STD='vec4 p=modelViewMatrix*instanceMatrix*vec4(position,1.);';
const beam=inst(cross,new T.ShaderMaterial({...add,vertexShader:VS(STD),fragmentShader:'varying vec2 u;varying vec3 c;varying float d,s;uniform float t;void main(){float x=1.-abs(u.x*2.-1.),a=x*x*x*pow(max(1.-u.y,0.),1.6)*(.8+.2*sin(t*2.4+s+u.y*6.));a*=.85+.3*sin(u.x*27.+t*1.3+s);gl_FragColor=vec4(c*a*.75*smoothstep(.4,2.2,d),1.);}'}),2);
const ring=inst(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.ShaderMaterial({...add,polygonOffset:true,polygonOffsetFactor:-4,vertexShader:VS(STD),fragmentShader:'varying vec2 u;varying vec3 c;varying float d,s;uniform float t;void main(){vec2 q=u*2.-1.;float r=length(q),w=fwidth(r),k=fract(t*.45+s*.1);float a=exp(-r*r*3.2)*.5+(1.-smoothstep(.02,.02+w*1.5,abs(r-.82)))*.75+(1.-smoothstep(.0,.10,abs(r-k*.82)))*(1.-k)*.35;gl_FragColor=vec4(c*a*step(r,1.),1.);}'}),1);
const aura=inst(new T.PlaneGeometry(1,1),new T.ShaderMaterial({...add,vertexShader:VS('vec4 p=modelViewMatrix*vec4(instanceMatrix[3].xyz,1.);p.xy+=position.xy*vec2(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz));p.z-=.25;'),fragmentShader:'varying vec2 u;varying vec3 c;varying float d,s;uniform float t;void main(){vec2 q=u*2.-1.;float r=length(q),a=exp(-r*r*3.4)*smoothstep(1.,.6,r)*(.85+.15*sin(t*3.+s));gl_FragColor=vec4(c*a*.42,1.);}'}),1);
/** Sparks that rise around what is worth taking. */
const spark=inst(new T.PlaneGeometry(1,1),new T.ShaderMaterial({...add,vertexShader:VS('float k=fract(t*.32+instanceMatrix[0].x);float a=instanceMatrix[0].y+t*.7;vec3 o=instanceMatrix[3].xyz+vec3(cos(a)*instanceMatrix[1].x,k*1.35,sin(a)*instanceMatrix[1].x);s=k;vec4 p=modelViewMatrix*vec4(o,1.);p.xy+=position.xy*.045*(1.-k*.6);').replace('void main','uniform float t;void main'),fragmentShader:'varying vec2 u;varying vec3 c;varying float d,s;void main(){float r=length(u*2.-1.);gl_FragColor=vec4(c*2.2*exp(-r*r*5.)*sin(s*3.14),1.);}'}),2);
for(const o of[beam,ring,aura])o.material.vertexShader=o.material.vertexShader;
const HOVER={arme:.78,munitions:.42,plaque:.46,soin:.42,argent:.42,gilet:.62,sac:.62},SIZE={arme:1.25,munitions:1.35,plaque:1.45,soin:1.15,argent:1.9,gilet:1.05,sac:1.05},HUE={munitions:0xd9b878,plaque:0x5aa9ff,soin:0x5fe07a,argent:0x8fe05a};
const kind=i=>i.k==='arme'?ARMS[i.a].n:i.k==='munitions'?'munitions_'+i.cal:i.k;let now=0;
/** Colour of the glow: rarity for a weapon, one colour for each other thing. */
const hue=i=>col.setHex(i.k==='arme'?TINT[i.lv]:i.k==='gilet'||i.k==='sac'?[0xd8d4c6,0xd8d4c6,0x4f8fd6,0xe2a53a][i.lv]:HUE[i.k]);
/** Where an object is on its way out of the chest: false once it rests. */
function flight(i,dt){const f=i.f;if(!f)return 1;f.t+=dt;const k=(f.t-f.wait)/f.T;if(k<=0)return 0;if(k>=1){delete i.f;return 1}return k}
function draw(items,on,dt){now+=dt;t.value=now;const e=camera.position,R=phone?30:52,L=[],n={};if(on)for(const i of items){if(i.f)flight(i,dt);const d=(i.x-e.x)**2+(i.y-e.y)**2+(i.z-e.z)**2;if(d<R*R){i.d=d;L.push(i)}}L.sort((a,b)=>a.d-b.d);let guns=0,h=0,sp=0;
 for(const i of L){const k=kind(i),w=i.k==='arme';let x=i.x,z=i.z,y=i.y+HOVER[i.k]+Math.sin(now*1.7+i.r)*.055,s=SIZE[i.k],fly=1;
  if(i.f){const q=(i.f.t-i.f.wait)/i.f.T;if(q<=0)continue;fly=q;const m=1-(1-q)**1.6;x=i.f.x+(i.x-i.f.x)*m;z=i.f.z+(i.z-i.f.z)*m;y=i.f.y+(y-i.f.y)*m+Math.sin(Math.PI*q)*i.f.up;s*=.35+.65*Math.min(1,q*1.8)}
  Q.setFromEuler(E.set(i.k==='plaque'?-.25:w?.10:.12,now*(w?1.05:1.5)+i.r+(1-fly)*9,0,'YXZ'));M.compose(P.set(x,y,z),Q,S.setScalar(s));
  if(w&&guns<NEAR&&i.d<900){const g=slot(guns++);dress(g,i);g.g.matrix.copy(M);g.g.matrixWorldNeedsUpdate=true;g.g.visible=true}
  else{const c=n[k]??0;if(c<MAX){n[k]=c+1;for(const{o,p}of FAR[k]){O.copy(M);if(p)O.multiply(new T.Matrix4().makeTranslation(p));else if(!w&&i.k!=='plaque'&&i.k!=='gilet'&&i.k!=='sac')O.multiply(new T.Matrix4().makeTranslation(0,-.09,0));o.setMatrixAt(c,O)}}}
  if(h<200){hue(i);const g=w?1:.55,rare=w?1+.25*i.lv:.7;aura.setMatrixAt(h,O.makeScale(w?1.75:.95,w?1.15:.95,1).setPosition(x,y,z));aura.setColorAt(h,col);const a=fly<1?fly*fly:1;ring.setMatrixAt(h,O.makeScale(1.15*g*a+.001,1,1.15*g*a+.001).setPosition(i.x,i.y+.02,i.z));ring.setColorAt(h,col);beam.setMatrixAt(h,O.makeScale(w?.62:.30,(w?1.5+.45*i.lv:.8)*a+.001,w?.62:.30).setPosition(i.x,i.y+.02,i.z));beam.setColorAt(h,col.multiplyScalar(rare));h++;
   if(w&&i.d<500&&fly===1)for(let j=0;j<3+i.lv*2&&sp<200;j++){O.makeScale(1,1,1);const m=O.elements;m[0]=(j*.37+i.r)%1;m[1]=j*2.4+i.r;m[4]=.32+.12*(j%3);O.setPosition(i.x,i.y+.1,i.z);spark.setMatrixAt(sp,O);spark.setColorAt(sp++,hue(i))}}}
 for(let j=guns;j<pool.length;j++)pool[j].g.visible=false;for(const k in FAR)for(const{o}of FAR[k]){o.count=n[k]??0;o.visible=o.count>0;o.instanceMatrix.needsUpdate=true}
 for(const[o,c]of[[aura,h],[ring,h],[beam,h],[spark,sp]]){o.count=c;o.visible=c>0;o.instanceMatrix.needsUpdate=true;o.instanceColor.needsUpdate=true}}
/** Throws an object out of a chest: it rises, turns, and lands where it will float. */
const toss=(i,x,y,z,j)=>{i.f={x,y,z,t:0,wait:.22+j*.10,T:.62+j*.03,up:1.05+.12*(j%3)}};
return{draw,toss,build,kind}}
