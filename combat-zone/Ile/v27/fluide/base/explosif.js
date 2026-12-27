// Against the dead: everything that blows up. The stand that sells it, the two heavy launchers, the C4, the machine guns made stronger.
import {pose as repere} from './reperes.js';
import * as T from 'three';
import {v3} from './monde.js';
import {vie} from './manches.js';
import {signe} from './atouts.js';
import {nomArme} from './noms_armes.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=k=>k*k*(3-2*k),ramp=(t,a,b)=>ease(clamp((t-a)/(b-a)));
/** What the stand sells: name, words, price in the Battle Royale (never), price against the dead, picture. */
export const EXPLO={c4:['2 charges de C4','Colle-les au sol, sur un mur ou sur une voiture, quatre à la fois. Une seule touche les fait toutes sauter.',0,700,{n:'charge_c4'}],
 obus40:['6 grenades de 40','Pour le MGL. Elles retombent en cloche et éclatent au premier choc.',0,800,{n:'obus40_lot'}],
 roquette:['2 roquettes','Pour le RPG. Le seul coup qui fait reculer un mastodonte.',0,1100,{n:'rk_lot'}],
 tourplus:['Tourelle renforcée','Toutes tes tourelles, posées ou à venir, deviennent plus solides et plus fortes. Jusqu’à la fin de la partie.',0,6000,{n:'tourelle2'}]};
const TOUR=[{t:100,far:42,hp:320,force:1},{t:140,far:46,hp:900,force:2.2},{t:180,far:52,hp:2200,force:4.5}],TOURP=[6000,15000],GAINS=[1,1.35,1.8,2.4];
/** Small picture of the round map and of the screen. */
const PIC={grenade:new Path2D('M20 9h8v5h-8zM28 9l10 5 3 13-3 1-4-10-7-4zM17.500 6.500a4.500 4.500 0 1 0 .01 9 4.500 4.500 0 1 0-.01-9zm0 2.200a2.300 2.300 0 1 1-.01 4.600 2.300 2.300 0 1 1 .01-4.600zM24 15c8 0 12.500 6 12.500 13.500S31 43 24 43s-12.500-7-12.500-14.500S16 15 24 15z'),forge:new Path2D('M4 17h31c3 0 6-1 9-3v5c-3 5-9 8-15 9v5h5v7H12v-7h5v-5C10 27 5 23 4 17zM10 4h13v7H10zM23 6h15v3H23z')};
// ---------- Reloading, seen from the eye ----------
const V=(x,y,z)=>new T.Vector3(x,y,z),key=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;return[K[i][1],K[i+1][1],ease(clamp((t-K[i][0])/(K[i+1][0]-K[i][0])))]};
/** MGL: one round after the other, pushed into the cylinder. RPG: a rocket brought up in front, then slid into the tube. */
export function charge(a,s,l,mix,grab,single){const t=s.reload;if(t>=0){if(!(a.lt>=0))a.first=true;else if(t<a.lt-.3)a.first=false}a.lt=t;
 if(a.obus==='g'){a.kk??=(()=>{const p=V(-.048,-.080,.080),f=V(.14,.08,-1),n=V(.66,.74,.05),A=grab(-1,p,f,n,.022,'charg'),B={...A,w:A.w.clone().add(V(0,.004,-.085))};a.rond=single('obus40');a.rond.userData.acc=1;a.o.add(a.rond);a.o.parent.userData.fresh?.(a.rond);return{a:{...A,w:A.w.clone().add(V(-.055,.012,.045))},b:B,z:A.w,o:{...A,w:A.w.clone().add(V(-.19,-.26,.10))}}})();const k=a.kk;a.rond.visible=t>.26&&t<.80;if(t<0)return;
  const last=a.ammo>=a.size-1,[p,q,x]=key([[0,a.first?a.left:k.b],[.28,k.o],[.32,k.o],[.58,k.a],[.64,k.a],[.80,k.b],[1,last?a.left:k.b]],t);mix(p,q,x,l);if(a.rond.visible){a.rond.rotation.x=-Math.PI/2;a.rond.position.set(-.0405,-.0702,-.03).add(l.w).sub(k.z)}return}
 a.kk??=(()=>{const A=grab(-1,V(-.008,-.042,-.315),V(.70,.12,-.70),V(.06,1,.05),.012,'garde');return{a:A,b:{...A,w:A.w.clone().add(V(0,0,-.31))},o:{...A,w:A.w.clone().add(V(-.20,-.44,-.02))}}})();const k=a.kk,m=a.mo;m.visible=s.empty?t>.20:true;m.position.set(0,0,0);if(t<0)return;
 const[p,q,x]=key([[0,a.left],[.17,k.o],[.24,k.o],[.50,k.b],[.58,k.b],[.80,k.a],[.87,k.a],[1,a.left]],t);mix(p,q,x,l);if(t>.20&&t<.84){m.position.copy(l.w).sub(k.a.w);if(t>.5)m.position.x*=.3}}
