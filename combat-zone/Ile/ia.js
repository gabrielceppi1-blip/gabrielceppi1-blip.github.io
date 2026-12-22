// The heads of the others: ways through the island, eyes, fights, loot, parachutes. Shared by all the modes.
import * as T from 'three';
import {v3,json} from './monde.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
const NAMES='Karnak,Sombra93,LeRenard,Vortex,Mistral,Nox,Tonio13,Rafale,Zephyr,Grizzly,Kobalt,Spectre,Milo,Corbac,Faucon7,Bastos,Orage,Titan,Lynx,Ramsès,Kenzo,Falco,Bruma,Sirocco,Delta9,Yoru,Barjo,Condor,Malik,Onyx,Pirate,Ragnar,Silex,Turbo,Viking,Wolf,Xeno,Zinedoux,Akira,Brutus,Cobra,Dragan,Ember,Foudre,Gringo,Hydra,Ivan,Jaguar,Kraken,Loco,Mamba,Neron,Ozone,Python,Quartz,Rocco,Samouraï,Tonnerre,Ulysse,Vega,Wasabi'.split(',');
export function brains(c){
const{W,PP,scene,phone,body,DAMAGE}=c,PL=W.PL,actors=[],S={skill:1,pace:1};
// ---------- Ways: squares of 2 m ----------
let N=448,CS=2,O=448,isle=null,main=null;const wall=new Uint8Array(N*N),ix=(x,z)=>clamp(Math.floor((z+O)/CS),0,N-1)*N+clamp(Math.floor((x+O)/CS),0,N-1),X=i=>((i%N)+.5)*CS-O,Z=i=>((i/N|0)+.5)*CS-O;
for(let i=0;i<N*N;i++){const x=X(i),z=Z(i);if(W.terrain(x,z)<-.7&&W.floor(x,z,9)<.5)wall[i]=1}
for(const e of W.solids){if(/^(quai|heliport|perron|pile|cargo|navire|cone|chalutier|balise|buisson|carton|sac|jerrican|pneu)/.test(e.n))continue;const b=e.b,m=/^(sapin|arbre|poteau|lampadaire)/.test(e.n)?.5:.75,r=e.r+1.5;for(let x=e.x-r;x<=e.x+r;x+=1)for(let z=e.z-r;z<=e.z+r;z+=1){const a=x-e.x,q=z-e.z,lx=(a*e.c-q*e.s)/e.k,lz=(a*e.s+q*e.c)/e.k;if(lx<b.min.x-m||lx>b.max.x+m||lz<b.min.z-m||lz>b.max.z+m)continue;const g=W.floor(x,z,e.y+1);if(e.hi>g+.55&&e.lo<g+1.5)wall[ix(x,z)]=1}}
const free=i=>i>=0&&i<N*N&&!wall[i];
function nearFree(x,z){const i=ix(x,z);if(!wall[i])return i;for(let r=1;r<(main?24:9);r++)for(let a=-r;a<=r;a++)for(const b of Math.abs(a)===r?Array.from({length:2*r+1},(_,k)=>k-r):[-r,r]){const j=i+a*N+b;if(free(j))return j}return-1}
/** A small map (or null: the island): where one can walk, houses included, tried with the size of a man. */
function survey(m){if(!m){if(isle){N=448;CS=2;O=448;wall.set(isle);main=null}return}isle??=wall.slice();CS=.7;N=160;O=56;wall.fill(1);const q=body.clone();q.radius=.29;for(let i=0;i<N*N;i++){const x=X(i),z=Z(i);if(m.edge(x,z)>-.6)continue;const t=W.terrain(x,z),g=W.under(x,t+1.45,z,2.2);if(g>t+.48||g<.2)continue;q.start.set(x,g+.62,z);q.end.set(x,g+1.4,z);if(!W.touch(q))wall[i]=0}
 // Only the largest piece counts: nobody is born in a closed yard.
 main=new Int32Array(N*N).fill(-1);let best=-1,most=0;for(let i=0;i<N*N;i++){if(wall[i]||main[i]>=0)continue;const L=[i];main[i]=i;for(let k=0;k<L.length;k++)for(const o of[1,-1,N,-N]){const j=L[k]+o;if(free(j)&&main[j]<0){main[j]=i;L.push(j)}}if(L.length>most){most=L.length;best=i}}for(let i=0;i<N*N;i++)main[i]=main[i]===best?1:0;return most}
const linked=i=>!main||main[i]===1;
const gs=new Float32Array(N*N),from=new Int32Array(N*N),mark=new Uint32Array(N*N),shut=new Uint32Array(N*N);let gen=0;const hk=[],hv=[];
const hpush=(k,v)=>{let i=hk.length;hk.push(k);hv.push(v);while(i){const p=(i-1)>>1;if(hk[p]<=k)break;hk[i]=hk[p];hv[i]=hv[p];i=p}hk[i]=k;hv[i]=v},hpop=()=>{const r=hv[0],k=hk.pop(),v=hv.pop();if(hk.length){let i=0;for(;;){let a=2*i+1;if(a>=hk.length)break;if(a+1<hk.length&&hk[a+1]<hk[a])a++;if(hk[a]>=k)break;hk[i]=hk[a];hv[i]=hv[a];i=a}hk[i]=k;hv[i]=v}return r};
const line=(a,b)=>{const x0=a%N,y0=a/N|0,x1=b%N,y1=b/N|0,n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0))*2;for(let i=1;i<n;i++)if(wall[Math.round(y0+(y1-y0)*i/n)*N+Math.round(x0+(x1-x0)*i/n)])return false;return true};
/** The way from one place to another: a list of points, or null. */
function way(x0,z0,x1,z1,most=14000){const s=nearFree(x0,z0),e=nearFree(x1,z1);if(s<0||e<0)return null;if(line(s,e))return[[x1,z1]];gen++;hk.length=hv.length=0;const ex=e%N,ey=e/N|0,h=i=>{const a=Math.abs(i%N-ex),b=Math.abs((i/N|0)-ey);return(Math.max(a,b)+.41*Math.min(a,b))*1.12};gs[s]=0;mark[s]=gen;from[s]=-1;hpush(h(s),s);let n=0,best=s,bh=1e9;
  while(hk.length&&n++<most){const i=hpop();if(shut[i]===gen)continue;shut[i]=gen;if(i===e){best=e;break}const q=h(i);if(q<bh){bh=q;best=i}for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){if(!a&&!b)continue;const j=i+a*N+b;if(!free(j)||a&&b&&(wall[i+a*N]||wall[i+b]))continue;const g=gs[i]+(a&&b?1.414:1);if(mark[j]===gen&&g>=gs[j])continue;mark[j]=gen;gs[j]=g;from[j]=i;hpush(g+h(j),j)}}
  const P=[];for(let i=best;i>=0;i=from[i])P.push(i);P.reverse();const o=[];let k=0;while(k<P.length-1){let j=Math.min(P.length-1,k+22);while(j>k+1&&!line(P[k],P[j]))j--;o.push([X(P[j]),Z(P[j])]);k=j}if(best===e)o.push([x1,z1]);return o}
