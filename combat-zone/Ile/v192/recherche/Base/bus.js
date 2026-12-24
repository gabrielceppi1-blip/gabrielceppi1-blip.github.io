// The line bus of the zombie map: it goes round by itself, stops at every place, carries whoever stands in it or on it, and runs over the dead.
import {pose as repere} from './reperes.js';
import * as T from 'three';
import {v3} from './monde.js';
import {Solid} from './solide.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),R=(a,b)=>a+Math.random()*(b-a);
/** How fast, how it brakes, how long it waits, what leaving at once costs. */
const TOP=8,ACC=1.1,BRAKE=1.5,SIDE=2,WAIT=20,PRICE=250,LANE=1,FRONT=2.88,BACK=-1.94,FLOOR=1.21,ROOF=3.41;
/** The two doors on the right side, along the bus. */
const DOORS=[4.04,-3.16];
export function omnibus({W,AI,G,V,$,scene,body,c,say,log,tone,play}){
const B={on:false,s:0,v:0,wait:0,at:0,dist:0},u=v3(),w=v3(),t0=v3();let P=null,N=0,L=0,STOPS=[],LIM=null,car=null,e=null,o=null,near=null,far=null,wheels=[],beams=null,shape=null,mark=null,ride=0,honk=0,dust=0,seen=0,wedge=0;
const guest=()=>!!(c.net?.on&&c.net.guest);
// ---------- The road, measured once ----------
const at=(s,q)=>{s=((s%L)+L)%L;const i=Math.min(N-1,s|0),k=s-i,a=P[i],b=P[(i+1)%N];return q.set(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k)};
/** One point every metre on the right lane, their height, and how fast one may go there. */
function measure(){const K=W.here.K,r=W.here.routes[0],F=[];let d=0;for(let i=0;i<r.length-1;i++){const[a,b]=[r[i],r[i+1]],l=Math.hypot(b[0]-a[0],b[1]-a[1]);F.push([d,a[0],a[1]]);d+=l}
 const n=Math.round(d),raw=[];let k=0;for(let i=0;i<n;i++){const s=i*d/n;while(k<F.length-1&&F[k+1][0]<=s)k++;const a=F[k],b=F[(k+1)%F.length],l=(k===F.length-1?d:b[0])-a[0],t=(s-a[0])/l;raw.push([a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t])}
 const soft=(A,m)=>A.map((_,i)=>{let x=0,y=0;for(let j=-m;j<=m;j++){const q=A[(i+j+n)%n];x+=q[0];y+=q[1]}return[x/(2*m+1),y/(2*m+1)]}),mid=soft(raw,4);
 const lane=soft(mid.map((p,i)=>{const a=mid[(i-2+n)%n],b=mid[(i+2)%n],x=b[0]-a[0],y=b[1]-a[1],l=Math.hypot(x,y);return[p[0]+y/l*LANE,p[1]-x/l*LANE]}),3),h=lane.map(([x,y])=>Math.max(W.terrain(x,-y),W.terrain(x+.8,-y),W.terrain(x-.8,-y),W.terrain(x,-y+.8),W.terrain(x,-y-.8)));
 P=lane.map(([x,y],i)=>{let q=0;for(let j=-3;j<4;j++)q+=h[(i+j+n)%n];return[x,q/7+.05,-y]});N=n;L=0;const D=P.map((p,i)=>Math.hypot(P[(i+1)%n][0]-p[0],P[(i+1)%n][2]-p[2]));L=n;B.long=D.reduce((a,b)=>a+b,0);
 LIM=P.map((p,i)=>{const a=P[(i-5+n)%n],b=P[(i+5)%n],q=Math.abs(ang(Math.atan2(b[0]-p[0],b[2]-p[2])-Math.atan2(p[0]-a[0],p[2]-a[2])))/5;return Math.min(TOP,Math.sqrt(SIDE/Math.max(q,1e-3)))});
 STOPS=(K.arrets??[]).map(([x,y,t])=>{let b=0,m=1e9;P.forEach((p,i)=>{const q=(p[0]-x)**2+(p[2]+y)**2;if(q<m){m=q;b=i}});return{s:b,t}}).sort((a,b)=>a.s-b.s)}
// ---------- What it looks like ----------
const halo=()=>{const k=document.createElement('canvas');k.width=k.height=64;const p=k.getContext('2d'),g=p.createRadialGradient(32,32,1,32,32,31);g.addColorStop(0,'rgba(255,246,220,1)');g.addColorStop(.25,'rgba(255,226,170,.45)');g.addColorStop(1,'rgba(255,200,120,0)');p.fillStyle=g;p.fillRect(0,0,64,64);return new T.CanvasTexture(k)};
function build(){if(o)return;const A=W.A.bus;o=new T.Group;o.rotation.order='YXZ';near=W.single('bus','near','hall');far=W.single('bus','far');for(const g of[near,far])g.traverse(m=>{if(m.isMesh){m.castShadow=g===near;m.receiveShadow=true;m.userData.vif=true;if(/^Vitrage/.test(m.material.name))m.castShadow=false}});o.add(near,far);
 wheels=[[1.12,FRONT],[-1.12,FRONT],[1.16,BACK],[-1.17,BACK],[.76,BACK],[-.76,BACK]].map(([x,z])=>{const g=new T.Group,q=W.single('bus_roue','near'),f=W.single('bus_roue','far'),r=new T.Group;for(const k of[q,f])k.traverse(m=>{if(m.isMesh){m.castShadow=k===q;m.userData.vif=true}});r.add(q,f);if(x<0)r.rotation.y=Math.PI;const s=new T.Group;s.add(r);g.add(s);g.position.set(x,.61,-z);o.add(g);return{g,s,q,f,front:z>0}});
 // Headlights: a glow, and two long soft cones in the mist.
 const map=halo(),cone=new T.CylinderGeometry(.16,2.5,17,20,1,true).translate(0,-8.5,0).rotateX(Math.PI/2),mat=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{k:{value:1}},vertexShader:'varying float y;varying vec3 n,v;void main(){y=uv.y;vec4 p=modelViewMatrix*vec4(position,1.);v=-p.xyz;n=normalMatrix*normal;gl_Position=projectionMatrix*p;}',fragmentShader:'uniform float k;varying float y;varying vec3 n,v;void main(){float f=abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(vec3(1.,.90,.70)*pow(f,2.4)*y*y*.20*k*smoothstep(.6,3.,length(v)),1.);}'});
 beams=new T.Group;for(const x of[-.95,.95]){const m=new T.Mesh(cone,mat);m.position.set(x,1.52,-5.56);m.rotation.set(-.05,x*-.03,0,'YXZ');m.frustumCulled=false;m.renderOrder=5;beams.add(m)}for(const[x,y,z,q]of[[-.95,1.52,-5.6,1.5],[.95,1.52,-5.6,1.5],[-.86,3.64,-4.56,1.1],[.86,3.64,-4.56,1.1]]){const l=new T.Sprite(new T.SpriteMaterial({map,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:.75}));l.position.set(x,y,z);l.scale.setScalar(q);beams.add(l)}
 for(const x of[-1.2,1.2]){const l=new T.Sprite(new T.SpriteMaterial({map,color:0xff3018,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:.6}));l.position.set(x,.95,5.36);l.scale.setScalar(.7);l.userData.stop=1;beams.add(l)}o.add(beams);
 o.lit=phare;o.visible=false;scene.add(o);
 const q=A.col,f=new Float32Array(A.bin,q.p,q.n*9),g=new Float32Array(q.n*9);let r=0,lo=1e9,hi=-1e9;for(let i=0;i<f.length;i+=3){g[i]=f[i];g[i+1]=f[i+2];g[i+2]=-f[i+1];r=Math.max(r,Math.hypot(g[i],g[i+2]));lo=Math.min(lo,g[i+1]);hi=Math.max(hi,g[i+1])}shape={o:new Solid(g),r,lo,hi};
 e={o:shape.o,x:0,y:-900,z:0,c:1,s:0,k:1,r:shape.r,lo:-900,hi:-899,R:shape.r+1.5,n:'bus',wagon:1,bus:1,dx:0,dz:0};car=e.car={n:'bus',h:5.3,e,p:v3(),yaw:0,pitch:0,on:false,was:null};
 mark=document.createElement('div');mark.className='repz';mark.style.setProperty('--c','#ffb547');mark.innerHTML='<span><svg viewBox="0 0 24 24" width="19" height="19" fill="currentColor"><path d="M5 3h14a2 2 0 0 1 2 2v12a2 2 0 0 1-1 1.7V21h-3v-2H7v2H4v-2.300A2 2 0 0 1 3 17V5a2 2 0 0 1 2-2zm0 4v5h6V7zm8 0v5h6V7zM6.500 14.500a1.300 1.300 0 1 0 0 2.600 1.300 1.300 0 0 0 0-2.600zm11 0a1.300 1.300 0 1 0 0 2.600 1.300 1.300 0 0 0 0-2.600z"/></svg></span><i style="font-style:normal"></i>';$('ath').append(mark);
 plaque=document.createElement('div');plaque.id='ligne13';$('ath').append(plaque);const st=document.createElement('style');st.textContent='#ligne13{display:none;position:absolute;left:50%;top:78px;transform:translateX(-50%);padding:4px 12px;background:rgba(10,12,14,.72);border-left:3px solid #ffb547;color:#ffe2ae;font-weight:800;font-size:13px;letter-spacing:.05em;white-space:nowrap}#ligne13 b{color:#fff}body.tel #ligne13{font-size:10px;top:52px}body.achat #ligne13{display:none!important}';document.head.append(st)}