// ---------- Machine guns made stronger ----------
const plate=new T.MeshStandardMaterial({color:0x3d4231,roughness:.72,metalness:.35}),bolt=new T.MeshStandardMaterial({color:0x23262a,roughness:.5,metalness:.7});
/** Second level: a shield. Third: a wider one, two guns side by side, a big box of belts. */
export function renforce(o,lv,gun){const h=o.head,put=(g,m,x,y,z,rx=0,ry=0,rz=0,s=h)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.rotation.set(rx,ry,rz);s.add(q);return q},w=lv>2?.40:.29,t=lv>2?.52:.40,dx=lv>2?.13:0;
 for(const s of[-1,1]){const p=put(new T.BoxGeometry(w,t,.014),plate,s*(w/2+.055+dx),-.02,-.20,-.10,s*.30);put(new T.BoxGeometry(w*.94,.026,.018),bolt,0,t/2-.03,-.004,0,0,0,p);put(new T.BoxGeometry(w*.94,.026,.018),bolt,0,-t/2+.03,-.004,0,0,0,p);for(const y of[-.33,0,.33])for(const x of[-.42,.42])put(new T.CylinderGeometry(.010,.010,.012,8).rotateX(Math.PI/2),bolt,x*w,y*t,-.010,0,0,0,p)}
 put(new T.BoxGeometry(.13+dx*2,.10,.014),plate,0,-t/2+.03,-.215,-.10);put(new T.BoxGeometry(.10,.03,.30),bolt,0,-.10,-.06);
 if(lv>2){const g=[];h.traverse(m=>{if(m.isMesh&&m.userData.gun)g.push(m)});for(const m of g){const q=m.clone();for(const[e,s]of[[m,-1],[q,1]]){e.matrixAutoUpdate=false;e.matrix=m.userData.gun.clone().premultiply(new T.Matrix4().makeTranslation(s*.085,0,0))}h.add(q)}put(new T.BoxGeometry(.20,.24,.30),plate,0,-.22,.10);put(new T.BoxGeometry(.205,.012,.305),bolt,0,-.095,.10)}
 return o}
/** A sign on the screen that shows the way to something, like that of the planes. */
export function balises({W,$,G,c}){const L={};return(id,s,hue,q,y,txt)=>{const e=L[id]??=(()=>{const e=document.createElement('div');e.className='repz';e.style.setProperty('--c',hue);e.innerHTML=`<span>${signe(s,19)}</span><i style="font-style:normal"></i>`;$('ath').append(e);return e})();let ok=false;if(q&&!G.dead&&!G.shop&&!G.pin&&c.mode==='sol'){const p=c.body.start,d=Math.hypot(q.x-p.x,q.z-p.z);if(d>4){const v=v3(q.x,q.y+y,q.z).project(c.camera),out=v.z>1;if(out){v.x*=-1;v.y=-1}const X=clamp(out?v.x>0?92:23:v.x*50+50,23,92),Y=Math.max(16,Math.min(X<30||X>70?66:74,50-v.y*50));repere(e,X,Y);const t=txt+Math.round(d)+' m',i=e.lastChild;if(i.textContent!==t)i.textContent=t;ok=true}}e.style.display=ok?'block':'none'}}
export const rond=(mp,u,q,W,big,yaw,h,k)=>{if(!q)return;const a=big?13:11;mp.save();mp.translate(u(q.x),u(q.z));mp.scale(W.ic,W.ic);mp.rotate(big?0:-yaw);mp.fillStyle=h;mp.strokeStyle='#10161a';mp.lineWidth=2;mp.beginPath();mp.arc(0,0,a,0,7);mp.fill();mp.stroke();mp.fillStyle='#fff';const s=a*1.5/48;mp.scale(s,s);mp.translate(-24,-24);mp.fill(PIC[k],'evenodd');mp.restore()};
/** Sets something big on the ground of a map: near and far shapes, what one bumps into, the squares the dead go round. */
export function pose(c,n,hx,hz){const{W,AI}=c,o=new T.Group,near=W.single(n),far=W.single(n,'far');for(const g of[near,far])g.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true;m.userData.vif=true}});o.add(near,far);o.visible=false;c.scene.add(o);let e=null,shut=[];
 return{o,near,far,q:null,off(){o.visible=false;this.q=null;if(e){const i=W.movers.indexOf(e);if(i>=0)W.movers.splice(i,1);e=null}for(const i of shut)AI.wall[i]=0;shut=[]},
 on(q){this.off();if(!q)return;this.q=q;o.position.set(q.x,q.y,q.z);o.rotation.y=q.yaw;o.visible=true;const s=W.octree(W.A[n]),co=Math.cos(q.yaw),si=Math.sin(q.yaw);e={o:s.o,x:q.x,y:q.y,z:q.z,c:co,s:si,k:1,r:s.r,lo:q.y+s.lo,hi:q.y+s.hi,R:s.r+1.2,n,b:s.box};W.movers.push(e);
  for(let x=-hx;x<=hx;x+=.35)for(let z=-hz;z<=hz;z+=.35){const i=AI.ix(q.x+x*co+z*si,q.z-x*si+z*co);if(!AI.wall[i]){AI.wall[i]=1;shut.push(i)}}},
 /** From the axes of the object to those of the world. */
 at(x,y,z,t=v3()){const q=this.q,a=Math.cos(q.yaw),b=Math.sin(q.yaw);return t.set(q.x+x*a+z*b,q.y+y,q.z-x*b+z*a)},
 lod(p){if(!o.visible)return;const d=o.position.distanceToSquared(p)<(c.phone?900:3000);near.visible=d;far.visible=!d}}}