// ---------- Doors: where one goes in ----------
const DOORS=json('portes.json'),HOMES=[];for(const k in DOORS)(PL.inst[k]??[]).forEach(m=>{const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a),at=(x,y)=>[m[0]+x*co-y*s,-(m[1]+x*s+y*co)];const L=DOORS[k].slice(0,3).map(([x,y,f])=>{const d={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[f];return{o:at(x+d[0]*1.8,y+d[1]*1.8),i:at(x-d[0]*2.2,y-d[1]*2.2)}}).filter(d=>free(ix(...d.o)));if(L.length)HOMES.push({k,x:m[0],z:-m[1],y:m[2],doors:L})});
// ---------- Eyes ----------
const q0=v3(),q1=v3();const sight=(a,b)=>{q0.set(a.x,a.y+(a.eye??1.55),a.z);q1.set(b.x,b.y+(b.eye??1.45)*.86,b.z);return W.sight(q0,q1)};
// ---------- One more ----------
let id=0;function add(kind,o){const a=PP.make(kind,{id:++id,hp:100,armor:0,team:id,name:'',gun:null,arm:null,state:'libre',path:null,pi:0,goal:null,target:null,seen:0,react:0,burst:0,shotT:0,hold:0,vx:0,vz:0,vy:0,v:0,look:R(-3,3),eye:1.55,wake:Math.random()*.4,strafe:1,strafeT:0,ammo:30,alive:true,dead:0,last:null,noise:0,visited:new Set,...o});a.sol=a.y;PP.play(a,o.clip0??'repos');actors.push(a);return a}
const player={player:true,x:0,y:0,z:0,team:0,alive:false,eye:1.6,noise:0,vx:0,vz:0};
const cap=body.clone();cap.radius=.27;
function place(a,dt,near){ // feet on the ground, out of the walls
  if(near){cap.start.set(a.x,a.y+.42,a.z);cap.end.set(a.x,a.y+1.35*Math.min(1.3,a.size),a.z);W.touch(cap,(n,d)=>{if(n.y<.5){a.x+=n.x*d;a.z+=n.z*d;a.bumped=1}})}
  const g=near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1);if(a.y>g+.5){a.vy=(a.vy??0)-16*dt;a.y=Math.max(g,a.y+a.vy*dt)}else{a.vy=0;a.y+=(g-a.y)*Math.min(1,dt*14)}a.sol=g}