let plaque=null;
// ---------- It moves ----------
/** The stop it is standing at, or the next one ahead. */
const ahead=()=>STOPS[B.at%STOPS.length];
const left=()=>{const q=ahead();return q?((q.s-B.s)%L+L)%L:1e9};
function pose(first){at(B.s+FRONT,u);at(B.s+BACK,w);const x=u.x-w.x,z=u.z-w.z,l=Math.hypot(x,z)||1,yaw=Math.atan2(-x,-z),q=car.was??={},n=first||!car.on;const k=-BACK/l,X=w.x+x*k,Z=w.z+z*k,Y=w.y+(u.y-w.y)*k;q.x=n?X:car.p.x;q.y=n?Y:car.p.y;q.z=n?Z:car.p.z;q.yaw=n?yaw:car.yaw;car.p.set(X,Y,Z);car.yaw=yaw;car.pitch=Math.atan2(u.y-w.y,l);car.on=true;at(B.s+FRONT+2.5,t0);car.steer=clamp(ang(Math.atan2(-(t0.x-u.x),-(t0.z-u.z))-yaw),-.6,.6);
 e.x=X;e.y=Y;e.z=Z;e.c=Math.cos(yaw);e.s=Math.sin(yaw);e.lo=Y+shape.lo;e.hi=Y+shape.hi;e.dx=X-q.x;e.dz=Z-q.z}