/** Where the data of the map puts it, else flat open ground near the first armoury. */
export function lieu(c,k,r,away=[]){const{W}=c,q=W.here?.K?.[k];if(q){const[x,y,d=0]=q;return{x,y:W.under(x,W.terrain(x,-y)+2.2,-y,4),z:-y,yaw:d*Math.PI/180}}
 const p=c.body.start,L=[...(W.PL.inst.caisse_armee??[]),...(W.here?[]:W.PL.shops)];if(!L.length)return null;const s=L.reduce((a,b)=>Math.hypot(a[0]-p.x,a[1]+p.z)<Math.hypot(b[0]-p.x,b[1]+p.z)?a:b),x0=s[0],z0=-s[1],P=c.CO.S.src??{},far=[{x:x0,z:z0,r:6.5},...L.map(m=>({x:m[0],z:-m[1],r:6})),...[...(P.m??[]),P.g,P.a].filter(Boolean).map(m=>({x:m[0],z:m[2],r:7.5})),...(W.here?.K?.depart??[[p.x,-p.z]]).map(m=>({x:m[0],z:-m[1],r:5.5})),...away.filter(Boolean).map(m=>({x:m.x,z:m.z,r:9}))];
 for(const w of[r,r*.75,r*.5]){const g=c.CO.ground(x0,z0,8,85,w,far);if(g)return{...g,yaw:Math.atan2(x0-g.x,z0-g.z)}}return null}
export const halo=(()=>{let t;return()=>t??=(()=>{const e=document.createElement('canvas');e.width=e.height=64;const p=e.getContext('2d'),g=p.createRadialGradient(32,32,1,32,32,31);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.2,'rgba(255,255,255,.55)');g.addColorStop(.5,'rgba(255,255,255,.16)');g.addColorStop(1,'rgba(255,255,255,0)');p.fillStyle=g;p.fillRect(0,0,64,64);return new T.CanvasTexture(e)})()})();
export const lueur=(h,s,x,y,z)=>{const l=new T.Sprite(new T.SpriteMaterial({map:halo(),color:h,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));l.scale.setScalar(s);l.position.set(x,y,z);return l};
// ====================================================================================
export function explosives(c){
const{W,AI,G,$,scene,body,phone,say,log,tone,puff,ARMS}=c,V_=c.V,S={L:[],C:[],late:[],n:0},ray=new T.Ray,q1=new T.Quaternion,t1=v3(),t2=v3(),t3=v3(),FW=v3(0,0,-1),idx=o=>ARMS.findIndex(a=>a.obus===o),LG=idx('g'),RK=idx('r'),mark=balises({W,$,G,c}),send=o=>{if(c.net?.on)c.net.send({k:'explo',...o})},r2=p=>[p.x,p.y,p.z].map(v=>+v.toFixed(2)),own=()=>S.C.filter(q=>!q.ghost).length;
const life=()=>vie(Math.max(1,V_.wave),V_.dur??0),up=a=>(1+.12*(a?.lv??0))*GAINS[a?.fo??0];
/** Reach and strength: they follow the dead, round after round. */
const force={g:a=>[6*(1+.08*(a?.fo??0)),Math.max(300,life()*1.7)*up(a)],r:a=>[8.5*(1+.08*(a?.fo??0)),Math.max(1100,life()*4.2)*up(a)],c:()=>[8,Math.max(900,life()*3.4)]};
// ---------- The stand ----------
const ST=pose(c,'stand_grenade',2.05,1.05);let bulb=null;{bulb=lueur(0xffc98a,1.5,0,2.02,-.02);const sol=new T.Mesh(new T.PlaneGeometry(5.6,3.6).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:halo(),color:0xffb469,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:.20,polygonOffset:true,polygonOffsetFactor:-6}));sol.position.set(0,.05,.5);const top=sol.clone();top.scale.set(.5,1,.42);top.position.set(0,.90,0);ST.o.add(bulb,sol,top)}
// ---------- The smoke left behind: one ribbon that turns to the eye, widens and dissolves ----------
const NT=60,ribbons=[];const ribM=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{c:{value:new T.Color(.62,.60,.56)},f:{value:0},o:{value:1}},vertexShader:'attribute vec3 k;varying vec3 u;varying float d;void main(){u=k;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}',fragmentShader:`varying vec3 u;varying float d;uniform vec3 c;uniform float f,o;float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}float n(vec2 p){vec2 i=floor(p),q=fract(p);q=q*q*(3.-2.*q);return mix(mix(h(i),h(i+vec2(1,0)),q.x),mix(h(i+vec2(0,1)),h(i+1.),q.x),q.y);}
 void main(){vec2 p=vec2(u.x,u.y*1.3);float s=n(p*1.1+vec2(0.,u.z))*.55+n(p*2.7-vec2(0.,u.z*1.6))*.30+n(p*6.)*.15,e=1.-abs(u.y);float a=smoothstep(.12,.62,e*(.55+.9*s))*smoothstep(1.,.35,u.z)*smoothstep(0.,.05,u.z);a*=o*exp(-f*f*d*d)*smoothstep(1.2,8.,d);if(a<.004)discard;gl_FragColor=vec4(c*(.55+.75*s),a);
 #include <colorspace_fragment>
 }`});