/** Goes towards a point at a speed; true when there. */
function go(a,x,z,v,dt,stop=.7){const dx=x-a.x,dz=z-a.z,l=Math.hypot(dx,dz);if(l<stop){a.wx=a.wz=0;return true}a.wx=dx/l*v;a.wz=dz/l*v;return false}
function follow(a,v,dt){if(!a.path)return true;while(a.pi<a.path.length){const p=a.path[a.pi];if(!go(a,p[0],p[1],v,dt,a.pi===a.path.length-1?.6:1.3))return false;a.pi++}a.path=null;return true}
const asks=[];function travel(a,x,z){a.path=null;a.want=[x,z];if(!a.asked){a.asked=true;asks.push(a)}}
function solve(n){while(n-->0&&asks.length){const a=asks.shift();a.asked=false;if(!a.alive||!a.want)continue;a.path=way(a.x,a.z,...a.want)??[a.want];a.pi=0;a.want=null;a.stuck=0}}
const SPEED={vise:0,marche:1.45,recule:1.45,gauche:1.45,droite:1.45,court:2.9,sprint:3.6,courtg:2.9,courtd:2.9};
/** The right movement of the legs for where one goes and looks. */
function legs(a){const v=a.v;if(a.reload>0&&v<.6){PP.play(a,'recharge',1);return}if(v<.35){PP.play(a,a.low?'accroupi':a.target||a.state==='combat'?'vise':'repos');return}const d=ang(Math.atan2(-a.vx,-a.vz)-a.yaw),k=Math.abs(d);let q;if(v>4.6&&k<.6)q='sprint';else if(k<.75)q=v>2.2?'court':'marche';else if(k>2.3)q='recule';else q=v>2.2?(d>0?'courtg':'courtd'):(d>0?'gauche':'droite');PP.play(a,q,clamp(v/SPEED[q],.6,1.9))}
// ---------- Fire ----------
const mz=v3(),mt=v3();
const br=new T.Ray;
function fire(a,t,quiet){const arm=a.arm,d=Math.hypot(t.x-a.x,t.z-a.z),run=Math.hypot(t.vx??0,t.vz??0);a.ammo--;a.shotT=arm.wait*(arm.bolt?1.15:1.12);a.noise=1.6;const far=arm.scope?190:95,p=clamp((arm.scope?.62:.40)*S.skill*(a.sure??1)*(1-d/far*.72)*(run>4?.62:run>1?.82:1)*(a.v>2?.6:1)*(t.eye<1.2?.8:1),.03,.8),_=0;let hit=Math.random()<p;
  const near=Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z)<230;if(near&&!a.hidden){const y=a.yaw;mz.set(a.x-Math.sin(y)*.95-Math.cos(y)*-.12,a.y+(a.low?.95:1.42),a.z-Math.cos(y)*.95+Math.sin(y)*-.12);const m=hit?.12:R(.35,1.3);mt.set(t.x+R(-m,m),t.y+(t.eye??1.5)*.8+R(-m,m)*.7,t.z+R(-m,m));
    // The bullet is a real one: it starts at the shoulder and stops at the first wall, container or car on its way.
    br.origin.set(a.x,a.y+(a.low?.95:1.45),a.z);br.direction.copy(mt).sub(br.origin);const D=br.direction.length();br.direction.divideScalar(D||1);const w=W.shot(br,hit?D:Math.min(260,D+120));if(w&&w.distance<D-(t.ride?3.6:.35))hit=false;mt.copy(br.origin).addScaledVector(br.direction,w?w.distance:hit?D:Math.min(260,D+120));if(w&&!w.wet&&w.distance<120)c.spark?.(mt,w);if(!w||w.distance>1)c.tracer(mz,mt,arm.cal);c.sound(arm.snd,mz,.8);if(t.player&&!hit)c.whiz(a)}
  else if(hit&&!sight(a,t))hit=false;
  if(!hit)return;const dm=(arm.shot?DAMAGE[arm.n]*5*Math.max(.12,1-d/24):DAMAGE[arm.n])*(1+.12*(a.lv??0))*(Math.random()<.1?1.7:1);if(t.player){c.hurt(dm*.5,a);a.sure=Math.min(1.25,(a.sure??1)+.03)}else damage(t,dm*(S.arene?(a.ally?.88:t.ally?.60:.72):t.ally?.4:a.ally?.9:.62*Math.max(S.pace,Math.hypot(a.x-body.start.x,a.z-body.start.z)<60?.45:0)),a)}