/** Everything comes from one place on the road, one speed and one clock: two computers that agree on them see the same bus. */
function advance(d){if(B.wait>0){B.v=0;B.wait-=d;if(B.wait<=0){if(guest()){B.wait=.001;return}B.wait=0;leave()}return}
 let m=LIM[B.s|0]??TOP;for(let i=2;i<22;i+=3)m=Math.min(m,Math.sqrt(LIM[(B.s+i|0)%N]**2+2*BRAKE*i));const g=left();m=Math.min(m,Math.sqrt(2*BRAKE*Math.max(0,g-.05))+.15);
 B.v+=clamp(m-B.v,-BRAKE*1.8*d,ACC*d);B.v=Math.max(.15,B.v);const s=Math.min(B.v*d,g);B.s=(B.s+s)%L;B.dist+=s;if(g-s<.03&&STOPS.length){B.s=ahead().s;if(guest())B.v=0;else stopHere()}}
function stopHere(){B.v=0;B.wait=WAIT;c.sound('bus_air',car.p,.8);if(aboard(body.start))say(ahead().t.toUpperCase(),2.2)}
function leave(){B.at=(B.at+1)%STOPS.length;c.sound('bus_klaxon',car.p,.9);c.sound('bus_air',car.p,.5,1.3)}
/** One small step, a hundred times a second when the player walks: nobody goes through a wall. */
function move(d){if(!B.on)return;advance(d);pose();if(lift)climb(d);if(car.was&&(e.dx||e.dz)){for(const a of AI.actors)if(a.alive&&!a.puppet&&a.state!=='saut'&&aboard(a,-.35)){const m=carry(e,a);if(!m)continue;a.x+=m.x;a.y+=m.y;a.z+=m.z;const y=car.yaw-car.was.yaw;a.yaw+=y;if(a.look!==undefined)a.look+=y;a.sol=undefined;a.path=null}c.bagage?.(p=>aboard(p)?carry(e,p):null,car.yaw-car.was.yaw)}
 free(d)}