function ribbon(k){let q=ribbons.find(q=>!q.on);if(!q){if(ribbons.length>9)return null;const g=new T.BufferGeometry,X=[];for(let i=0;i<NT-1;i++)X.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setAttribute('position',new T.BufferAttribute(new Float32Array(NT*6),3));g.setAttribute('k',new T.BufferAttribute(new Float32Array(NT*6),3));g.setIndex(X);const m=new T.Mesh(g,ribM());m.frustumCulled=false;m.renderOrder=4;scene.add(m);q={m,g};ribbons.push(q)}const r=k==='r';Object.assign(q,{on:true,P:[],s:0,life:r?1.9:.85,a:r?.10:.03,b:r?.85:.22,gap:r?1.7:1.1});q.m.material.uniforms.o.value=r?.78:.55;q.m.visible=true;return q}
const wisp=(q,p)=>{const l=q.P.at(-1);if(l)q.s+=l.p.distanceTo(p);if(q.P.length>=NT)q.P.shift();q.P.push({p:p.clone(),t:0,s:q.s,j:v3(R(-.25,.25),R(.1,.5),R(-.25,.25))})};
function smoke(dt){const e=c.camera.position,fog=scene.fog?.density??0;for(const q of ribbons){if(!q.on)continue;for(const w of q.P){w.t+=dt;w.p.addScaledVector(w.j,dt)}while(q.P.length&&q.P[0].t>q.life)q.P.shift();if(!q.P.length){q.on=false;q.m.visible=false;continue}const A=q.g.attributes.position.array,K=q.g.attributes.k.array,n=q.P.length;for(let i=0;i<n;i++){const w=q.P[i],a=q.P[Math.max(0,i-1)].p,b=q.P[Math.min(n-1,i+1)].p,x=clamp(w.t/q.life),r=q.a+(q.b-q.a)*Math.sqrt(x);t1.copy(b).sub(a);t2.copy(w.p).sub(e);t3.crossVectors(t1,t2);const l=t3.length();if(l<1e-4)t3.set(0,1,0);else t3.divideScalar(l);for(const s of[0,1]){const j=(i*2+s)*3,z=s?r:-r;A[j]=w.p.x+t3.x*z;A[j+1]=w.p.y+t3.y*z;A[j+2]=w.p.z+t3.z*z;K[j]=w.s*.8;K[j+1]=s?1:-1;K[j+2]=x}}q.g.attributes.position.needsUpdate=q.g.attributes.k.needsUpdate=true;q.g.setDrawRange(0,Math.max(0,n-1)*6);q.m.material.uniforms.f.value=fog}}
// ---------- What flies ----------
const pool={g:[],r:[]},make=k=>{const o=new T.Group,m=W.single(k==='g'?'obus40':'rk_fusee');if(k==='g'){m.rotation.x=-Math.PI/2;m.scale.setScalar(1.25)}else{m.position.z=.24;const f=lueur(0xffa04a,1.1,0,0,.34),b=lueur(0xfff2d0,.45,0,0,.32);o.add(f,b);o.f=f}o.add(m);scene.add(o);return o};
function launch(k,p,v,ghost,a){const o=pool[k].pop()??make(k);o.visible=true;const q={k,o,p:p.clone(),v:v.clone(),t:0,s:0,ghost,a,w:ribbon(k)};if(q.w)wisp(q.w,p);if(!ghost)[q.r,q.d]=force[k](a);aimAt(q);S.L.push(q);return q}
const aimAt=q=>{q.o.position.copy(q.p);q.o.quaternion.setFromUnitVectors(FW,t1.copy(q.v).normalize())};
/** The trigger: from the muzzle towards what the eye looks at. */
function fire(a,wide=0){const k=a.obus,e=c.camera.position,Q=c.camera.quaternion,d=v3(R(-1,1)*wide,R(-1,1)*wide,-1).normalize().applyQuaternion(Q);ray.origin.copy(e);ray.direction.copy(d);const h=W.shot(ray,240),w=AI.hit(ray,h?h.distance:240),D=Math.min(h?.distance??140,w?.d??140);
 const from=v3(k==='r'?.13:.10,-.085,k==='r'?-.80:-.66).applyQuaternion(Q).add(e);send({a:'tir',t:k,p:r2(from),v:r2(d.clone().multiplyScalar(k==='g'?52:30))});
 c.play(k==='g'?'lance_g':'lance_r',k==='g'?.95:.85,R(.94,1.04));tone(k==='g'?82:58,.35,.22);c.shake(k==='g'?.035:.09);
 // Something right in front of the muzzle: it goes off in one's face.
 if(D<.95){const p=e.clone().addScaledVector(d,Math.max(.2,D-.15)),[r,g]=force[k](a);c.boom(p,r,g,AI.player);return}
 const v=e.clone().addScaledVector(d,Math.max(D,4)).sub(from).normalize();launch(k,from,v.multiplyScalar(k==='g'?52:30),false,a);
 for(let i=0;i<(k==='g'?3:6);i++)puff(from,v3(d.x*R(2,7)+R(-.8,.8),d.y*3+R(.2,1),d.z*R(2,7)+R(-.8,.8)),R(.6,1.2),R(1.7,2.1),0xb9b6ac);
 // The blast that leaves by the back of the tube.
 if(k==='r'){t2.set(.13,-.06,.62).applyQuaternion(Q).add(e);for(let i=0;i<10;i++)puff(t2,v3(-d.x*R(4,11)+R(-1,1),R(0,1.4),-d.z*R(4,11)+R(-1,1)),R(.8,1.5),2.3,0xc9c5ba);puff(t2,v3(-d.x*6,0,-d.z*6),.14,1.6,0xffa040,1)}}
