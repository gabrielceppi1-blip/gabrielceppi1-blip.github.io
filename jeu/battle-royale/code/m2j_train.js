// The train of MONTAMBRE 2: a loop of 3.2 km, eight stations, tunnels and a viaduct one crosses on its roof. Where it is depends on one clock only (m2j_horaire.js): the host says the hour, everybody sees it at the same place. Wagons, wheels and couplings are those of train.js.
import * as T from 'three';
import {v3} from './monde.js';
import {mobile} from './decors2.js';
import {horaire} from './m2j_horaire.js';import {CIEL2} from './m2j_base.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
export function boucle({W,scene,blob,horn,bell}){if(!W.PL.rail?.voie?.length){/* a map without rails yet: a ring at the bottom of the open sea, nobody sees it */const V=Array.from({length:601},(_,i)=>[-3600+190*Math.cos(i%600*Math.PI/300),-3600+190*Math.sin(i%600*Math.PI/300),-60]);W.PL.rail={voie:V,gares:[{nom:'',x:V[0][0],y:V[0][1]},{nom:'',x:V[300][0],y:V[300][1]}],passages:[],tunnels:[]}}
/* One point for each metre, whatever the drawing of the map says (Montambre has one for two metres: the wagons stood twice too far apart). */const L=W.PL.rail.voie.flatMap((p,i,V)=>{const q=V[i+1];if(!q)return[p];const n=Math.max(1,Math.round(Math.hypot(q[0]-p[0],q[1]-p[1])));return Array.from({length:n},(_,k)=>p.map((v,j)=>v+(q[j]-v)*k/n))}),N=L.length-1,SPEED=20,near=(x,y)=>{let b=0,d=1e9;L.forEach((p,i)=>{const e=(p[0]-x)**2+(p[1]-y)**2;if(e<d){d=e;b=i}});return b};
const H=horaire(L,W.PL.rail.gares.map(g=>near(g.x,g.y)),SPEED),TOUR=N;
const at=(s,o)=>{s=((s%N)+N)%N;const i=s|0,k=s-i,p=L[i],q=L[i+1];return o.set(p[0]+(q[0]-p[0])*k,p[2]+(q[2]-p[2])*k,-(p[1]+(q[1]-p[1])*k))};
const CARS=[['train_loco',6.6],['train_citerne',6.05],['train_couvert',5.4],['train_caisses',6.05],['train_plat',6.05],['train_auto',6.05],['train_plat',6.05],['train_couvert',5.4]],models={},shape={};
const u=v3(),w=v3(),cars=[];let back=0;
/* the bogies follow the rails, the wheels turn with the way done, the couplings go from one hook to the other */const RA=.46,PIV=.68,copies=(n,k)=>{const g=W.single(n),L=[];g.traverse(m=>{if(!m.isMesh)return;const o=new T.InstancedMesh(m.geometry,mobile(m.material),k);o.frustumCulled=false;o.castShadow=o.receiveShadow=true;o.userData.vif=true;o.count=0;o.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(o);L.push(o)});return L},BOG=copies('train_bogie',CARS.length*2),ESS=copies('train_essieu',CARS.length*4),ATT=copies('train_attelage',CARS.length-1),m0=new T.Matrix4,m1=new T.Matrix4,m2=new T.Matrix4,UN=v3(1,1,1),q0=new T.Quaternion,e0=new T.Euler(0,0,0,'YXZ'),a1=v3(),a2=v3(),b1=v3(),b2=v3();
const halo=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),r=g.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,64,64);return new T.CanvasTexture(c)})(),feu=(o,x,y,z,c,k)=>{const l=new T.Sprite(new T.SpriteMaterial({map:halo,color:c,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));l.position.set(x,y,z);l.scale.setScalar(k);o.add(l);return l};
for(const[n,h]of CARS){const o=new T.Group,q=models[n]??={near:W.single(n),far:W.single(n,'far')},a=q.used?q.near.clone():q.near,f=q.used?q.far.clone():q.far;q.used=1;for(const g of[a,f])g.traverse(m=>{if(m.isMesh){m.receiveShadow=true;m.castShadow=g===a;m.userData.vif=true}});o.add(a,f);o.rotation.order='YXZ';const s=shape[n]??=W.octree(W.A[n]);
  if(cars.length)back+=cars[cars.length-1].h+h+.55;const e={o:s.o,x:0,y:-900,z:0,c:1,s:0,k:1,r:s.r,lo:-900,hi:-899,R:s.r+1.5,n,wagon:1,dx:0,dz:0};
  const b=new T.Mesh(new T.PlaneGeometry(4.6,h*2.2).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:blob,color:0,transparent:true,opacity:.75,depthWrite:false}));b.position.y=.13;b.renderOrder=1;o.add(b);
  const c={n,h,back,o,near:a,far:f,e,p:v3(),yaw:0,pitch:0,on:false,was:null};e.car=c;cars.push(c);W.movers.push(e);scene.add(o);o.visible=false}