function damage(a,d,by,head){if(!a.alive)return false;const s=Math.min(a.armor,d);a.armor-=s;a.hp-=d-s;a.flash=1;a.hurt=2;if(by&&!a.target&&by.alive!==false){a.last={x:by.x,z:by.z,t:4};a.look=Math.atan2(a.x-by.x,a.z-by.z);a.alarm=by}if(a.hp<=0){kill(a,by,head);return true}return false}
function kill(a,by,head){a.alive=false;a.killer=by;a.dead=0;a.hp=0;a.path=null;a.target=null;a.pitch=0;const z=/z_/.test(a.clip)||a.team==='z';if(z)PP.play(a,Math.random()<.5?'z_mort1':'z_mort2',1,true);else PP.play(a,pick(['mort1','mort2','mort3']),1.15,true);a.mix=1;c.fallen?.(a,by,head)}
// ---------- Fights ----------
const rival=(a,b)=>b.alive&&b.team!==a.team&&!b.hidden&&b.state!=='saut';
function watch(a){let best=null,bd=1e9;const L=S.list;for(const b of L){if(b===a||!rival(a,b))continue;const dx=b.x-a.x,dz=b.z-a.z,d=Math.hypot(dx,dz),range=((a.arm?.scope?135:78)+(b.noise>0?45:0))*(b.player||b.ally||a.ally?1:.75*S.pace);if(d>range)continue;const k=Math.abs(ang(Math.atan2(-dx,-dz)-a.yaw));if(k>1.15&&d>9&&b!==a.alarm&&!(b.noise>0&&d<55))continue;const s=d*(b===a.target?.7:1)*(b===a.alarm?.5:1);if(s<bd){bd=s;best=b}}
  a.alarm=null;if(best&&!sight(a,best))best=null;if(best){if(a.target!==best){a.react=R(.28,.75)/S.skill+(bd>45?.25:0);a.burst=0}a.target=best;a.last={x:best.x,z:best.z,t:7};a.seen=1}else if(a.target){a.target=null}}