function burst(q,p,hit){S.L.splice(S.L.indexOf(q),1);if(q.w)wisp(q.w,p);q.o.visible=false;pool[q.k].push(q.o);if(q.ghost)return;const Z=c.Z().S;if(AI.actors.some(a=>a.alive&&a.team==='z'&&Math.hypot(a.x-p.x,a.y+.9-p.y,a.z-p.z)<q.r))Z.hits++;c.boom(p,q.r,q.d,AI.player);
 // Right on somebody big: the point of the charge goes through, on top of the blast.
 if(hit?.alive)AI.damage(hit,q.d*(q.k==='r'?.8:.4),AI.player)}
function fly(dt){for(const q of[...S.L]){q.t+=dt;let left=dt;if(q.k==='r'){const v=q.v.length();q.v.multiplyScalar(Math.min(96,v+dt*95)/v);q.v.y-=.7*dt}else q.v.y-=9.8*dt;
  while(left>0&&S.L.includes(q)){const h=Math.min(left,.02);left-=h;const l=q.v.length()*h;ray.origin.copy(q.p);ray.direction.copy(q.v).normalize();const w=W.shot(ray,l+.06),z=AI.hit(ray,l+.12),s=c.SV.shot(ray,l+1.5),D=Math.min(w?.distance??1e9,z?.d??1e9,s?.d??1e9);
   if(D<l+.12||s){q.p.addScaledVector(ray.direction,Math.max(0,Math.min(D,l+1.5)-.12));if(w&&D===w.distance&&w.normal)q.p.addScaledVector(w.normal,.10);burst(q,q.p.clone(),z&&D===z.d?z.a:null);break}q.p.addScaledVector(q.v,h);q.s+=l;if(q.w&&q.s>q.w.gap){q.s=0;wisp(q.w,t2.copy(q.p).addScaledVector(ray.direction,q.k==='r'?-.4:-.05))}}
  if(!S.L.includes(q))continue;if(q.t>5||q.p.y<-3){burst(q,q.p.clone());continue}aimAt(q);if(q.o.f)q.o.f.scale.setScalar(R(.8,1.4))}}