/** Up the ladder behind: hand over hand, then on the roof. */
let lift=null;function climb(d){lift.t+=d;const k=Math.min(1,lift.t/.95),g=Math.max(0,(lift.t-.95)/.2);if(G.dead||c.mode!=='sol'){lift=null;return}if(lift.t>lift.n){lift.n+=.24;play('pas1',.35,1.2)}world(.64,(ROOF+.06)*k,-5.72+.95*Math.min(1,g),t0);c.stand(t0.x,t0.y,t0.z,car.yaw);if(g>=1)lift=null}
/** Carries a point standing on it to where it has gone. */
function carry(q,p){const c0=q.car,k=c0.was;if(!c0.on||!k)return null;const x=p.x-k.x,z=p.z-k.z,d=c0.yaw-k.yaw,a=Math.cos(d),n=Math.sin(d);return u.set(c0.p.x+x*a+z*n-p.x,c0.p.y-k.y,c0.p.z-x*n+z*a-p.z)}
/** A point of the world seen from the bus: x to its right, y up, z to the front. */
const local=(p,q)=>{const x=p.x-car.p.x,z=p.z-car.p.z,k=e.c,n=e.s;return q.set(x*k-z*n,p.y-car.p.y,-(x*n+z*k))},world=(x,y,z,q)=>q.set(car.p.x+x*e.c-z*e.s,car.p.y+y,car.p.z-x*e.s-z*e.c);
const l0=v3(),l1=v3(),l2=v3();
/** Is this point in the bus or on its roof? */
function aboard(p,dy=0){if(!car?.on)return false;const y=p.y-car.p.y+dy;if(Math.abs(p.x-car.p.x)>6||Math.abs(p.z-car.p.z)>6||y<-.2||y>4.6)return false;local(p,l0);return Math.abs(l0.x)<1.46&&l0.z>-5.35&&l0.z<5.05&&y>.25}
/** The player is never pushed into a wall: caught between the bus and something, he is put aside where there is room. */
function free(d){if(!e.dx&&!e.dz||G.dead||c.mode!=='sol'){wedge=0;return}local(body.start,l0);const y=body.start.y-.28-car.p.y;if(y>2.6||aboard(body.start)||Math.abs(l0.x)>1.75||l0.z<-5.6||l0.z>6.7){wedge=0;return}
 wedge+=d;if(wedge<.12)return;const s=l0.x<0?-1:1;for(const[x,z]of[[2.3*s,l0.z],[2.9*s,l0.z],[-2.3*s,l0.z],[2.6*s,l0.z-2],[-2.8*s,l0.z],[0,-7.2],[1,-8.5]]){world(x,0,z,t0);const g=W.under(t0.x,car.p.y+1.4,t0.z,3.5);if(Math.abs(g-car.p.y)>1.1)continue;const X=body.start.x,Y=body.start.y,Z=body.start.z,h=body.end.y-Y;body.start.set(t0.x,g+.33,t0.z);body.end.set(t0.x,g+.33+h,t0.z);let hit=false;W.touch(body,(n,q)=>{if(q>.05&&n.y<.6)hit=true});if(!hit){wedge=0;c.shake(.15);return}body.start.set(X,Y,Z);body.end.set(X,Y+h,Z)}}
