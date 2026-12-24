// The dogs of the dead, the ones who hide behind a shield, the armour of the heavy squad: what is worn or done besides walking and biting.
import * as T from 'three';
import {v3} from './monde.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a);
export function beasts({AI,PP,W,c,V,scene}){const G=c.G;
// ---------- Dogs ----------
/** A dog has thrown the player to the ground. */
function pin(a){if(G.pin||G.dead||G.safe>0||c.mode!=='sol'||!a.alive)return false;G.pin={a,t:0,bite:.45,yaw:Math.atan2(-(a.x-AI.player.x),-(a.z-AI.player.z)),kill:0};G.busy=null;c.closeShop();a.grab=true;document.body.classList.add('pin');c.bark(a,1.4);c.shake(.3);c.sound('atterrit_herbe',a,1);if(!V.dogs){V.dogs=1;c.say(c.phone?'UN CHIEN EST SUR TOI : appuie sur le bouton pour lui briser le cou':'UN CHIEN EST SUR TOI : '+c.keyName('KeyE')+' pour lui briser le cou',3.5)}return true}
function free(){const p=G.pin;G.pin=null;document.body.classList.remove('pin');if(p){p.a.grab=false;p.a.rest=R(1.6,2.6)}}
/** The neck: half a second of effort, then nothing moves any more. */
function snap(){const p=G.pin;if(p&&!p.kill){p.kill=.62;c.bark(p.a,1.9)}}
function pinned(dt){const p=G.pin;if(!p)return;const a=p.a;if(!a.alive||G.dead||c.mode!=='sol'||!AI.actors.includes(a)){free();return}p.t+=dt;const q=AI.player,D=.98;a.x=q.x-Math.sin(p.yaw)*D;a.z=q.z-Math.cos(p.yaw)*D;const g=W.under(a.x,q.y+.9,a.z,2.4);a.y=Math.abs(g-q.y)<1?g:q.y;a.sol=a.y;a.yaw=a.look=p.yaw+Math.PI;a.vx=a.vz=a.v=0;PP.play(a,'c_mord',p.kill?1.7:1);
 if(p.kill){if((p.kill-=dt)<=0){c.crack();c.shake(.12);AI.damage(a,1e5,AI.player,false);c.event('chiens');free()}return}
 if((p.bite-=dt)<=0){p.bite=.5;c.hurt(Math.min(20,7+V.wave*.45),a);c.shake(.07);if(Math.random()<.5)c.bark(a,1.1)}if(p.t>8)free()}
/** The turn of a dog: true when it does something else than run; 2 when it is in the air. */
function dog(a,t,d,dt){if(a.grab){if(G.pin?.a===a)return 2;a.grab=false}
 if(a.hold>0){t=a.on??t;a.hold-=dt;const w=Math.atan2(-(a.x-t.x),-(a.z-t.z));if(!t.alive||!t.remote)a.hold=0;a.x=t.x-Math.sin(w)*.95;a.z=t.z-Math.cos(w)*.95;a.y=a.sol=t.y;a.yaw=w+Math.PI;PP.play(a,'c_mord');return 2}
 if(a.leap){const L=a.leap;L.t+=dt;const k=L.t/L.T;if(k>.22){const m=Math.min(1,dt/(L.T*.78));{const X=a.x+L.x*m,Z=a.z+L.z*m;if(!AI.wall[AI.ix(X,Z)]||AI.wall[AI.ix(a.x,a.z)]){a.x=X;a.z=Z}else L.x=L.z=0}const u=clamp((k-.22)/.78,0,1);a.y=L.y0+(L.y1-L.y0)*u+2.6*u*(1-u);a.sol=L.y0+(L.y1-L.y0)*u}
  if(!L.hit&&k>.4&&d<1.05&&Math.abs(t.y-a.y)<1.6){L.hit=true;if(t.player){if(!pin(a))c.hurt(a.force,a)}else if(t.remote&&c.net?.on){c.net.pin(a,t);a.on=t;a.hold=7.5}else if(t.turret)c.hitTurret(t,a.force);else AI.damage(t,a.force*1.5,a)}
  if(k>=1){a.leap=null;a.rest=R(1.7,3);a.vx=a.vz=0}return 2}
 a.rest=(a.rest??0)-dt;if(a.rest<0&&d>2.1&&d<5&&Math.abs(t.y-a.y)<1.1&&!(t.player&&(G.pin||G.safe>0))&&AI.sight(a,t)){const T_=.62,x=t.x+(t.vx??0)*.42-a.x,z=t.z+(t.vz??0)*.42-a.z,l=Math.hypot(x,z)||1,m=Math.min(5.6,Math.max(1,l-.55));a.leap={t:0,T:T_,x:x/l*m,z:z/l*m,y0:a.y,y1:clamp(t.y,a.y-.8,a.y+.8)};a.look=a.yaw=Math.atan2(-x,-z);PP.play(a,'c_saut',1.08,true);c.bark(a,1.25);return 2}
 return false}
// ---------- The one behind its shield ----------
/** What is left of a blow: nothing gets through the shield from the front; hammered, it gives way for a moment. */
function guard(a){a.poise=0;a.bris=0;a.shield=(d,by,head)=>{if(AI.S.boum){a.bris=1.6;return d}if(a.bris>0||a.hit>0)return head?d*2.4:d*1.3;if(!by||by.x===undefined)return d;const w=Math.atan2(-(by.x-a.x),-(by.z-a.z)),o=Math.abs(Math.atan2(Math.sin(w-a.yaw),Math.cos(w-a.yaw)));if(o>1.15)return d*1.3;a.poise+=Math.min(1,d/40);c.clang(a);for(let i=0;i<2;i++)c.puff(v3(a.x-Math.sin(a.yaw)*.6,a.y+R(.8,1.6)*a.size,a.z-Math.cos(a.yaw)*.6),v3(R(-2,2),R(.5,2),R(-2,2)),.22,.35,0xffcf70,1);if(a.poise>8){a.poise=0;a.bris=1.7;PP.play(a,'z_frappe',.55,true)}return d*.04}}
const steel=new T.MeshStandardMaterial({color:0x23272a,roughness:.5,metalness:.55}),edge=new T.MeshStandardMaterial({color:0x4d5458,roughness:.42,metalness:.8}),glass=new T.MeshStandardMaterial({color:0x10181c,roughness:.12,metalness:.3,transparent:true,opacity:.72});
/** A plate bent like a tile, with rounded corners. */
function plate(w,h,t,bend,r=.07,hole){const s=new T.Shape,x=w/2,y=h/2;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);if(hole){const[a,b,c_,d]=hole,p=new T.Path;p.moveTo(a,b);p.lineTo(a,d);p.lineTo(c_,d);p.lineTo(c_,b);p.closePath();s.holes.push(p)}
 let g=new T.ExtrudeGeometry(s,{depth:t,bevelEnabled:true,bevelThickness:.006,bevelSize:.006,bevelSegments:2,curveSegments:5});g=slice(g,w,10);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getZ(i)+bend*(p.getX(i)/x)**2);g.computeVertexNormals();const uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){uv[i*2]=p.getX(i)/w+.5;uv[i*2+1]=p.getY(i)/h+.5}g.setAttribute('uv',new T.BufferAttribute(uv,2));return g}