// ---------- C4 ----------
const bricks=[];const E3=[v3(),v3(),v3()],M=new T.Matrix4;
function brick(p,n,d,o={}){const g=bricks.pop()??(()=>{const g=new T.Group,m=W.single('charge_c4');m.traverse(x=>{if(x.isMesh){x.castShadow=true;x.receiveShadow=true;x.userData.vif=true}});const l=lueur(0xff2a18,.24,.02,.10,.03);g.add(m,l);g.l=l;return g})();const[X,Y,Z]=E3;Y.copy(n).normalize();Z.copy(d).addScaledVector(Y,-d.dot(Y));if(Z.lengthSq()<1e-4)Z.set(0,1,0).addScaledVector(Y,-Y.y);Z.normalize().negate();X.crossVectors(Y,Z);g.position.copy(p);g.quaternion.setFromRotationMatrix(M.makeBasis(X,Y,Z));g.visible=true;scene.add(g);const q={o:g,p:p.clone(),n:Y.clone(),w:0,...o};S.C.push(q);return q}
/** Stuck on something that moves: it goes along. */
function hold(q,e){const x=q.p.x-e.x,z=q.p.z-e.z;q.e=e;q.l=v3(x*e.c-z*e.s,q.p.y-e.y,x*e.s+z*e.c);q.a=Math.atan2(e.s,e.c);q.q=q.o.quaternion.clone()}
function follow(q){const e=q.e;if(!W.movers.includes(e)){q.e=null;return}q.p.set(e.x+q.l.x*e.c+q.l.z*e.s,e.y+q.l.y,e.z-q.l.x*e.s+q.l.z*e.c);q.o.position.copy(q.p);q.o.quaternion.copy(q.q).premultiply(q1.setFromAxisAngle(t1.set(0,1,0),Math.atan2(e.s,e.c)-q.a))}
const can4=()=>G.on&&G.survie&&!G.dead&&!G.pin&&!G.shop&&c.mode==='sol';
function stick(){if(!can4())return;if(!G.c4){log('Pas de C4 : il y en a au stand de grenades');return}if(own()>=4){log('Quatre charges au maximum : '+(phone?'bouton FEU':'touche '+c.keyName('KeyN'))+' pour les faire sauter');return}
 const Q=c.camera.quaternion,d=v3(0,0,-1).applyQuaternion(Q);ray.origin.copy(c.camera.position);ray.direction.copy(d);let h=W.shot(ray,2.5),p,n,e=null;if(h&&!h.wet){n=h.normal.clone();if(n.dot(d)>0)n.negate();p=ray.origin.clone().addScaledVector(d,h.distance);if(h.e&&W.movers.includes(h.e))e=h.e}else{const a=c.K.ahead(1.1);if(!a){log('Pas la place ici');return}p=v3(...a);n=v3(0,1,0)}
 G.c4--;const q=brick(p,n,d,{id:'p'+(c.net?.pid??0)+'_'+ ++S.n});if(e)hold(q,e);c.geste?.('pose');c.play('recharge0',.55,.8);tone(1500,.09,.07);setTimeout(()=>tone(2100,.09,.10),130);send({a:'c4',i:q.id,p:r2(p),n:r2(n),d:r2(d),b:e?.bus?r2(q.l):0});log(own()===1?(phone?'Bouton FEU':'Touche '+c.keyName('KeyN'))+' : tout fait sauter':own()+' charges posées')}
function gone(q){const i=S.C.indexOf(q);if(i>=0)S.C.splice(i,1);scene.remove(q.o);bricks.push(q.o)}
/** All at once, or nearly: a breath between two makes them heard. */
function blow(){if(!G.on||!G.survie||G.dead)return;const L=S.C.filter(q=>!q.ghost&&!q.late);if(!L.length){log(G.c4?'Pose d’abord une charge : '+(phone?'bouton C4':'touche '+c.keyName('KeyB')):'Aucune charge posée');return}tone(2400,.10,.05);L.forEach((q,i)=>{q.late=.12+i*.09})}
function charges(dt){for(const q of[...S.C]){if(q.e)follow(q);q.w+=dt;q.o.l.visible=q.late?true:q.w%1.1<.14;if(q.late&&(q.late-=dt)<=0){const p=q.p.clone().addScaledVector(q.n,.22),[r,d]=force.c();gone(q);send({a:'c4x',i:q.id});c.boom(p,r,d,AI.player)}}}
// ---------- What the shop asks ----------
const has=i=>G.slots.some(s=>s?.a===i),fr=n=>n.toLocaleString('fr-FR'),AMMO={obus40:[LG,6],roquette:[RK,2]},lv=()=>G.tourLv??1;
/** Why it can not be bought, or nothing. */
function can(k){if(!G.survie)return EXPLO[k]?'Contre les zombies seulement.':'';if(k==='c4'&&G.c4>=6)return'Ton sac est plein.';if(k==='tourplus'&&lv()>=3)return'Au maximum, jusqu’à la fin de la partie.';const m=AMMO[k];if(m){const a=ARMS[m[0]];if(!has(m[0]))return`Il te faut d’abord le ${nomArme(a.n)}.`;if(G.bag[a.cal]>=c.capB(a.cal))return'Tes poches sont pleines.'}return''}
/** Heavy rounds cost more to fill up. */
const price=k=>!G.survie?0:k==='tourplus'?TOURP[Math.min(1,lv()-1)]:k==='munitions'&&(has(LG)||has(RK))?350+(has(LG)?900:0)+(has(RK)?1400:0):0;
const nom=k=>k==='*MGL'||k==='*RPG'?k.slice(1)+' (stand de grenades)':'';
function buy(k,w){if(!G.survie)return false;const p=body.start;if(w>=0&&ARMS[w].obus){const a=ARMS[w];c.takeGun({...c.mineOf(w),set:{},lv:0,x:p.x,y:p.y-.28,z:p.z});G.bag[a.cal]=Math.min(c.capB(a.cal),G.bag[a.cal]+(a.obus==='g'?12:4));log('Attention : l’explosion te blesse aussi de près');return true}
 if(k==='c4'){G.c4=Math.min(6,G.c4+2);log(phone?'Bouton C4 pour coller une charge':'Touche '+c.keyName('KeyB')+' pour coller une charge');return true}const m=AMMO[k];if(m){const cal=ARMS[m[0]].cal;G.bag[cal]=Math.min(c.capB(cal),G.bag[cal]+m[1]);return true}
 if(k==='tourplus'){G.tourLv=lv()+1;say('TOURELLES NIVEAU '+G.tourLv,2);for(const q of c.K.L.filter(q=>q.k==='tourelle'&&!q.ghost)){const o={...TOUR[G.tourLv-1],lv:G.tourLv},r=[q.p.x,q.p.y,q.p.z];if(c.net?.on)c.net.send({k:'renfortfin',t:q.k,p:[r[0],r[2]]});c.K.gone(q);c.K.set('tourelle',...r,q.yaw,o)}return true}return false}