function hide(a,t){for(let i=0;i<14;i++){const g=R(0,6.28),d=R(4,15),x=a.x+Math.cos(g)*d,z=a.z+Math.sin(g)*d,j=ix(x,z);if(wall[j])continue;const p={x,y:W.floor(x,z,a.y+2),z,eye:1.4};if(!sight(p,t))return[x,z]}return null}
function fight(a,dt){const t=a.target,dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz);a.look=Math.atan2(-dx,-dz);a.aimp=clamp(Math.atan2(t.y+(t.eye??1.5)*.8-a.y-1.42,d),-.7,.7);a.react-=dt;
  if((a.hp<42||a.reload>0&&d>14)&&!a.fled&&Math.random()<dt*2.2){const h=hide(a,t);a.fled=5;if(h){a.state='abri';a.path=way(a.x,a.z,...h,1500)??[h];a.pi=0;return}}
  a.strafeT-=dt;if(a.strafeT<0){a.strafeT=R(.6,1.7);a.strafe=pick([-1,1,-1,1,0]);a.low=!phone||d>8?Math.random()<(d>25?.45:.15):false;if(a.arm.scope)a.strafe*=Math.random()<.5?1:0}
  const near=a.arm.scope&&(!a.ally||S.arene)?28:a.push??9,far=a.arm.scope?95:34,f=d<near?-.7:d>far?1:a.brave>.6&&d>14?.6:0,v=a.low?0:3.1,ux=dx/d,uz=dz/d;a.wx=(ux*f-uz*a.strafe)*v;a.wz=(uz*f+ux*a.strafe)*v;if(a.ally&&!S.arene){const X=player.x-a.x,Z=player.z-a.z,D=Math.hypot(X,Z);if(D>13){a.wx=X/D*4.6;a.wz=Z/D*4.6}else if(d>16){a.wx*=.25;a.wz*=.25}}const j=ix(a.x+a.wx*.8,a.z+a.wz*.8);if(wall[j]&&!a.inside){a.strafe*=-1;a.wx=a.wz=0}
  if(a.react<=0&&a.reload<=0&&Math.abs(ang(a.yaw-a.look))<.25){a.shotT-=dt;a.hold-=dt;if(a.hold<=0&&a.shotT<=0){if(a.burst<=0)a.burst=a.arm.bolt?1:d<13?9:3+(Math.random()*4|0);fire(a,t);if(--a.burst<=0)a.hold=a.arm.bolt?.5:R(.22,.7)*(1+d/70);if(a.ammo<=0){a.reload=a.arm.load*1.25;a.ammo=a.arm.size}}}}
// ---------- Battle Royale ----------
function home(a){const z=c.zone(),t=z.next??z.zone;let best=null,b=1e9;for(let i=0;i<26;i++){const h=pick(HOMES);if(a.visited.has(h)||Math.hypot(h.x-t.x,h.z-t.z)>t.r-6)continue;const d=Math.hypot(h.x-a.x,h.z-a.z)+R(0,60);if(d<b){b=d;best=h}}return best}
function wander(a){const z=c.zone(),t=z.next??z.zone,r=Math.max(2,t.r*.75);for(let i=0;i<20;i++){const g=R(0,6.28),d=Math.sqrt(Math.random())*r,x=t.x+Math.cos(g)*d,q=t.z+Math.sin(g)*d;if(free(ix(x,q))){travel(a,x,q);return}}travel(a,t.x,t.z)}
function live(a,dt){const z=c.zone();a.fled=Math.max(0,(a.fled??0)-dt);if(a.reload>0)a.reload-=dt;
  if(a.target&&a.target.alive&&a.arm){if(a.state!=='abri'){a.state='combat';fight(a,dt);return}}
  if(a.state==='abri'){a.low=false;if(follow(a,5.2,dt)){a.wx=a.wz=0;a.low=true;a.heal=(a.heal??0)+dt;if(a.last)a.look=Math.atan2(a.x-a.last.x,a.z-a.last.z);if(a.heal>3.2){a.heal=0;a.hp=Math.min(100,a.hp+55);a.armor=Math.min(100,a.armor+50);a.state='libre'}}return}
  a.low=false;a.aimp=0;if(a.state==='combat')a.state='libre';
  if(a.last&&(!a.ally||S.arene)){a.last.t-=dt;if(a.last.t<=0||a.brave<.35)a.last=null;else{if(!a.path&&!a.asked)travel(a,a.last.x,a.last.z);if(follow(a,3.4,dt)&&a.path===null&&!a.asked){a.look+=dt*1.6;a.wx=a.wz=0}else a.look=Math.atan2(-a.wx,-a.wz);return}}
  if(S.arene){S.arene(a,dt);return}if(a.ally){ally(a,dt);return}
  // The zone comes first.
  const zn=z.next??z.zone,out=Math.hypot(a.x-zn.x,a.z-zn.z)-zn.r;if(out>0&&!a.inside&&a.state!=='fuite'&&(z.closing||z.left<out/4.6+a.wary)){a.state='fuite';a.goal=null;wander(a)}
  if(a.state==='fuite'){if(follow(a,5.4,dt)&&!a.asked){a.state='libre'}else a.look=Math.atan2(-a.wx,-a.wz);return}
  if(a.state==='pause'){a.wx=a.wz=0;a.hold-=dt;a.look+=Math.sin(a.t*6+a.id)*dt*.9;if(a.hold<=0){if(a.inside){a.state='sortir'}else a.state='libre'}return}
  if(a.state==='entrer'){a.look=Math.atan2(-a.wx,-a.wz);if(go(a,...a.door.i,2.6,dt,.6)||(a.tryT-=dt)<0){a.state='pause';a.hold=R(2.2,5);a.inside=true;loot(a)}return}
  if(a.state==='sortir'){a.look=Math.atan2(-a.wx,-a.wz);if(go(a,...a.door.o,2.8,dt,.7)||(a.tryT-=dt)<-6){a.state='libre';a.inside=false}return}
  if(a.state==='aller'){if(follow(a,4.9,dt)&&!a.asked){a.state='entrer';a.tryT=4}else a.look=Math.atan2(-a.wx,-a.wz);return}
  a.wx=a.wz=0;const h=z.phase<4?home(a):null;if(h&&Math.random()<.85){a.visited.add(h);a.door=h.doors.reduce((p,q)=>Math.hypot(q.o[0]-a.x,q.o[1]-a.z)<Math.hypot(p.o[0]-a.x,p.o[1]-a.z)?q:p);a.state='aller';travel(a,...a.door.o)}else{a.state='fuite';wander(a)}}