// ---------- The dead: run over, thrown aside, or climbing in ----------
const LANES=[1.95,.52];
/** For somebody after a prey in the bus: the next point to walk to, or null when nothing special is needed. */
function way(a,t,dt){if(!B.on||!car.on||Math.abs(a.x-car.p.x)>26||Math.abs(a.z-car.p.z)>26)return null;const inT=aboard(t),inA=aboard(a);if(!inT&&!inA)return null;local(a,l1);local(t,l2);const run=B.v>.6,go=(x,z)=>{world(x,0,z,t0);return[t0.x,t0.z]};
 a.path=null;a.up=0;a.bord=1;
 if(inT&&l2.y>ROOF-.5){ // on the roof: by the ladder behind
  if(l1.y>ROOF-.6)return go(clamp(l2.x,-1.1,1.1),l2.z);if(inA){const n=DOORS.reduce((p,q)=>Math.abs(q-l1.z)<Math.abs(p-l1.z)?q:p);return Math.abs(l1.z-n)>.3&&l1.x<.75?go(.2,n):go(2.1,n)}
  if(l1.z<-5.2&&Math.abs(l1.x-.64)<.75){if(l1.z>-6.1){a.ech=Math.max(a.ech??0,l1.y)+dt*2.3;a.y=car.p.y+a.ech;a.sol=undefined;a.vy=0;if(a.ech>ROOF+.05){a.ech=0;world(.64,ROOF+.03,-4.7,t0);a.x=t0.x;a.y=t0.y;a.z=t0.z}return go(.64,-5.75)}return go(.64,-5.6)}a.ech=0;
  if(l1.z>-5.5&&Math.abs(l1.x)<2)return go(l1.x<0?-2.25:2.25,-6.6);return go(.64,l1.z>-5.8?-6.7:-5.75)}
 if(inA&&l1.y<ROOF-.6){ // inside: along the aisle, or out by a door
  if(inT)return l2.x>.6&&DOORS.some(z=>Math.abs(z-l2.z)<.6)&&Math.abs(l1.z-l2.z)>.5?go(.16,l2.z):Math.abs(l1.z-l2.z)<1.2?go(l2.x,l2.z):go(clamp(l1.x,-.1,.36)*.5+.08,l1.z+clamp(l2.z-l1.z,-1.5,1.5));
  const n=DOORS.reduce((p,q)=>Math.abs(q-l1.z)+Math.abs(q-l2.z)*.6<Math.abs(p-l1.z)+Math.abs(p-l2.z)*.6?q:p);return Math.abs(l1.z-n)>.28&&l1.x<.8?go(l1.x>.55?.3:.16,n):go(2.4,n)}
 if(inA)return go(0,-7);
 // outside: to a door, round the bus if it is on the other side
 const n=run?DOORS[1]:DOORS.reduce((p,q)=>Math.hypot(q-l1.z,1.8-l1.x)+.5*Math.abs(q-l2.z)<Math.hypot(p-l1.z,1.8-l1.x)+.5*Math.abs(p-l2.z)?q:p);
 if(l1.x>1.3){if(Math.abs(l1.z-n)<.34)return go(.1,n);if(l1.x<1.9||Math.abs(l1.z-n)<.5)return go(1.95,n+(run?.5:0));return go(LANES[0],n+(run?.8:0))}
 if(l1.z<-5.3)return go(2.5,-6.1);if(l1.z>5.1)return go(2.5,run?5.2:6.9);return l1.z<1||run?go(-2.4,-6.6):go(-2.4,7)}
/** What the bus does to those around it, once a picture. */
function crush(dt){if(guest())return;const run=B.v;for(const a of AI.actors){if(!a.alive||a.puppet||a.state==='saut'||Math.abs(a.x-car.p.x)>9||Math.abs(a.z-car.p.z)>9)continue;local(a,l1);if(l1.y>1||l1.y<-1.5)continue;const z=a.team==='z',x=Math.abs(l1.x),front=l1.z>4.6&&l1.z<6.9&&x<1.62*(1-Math.max(0,l1.z-5.3)*.3)+.3,under=x<1.3&&l1.z>-5.2&&l1.z<=4.6;
  if(run>1.6&&(front||under)){if(z&&!a.boss){a.vx=-e.s*run*1.6+e.c*(l1.x<0?-3:3);a.vz=-e.c*run*1.6-e.s*(l1.x<0?-3:3);for(let i=0;i<5;i++)c.puff(v3(a.x,a.y+R(.4,1.4),a.z),v3(R(-2,2),R(.5,3),R(-2,2)),.35,.6,0x5a1210);AI.damage(a,1e5,null);c.sound('pas1',a,1,.55);if(ride>0)c.shake(.05);continue}
   if(z&&(a.busT??0)<=0){a.busT=1.2;AI.damage(a,260,null);c.sound('pas1',a,1,.45)}const s=l1.x<0?-1:1;world(s*(front?2.1:1.9),0,l1.z-.2,t0);a.x+=(t0.x-a.x)*Math.min(1,dt*8);a.z+=(t0.z-a.z)*Math.min(1,dt*8)}
  if(a.busT>0)a.busT-=dt}}