function card(g){const k=g.id;if(k==='tourplus'){const L=lv();Object.assign(g,{lv:L,max:3,r:'#e2a53a',now:`Vie ${fr(TOUR[L-1].hp)} · dégâts ×${String(TOUR[L-1].force).replace('.',',')}`,next:L<3?`Vie ${fr(TOUR[L].hp)} · dégâts ×${String(TOUR[L].force).replace('.',',')} · ${TOUR[L].t} s`:'',pic:{n:L>1?'tourelle3':'tourelle2'}})}
 else if(k==='munitions'&&(has(LG)||has(RK)))g.d+=' Les grenades de 40 et les roquettes coûtent plus cher à remplir.';else if(k==='c4'){g.r='#a55ad8';g.n||=G.c4+'/6'}else if(AMMO[k]&&!g.n){const a=ARMS[AMMO[k][0]];g.r='#3f86d8';g.n=G.bag[a.cal]+'/'+c.capB(a.cal)}else if(k==='tourelle'&&G.survie&&lv()>1){g.pic={n:'tourelle'+lv()};g.t='Tourelle niveau '+lv()}else if(k==='*MGL'||k==='*RPG')g.r='#e2a53a';return g}
/** The mystery case: once in a while, a heavy one. */
function rare(L){if(Math.random()>.05)return null;const M=L.filter(i=>ARMS[i].obus);if(!M.length)return null;const i=M[Math.random()*M.length|0],k=ARMS[i].cal;G.bag[k]=Math.min(c.capB(k),(G.bag[k]??0)+(ARMS[i].obus==='g'?12:4));return i}
let told=0;function vide(a){const n=performance.now();if(n-told<900)return;told=n;log(a.obus==='g'?'Plus de grenades de 40 : achète-en au stand':'Plus de roquettes : achète-en au stand')}
// ---------- In the hands ----------
let ammo=-1,had=null;
/** Where the eye goes for these two, and how they are held while they are loaded. */
function tenir(h,a,aim,rr,kick){if(!a.obus)return;if(a.ammo!==ammo||a!==had){if(a===had&&a.ammo>ammo&&a.obus==='g')a.turn=(a.turn??0)+1;ammo=a.ammo;had=a}if(a.obus==='r'){h.position.x+=(a.oeil??0)*aim;h.position.z+=rr*.20+kick*.05;h.position.y+=rr*.045;h.rotation.z-=rr*.30;h.rotation.y+=rr*.10}else{const n=performance.now(),d=Math.min(.05,(n-(tenir.n??n))/1000);tenir.n=n;tilt+=((rr>0?1:0)-tilt)*Math.min(1,d*9);
  // Held tilted from the first round to the last, instead of coming back up between two.
  const k=ease(clamp(tilt));h.position.x-=k*.045;h.position.y+=rr*.04+k*.040;h.position.z+=kick*.02-k*.03;h.rotation.x+=rr*.18-k*.08;h.rotation.y-=k*.30;h.rotation.z-=rr*.42+k*.30}}let tilt=0;