function loot(a){if(!a.arm||Math.random()<.4){const r=Math.random();arm(a,r<.28?0:r<.52?1:r<.62?2:r<.79?6:r<.89?7:r<.96?8:4);a.lv=Math.min(2,(a.lv??-1)+1)}a.armor=Math.min(100,a.armor+50);a.hp=Math.min(100,a.hp+30);c.picked?.(a)}
function arm(a,i){a.arm=c.ARMS[i];a.gun=a.arm.n;a.ammo=a.arm.size;a.reload=0}
/** A friend: stays near the player, looks everywhere, shoots the others. */
function ally(a,dt){const p=player,s=a.slot??0,g=p.yaw+Math.PI+[0,.9,-.9,1.7,-1.7][s%5]+(s>4?.4:0),r=2.6+s*.45,x=p.x+Math.sin(g+Math.PI)*r*-1,z=p.z+Math.cos(g+Math.PI)*r*-1,d=Math.hypot(p.x-a.x,p.z-a.z);if(d>95||Math.abs(p.y-a.y)>9&&d<14&&(a.lostT=(a.lostT??0)+dt)>9){a.lostT=0;const j=nearFree(p.x-Math.sin(p.yaw+Math.PI)*14,p.z-Math.cos(p.yaw+Math.PI)*14);if(j>=0){a.x=X(j);a.z=Z(j);a.y=W.floor(a.x,a.z,p.y+3)}return}
  a.rep=(a.rep??0)-dt;if(d>r+2.5&&a.rep<0){a.rep=.7;const j=ix(x,z);travel(a,...(wall[j]?[p.x,p.z]:[x,z]))}if(!follow(a,d>9?6.2:4.2,dt)){a.look=Math.atan2(-a.wx,-a.wz);return}a.wx=a.wz=0;if((a.lookT=(a.lookT??0)-dt)<0){a.lookT=R(1.2,3.5);a.look=p.yaw+R(-1.4,1.4)}}