// ---------- For the rest of the game ----------
function begin(){stop();if(!W.here?.K.arrets||!W.A.bus)return;measure();build();B.on=true;B.at=0;B.s=STOPS[0].s;B.v=0;B.wait=WAIT+25;B.dist=0;car.on=false;car.was=null;pose(true);if(!W.movers.includes(e))W.movers.push(e);o.visible=true;log('Un vieux bus attend au péage : il part tout seul, monte dedans')}
/** Its headlight waits in the scene, dark: a light that comes or goes makes every material be built again. */
const phare=new T.SpotLight(0xffe6bc,0,34,.52,.7,1.2);phare.visible=false;scene.add(phare,phare.target);
function lumiere(){phare.visible=!!(W.here?.K.arrets&&W.A.bus);phare.intensity=0}
function stop(){B.on=false;if(!o)return;const i=W.movers.indexOf(e);if(i>=0)W.movers.splice(i,1);car.on=false;o.visible=false;o.lit.intensity=0;mark.style.display=plaque.style.display='none';ride=0;lift=null}
function tick(dt){if(!B.on)return;ride=aboard(body.start)?1:0;crush(dt);
 // Somebody on the road in front: a long blow of the horn.
 if((honk-=dt)<0&&B.v>3){local(body.start,l0);if(l0.z>7&&l0.z<24&&Math.abs(l0.x)<2.6&&Math.abs(l0.y)<3){honk=5;c.sound('bus_klaxon',car.p,1.1)}}
 if((dust-=dt)<0){dust=B.v>1?.10:.32;if(c.camera.position.distanceTo(car.p)<60){world(-1.1,.45,-5.5,t0);c.puff(t0,v3(-e.s*-1.2,.35,e.c*1.2),.5,B.v>1?1.3:1.7,0x4c4a46);if(B.v>4)for(const x of[-1.2,1.2]){world(x,.1,-3,t0);c.puff(t0,v3(R(-.5,.5),.5,R(-.5,.5)),.55,1.2,0x6d675c)}}}}
/** Leaves at once. The host decides; the guest asks. */
function go(){if(!B.on||B.wait<1.2)return false;B.wait=.6;return true}
function offer(){if(!B.on||G.shop||lift)return null;local(body.start,l0);if(Math.abs(l0.x-.64)<1&&l0.z>-6.9&&l0.z<-5.3&&l0.y<1.3&&B.v<4)return{t:'Monter sur le toit du bus',f:()=>{lift={t:0,n:0}}};if(B.wait<=1.2)return null;if(!aboard(body.start)||l0.z<3||l0.x>1.2||l0.y>3)return null;const m=Math.ceil(B.wait);return{t:`Faire partir le bus · ${PRICE} $`+(G.cash<PRICE?` (il part tout seul dans ${m} s)`:` · prochain arrêt : ${STOPS[(B.at+1)%STOPS.length].t}`),f:()=>{if(G.cash<PRICE){tone(160,.2,.18);return}G.cash-=PRICE;tone(620,.12,.15);if(guest())c.net.send({k:'bus'});go();c.event('bus')}}}
let said='';function hud(){if(!B.on)return;const p=body.start,d=Math.hypot(car.p.x-p.x,car.p.z-p.z),q=ahead(),next=B.wait>0?STOPS[(B.at+1)%STOPS.length]:q;let ok=false;if(!ride&&!G.dead&&!G.shop&&!G.pin&&c.mode==='sol'&&d>7){const v=u.set(car.p.x,car.p.y+4.1,car.p.z).project(c.camera),out=v.z>1;if(out){v.x*=-1;v.y=-1}const X=clamp(out?v.x>0?92:23:v.x*50+50,23,92),Y=clamp(50-v.y*50,16,X<30||X>70?66:74);repere(mark,X,Y);const t=Math.round(d)+' m · '+(B.wait>0?`à l’arrêt ${Math.ceil(B.wait)} s`:`vers ${q.t}`),i=mark.lastChild;if(i.textContent!==t)i.textContent=t;ok=true}mark.style.display=ok?'block':'none';
 const t=ride&&!G.dead&&!G.shop?B.wait>0?`<b>${q.t}</b> · départ dans ${Math.ceil(B.wait)} s · prochain arrêt : ${next.t}`:`Prochain arrêt : <b>${next.t}</b> · ${Math.round(left()*B.long/L)} m`:'';if(t!==said){said=t;plaque.innerHTML=t;plaque.style.display=t?'block':'none'}}