/** Cuts the long triangles so that the plate can bend. */
function slice(g,w,n){let f=[...(g.index?g.toNonIndexed():g).attributes.position.array];for(let k=1;k<n;k++){const X=-w/2+w*k/n,o=[];for(let i=0;i<f.length;i+=9){const P=[0,3,6].map(j=>[f[i+j],f[i+j+1],f[i+j+2]]),A=P.filter(p=>p[0]<X-1e-6).length,B=P.filter(p=>p[0]>X+1e-6).length;if(!A||!B){o.push(...P.flat());continue}for(const s of[-1,1]){const q=[];for(let j=0;j<3;j++){const a=P[j],b=P[(j+1)%3],da=(a[0]-X)*s,db=(b[0]-X)*s;if(da>=-1e-9)q.push(a);if(da*db<-1e-12){const t=da/(da-db);q.push(a.map((v,m)=>v+(b[m]-v)*t))}}for(let j=1;j<q.length-1;j++)o.push(...q[0],...q[j],...q[j+1])}}f=o}const r=new T.BufferGeometry;r.setAttribute('position',new T.Float32BufferAttribute(f,3));return r}
/** Splashes of blood, runs and scratches, drawn once for all the shields. */
const stain=(()=>{const e=document.createElement('canvas');e.width=256;e.height=512;const p=e.getContext('2d');let r=77;const n=()=>(r=r*16807%2147483647)/2147483647;
 for(let i=0;i<90;i++){p.strokeStyle=`rgba(150,156,158,${.12+n()*.3})`;p.lineWidth=.6+n()*1.3;const x=n()*256,y=n()*512,a=n()*6.28,l=6+n()*46;p.beginPath();p.moveTo(x,y);p.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);p.stroke()}
 for(let i=0;i<13;i++){const x=n()*256,y=n()*512;p.fillStyle='rgba(16,17,18,.95)';p.beginPath();p.arc(x,y,2+n()*2.4,0,7);p.fill();p.strokeStyle='rgba(176,182,184,.7)';p.lineWidth=1.3;p.stroke()}
 for(const[X,Y,k]of[[150,250,1],[84,392,.7],[196,430,.5],[60,170,.45]]){for(let i=0;i<150*k;i++){const a=n()*6.28,d=n()**2.2*78*k,s=(1-d/(90*k))*9*n()+.7;p.fillStyle=`rgba(${58+n()*32|0},${5+n()*5|0},${4+n()*4|0},${.65+n()*.35})`;p.beginPath();p.ellipse(X+Math.cos(a)*d,Y+Math.sin(a)*d,s,s*(.6+n()*.8),a,0,7);p.fill()}
  for(let i=0;i<7*k;i++){const x=X+(n()-.5)*50*k,l=30+n()*95*k;const g=p.createLinearGradient(0,Y,0,Y+l);g.addColorStop(0,'rgba(74,8,6,.9)');g.addColorStop(1,'rgba(60,6,5,.55)');p.fillStyle=g;p.fillRect(x,Y,1.4+n()*2.2,l)}}
 const t=new T.CanvasTexture(e);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return new T.MeshStandardMaterial({map:t,transparent:true,roughness:.5,metalness:.1,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4})})();