for(const x of[-.92,.92]){feu(cars[0].o,x,2.02,-6.52,new T.Color(1.6,1.35,.95),1.1);feu(cars.at(-1).o,x*1.35,1.75,cars.at(-1).h-.02,new T.Color(1.5,.12,.06),.34)}
const LONG=back+13;let u0=Math.random()*H.T,s=H.ou(u0),arret=0,dep=0,tours=0,horned=-1,bells=0;
const S=W.PL.rail.passages.map(p=>({s:near(p[0],p[1]),x:p[0],z:-p[1]})),red=new T.MeshBasicMaterial({color:new T.Color(6,.25,.12),toneMapped:true,side:T.DoubleSide}),round=new T.CircleGeometry(.115,16);
/* metres from the engine to this point of the way, 0 while the train is over it, 9999 when it is not coming */const devant=q=>{const d=((q-s)%N+N)%N;return d<110?d:N-d<LONG+6?0:9999},CRI=[...S.map(q=>q.s),...H.G,...(W.PL.rail.tunnels??[]).map(t=>near(t[0],t[1]))];let gens=0;
const signals=(W.PL.inst.feu_passage??[]).map(([x,y,z,d])=>{const g=new T.Group;g.position.set(x,z,-y);g.rotation.y=d*Math.PI/180;const l=[-.46,.46].map(k=>{const m=new T.Mesh(round,red);m.position.set(k,3.04,.30);g.add(m);return m});g.visible=false;scene.add(g);return{g,l,c:S.reduce((a,b)=>Math.hypot(a.x-x,a.z+y)<Math.hypot(b.x-x,b.z+y)?a:b)}});
function pose(c){const m=s-c.back,on=!cache;c.on=on;const e=c.e;if(!on){if(e.lo>-800){e.lo=-900;e.hi=-899;e.y=-900}c.o.visible=false;c.was=null;return}
  at(m+c.h*.68,u);at(m-c.h*.68,w);const x=(u.x+w.x)/2,z=(u.z+w.z)/2,y=(u.y+w.y)/2+.02,yaw=Math.atan2(-(u.x-w.x),-(u.z-w.z));
  const q=c.was??={};q.x=c.first?x:c.p.x;q.y=c.first?y:c.p.y;q.z=c.first?z:c.p.z;q.yaw=c.first?yaw:c.yaw;c.first=false;c.p.set(x,y,z);c.yaw=yaw;c.pitch=Math.atan2(u.y-w.y,Math.hypot(u.x-w.x,u.z-w.z));e.x=x;e.y=y;e.z=z;e.c=Math.cos(yaw);e.s=Math.sin(yaw);e.lo=y;e.hi=y+shape[c.n].hi;e.dx=x-q.x;e.dz=z-q.z}