// ---------- Jump from the plane ----------
function drop(a,x,y,z,tx,tz){Object.assign(a,{x,y,z,state:'saut',tx,tz,fallv:0,hidden:false,sol:undefined});a.open=W.floor(tx,tz,60)+R(42,62);PP.play(a,'voile',1,true)}
const chute=new T.InstancedMesh(c.canopy,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8}),60);chute.frustumCulled=false;chute.count=0;scene.add(chute);
function falling(a,dt){const g=W.floor(a.tx,a.tz,60),dx=a.tx-a.x,dz=a.tz-a.z,d=Math.hypot(dx,dz),veil=a.y<a.open;a.fallv+=((veil?-7.5:-42)-a.fallv)*Math.min(1,dt*(veil?1.8:.9));const v=Math.min(veil?11:34,d/Math.max(.6,(a.y-g)/-a.fallv));if(d>.2){a.x+=dx/d*Math.min(v*dt,d);a.z+=dz/d*Math.min(v*dt,d);a.yaw=Math.atan2(-dx,-dz)}a.y+=a.fallv*dt;a.veil=veil;if(a.y<=g+.05){a.y=a.sol=g;a.state='libre';a.veil=false;a.vy=0;PP.play(a,'vise');a.landed=true}}
// ---------- Every picture ----------
let turn=0;const alive=()=>actors.reduce((n,a)=>n+(a.alive&&!a.ally?1:0),0);
function tick(dt){turn++;Object.assign(player,c.me());S.list=player.alive?[player,...actors]:actors;player.noise=Math.max(0,player.noise-dt);solve(phone?1:2);const px=c.camera.position.x,pz=c.camera.position.z;
  for(let i=actors.length;i--;){const a=actors[i];if(!a)continue;if(!a.alive){a.dead+=dt;if(a.dead<3)PP.step(a,dt);if(a.dead>(c.mode==='survie'?7:22)){a.y-=dt*.4;a.sol=undefined;if(a.dead>(c.mode==='survie'?9:25))actors.splice(i,1)}continue}
    const d2=Math.hypot(a.x-px,a.z-pz),near=d2<(phone?55:90)||a.ally;let q=dt;if(!near){a.lag=(a.lag??0)+dt;if((turn+a.id)%4)continue;q=Math.min(.2,a.lag);a.lag=0}
    a.noise=Math.max(0,a.noise-q);if(a.state==='saut'){falling(a,q);PP.step(a,q);continue}if(a.brain){a.brain(a,q,near);PP.step(a,q);continue}
    if(a.state==='avion')continue;
    a.wake-=q;if(a.wake<=0){a.wake=d2<220?R(.22,.4):R(.7,1.1);if(a.arm)watch(a)}
    a.wx??=0;a.wz??=0;live(a,q);const k=Math.min(1,q*9);a.vx+=((a.wx||0)-a.vx)*k;a.vz+=((a.wz||0)-a.vz)*k;a.x+=a.vx*q;a.z+=a.vz*q;a.v=Math.hypot(a.vx,a.vz);
    if(near||(turn>>2)%2)place(a,q,near);if(a.path&&a.v>1){a.sx??=a.x;a.sz??=a.z;a.stuck=(a.stuck??0)+q;if(a.stuck>1.6){if(Math.hypot(a.x-a.sx,a.z-a.sz)<1.2){const e=a.path[a.path.length-1];const j=nearFree(a.x+R(-3,3),a.z+R(-3,3));if(j>=0&&!near){a.x=X(j);a.z=Z(j)}else if(j>=0)a.path.splice(a.pi,0,[X(j),Z(j)])}a.stuck=0;a.sx=a.x;a.sz=a.z}}
    a.yaw+=ang(a.look-a.yaw)*Math.min(1,q*(a.target?8:6));a.pitch+=((a.aimp??0)-a.pitch)*Math.min(1,q*8);a.eye=a.low?1.05:1.55;legs(a);PP.step(a,q)}
  near2()}