function chart(mp,x,big,yaw){if(!B.on)return;mp.save();for(const q of STOPS){const p=P[q.s];mp.save();mp.translate(x(p[0]),x(p[2]));mp.scale(W.ic,W.ic);mp.rotate(big?0:-yaw);mp.fillStyle='#ffb547';mp.strokeStyle='#10161a';mp.lineWidth=1.5;mp.beginPath();mp.arc(0,0,big?6:4,0,7);mp.fill();mp.stroke();if(big){mp.font='800 15px Arial';mp.textAlign='center';mp.lineWidth=4;mp.strokeStyle='rgba(0,0,0,.75)';mp.fillStyle='#fff';mp.strokeText(q.t.toUpperCase(),0,-12);mp.fillText(q.t.toUpperCase(),0,-12)}mp.restore()}
 mp.translate(x(car.p.x),x(car.p.z));mp.scale(W.ic,W.ic);mp.rotate(-car.yaw);mp.fillStyle='#ffb547';mp.strokeStyle='#10161a';mp.lineWidth=2;const a=big?7:5.5,b=a*2.300;mp.beginPath();mp.moveTo(-a,b);mp.lineTo(-a,-b*.7);mp.lineTo(0,-b*1.25);mp.lineTo(a,-b*.7);mp.lineTo(a,b);mp.closePath();mp.fill();mp.stroke();mp.restore()}
let spin=0,sway=0;function draw(dt){if(!o)return;o.visible=B.on;if(!B.on)return;const d=c.camera.position.distanceTo(car.p);near.visible=d<48;far.visible=!near.visible;seen+=dt;spin+=B.v*dt/.613;sway+=(car.steer*B.v*.012-sway)*Math.min(1,dt*3);const j=B.v>.3?.006*Math.sin(seen*17)*Math.min(1,B.v/4):.0025*Math.sin(seen*46);
 o.position.copy(car.p);o.position.y+=j;o.rotation.set(car.pitch,car.yaw,sway+j*.4);for(const q of wheels){q.q.visible=near.visible;q.f.visible=!near.visible;q.s.rotation.x=-spin;q.g.rotation.y=q.front?car.steer*.9:0}
 for(const l of beams.children)if(l.userData.stop)l.material.opacity=B.wait>0||B.v<LIM[B.s|0]-2?.95:.4;o.updateMatrixWorld();phare.position.set(0,1.7,-6.6).applyMatrix4(o.matrixWorld);phare.target.position.set(0,-.4,-20).applyMatrix4(o.matrixWorld);phare.target.updateMatrixWorld();phare.intensity=d<70?70:0;beams.visible=d<120;
 sing(dt)}
// ---------- Its engine ----------
let src=null,gain=null,out=null,S=null,ac=null;function listen(a,q,s){ac=a;out=q;S=s;if(!B.on){if(gain)gain.gain.setTargetAtTime(0,a.currentTime,.2);return}if(!src&&s.bus_moteur){src=a.createBufferSource();gain=a.createGain();src.buffer=s.bus_moteur;src.loop=true;src.loopStart=.06;src.loopEnd=s.bus_moteur.duration-.08;gain.gain.value=0;src.connect(gain).connect(q);src.start()}}
function sing(){if(!gain||!ac)return;const d=c.camera.position.distanceTo(car.p),v=ride?.42:.75/(1+(d/9)**1.7);gain.gain.setTargetAtTime(v*(.65+.35*Math.min(1,B.v/5)),ac.currentTime,.15);src.playbackRate.setTargetAtTime(.85+B.v*.085+(B.v%2.7)*.05,ac.currentTime,.25)}
/** For the network: where on the road (centimetres), speed, seconds left at the stop, next stop. */
const state=()=>B.on?[Math.round(B.s*100),Math.round(B.v*100),Math.round(B.wait*10),B.at]:null;
/** The guest's bus follows the host's: gently when it is close, at once when it is far. */
function mirror(a){if(!a||!B.on)return;const[s,v,q,n]=[a[0]/100,a[1]/100,a[2]/10,a[3]];let d=((s-B.s)%L+L*1.5)%L-L/2;if(Math.abs(d)>6){B.s=s;B.v=v;car.on=false}else{B.s=(B.s+d*.12+L)%L;B.v+=(v-B.v)*.3}B.at=n;if(q>0&&B.wait<=0&&Math.abs(d)<1.5){B.s=s;stopHere();B.wait=q}else if(q>0)B.wait+=(q-B.wait)*.5;else if(B.wait>0){B.wait=0;c.sound('bus_klaxon',car.p,.9);c.sound('bus_air',car.p,.5,1.3)}}
return{lumiere,B,begin,stop,tick,move,carry,draw,hud,chart,offer,state,mirror,go,way,aboard,local,world,listen,get car(){return car},get stops(){return STOPS},get long(){return B.long},get road(){return P}}}