/** Moves all the wagons; one small step at a time so that nobody goes through a wall. */
let cache=false,dit=-1,calage=0;function move(dt){if(cache)return;/* a guest catches up with the hour of the host little by little: a jump would throw whoever stands on it */if(calage){const k=Math.sign(calage)*Math.min(Math.abs(calage),dt*.25);u0+=k;calage-=k}const a=H.ou(u0);u0+=dt;if(u0>=H.T){u0-=H.T;tours++;api.start?.(cars)}s=H.ou(u0);arret=H.arret(u0);for(const c of cars)pose(c)}
/** Carries a point standing on a wagon to where the wagon has gone. */
function carry(e,p){const c=e.car,q=c.was;if(!c.on||!q)return null;const x=p.x-q.x,z=p.z-q.z,d=c.yaw-q.yaw,k=Math.cos(d),n=Math.sin(d);return u.set(c.p.x+x*k+z*n-p.x,c.p.y-q.y,c.p.z-x*n+z*k-p.z)}
/** Inside the tunnel: how far under the hill a wagon's point is. */
const deep=()=>false;
/** Beside the track, a few steps before the mouth of the tunnel. */
function beside(p){const m=near(p.x,-p.z);at(m,u);at(m+1,w);const x=w.x-u.x,z=w.z-u.z,l=Math.hypot(x,z);return v3(u.x+z/l*5,u.y,u.z-x/l*5)}
const world=(c,x,y,z,o)=>o.set(c.p.x+x*Math.cos(c.yaw)+z*Math.sin(c.yaw),c.p.y+y,c.p.z-x*Math.sin(c.yaw)+z*Math.cos(c.yaw));
let t=0;
/** Places the bogies, the axles and the couplings of the wagons that are near. */
function roule(eye){let nb=0,ne=0,na=0;const put=(L,n,m)=>{for(const o of L)o.setMatrixAt(n,m)};
  for(let i=0;i<cars.length;i++){const c=cars[i];if(!c.on||!c.near.visible)continue;const m=s-c.back;
    for(const k of[1,-1]){const p=m+k*c.h*PIV;at(p+.9,a1);at(p-.9,a2);const yaw=Math.atan2(-(a1.x-a2.x),-(a1.z-a2.z)),pit=Math.atan2(a1.y-a2.y,Math.hypot(a1.x-a2.x,a1.z-a2.z));m0.compose(b1.copy(a1).add(a2).multiplyScalar(.5),q0.setFromEuler(e0.set(pit,yaw,0)),UN);put(BOG,nb++,m0);
      for(const y of[.9,-.9]){m1.makeRotationX(-(p+y)/RA%(Math.PI*2)).setPosition(0,.33+RA,-y);put(ESS,ne++,m2.multiplyMatrices(m0,m1))}}
    const d=cars[i+1];if(d?.on){b1.set(0,1.40,c.h-.05).applyEuler(c.o.rotation).add(c.p);b2.set(0,1.40,-(d.h-.05)).applyEuler(d.o.rotation).add(d.p);a1.copy(b2).sub(b1);m0.compose(b1.add(b2).multiplyScalar(.5),q0.setFromEuler(e0.set(-Math.atan2(a1.y,Math.hypot(a1.x,a1.z)),Math.atan2(a1.x,a1.z),0)),UN);put(ATT,na++,m0)}}
  for(const[L,n]of[[BOG,nb],[ESS,ne],[ATT,na]])for(const o of L){o.count=n;o.visible=n>0;if(n)o.instanceMatrix.needsUpdate=true}}