// ---------- Screen ----------
const chip=(i,k,t)=>{const e=document.createElement('span');e.id=i;e.style.display='none';e.innerHTML=`<kbd></kbd>${t} <b>0</b>`;$('o_mine').after(e);return{e,k,on(v,n){const s=v?'':'none';if(e.style.display!==s)e.style.display=s;if(v){const b=e.lastChild,x=String(n),q=c.keyName(k);if(b.textContent!==x)b.textContent=x;if(e.firstChild.textContent!==q)e.firstChild.textContent=q}}}},hFeu=chip('o_feu','KeyN','Feu'),hC4=chip('o_c4','KeyB','C4');
let bC4=null,bFeu=null;if(phone){const b=(css,t,f)=>{const e=document.createElement('div');e.className='b br';e.style.cssText=css+';width:52px;height:52px;font-size:10px;display:none';e.innerHTML=`<small>${t}</small><br><span></span>`;e.addEventListener('touchstart',v=>{v.preventDefault();v.stopPropagation();f()},{passive:false});$('tactile').append(e);return{on(v,n){e.style.display=v?'':'none';const s=e.lastChild;if(v&&s.textContent!==String(n))s.textContent=n}}};bC4=b('right:178px;bottom:178px','C4',stick);bFeu=b('right:178px;bottom:238px;background:rgba(160,50,30,.75)','FEU',blow)}
function hud(){const n=own(),a=G.dead?0:G.c4,b=G.dead?0:n;hC4.on(a>0,a);hFeu.on(b>0,b);bC4?.on(a>0,a);bFeu?.on(b>0,b);mark('grenade','grenade','#c9d06a',ST.q,3.0,'')}
const chart=(mp,u,big,yaw)=>rond(mp,u,ST.q,W,big,yaw,'#5d7a2c','grenade');
/** What the key E does here. */
function offer(){if(!ST.q||G.shop)return null;const p=body.start;ST.at(0,0,.9,t3);return Math.hypot(t3.x-p.x,t3.z-p.z)<2.6&&Math.abs(ST.q.y+.28-p.y)<1.8?{t:'Stand de grenades',f:()=>c.stand([ST.q.x,-ST.q.z])}:null}
function press(k){if(!G.survie)return false;if(k==='KeyB'){stick();return true}if(k==='KeyN'){blow();return true}return false}
function draw(){if(!ST.q)return;ST.lod(c.camera.position);const t=performance.now()/1000;bulb.material.opacity=.85+.10*Math.sin(t*9)*Math.sin(t*2.3)}
function begin(away){stop();G.c4=0;G.tourLv=1;G.bag[40]=G.bag[85]=0;ST.on(lieu(c,'grenade',2.9,away))}
/** The match is over: nothing is left behind, neither in the air nor on the ground. */
function stop(){for(const q of S.L){q.o.visible=false;pool[q.k].push(q.o)}S.L.length=0;for(const q of ribbons){q.on=false;q.m.visible=false}for(const q of[...S.C])gone(q);S.n=0;ST.off();G.c4=0;delete G.bag[40];delete G.bag[85];hC4.on(0);hFeu.on(0);bC4?.on(0);bFeu?.on(0);mark('grenade','grenade','#c9d06a',null,0,'')}
/** What the other players do. {a:'tir',t,p,v} · {a:'c4',i,p,n,d} · {a:'c4x',i} · the explosions themselves come with the message « boum ». */
function net(o){if(!G.on||!G.survie)return;if(o.a==='tir'){const p=v3(...o.p);launch(o.t==='r'?'r':'g',p,v3(...o.v),true);c.sound(o.t==='r'?'lance_r':'lance_g',p,1);for(let i=0;i<4;i++)puff(p,v3(R(-1,1),R(.2,1),R(-1,1)),.8,1,0xb9b6ac)}else if(o.a==='c4'){if(S.C.length<20){const q=brick(v3(...o.p),v3(...o.n),v3(...o.d),{id:o.i,ghost:true}),e=o.b&&W.movers.find(e=>e.bus);if(e){hold(q,e);q.l.set(...o.b)}}c.sound('recharge0',v3(...o.p),.6,.8)}else if(o.a==='c4x'){const q=S.C.find(q=>q.ghost&&q.id===o.i);if(q)gone(q)}}
/** Pictures of the shop. */
function photos(m){m.obus40_lot=()=>{const g=new T.Group;for(let i=0;i<6;i++){const o=W.single('obus40');o.position.set((i%3-1)*.056,.05,(i/3|0)*.056-.028);g.add(o)}return g};m.rk_lot=()=>{const g=new T.Group;for(const s of[-1,1]){const o=W.single('rk_fusee');o.position.set(s*.062,s*.012,s*.05);g.add(o)}return g};for(const n of[2,3])m['tourelle'+n]=()=>{const o=c.K.model('tourelle'+n);o.head.rotation.y=.35;return o}}
const tiedes=()=>{for(const k of['g','r'])if(!pool[k].length){const o=make(k);o.visible=false;pool[k].push(o)}if(!bricks.length&&!S.C.length){const q=brick(v3(0,-50,0),v3(0,1,0),v3(0,0,1));gone(q)}return[pool.g[0],pool.r[0],bricks[0]].filter(Boolean)};
return{tiedes,S,ST,photos,begin,stop,offer,chart,hud,draw,press,fire,tenir,vide,can,price,buy,card,rare,nom,net,stick,blow,force,tour:()=>({...TOUR[lv()-1],lv:lv()}),tick(dt){fly(dt);charges(dt);smoke(dt)}}}