/** Nobody inside another. */
function near2(){for(let i=0;i<actors.length;i++){const a=actors[i];if(!a.alive||a.state==='saut'||a.state==='avion')continue;for(let j=i+1;j<actors.length;j++){const b=actors[j];if(!b.alive||b.state==='saut'||b.state==='avion')continue;const dx=b.x-a.x,dz=b.z-a.z,r=.36*(a.size+b.size);if(Math.abs(dx)>r||Math.abs(dz)>r||Math.abs(a.y-b.y)>1.5)continue;const d=Math.hypot(dx,dz)||.01;if(d<r){const k=(r-d)*.25/d;a.x-=dx*k;a.z-=dz*k;b.x+=dx*k;b.z+=dz*k}}
   if(player.alive){const dx=a.x-player.x,dz=a.z-player.z,d=Math.hypot(dx,dz),r=.3+.3*a.size;if(d<r&&d>.01&&Math.abs(a.y-player.y)<1.5){a.x+=dx/d*(r-d);a.z+=dz/d*(r-d)}}}return 0}
/** What a bullet of the player meets first: {a, d, head}. */
const oc=v3();function hit(ray,far=900,skip){let best=null;const o=ray.origin,d=ray.direction;for(const a of actors){if(!a.alive||a===skip||a.hidden||a.ally||a.state==='avion')continue;const s=a.size,low=a.low?.66:1,rad=.30*s+(phone?.06:0);oc.set(a.x-o.x,0,a.z-o.z);const t0=oc.x*d.x+oc.z*d.z,dl=d.x*d.x+d.z*d.z;const t=dl>1e-4?t0/dl:(a.y+1-o.y)/d.y;if(t<0||t>far+1)continue;const y=o.y+d.y*t-a.y,h=Math.hypot(o.x+d.x*t-a.x,o.z+d.z*t-a.z);const hy=1.68*s*low,H=y>hy-.17*s&&y<hy+.19*s&&h<.17*s+(phone?.03:0),B=y>.02&&y<hy-.1*s&&h<rad;if((H||B)&&(!best||t<best.d))best={a,d:Math.max(0,t-.25),head:H}}return best&&best.d<far?best:null}
const m4=new T.Matrix4,qq=new T.Quaternion,up=v3(0,1,0),one=v3(1,1,1);
function draw(cam,zoom){PP.draw(actors,cam,zoom);let n=0;for(const a of actors)if(a.veil&&n<60&&!a.hidden)chute.setMatrixAt(n++,m4.compose(q0.set(a.x,a.y+.2,a.z),qq.setFromAxisAngle(up,a.yaw),one));chute.count=n;chute.visible=n>0;if(n)chute.instanceMatrix.needsUpdate=true}
const clear=()=>{actors.length=0;asks.length=0;chute.count=0};
/** Fifty-nine people in the plane. */
function crowd(total,teams){clear();const names=NAMES.slice().sort(()=>Math.random()-.5);for(let i=0;i<total;i++){const a=add(pick(['soldat','soldat2','raid','soldat','soldat2']),{team:teams?1+((i+1)>>1):1+i,name:names[i%names.length],state:'avion',hidden:true,brave:Math.random(),wary:R(5,40),tint:[R(.85,1.12),R(.85,1.12),R(.85,1.1)]});const h=pick(HOMES);a.h0=h;a.jump=null}return actors}
/** They jump when the plane passes close to where they want to land. */
function plane(p,d){for(const a of actors){if(a.state!=='avion')continue;const h=a.h0;if(a.jump===null)a.jump=clamp((h.x*d.x+h.z*d.z)-R(20,70),-330,330);if(p.x*d.x+p.z*d.z>=a.jump){const t=pick(h.doors).o;drop(a,p.x+R(-2,2),p.y-3,p.z+R(-2,2),...t)}}}
/** Outside the zone, everybody suffers. */
let gasT=0;function gas(z,d,dt){gasT+=dt;if(gasT<1)return;gasT=0;for(const a of actors)if(a.alive&&a.state!=='avion'&&a.state!=='saut'&&!a.duel&&Math.hypot(a.x-z.x,a.z-z.z)>z.r+1){a.hp-=d;if(a.hp<=0)kill(a,null)}}
return{survey,linked,names:()=>NAMES.slice().sort(()=>Math.random()-.5),gas,actors,add,tick,draw,hit,damage,kill,way,nearFree,free,wall,ix,X,Z,sight,drop,crowd,plane,clear,alive,player,arm,place,go,follow,travel,fire,S,HOMES,legs,ang,watch,fight}}