const mesh=(g,m,x=0,y=0,z=0,a=0,b=0,c_=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(a,b,c_);o.castShadow=true;o.userData.vif=true;return o};
function shieldModel(){const o=new T.Group,q=new T.Group;q.add(mesh(plate(.62,1.18,.014,.085,.06,[-.21,.22,.21,.42]),steel,0,0,0,0,Math.PI));q.add(mesh(plate(.46,.23,.008,.045,.01),glass,0,.32,-.012,0,Math.PI));for(const y of[-.52,-.08,.50])q.add(mesh(plate(.60,.045,.012,.08,.01),edge,0,y,-.012,0,Math.PI));for(const s of[-1,1])for(const y of[-.5,-.06,.48])q.add(mesh(new T.SphereGeometry(.013,8,6),edge,s*.26,y,.045));{const d=mesh(plate(.60,1.16,.0005,.085,.06),stain,0,0,-.0275,0,Math.PI);d.castShadow=false;q.add(d)}o.add(q);scene.add(o);return o}
// ---------- Armour of the heavy squad: hung on the bones ----------
/** What hangs on a bone: an object of the world turned towards where the body looks, at its place on the body at rest. */
function armourModel(){const o=[],put=(bone,n,y,z,kx,ky,kz,paint)=>{const q=new T.Group,m=W.single(n,c.phone?'far':'near');m.children.forEach((e,i)=>{e.castShadow=true;e.userData.vif=true;e.material=e.material.clone();const[r,g,b,h,k]=paint[Math.min(i,paint.length-1)];e.material.color.setRGB(r,g,b);if(h){e.material.roughness=h;e.material.metalness=k}});m.rotation.y=Math.PI;m.scale.set(kx,ky,kz);m.position.set(0,y,z);q.add(m);q.matrixAutoUpdate=false;scene.add(q);o.push({bone,q})};
 put(5,'casque_lourd',1.50,-.05,1.14,1.32,1.34,[[.05,.05,.05,.45,.8],[.036,.041,.027,.76,.12],[.030,.034,.023,.8,.1],[.006,.008,.009,.09,.5]]);put(3,'gilet_lourd',.86,.0,1.12,1.0,1.18,[[.86,.92,.74]]);return o}
const shields=[],suits=[];
/** Everything worn follows the bodies. */
function dress(){let k=0,j=0;for(const a of AI.actors){if(!a.alive||a.hidden)continue;if(a.type==='garde'&&k<6){const o=shields[k]??=shieldModel();k++;const low=a.bris>0||a.hit>0?1:0;a.bas2=(a.bas2??0)+(low-(a.bas2??0))*.18;const b=a.bas2,s=a.size,f=.50*s;o.visible=true;o.scale.setScalar(s);o.position.set(a.x-Math.sin(a.yaw)*f-Math.cos(a.yaw)*.30*b,a.y+(1.12-.42*b)*s,a.z-Math.cos(a.yaw)*f+Math.sin(a.yaw)*.30*b);o.rotation.set(-.06-.35*b,a.yaw+.5*b,.35*b,'YXZ')}
  else if(a.type==='lourd'&&j<8){const o=suits[j]??=armourModel();j++;for(const p of o){p.q.visible=true;PP.hold(a,p.q.matrix,p.bone);p.q.matrixWorldNeedsUpdate=true}}}
 for(;k<shields.length;k++)shields[k].visible=false;for(;j<suits.length;j++)for(const p of suits[j])p.q.visible=false}
function tiedes(){if(!shields.length){const o=shieldModel();o.visible=false;shields.push(o)}if(!suits.length){const L=armourModel();for(const p of L)p.q.visible=false;suits.push(L)}return[shields[0],...suits[0].map(p=>p.q)]}
return{tiedes,pin,free,snap,pinned,dog,guard,dress,tick(dt){for(const a of AI.actors)if(a.bris>0)a.bris-=dt},stop(){free();for(const o of shields)o.visible=false;for(const L of suits)for(const p of L)p.q.visible=false}}}