function draw(dt,eye){t+=dt;for(const c of cars){c.o.visible=c.on;if(!c.on)continue;const d=c.p.distanceTo(eye);c.near.visible=d<75;c.far.visible=!c.near.visible;c.o.position.copy(c.p);c.o.rotation.set(c.pitch,c.yaw,0)}
  roule(eye);
  for(const g of signals){const on=!cache&&devant(g.c.s)<110;g.g.visible=on;if(on){const k=t*1.7%1<.5;g.l[0].visible=k;g.l[1].visible=!k}}
  if(cache)return;/* the horn: a level crossing, a station, the mouth of a tunnel, somebody on the rails in front */const i=CRI.findIndex(q=>{const d=((q-s)%N+N)%N;return d>88&&d<104});if(i>=0&&i!==horned&&arret<=0){horned=i;horn(cars[0].p)}if(i<0)horned=-1;
  gens-=dt;if(gens<=0&&arret<=0){const e=near(eye.x,-eye.z),p=L[e],d=((e-s)%N+N)%N;if(d>4&&d<95&&Math.hypot(p[0]-eye.x,p[1]+eye.z)<2.6&&Math.abs(p[2]-eye.y+1.6)<2.4){gens=3.2;horn(cars[0].p);api.gare?.()}else gens=.25}
  if((bells+=dt)>.59){bells=0;for(const q of S)if(devant(q.s)<110&&Math.hypot(q.x-eye.x,q.z-eye.z)<70){bell(u.set(q.x,L[q.s][2]+3,q.z));break}}}
/** How loud the wheels are here, 0 to 1. */
const loud=eye=>{let d=1e9;for(const c of cars)if(c.on)d=Math.min(d,c.p.distanceTo(eye));return clamp(1-d/110,0,1)**2};
/** Somebody on the rails in front of the engine steps aside. */
function dodge(a,dt){if(cache||arret>0)return;const c=cars[0],x=a.x-c.p.x,z=a.z-c.p.z,f=-Math.sin(c.yaw)*x-Math.cos(c.yaw)*z,r=Math.cos(c.yaw)*x-Math.sin(c.yaw)*z;if(f>-LONG&&f<16&&Math.abs(r)<2.3&&Math.abs(a.y-c.p.y)<1.4){const k=(r<0?-1:1)*7*dt;a.x+=Math.cos(c.yaw)*k;a.z-=Math.sin(c.yaw)*k}}
/** At this speed the shapes alone do not always push (a step of the feet that moves too much is undone, jeu.js): whoever is found inside a wagon, below its floor, is put beside the track. p: the feet. null, or [x, z to move by, side]. */
const chasse=p=>{for(const c of cars){if(!c.on)continue;const x=p.x-c.p.x,z=p.z-c.p.z,y=p.y-c.p.y;if(y<-.9||y>.85||Math.abs(x)+Math.abs(z)>16)continue;const C=Math.cos(c.yaw),D=Math.sin(c.yaw),f=-D*x-C*z,r=C*x-D*z;if(Math.abs(r)>1.15||f<-c.h-.2||f>c.h+(c===cars[0]?.75:.3))continue;const k=(r<0?-1:1)*1.95-r;return[C*k,-D*k,k]}return null};
const saute=()=>{for(const c of cars)c.first=true};
const api={hide(h){cache=!!h;for(const L of[BOG,ESS,ATT])for(const o of L){o.count=0;o.visible=false}if(h)for(const c of cars){c.on=false;c.o.visible=false;c.e.lo=-900;c.e.hi=-899;c.e.y=-900}saute();for(const g of signals)g.g.visible=false},cars,move,carry,chasse,vite:()=>cache?0:H.vitesse(u0),deep,beside,world,draw,loud,dodge,SPEED,H,at,near,L,
 /* what goes on the network (reseau.js): the hour of the train times SPEED, so that its tolerance of 2.2 is a little more than two metres */get s(){return u0*SPEED},set s(v){const d=((v/SPEED-u0)%H.T+H.T*1.5)%H.T-H.T/2;if(Math.abs(d)>1.5){u0=((v/SPEED%H.T)+H.T)%H.T;calage=0;s=H.ou(u0);saute()}else calage=d},get wait(){return 0},set wait(v){},get metre(){return s},get arret(){return arret},get tours(){return tours},/* the sky of the match travels with the hour of the train: [seed, second of the day] ; without anything: what the host says */ciel(v){if(!v)return[CIEL2.graine,Math.round(CIEL2.s?.()??0)];CIEL2.graine=v[0];CIEL2.cale?.(v[1])},/** The next station: its name, seconds before the train is there (0: it stands there). */prochaine(){return H.prochaine(u0)}};saute();for(const c of cars)pose(c);return api}
