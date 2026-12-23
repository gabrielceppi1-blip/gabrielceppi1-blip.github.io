// The heads of the others: ways through the island, eyes, fights, loot, parachutes. Shared by all the modes.
import * as T from 'three';
import {v3,json} from './monde.js';
import {steps} from './pas.js';
import {flotte,nager,brasser} from './nage.js';
import {ILE,sentiers} from './iles.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
const NAMES='Karnak,Sombra93,LeRenard,Vortex,Mistral,Nox,Tonio13,Rafale,Zephyr,Grizzly,Kobalt,Spectre,Milo,Corbac,Faucon7,Bastos,Orage,Titan,Lynx,Ramsès,Kenzo,Falco,Bruma,Sirocco,Delta9,Yoru,Barjo,Condor,Malik,Onyx,Pirate,Ragnar,Silex,Turbo,Viking,Wolf,Xeno,Zinedoux,Akira,Brutus,Cobra,Dragan,Ember,Foudre,Gringo,Hydra,Ivan,Jaguar,Kraken,Loco,Mamba,Neron,Ozone,Python,Quartz,Rocco,Samouraï,Tonnerre,Ulysse,Vega,Wasabi'.split(',');
export function brains(c){
const{W,PP,scene,phone,body,DAMAGE}=c,PL=W.PL,actors=[],S={skill:1,pace:1},ST=steps(W,body);
// ---------- Ways: squares of 2 m ----------
let N=448,CS=2,O=448,isle=null,main=null,whole=null,barre=null;const pain=new Uint8Array(N*N),bar=new Uint8Array(N*N),wall=new Uint8Array(N*N),ix=(x,z)=>clamp(Math.floor((z+O)/CS),0,N-1)*N+clamp(Math.floor((x+O)/CS),0,N-1),X=i=>((i%N)+.5)*CS-O,Z=i=>((i/N|0)+.5)*CS-O;
for(let i=0;i<N*N;i++){const x=X(i),z=Z(i);if(W.terrain(x,z)<-.7&&W.floor(x,z,200)<.5)wall[i]=1;/* the cliffs of the second map */else if(ILE===2&&Math.hypot(W.terrain(x+1,z)-W.terrain(x-1,z),W.terrain(x,z+1)-W.terrain(x,z-1))>2.5&&W.floor(x,z,200)<W.terrain(x,z)+.3)wall[i]=1}
for(const e of W.solids){if(/^(digue|viaduc|halle_peage|grue_quai|jetee|tuyaux_haut|pylone|mat_tyro|quai|heliport|perron|pile|cargo|navire|cone|chalutier|balise|buisson|carton|sac|jerrican|pneu)/.test(e.n))continue;const b=e.b,m=/^(sapin|arbre|poteau|lampadaire)/.test(e.n)?.5:.75,r=e.r+1.5;for(let x=e.x-r;x<=e.x+r;x+=1)for(let z=e.z-r;z<=e.z+r;z+=1){const a=x-e.x,q=z-e.z,lx=(a*e.c-q*e.s)/e.k,lz=(a*e.s+q*e.c)/e.k;if(lx<b.min.x-m||lx>b.max.x+m||lz<b.min.z-m||lz>b.max.z+m)continue;const g=W.floor(x,z,e.y+1);if(e.hi>g+.55&&e.lo<g+1.5)wall[ix(x,z)]=1}}
const barIle=(()=>{const L=new Uint8Array(N*N),y=(x,z)=>W.floor(x,z,W.terrain(x,z)+1.5),v=(x,z,h)=>({x,y:y(x,z)+h,z});for(let i=0;i<N*N-N;i++){if(wall[i])continue;const x=X(i),z=Z(i);for(const[o,b]of[[1,1],[N,2]]){const j=i+o;if(wall[j])continue;const p=X(j),q=Z(j);if(Math.abs(y(x,z)-y(p,q))<1.2&&!W.sight(v(x,z,.75),v(p,q,.75))&&!W.sight(v(x,z,1.35),v(p,q,1.35)))L[i]|=b}}return L})();bar.set(barIle);
if(ILE===2){main=whole=sentiers(W,body,wall,bar,N,X,Z,ix);barre=bar.slice()}
/** From one place to its neighbour (o: ±1, ±N, or both for a corner): nothing in between. */
const pass1=(i,o)=>o===1?!(bar[i]&1):o===-1?!(bar[i-1]&1):o===N?!(bar[i]&2):!(bar[i-N]&2),pass=(i,p,q=0)=>!q?pass1(i,p):!p?pass1(i,q):!wall[i+p]&&!wall[i+q]&&pass1(i,p)&&pass1(i+p,q)&&pass1(i,q)&&pass1(i+q,p);
const free=i=>i>=0&&i<N*N&&!wall[i];
function nearFree(x,z){const i=ix(x,z);if(!wall[i])return i;for(let r=1;r<(main?24:9);r++)for(let a=-r;a<=r;a++)for(const b of Math.abs(a)===r?Array.from({length:2*r+1},(_,k)=>k-r):[-r,r]){const j=i+a*N+b;if(free(j))return j}return-1}
/** A small map (or null: the island): where one can walk, houses included, tried with the size of a man. */
function survey(m){pain.fill(0);bar.fill(0);if(!m){if(isle){N=448;CS=2;O=448;wall.set(isle);main=whole}bar.set(barre??barIle);return}isle??=wall.slice();CS=.7;if(m.K.zom){N=448;O=156.8}else{N=160;O=56}wall.fill(1);const q=body.clone();q.radius=.29;for(let i=0;i<N*N;i++){const x=X(i),z=Z(i);if(m.edge(x,z)>-.6)continue;const t=W.terrain(x,z),g=W.under(x,t+1.45,z,2.2);if(g>t+.48||g<.2)continue;q.start.set(x,g+.62,z);q.end.set(x,g+1.4,z);if(!W.touch(q))wall[i]=0}
 // A thin wall can stand between two places: it is remembered on the edge they share.
 for(let i=0;i<N*N;i++){if(wall[i])continue;for(const[o,b]of[[1,1],[N,2]]){const j=i+o;if(!free(j))continue;const x=(X(i)+X(j))/2,z=(Z(i)+Z(j))/2,g=W.under(x,W.terrain(x,z)+1.45,z,2.2);q.start.set(x,g+.62,z);q.end.set(x,g+1.4,z);if(W.touch(q))bar[i]|=b}}
 // Only the largest piece counts: nobody is born in a closed yard.
 main=new Int32Array(N*N).fill(-1);let best=-1,most=0;for(let i=0;i<N*N;i++){if(wall[i]||main[i]>=0)continue;const L=[i];main[i]=i;for(let k=0;k<L.length;k++)for(const o of[1,-1,N,-N]){const j=L[k]+o;if(free(j)&&main[j]<0&&pass(L[k],o)){main[j]=i;L.push(j)}}if(L.length>most){most=L.length;best=i}}for(let i=0;i<N*N;i++){main[i]=main[i]===best?1:0;if(!main[i])wall[i]=1}return most}   // nor walks in the hollow of a wreck
const linked=i=>!main||main[i]===1;
const gs=new Float32Array(N*N),from=new Int32Array(N*N),mark=new Uint32Array(N*N),shut=new Uint32Array(N*N);let gen=0;const hk=[],hv=[];
const hpush=(k,v)=>{let i=hk.length;hk.push(k);hv.push(v);while(i){const p=(i-1)>>1;if(hk[p]<=k)break;hk[i]=hk[p];hv[i]=hv[p];i=p}hk[i]=k;hv[i]=v},hpop=()=>{const r=hv[0],k=hk.pop(),v=hv.pop();if(hk.length){let i=0;for(;;){let a=2*i+1;if(a>=hk.length)break;if(a+1<hk.length&&hk[a+1]<hk[a])a++;if(hk[a]>=k)break;hk[i]=hk[a];hv[i]=hv[a];i=a}hk[i]=k;hv[i]=v}return r};
const line=(a,b)=>{const x0=a%N,y0=a/N|0,x1=b%N,y1=b/N|0,n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0))*2;let o=a;for(let i=1;i<=n;i++){const k=Math.round(y0+(y1-y0)*i/n)*N+Math.round(x0+(x1-x0)*i/n);if(k===o)continue;if(wall[k]||pain[k]>3)return false;const q=k%N-o%N,p=(k/N|0)-(o/N|0);if(!pass(o,p*N,q))return false;o=k}return true};
/** The free place where one really stands: never the one behind the wall one leans on. */
function from0(a){const i=ix(a.x,a.z);if(!wall[i])return i;const L=[];for(let p=-3;p<4;p++)for(let q=-3;q<4;q++){const j=i+p*N+q;if(free(j)&&linked(j))L.push([Math.hypot(X(j)-a.x,Z(j)-a.z),j])}L.sort((p,q)=>p[0]-q[0]);for(const[d,j]of L.slice(0,14)){let ok=true;for(let k=.2,n=Math.ceil(d/.3);ok&&k<n;k++)ok=room(a,a.x+(X(j)-a.x)*k/n,a.z+(Z(j)-a.z)*k/n,.12);if(ok)return j}return nearFree(a.x,a.z)}
/** The way from one place to another: a list of points, or null. */
function way(x0,z0,x1,z1,most=14000,a){const s=a?from0(a):nearFree(x0,z0),e=nearFree(x1,z1);if(s<0||e<0)return null;if(line(s,e))return[[x1,z1]];gen++;hk.length=hv.length=0;const ex=e%N,ey=e/N|0,h=i=>{const a=Math.abs(i%N-ex),b=Math.abs((i/N|0)-ey);return(Math.max(a,b)+.41*Math.min(a,b))*1.12};gs[s]=0;mark[s]=gen;from[s]=-1;hpush(h(s),s);let n=0,best=s,bh=1e9;
  while(hk.length&&n++<most){const i=hpop();if(shut[i]===gen)continue;shut[i]=gen;if(i===e){best=e;break}const q=h(i);if(q<bh){bh=q;best=i}for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){if(!a&&!b)continue;const j=i+a*N+b;if(!free(j)||!pass(i,a*N,b))continue;const g=gs[i]+(a&&b?1.414:1)+pain[j];if(mark[j]===gen&&g>=gs[j])continue;mark[j]=gen;gs[j]=g;from[j]=i;hpush(g+h(j),j)}}
  const P=[];for(let i=best;i>=0;i=from[i])P.push(i);P.reverse();const o=[];let k=0;while(k<P.length-1){let j=Math.min(P.length-1,k+22);while(j>k+1&&!line(P[k],P[j]))j--;o.push([X(P[j]),Z(P[j])]);k=j}if(best===e)o.push([x1,z1]);return o}
// ---------- Doors: where one goes in ----------
const DOORS=json('portes.json'),HOMES=[];for(const k in DOORS)(PL.inst[k]??[]).forEach(m=>{const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a),at=(x,y)=>[m[0]+x*co-y*s,-(m[1]+x*s+y*co)];const L=DOORS[k].slice(0,3).map(([x,y,f])=>{const d={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[f];return{o:at(x+d[0]*1.8,y+d[1]*1.8),i:at(x-d[0]*2.2,y-d[1]*2.2)}}).filter(d=>free(ix(...d.o)));if(L.length)HOMES.push({k,x:m[0],z:-m[1],y:m[2],doors:L})});
for(const h of HOMES){const e=W.solids.find(e=>e.n===h.k&&Math.hypot(e.x-h.x,e.z-h.z)<1);h.id=h.k+h.x.toFixed(0)+'_'+h.z.toFixed(0);if(!e){h.r=9;h.top=h.y+8;continue}const b=e.b,m=2.6;h.r=Math.hypot(b.max.x-b.min.x,b.max.z-b.min.z)/2;h.top=Math.min(e.hi+.5,h.y+16);h.in=(x,z)=>{const a=x-e.x,q=z-e.z,X=(a*e.c-q*e.s)/e.k,Y=(a*e.s+q*e.c)/e.k;return X>b.min.x-m&&X<b.max.x+m&&Y>b.min.z-m&&Y<b.max.z+m};h.deep=(x,z)=>{const a=x-e.x,q=z-e.z,X=(a*e.c-q*e.s)/e.k,Y=(a*e.s+q*e.c)/e.k;return X>b.min.x+.7&&X<b.max.x-.7&&Y>b.min.z+.7&&Y<b.max.z-.7}}
/** The inside of a house, measured when the first one comes close. */
const inside=h=>ST.area(h.id,{x0:h.x-h.r-2.6,x1:h.x+h.r+2.6,z0:h.z-h.r-2.6,z1:h.z+h.r+2.6,y0:h.y-.6,y1:h.top,in:h.in,doors:h.doors.map(d=>[...d.o])});
/** Follows a way inside: every point has its height. */
function climb(a,v,dt){if(!a.steps)return true;while(a.si<a.steps.length){const p=a.steps[a.si];if(!go(a,p[0],p[1],v,dt,a.si===a.steps.length-1?.32:.34)){a.floorY=p[2];a.slow=(a.slow??0)+dt;if(a.slow>2.2){a.slow=0;a.steps=null;return true}return false}a.slow=0;a.si++}a.steps=null;return true}
function walkTo(a,x,y,z){const P=a.area&&ST.path(a.area,a,x,y,z);if(!P)return false;a.steps=P;a.si=0;a.slow=0;return true}
// ---------- Eyes ----------
const q0=v3(),q1=v3();const sight=(a,b)=>{q0.set(a.x,a.y+(a.eye??1.55),a.z);q1.set(b.x,b.y+(b.eye??1.45)*.86,b.z);return W.sight(q0,q1)};
// ---------- One more ----------
let id=0;function add(kind,o){const a=PP.make(kind,{id:++id,hp:100,armor:0,team:id,name:'',gun:null,arm:null,state:'libre',path:null,pi:0,goal:null,target:null,seen:0,react:0,burst:0,shotT:0,hold:0,vx:0,vz:0,vy:0,v:0,look:R(-3,3),eye:1.55,wake:Math.random()*.4,strafe:1,strafeT:0,ammo:30,alive:true,dead:0,last:null,noise:0,visited:new Set,...o});a.sol=a.y;PP.play(a,o.clip0??'repos');actors.push(a);return a}
/** Whom a friend follows: the one who called it. */
const chief=a=>a.owner?.alive?a.owner:player;
const player={player:true,x:0,y:0,z:0,team:0,alive:false,eye:1.6,noise:0,vx:0,vz:0};
const cap=body.clone();cap.radius=.27;
function place(a,dt,near){ // feet on the ground, out of the walls
  if(near){cap.start.set(a.x,a.y+.62,a.z);cap.end.set(a.x,a.y+1.35*Math.min(1.3,a.size),a.z);W.touch(cap,(n,d)=>{if(n.y<.5){a.x+=n.x*d;a.z+=n.z*d;a.bumped=1;c.touche?.(a,n)}})}
  const g=flotte(a,near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1));if(a.y>g+.5){a.vy=(a.vy??0)-16*dt;a.y=Math.max(g,a.y+a.vy*dt)}else{a.vy=0;a.y+=(g-a.y)*Math.min(1,dt*(a.nage?5:14))}a.sol=a.nage?undefined:g}
// ---------- Caught somewhere: feel around, step aside, remember the place, take another way ----------
const room=(a,x,z,thin=.27)=>{cap.radius=thin;const r=room1(a,x,z);cap.radius=.27;return r},room1=(a,x,z)=>{const g=W.under(x,a.y+.95,z,2.6);if(Math.abs(g-a.y)>.8)return false;cap.start.set(x,g+.62,z);cap.end.set(x,g+1.35*Math.min(1.3,a.size),z);return!W.touch(cap)};
const sidestep=a=>{const w=Math.hypot(a.wx,a.wz)||1,ux=a.wx/w,uz=a.wz/w,back=Math.min(1,(a.jam-1)*.3);let best=null,b=-1e9;for(let i=0;i<12;i++){const g=i*Math.PI/6,x=Math.cos(g),z=Math.sin(g);let q=(x*ux+z*uz)*(.7-back)+Math.random()*.5;if(room(a,a.x+x*.45,a.z+z*.45))q+=1;else q-=1;if(room(a,a.x+x*1.1,a.z+z*1.1))q+=1;if(q>b){b=q;best=[x,z]}}return best};
/** Looks at what the legs wanted and at what they got; wx, wz: where one wanted to go. */
function unstick(a,dt,near){const w=Math.hypot(a.wx,a.wz);if(a.slip){a.slip.t-=dt;if(a.slip.t<=0){a.slip=null;a.tw=0;if(a.goal2){travel(a,...a.goal2);a.goal2=null}}return}
  if(w<1){a.tw=0;return}if(!a.tw){a.tw=a.tl=0;a.tx=a.x;a.tz=a.z;a.dx=a.dz=0}a.tw+=dt;a.tl+=w*dt;a.dx+=a.wx*dt;a.dz+=a.wz*dt;if(a.tw<.6)return;const wanted=Math.hypot(a.dx,a.dz),got=Math.hypot(a.x-a.tx,a.z-a.tz);a.tw=0;if(wanted<a.tl*.5)return;if(got>wanted*.3){a.jam=Math.max(0,(a.jam??0)-.25);return}
  a.jam=(a.jam??0)+1;const j=ix(a.x+a.dx/wanted*.8,a.z+a.dz/wanted*.8);if(near&&pain[j]<40)pain[j]+=4;const e=a.path?.length?a.path[a.path.length-1]:null;
  // Nobody looks and nothing helped: out of the hole.
  if(a.jam>=(near?7:3)){const X0=a.x-c.camera.position.x,Z0=a.z-c.camera.position.z;if(!near||Math.hypot(X0,Z0)>30||!sight({x:c.camera.position.x,y:c.camera.position.y,z:c.camera.position.z,eye:0},a)){const k=nearFree(a.x+R(-2,2),a.z+R(-2,2));if(k>=0&&linked(k)){a.x=X(k);a.z=Z(k);a.y=W.floor(a.x,a.z,a.y+1.5);a.sol=undefined}}a.jam=1}
  const d=sidestep(a);a.slip={x:d[0],z:d[1],t:.35+Math.min(.6,a.jam*.12)};
  if(a.jam>=4){a.path=a.steps=a.via=a.last=null;a.goal2=null;if(a.home)a.visited.add(a.home);if(!a.inside&&!a.brain&&a.state!=='combat')a.state='libre'}else if(e){a.goal2=e;a.path=null;a.want=null}else if(a.steps&&a.jam>=2)a.steps=null}
const slipping=a=>{if(a.slip){a.wx=a.slip.x*3.4;a.wz=a.slip.z*3.4}};
/** Goes towards a point at a speed; true when there. */
function go(a,x,z,v,dt,stop=.7){const dx=x-a.x,dz=z-a.z,l=Math.hypot(dx,dz);if(l<stop){a.wx=a.wz=0;return true}a.wx=dx/l*v;a.wz=dz/l*v;return false}
function follow(a,v,dt){if(!a.path)return true;while(a.pi<a.path.length){const p=a.path[a.pi];if(!go(a,p[0],p[1],v,dt,a.pi===a.path.length-1?.6:1.3))return false;a.pi++}a.path=null;return true}
const asks=[];function travel(a,x,z){a.path=null;a.want=[x,z];if(!a.asked){a.asked=true;asks.push(a)}}
function solve(n){while(n-->0&&asks.length){const a=asks.shift();a.asked=false;if(!a.alive||!a.want)continue;a.path=way(a.x,a.z,...a.want,main&&N>200?40000:14000,a)??[a.want];a.pi=0;a.want=null;a.stuck=0}}
const SPEED={vise:0,marche:1.45,recule:1.45,gauche:1.45,droite:1.45,court:2.9,sprint:3.6,courtg:2.9,courtd:2.9};
const SENS={recule:Math.PI,gauche:Math.PI/2,courtg:Math.PI/2,droite:-Math.PI/2,courtd:-Math.PI/2};
/** The hips turn towards where one goes while the chest keeps looking. */
const hips=a=>{a.pas=a.v<.35?0:clamp(ang(Math.atan2(-a.vx,-a.vz)-a.yaw-(SENS[a.clip]??0)),-1.05,1.05)};
/** The right movement of the legs for where one goes and looks. */
function legs(a){if(a.nage){brasser(a,PP);return}const v=a.v;if(v<.35||a.reload>0&&v<.6){
  // Standing: the feet stay where they are while the chest turns, then take a small step.
  a.plant??=a.yaw;let o=ang(a.plant-a.yaw);if(Math.abs(o)>.75)a.pivot=true;if(a.pivot){a.plant=ang(a.plant-o*.14);o=ang(a.plant-a.yaw);if(Math.abs(o)<.06)a.pivot=false}a.pas=clamp(o,-1.05,1.05);
  if(a.reload>0)PP.play(a,'recharge',1);else if(a.pivot&&!a.low)PP.play(a,o>0?'droite':'gauche',.9);else PP.play(a,a.low?'accroupi':a.target||a.state==='combat'?'vise':'repos');return}
 a.plant=a.yaw;a.pivot=false;const d=ang(Math.atan2(-a.vx,-a.vz)-a.yaw),k=Math.abs(d),was=a.dirc??0,F=was===0?1.2:1.0,B=was===2?1.95:2.15;const m=k<F?0:k>B?2:1;a.dirc=m;const q=m===0?(v>4.6&&k<.6?'sprint':v>2.2?'court':'marche'):m===2?'recule':v>2.2?(d>0?'courtg':'courtd'):(d>0?'gauche':'droite');PP.play(a,q,clamp(v/SPEED[q],.6,1.9));hips(a)}
// ---------- Fire ----------
const mz=v3(),mt=v3();
const br=new T.Ray;
function fire(a,t,quiet){const arm=a.arm,d=Math.hypot(t.x-a.x,t.z-a.z),run=Math.hypot(t.vx??0,t.vz??0);a.mouille=1;a.ammo--;a.shotT=arm.wait*(arm.bolt?1.15:1.12);a.noise=1.6;a.recul=1;const far=arm.scope?190:95,p=clamp((arm.scope?.62:.40)*S.skill*(a.sure??1)*(1-d/far*.72)*(run>4?.48:run>1.6?.72:1)*(a.v>2?.6:1)*(t.eye<1.2?.8:1),.03,.8),_=0;let hit=Math.random()<p;
  const near=Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z)<230;const seen2=!near&&c.net?.near(a.x,a.z)<230;if((near||seen2)&&!a.hidden){const y=a.yaw;mz.set(a.x-Math.sin(y)*.95-Math.cos(y)*-.12,a.y+(a.low?.95:1.42),a.z-Math.cos(y)*.95+Math.sin(y)*-.12);const m=hit?.12:R(.35,1.3);mt.set(t.x+R(-m,m),t.y+(t.eye??1.5)*.8+R(-m,m)*.7,t.z+R(-m,m));
    // The bullet is a real one: it starts at the shoulder and stops at the first wall, container or car on its way.
    br.origin.set(a.x,a.y+(a.low?.95:1.45),a.z);br.direction.copy(mt).sub(br.origin);const D=br.direction.length();br.direction.divideScalar(D||1);const w=W.shot(br,hit?D:Math.min(260,D+120));if(w&&w.distance<D-(t.ride?3.6:.35)){if(w.wet&&D-w.distance<2)a.mouille=1-(D-w.distance)/2;else hit=false}mt.copy(br.origin).addScaledVector(br.direction,w?w.distance:hit?D:Math.min(260,D+120));if(w&&!w.wet&&w.distance<120)c.spark?.(mt,w);if(!w||w.distance>1)if(near){c.tracer(mz,mt,arm.cal);c.sound(arm.snd,mz,.8)}c.net?.botShot(a,mz,mt,arm.cal,arm.snd);if(t.player&&!hit)c.whiz(a)}
  else if(hit&&!sight(a,t))hit=false;
  if(!hit)return;const dm=a.mouille*(arm.shot?DAMAGE[arm.n]*5*Math.max(.12,1-d/24):DAMAGE[arm.n])*(1+.08*(a.lv??0))*(Math.random()<.1?1.7:1);if(t.player){c.hurt(dm*.5,a);a.sure=Math.min(1.25,(a.sure??1)+.03)}else if(t.remote)damage(t,dm*.5,a);else damage(t,dm*(S.arene?(a.ally?.88:t.ally?.60:.72):t.ally?.4:a.ally?.9:.62*Math.max(S.pace,Math.hypot(a.x-body.start.x,a.z-body.start.z)<60?.45:0)),a)}
function damage(a,d,by,head){if(!a.alive)return false;if((a.remote||a.puppet)&&c.net?.damage(a,d,by,head)){a.flash=1;if(by?.player)c.dealt?.(a,Math.min(d,Math.max(1,a.hp??600)),head);return false}if(by?.player)c.dealt?.(a,Math.min(d,Math.max(0,a.hp)+a.armor),head);if(a.shield)d=a.shield(d,by,head);const s=Math.min(a.armor,d);a.armor-=s;a.hp-=d-s;a.flash=S.dur?0:1;a.hurt=2;if(by&&by.x!==undefined){const X=a.x-by.x,Z=a.z-by.z,D=Math.hypot(X,Z)||1,k=Math.min(.2,.05+d*.0022)/Math.max(1,a.size);a.cx=clamp((a.cx??0)+X/D*k,-.24,.24);a.cz2=clamp((a.cz2??0)+Z/D*k,-.24,.24)}if(by&&!a.target&&by.alive!==false){a.last={x:by.x,y:by.y,z:by.z,t:4};a.look=Math.atan2(a.x-by.x,a.z-by.z);a.alarm=by}if(a.hp<=0){kill(a,by,head);return true}return false}
function kill(a,by,head){if(by&&by.x!==undefined){const X=a.x-by.x,Z=a.z-by.z,D=Math.hypot(X,Z)||1,k=(head?1.1:1.7)/Math.max(1,a.size);a.gx=X/D*k+(a.vx??0)*.45;a.gz=Z/D*k+(a.vz??0)*.45}a.alive=false;a.killer=by;a.dead=0;a.hp=0;a.path=null;a.target=null;a.pitch=0;c.net?.killed(a,by,head);const z=/z_/.test(a.clip)||a.team==='z',eau=/^(nage|brasse)/.test(a.clip);if(a.kind==='chien')PP.play(a,'c_mort',1.1,true);else PP.play(a,PP.chute(a,by,head,S.boum),z?1:1.15,true);a.mix=1;if(eau)a.t=.5;c.fallen?.(a,by,head)}
// ---------- Fights ----------
const rival=(a,b)=>b.alive&&b.team!==a.team&&!b.hidden&&b.state!=='saut';
function watch(a){let best=null,bd=1e9;const L=S.list;for(const b of L){if(b===a||!rival(a,b))continue;const dx=b.x-a.x,dz=b.z-a.z,d=Math.hypot(dx,dz),range=((a.arm?.scope?135:78)+(b.noise>0?45:0))*(b.voile??1)*(b.eau??1)*(b.player||b.remote||b.ally||a.ally?1:.75*S.pace);if(d>range)continue;const k=Math.abs(ang(Math.atan2(-dx,-dz)-a.yaw));if(k>1.15&&d>9&&b!==a.alarm&&!(b.noise>0&&d<55))continue;const s=d*(b===a.target?.7:1)*(b===a.alarm?.5:1);if(s<bd){bd=s;best=b}}
  a.alarm=null;if(best&&!sight(a,best))best=null;if(best){if(a.target!==best){a.react=R(.28,.75)/S.skill+(bd>45?.25:0)-(a.last?.12:0);a.burst=0;a.showT=0;call(a,best)}a.target=best;a.via=null;a.last={x:best.x,y:best.y,z:best.z,t:7};a.seen=1}else if(a.target){const t=a.target;a.target=null;if(t.alive!==false)lost(a,t)}else hear(a)}
const mine=a=>(!a.ally||S.arene)&&!S.busy?.(a);
/** A way round, by the side of where somebody is. */
function flank(a,t){const dx=a.x-t.x,dz=a.z-t.z,d=Math.hypot(dx,dz);if(d<7)return null;const s=Math.random()<.5?1:-1;for(const k of[s,-s])for(let i=0;i<3;i++){const w=R(6,Math.min(13,d*.7)),f=R(0,5),x=t.x+(dx*f-dz*w*k)/d,z=t.z+(dz*f+dx*w*k)/d,j=ix(x,z);if(free(j)&&linked(j))return[x,z]}return null}
/** Lost from sight: they ran on, so one looks a little further, straight ahead or from the side. */
function lost(a,t){a.last={x:t.x+(t.vx??0)*.9,y:t.y,z:t.z+(t.vz??0)*.9,t:8};if(a.inside)return;a.path=null;a.via=mine(a)&&a.brave>.35&&Math.random()<.5?flank(a,a.last):null;a.viaT=5}
/** Tells the others of the team. */
function call(a,t){for(const o of actors)if(o!==a&&o.alive&&o.team===a.team&&!o.target&&!o.brain&&!o.inside&&!o.last&&mine(o)&&Math.hypot(o.x-a.x,o.z-a.z)<34&&Math.random()<.65){o.last={x:t.x+R(-2,2),y:t.y,z:t.z+R(-2,2),t:6};o.path=null;o.via=Math.random()<.6?flank(o,t):null;o.viaT=5;if(o.state!=='abri')o.state='libre'}}
/** Shots close by: goes and sees, or waits for them, according to the heart. */
function hear(a){if(a.last||a.inside||!mine(a)||(a.deaf??0)>0||a.state==='abri'||a.state==='fuite'||a.state==='entrer')return;let b=null,bd=1e9;for(const o of S.list){if(!(o.noise>0)||o===a||!rival(a,o))continue;const d=Math.hypot(o.x-a.x,o.z-a.z);if(d<o.noise*(S.arene?34:40)&&d<bd){bd=d;b=o}}if(!b)return;a.deaf=R(2.5,7);if(Math.random()>(S.arene?.75:.45))return;const e=1+bd*.12;a.last={x:b.x+R(-e,e),y:b.y,z:b.z+R(-e,e),t:6};a.path=null;a.state='libre';a.via=a.brave>.35&&Math.random()<.45?flank(a,a.last):null;a.viaT=5}
function hide(a,t){let best=null,b=1e9,n=0;const D=Math.hypot(t.x-a.x,t.z-a.z);for(let i=0;i<18&&n<3;i++){const g=R(0,6.28),d=R(2.5,14),x=a.x+Math.cos(g)*d,z=a.z+Math.sin(g)*d,j=ix(x,z);if(wall[j]||!linked(j))continue;const p={x,y:W.floor(x,z,a.y+2),z,eye:1.4};if(sight(p,t))continue;n++;const q=d+Math.max(0,D-Math.hypot(t.x-x,t.z-z))*1.5;if(q<b){b=q;best=[x,z]}}return best}
/** A place close by where the other one does not see us; inside a house, one of its rooms. */
function shelter(a,t){if(a.inside&&a.area?.ready){const q=ST.any(a.area,(x,y,z)=>Math.hypot(x-a.x,z-a.z)<7&&Math.abs(y-a.y)<1&&!sight({x,y,z,eye:1.4},t),24);return q&&[q[0],q[2],q[1]]}const h=hide(a,t);return h&&[...h,a.y]}
const reach=(a,q)=>{if(a.inside&&a.area?.ready)return walkTo(a,q[0],q[2]??a.y,q[1]);a.path=way(a.x,a.z,q[0],q[1],1500,a)??[[q[0],q[1]]];a.pi=0;return true};
function shoot(a,t,d,dt){if(!a.nage&&a.react<=0&&a.reload<=0&&Math.abs(ang(a.yaw-a.look))<.25){a.shotT-=dt;a.hold-=dt;if(a.hold<=0&&a.shotT<=0){if(a.burst<=0)a.burst=a.arm.bolt?1:d<13?9:3+(Math.random()*4|0);fire(a,t);if(--a.burst<=0)a.hold=a.arm.bolt?.5:R(.22,.7)*(1+d/70);if(a.ammo<=0){a.reload=a.arm.load*1.25;a.ammo=a.arm.size}}}}
function fight(a,dt){const t=a.target,dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz)||.1;a.look=Math.atan2(-dx,-dz);a.aimp=clamp(Math.atan2(t.y+(t.eye??1.5)*.8-a.y-1.42,d),-.9,.9);a.react-=dt;a.expo=(a.expo??0)+dt;a.showT=(a.showT??0)+dt;
  if(a.showT>a.nerve+(a.brave>.4?2:6)&&!a.inside&&mine(a)&&!a.arm.scope&&d>7){a.showT=0;const p=flank(a,t);if(p){a.path=way(a.x,a.z,...p,1500,a)??[p];a.pi=0;a.manT=R(1.4,3);a.state='contour';return}}
  // Hurt, empty, or in the open for too long: behind something, then out again.
  if(!a.fled&&(a.hp<(S.dur?12:42)||a.reload>0&&d>9||a.expo>a.nerve&&d>11)&&Math.random()<dt*3){const h=shelter(a,t);a.fled=a.hp<42?5:3.5;if(h&&reach(a,h)){a.state='abri';a.peek=[a.x,a.z,a.y];a.heal=0;a.sit=a.hp<60?3.2:R(.5,1.5);a.expo=0;a.nerve=R(1.4,3.6);return}}
  if(a.bombs>0&&d>9&&d<27&&(a.lobT=(a.lobT??R(2,6))-dt)<0){a.lobT=R(5,11);if(!a.inside||Math.abs(t.y-a.y)<1){a.bombs--;c.lob?.(a,t)}}
  a.strafeT-=dt;if(a.strafeT<0){a.strafeT=R(.5,1.5);a.strafe=pick([-1,1,-1,1,0]);a.low=!phone||d>8?Math.random()<(d>25?.45:.15):false;if(a.arm.scope)a.strafe*=Math.random()<.5?1:0}
  const near=a.arm.scope&&(!a.ally||S.arene)?28:a.push??9,far=a.arm.scope?95:34,f=d<near?-.7:d>far?1:a.brave>.6&&d>14?.6:0,v=a.low?0:3.3,ux=dx/d,uz=dz/d;a.wx=(ux*f-uz*a.strafe)*v;a.wz=(uz*f+ux*a.strafe)*v;if(a.ally&&!S.arene){const P=chief(a),X=P.x-a.x,Z=P.z-a.z,D=Math.hypot(X,Z);if(D>13){a.wx=X/D*4.6;a.wz=Z/D*4.6}else if(d>16){a.wx*=.25;a.wz*=.25}}
  if(a.inside&&a.area?.ready){if(ST.near(a.area,a.x+a.wx*.22,a.y,a.z+a.wz*.22,.5)<0){a.strafe*=-1;a.wx=a.wz=0}}else{const j=ix(a.x+a.wx*.8,a.z+a.wz*.8);if(wall[j]){a.strafe*=-1;a.wx=a.wz=0}}
  shoot(a,t,d,dt)}
// ---------- Battle Royale ----------
function home(a){const z=c.zone(),t=z.next??z.zone;let best=null,b=1e9;for(let i=0;i<26;i++){const h=pick(HOMES);if(a.visited.has(h)||Math.hypot(h.x-t.x,h.z-t.z)>t.r-6)continue;const d=Math.hypot(h.x-a.x,h.z-a.z)+R(0,60);if(d<b){b=d;best=h}}return best}
function wander(a){const z=c.zone(),t=z.next??z.zone,r=Math.max(2,t.r*.75);for(let i=0;i<20;i++){const g=R(0,6.28),d=Math.sqrt(Math.random())*r,x=t.x+Math.cos(g)*d,q=t.z+Math.sin(g)*d;if(free(ix(x,q))){travel(a,x,q);return}}travel(a,t.x,t.z)}
const close=a=>Math.min(Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z),c.net?.near(a.x,a.z)??1e9)<(phone?70:170);
/** What to do in a house: the chest, then what lies there, then a look through the windows. */
function errand(a){const h=a.home,A=a.area;if(!A?.ready||!h)return false;let best=null,b=1e9;
  for(const q of S.chests?.()??[])if(!q.open&&q.by!==a&&!(q.by?.alive)&&h.in?.(q.x,q.z)&&Math.abs(q.y-a.y)<14){const d=Math.hypot(q.x-a.x,q.z-a.z)+Math.abs(q.y-a.y)*3;if(d<b){b=d;best=q}}
  if(best){for(const[u,v]of[[0,1],[1,0],[0,-1],[-1,0],[.7,.7],[-.7,.7],[.7,-.7],[-.7,-.7]]){const i=ST.near(A,best.x+u*1.05,best.y,best.z+v*1.05,.55);if(i>=0&&walkTo(a,A.x[i],A.y[i],A.z[i])){best.by=a;a.todo={k:'coffre',q:best};return true}}}
  let it=null;b=1e9;for(const i of S.items?.()??[]){if(i.f||i.on||!h.in?.(i.x,i.z)||!wants(a,i)||Math.abs(i.y-a.y)>9)continue;const d=Math.hypot(i.x-a.x,i.z-a.z)+Math.abs(i.y-a.y)*3;if(d<b){b=d;it=i}}
  if(it&&(a.chores=(a.chores??0)+1)<5&&walkTo(a,it.x,it.y,it.z)){a.todo={k:'objet',i:it};return true}
  if((a.rooms=(a.rooms??0)+1)<=(a.brave<.5?3:2)){const q=ST.any(A,(x,y,z)=>h.deep?.(x,z)&&Math.hypot(x-a.x,z-a.z)>2.5);if(q&&walkTo(a,...q)){a.todo={k:'guet'};return true}}
  return false}
const wants=(a,i)=>i.k==='arme'?!a.arm||(i.lv??0)>(a.lv??0)+.5:i.k==='plaque'?a.armor<100:i.k==='soin'?a.hp<70:i.k==='argent'?Math.random()<.02:false;
/** Takes what is on the ground. */
function grab(a,i){if(i.k==='arme'){const o=a.arm&&{a:a.arm.i,lv:a.lv??0};arm(a,i.a);a.lv=i.lv??0;if(i.set)a.set=i.set;S.took?.(i,o,a)}else{if(i.k==='plaque')a.armor=Math.min(100,a.armor+50);if(i.k==='soin')a.hp=Math.min(100,a.hp+45);S.took?.(i,null,a)}}
/** The longest view from where one stands: through a window or a door. */
const vr=new T.Ray;function lookout(a){let b=0,best=a.look;const g=R(0,6.28);for(let i=0;i<10;i++){const y=g+i*.628;vr.origin.set(a.x,a.y+1.5,a.z);vr.direction.set(-Math.sin(y),0,-Math.cos(y));const h=W.shot(vr,60,null,true),d=h?h.distance:60;if(d>b){b=d;best=y}}a.view=best;return b}
function dwell(a,dt){const A=a.area;if(!A?.ready){a.wx=a.wz=0;return}if(!a.todo&&!a.leaving&&!errand(a)){a.leaving=true;const d=a.door.o;if(!walkTo(a,d[0],W.terrain(...d),d[1])){a.leaving=false;out(a);return}}
  if(a.steps){a.busyT=0;if(!climb(a,a.leaving?3.2:2.7,dt)){a.look=Math.atan2(-a.wx,-a.wz);return}}
  a.wx=a.wz=0;if(a.leaving){out(a);return}const o=a.todo;a.busyT=(a.busyT??0)+dt;
  if(o.k==='coffre'){const q=o.q;a.look=Math.atan2(a.x-q.x,a.z-q.z);if(q.open&&!o.mine){a.todo=null;q.by=null;return}a.low=a.busyT<1.1;if(!o.mine&&a.busyT>1){o.mine=true;a.busyT=0;S.opened?.(q,a)}if(o.mine&&a.busyT>.95){for(const i of(S.items?.()??[]).filter(i=>!i.f&&Math.hypot(i.x-a.x,i.z-a.z)<2.6&&Math.abs(i.y-a.y)<1&&wants(a,i)))grab(a,i);a.todo=null;a.chores=0}return}
  if(o.k==='objet'){if((S.items?.()??[]).includes(o.i)&&Math.hypot(o.i.x-a.x,o.i.z-a.z)<1.5)grab(a,o.i);a.todo=null;return}
  if(a.view===undefined||a.busyT<=dt*1.5){lookout(a);a.stay=R(1.2,a.brave<.5?6:3)}a.look=a.view+Math.sin(a.t*.9+a.id)*.35;if(a.busyT>a.stay){a.todo=null;a.view=undefined}}
function out(a){a.inside=false;a.area=a.steps=a.todo=null;a.leaving=false;a.state='libre';a.floorY=undefined;a.rooms=a.chores=0}
/** A grenade at one's feet: away from it. */
function grenade(a,dt){if(a.flee){a.flee.t-=dt;if(a.flee.t>0){a.wx=a.flee.x*5.6;a.wz=a.flee.z*5.6;a.look=Math.atan2(-a.wx,-a.wz);a.low=false;return true}a.flee=null}
  if(!a.inside)for(const n of c.nades??[]){const p=n.o.position,d=Math.hypot(p.x-a.x,p.z-a.z);if(d>6||Math.abs(p.y-a.y)>3||n.t>2.1)continue;const S2=n.seen??=new Set;if(S2.has(a))continue;S2.add(a);if(Math.random()>.35+.5*(a.brave??.5))continue;let best=null,b=d;const from=ix(a.x,a.z);for(let i=0;i<10;i++){const g=i*.628,x=a.x+Math.cos(g)*5,z=a.z+Math.sin(g)*5,j=ix(x,z),q=Math.hypot(p.x-x,p.z-z);if(q>b&&free(j)&&line(from,j)){b=q;best=[Math.cos(g),Math.sin(g)]}}if(best){a.flee={x:best[0],z:best[1],t:Math.min(1.6,n.t+.1)};a.path=null;if(a.state!=='combat')a.state='libre';return true}}return false}
function live(a,dt){const z=c.zone();a.nerve??=R(1.4,3.6);a.fled=Math.max(0,(a.fled??0)-dt);if(a.reload>0)a.reload-=dt;
  if(a.deaf>0)a.deaf-=dt;if(a.bold>0)a.bold-=dt;if(grenade(a,dt))return;if(!a.target&&a.arm&&a.reload<=0&&a.ammo<a.arm.size*.5){if((a.calmT=(a.calmT??0)+dt)>1.2){a.calmT=0;a.reload=a.arm.load*1.25;a.ammo=a.arm.size}}else a.calmT=0;
  if(a.state==='contour'){a.low=false;a.manT-=dt;const there=follow(a,4.9,dt),t=a.target;if(t?.alive){const dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz);a.look=Math.atan2(-dx,-dz);a.aimp=clamp(Math.atan2(t.y+(t.eye??1.5)*.8-a.y-1.42,d),-.9,.9);a.react-=dt;shoot(a,t,d,dt)}else a.look=Math.atan2(-a.wx,-a.wz);if(there||a.manT<0){a.path=null;a.state=t?.alive?'combat':'libre'}return}
  if(a.target&&a.target.alive&&a.arm){if(a.state!=='abri'){if(a.todo?.q)a.todo.q.by=null;a.todo=a.steps=null;a.state='combat';fight(a,dt);return}}else a.expo=0;
  if(a.state==='abri'){a.low=false;const there=a.inside&&a.area?climb(a,4.4,dt):follow(a,5.4,dt);if(there){a.wx=a.wz=0;a.low=true;a.heal=(a.heal??0)+dt;if(a.last)a.look=Math.atan2(a.x-a.last.x,a.z-a.last.z);if(a.target&&a.heal>.35&&a.reload<=0&&a.hp>25){a.state='combat';a.low=false;return}
      if(a.heal>a.sit){a.heal=0;if(a.hp<70&&a.sit>3){a.hp=Math.min(S.dur||100,a.hp+55);a.armor=S.dur?0:Math.min(100,a.armor+50)}a.state='libre';a.low=false;if(a.peek&&reach(a,a.peek)){a.state='coin';a.peekT=2.4}}}else a.look=Math.atan2(-a.wx,-a.wz);return}
  if(a.state==='coin'){a.peekT-=dt;const there=a.inside&&a.area?climb(a,2.6,dt):follow(a,2.6,dt);if(a.last)a.look=Math.atan2(a.x-a.last.x,a.z-a.last.z);if(there||a.peekT<0){a.path=a.steps=null;a.state='libre'}return}
  a.low=false;a.aimp=0;if(a.state==='combat')a.state='libre';
  if(a.last&&(!a.ally||S.arene)){a.last.t-=dt;if(a.last.t<=0){a.last=null;a.via=null}else if(a.brave<.35&&!a.inside&&!(a.bold>0)){a.last.t=Math.min(a.last.t,3.6);if(a.last.t<dt*2)a.bold=R(12,20);a.wx=a.wz=0;a.low=true;a.look=Math.atan2(a.x-a.last.x,a.z-a.last.z)+Math.sin(a.t*1.3)*.25;return}else if(a.inside&&a.area?.ready){if(!a.steps&&(a.seek=(a.seek??0)-dt)<0){a.seek=1.5;if(!walkTo(a,a.last.x,a.last.y??a.y,a.last.z))a.last=null}if(a.last&&!climb(a,2.8,dt))a.look=Math.atan2(-a.wx,-a.wz);else if(a.last){a.wx=a.wz=0;a.look+=dt*1.6}if(a.last)return}
    else if(a.via){a.last.t+=dt;a.viaT-=dt;if(!a.path&&!a.asked)travel(a,...a.via);const far=Math.hypot(a.via[0]-a.x,a.via[1]-a.z);if(far<1.5||a.viaT<0){a.via=null;a.path=null}else follow(a,4.7,dt);a.look=Math.atan2(-a.wx,-a.wz);return}
    else{if(!a.path&&!a.asked)travel(a,a.last.x,a.last.z);if(follow(a,3.6,dt)&&a.path===null&&!a.asked){a.look+=dt*1.6;a.wx=a.wz=0}else a.look=Math.atan2(-a.wx,-a.wz);return}}
  if(S.arene){S.arene(a,dt);return}if(a.ally){ally(a,dt);return}
  // The zone comes first.
  const zn=z.next??z.zone,off=Math.hypot(a.x-zn.x,a.z-zn.z)-zn.r;if(off>0&&a.state!=='fuite'&&(z.closing||z.left<off/4.6+a.wary)){if(a.inside&&a.area?.ready){if(!a.leaving){if(a.todo?.q)a.todo.q.by=null;a.todo=null;a.rooms=9;a.chores=9}}else{a.inside=false;a.state='fuite';a.goal=null;wander(a)}}
  if(a.state==='fuite'){if(follow(a,5.4,dt)&&!a.asked){a.state='libre'}else a.look=Math.atan2(-a.wx,-a.wz);return}
  if(a.inside&&a.area){dwell(a,dt);return}
  if(a.state==='pause'){a.wx=a.wz=0;a.hold-=dt;a.look+=Math.sin(a.t*6+a.id)*dt*.9;if(a.hold<=0){if(a.inside){a.state='sortir'}else a.state='libre'}return}
  if(a.state==='entrer'){a.look=Math.atan2(-a.wx,-a.wz);if(go(a,...a.door.i,2.6,dt,.6)||(a.tryT-=dt)<0){a.state='pause';a.hold=R(2.2,5);a.inside=true;loot(a)}return}
  if(a.state==='sortir'){a.look=Math.atan2(-a.wx,-a.wz);if(go(a,...a.door.o,2.8,dt,.7)||(a.tryT-=dt)<-6){a.state='libre';a.inside=false}return}
  if(a.state==='aller'){const n=Math.hypot(a.door.o[0]-a.x,a.door.o[1]-a.z);if(n<45&&close(a))inside(a.home);if(follow(a,4.9,dt)&&!a.asked){if(n<3&&close(a)){const A=inside(a.home);if(!A.ready){a.wx=a.wz=0;a.look+=dt*Math.sin(a.t*2+a.id);if((a.waitT=(a.waitT??0)+dt)<6)return}else if(ST.near(A,a.x,a.y,a.z,2.2)>=0){a.area=A;a.inside=true;a.state='dedans';a.todo=null;a.leaving=false;a.rooms=a.chores=0;a.waitT=0;return}}a.waitT=0;a.state='entrer';a.tryT=4}else a.look=Math.atan2(-a.wx,-a.wz);return}
  a.wx=a.wz=0;const h=z.phase<4?home(a):null;if(h&&Math.random()<.85){a.visited.add(h);a.home=h;a.door=h.doors.reduce((p,q)=>Math.hypot(q.o[0]-a.x,q.o[1]-a.z)<Math.hypot(p.o[0]-a.x,p.o[1]-a.z)?q:p);a.state='aller';travel(a,...a.door.o)}else{a.state='fuite';wander(a)}}
function loot(a){if(S.far?.(a.home,a))return;if(!a.arm||Math.random()<.4){const r=Math.random();arm(a,r<.28?0:r<.52?1:r<.62?2:r<.79?6:r<.89?7:r<.96?8:4);a.lv=Math.min(2,(a.lv??-1)+1)}a.armor=Math.min(100,a.armor+50);a.hp=Math.min(100,a.hp+30);c.picked?.(a)}
function arm(a,i){a.bombs??=Math.random()<.55?1:0;a.arm=c.ARMS[i];a.gun=a.arm.n;a.ammo=a.arm.size;a.reload=0}
/** A friend: stays near the player, looks everywhere, shoots the others. */
function ally(a,dt){const p=chief(a),s=a.slot??0,g=p.yaw+Math.PI+[0,.9,-.9,1.7,-1.7][s%5]+(s>4?.4:0),r=2.6+s*.45,x=p.x+Math.sin(g+Math.PI)*r*-1,z=p.z+Math.cos(g+Math.PI)*r*-1,d=Math.hypot(p.x-a.x,p.z-a.z);if(d>95||Math.abs(p.y-a.y)>9&&d<14&&(a.lostT=(a.lostT??0)+dt)>9){a.lostT=0;const j=nearFree(p.x-Math.sin(p.yaw+Math.PI)*14,p.z-Math.cos(p.yaw+Math.PI)*14);if(j>=0){a.x=X(j);a.z=Z(j);a.y=W.floor(a.x,a.z,p.y+3)}return}
  a.rep=(a.rep??0)-dt;if(d>r+2.5&&a.rep<0){a.rep=.7;const j=ix(x,z);travel(a,...(wall[j]?[p.x,p.z]:[x,z]))}if(!follow(a,d>9?6.2:4.2,dt)){a.look=Math.atan2(-a.wx,-a.wz);return}a.wx=a.wz=0;if((a.lookT=(a.lookT??0)-dt)<0){a.lookT=R(1.2,3.5);a.look=p.yaw+R(-1.4,1.4)}}
// ---------- Jump from the plane ----------
function drop(a,x,y,z,tx,tz){Object.assign(a,{x,y,z,state:'saut',tx,tz,fallv:0,hidden:false,sol:undefined});a.open=W.floor(tx,tz,60)+R(42,62);PP.play(a,'voile',1,true)}
const grown=new T.Vector3(1,1,1),chute=new T.InstancedMesh(c.canopy,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8}),60);chute.frustumCulled=false;chute.count=0;scene.add(chute);
function falling(a,dt){const g=W.floor(a.tx,a.tz,60),dx=a.tx-a.x,dz=a.tz-a.z,d=Math.hypot(dx,dz),veil=a.y<a.open;a.fallv+=((veil?-7.5:-42)-a.fallv)*Math.min(1,dt*(veil?1.8:.9));const v=Math.min(veil?11:34,d/Math.max(.6,(a.y-g)/-a.fallv));if(d>.2){a.x+=dx/d*Math.min(v*dt,d);a.z+=dz/d*Math.min(v*dt,d);a.yaw=Math.atan2(-dx,-dz)}const roof=d>1&&a.y<g+30?W.floor(a.x+dx/d*2.5,a.z+dz/d*2.5,60)+1.3:-9;if(a.y+a.fallv*dt>roof||a.y<roof-6)a.y+=a.fallv*dt;else a.fallv=Math.max(a.fallv,-3);a.veil=veil;if(a.y<=g+.05){a.y=a.sol=g;a.state='libre';a.veil=false;a.vy=0;PP.play(a,'vise');a.landed=true}}
// ---------- Every picture ----------
let turn=0;const alive=()=>actors.reduce((n,a)=>n+(a.alive&&!a.ally?1:0),0);
function tick(dt){turn++;if(turn%1800===0)for(let i=0;i<pain.length;i++)pain[i]>>=1;Object.assign(player,c.me());S.list=player.alive?[player,...actors]:actors;player.noise=Math.max(0,player.noise-dt);solve(phone?1:2);ST.work(phone?1:2);const px=c.camera.position.x,pz=c.camera.position.z;
  for(let i=actors.length;i--;){const a=actors[i];if(!a)continue;if(!a.alive&&a.remote){a.dead+=dt;if(a.dead<3)PP.step(a,dt);if(a.dead>6)a.hidden=true;continue}if(!a.alive){a.dead+=dt;if(a.dead<.75&&a.gx!==undefined){const k=dt*(1-a.dead/.75),x=a.x+a.gx*k,z=a.z+a.gz*k;if(room(a,x,z,.2)){a.x=x;a.z=z}}if(a.dead<3)PP.step(a,dt);if(a.dead>(c.mode==='survie'?7:22)){a.y-=dt*(a.size>1.3||a.kind==='gonfle'?a.size*.5:.4);a.sol=undefined;if(a.dead>(c.mode==='survie'?9:25))actors.splice(i,1)}continue}
    const d2=Math.min(Math.hypot(a.x-px,a.z-pz),c.net?.near(a.x,a.z)??1e9),near=d2<(phone?55:90)||a.ally;let q=dt;if(!near){a.lag=(a.lag??0)+dt;if((turn+a.id)%4)continue;q=Math.min(.2,a.lag);a.lag=0}
    if(S.fige&&a.team!==0&&!a.ally&&!a.remote){a.vx=a.vz=a.v=0;PP.step(a,0);continue}a.noise=Math.max(0,a.noise-q);if(a.state==='saut'&&!a.puppet){falling(a,q);PP.step(a,q);continue}if(a.brain){a.brain(a,q,near);PP.step(a,q);continue}
    if(a.state==='avion')continue;
    a.wake-=q;if(a.wake<=0){a.wake=d2<220?R(.22,.4):R(.7,1.1);if(a.arm)watch(a)}
    a.wx??=0;a.wz??=0;live(a,q);slipping(a);if(a.nage)nager(W,a,a.ally&&!S.arene?chief(a):null,q);const k=Math.min(1,q*9);a.vx+=((a.wx||0)-a.vx)*k;a.vz+=((a.wz||0)-a.vz)*k;a.x+=a.vx*q;a.z+=a.vz*q;a.v=Math.hypot(a.vx,a.vz);
    if(a.inside&&a.area&&!near&&a.floorY!==undefined){a.y+=(a.floorY-a.y)*Math.min(1,q*5);a.sol=a.y}else if(near||(turn>>2)%2)place(a,q,near);unstick(a,q,near);
    a.yaw+=ang(a.look-a.yaw)*Math.min(1,q*(a.target?8:6));a.pitch+=((a.aimp??0)-a.pitch)*Math.min(1,q*8);a.eye=a.low?1.05:1.55;legs(a);PP.step(a,q)}
  near2()}
/** Nobody inside another. */
function near2(){for(let i=0;i<actors.length;i++){const a=actors[i];if(!a.alive||a.state==='saut'||a.state==='avion')continue;for(let j=i+1;j<actors.length;j++){const b=actors[j];if(!b.alive||b.state==='saut'||b.state==='avion')continue;const dx=b.x-a.x,dz=b.z-a.z,r=.36*(a.size+b.size);if(Math.abs(dx)>r||Math.abs(dz)>r||Math.abs(a.y-b.y)>1.5)continue;const d=Math.hypot(dx,dz)||.01;if(d<r){const k=(r-d)*.25/d;a.x-=dx*k;a.z-=dz*k;b.x+=dx*k;b.z+=dz*k}}
   if(player.alive){const dx=a.x-player.x,dz=a.z-player.z,d=Math.hypot(dx,dz),r=.3+.3*a.size;if(d<r&&d>.01&&Math.abs(a.y-player.y)<1.5){a.x+=dx/d*(r-d);a.z+=dz/d*(r-d)}}}return 0}
/** What a bullet of the player meets first: {a, d, head}. */
/** A dog is three balls: head, chest, hips. The giants too have the head where one sees it, and wide shoulders: [forward, height, radius, head]. */
/** A swimmer lies down: his balls follow the movement he makes. */
const BOULES={nage:[[.51,.47,.18,1],[.24,.36,.25,0],[-.10,.22,.23,0],[-.52,.13,.20,0],[-.90,.10,.15,0]],nage_place:[[.05,.56,.18,1],[0,.24,.27,0],[0,-.12,.25,0]],brasse:[[.54,.63,.18,1],[.25,.53,.25,0],[-.07,.40,.23,0],[-.50,.35,.20,0],[-.88,.34,.15,0]],brasse_bas:[[.53,.18,.18,1],[.25,.32,.25,0],[-.06,.46,.23,0],[-.38,.74,.20,0],[-.66,1,.15,0]],brasse_haut:[[.30,.92,.18,1],[.15,.64,.25,0],[-.05,.36,.23,0],[-.36,.07,.20,0],[-.64,-.18,.15,0]],chien:[[.46,.80,.15,1],[.20,.56,.23,0],[-.18,.54,.22,0]],behemoth:[[.32,1.45,.18,1],[.05,1.24,.42,0],[0,.92,.36,0],[0,.45,.30,0]],colosse:[[.17,1.48,.17,1],[0,1.27,.36,0],[0,.90,.28,0],[0,.45,.28,0]],gonfle:[[.26,1.52,.24,1],[.04,1.08,.47,0],[0,.50,.32,0]]};
const boules=a=>BOULES[a.clip]??BOULES[a.kind];function hound(a,o,d,far){let b=null;const s=a.size,fx=-Math.sin(a.yaw)*s,fz=-Math.cos(a.yaw)*s,p=phone?.06:0;for(const[k,h,r,H]of boules(a)){oc.set(a.x+fx*k-o.x,a.y+h*s-o.y,a.z+fz*k-o.z);const t=oc.dot(d);if(t<0||t>far+1)continue;if(oc.lengthSq()-t*t<(r*s+p)**2&&(!b||t<b.d))b={a,d:Math.max(0,t-.15),head:!!H}}return b&&b.d<far?b:null}
const oc=v3();function hit(ray,far=900,skip){let best=null;const o=ray.origin,d=ray.direction;for(const a of actors){if(!a.alive||a===skip||a.hidden||a.ally&&!S.dur||a.state==='avion')continue;if(boules(a)){const h=hound(a,o,d,far);if(h&&(!best||h.d<best.d))best=h;continue}const s=a.size,low=a.low?.66:1,rad=.30*s+(phone?.06:0);oc.set(a.x-o.x,0,a.z-o.z);const t0=oc.x*d.x+oc.z*d.z,dl=d.x*d.x+d.z*d.z;const t=dl>1e-4?t0/dl:(a.y+1-o.y)/d.y;if(t<0||t>far+1)continue;const y=o.y+d.y*t-a.y,h=Math.hypot(o.x+d.x*t-a.x,o.z+d.z*t-a.z);const hy=1.68*s*low,H=y>hy-.17*s&&y<hy+.19*s&&h<.17*s+(phone?.03:0),B=y>.02&&y<hy-.1*s&&h<rad;if((H||B)&&(!best||t<best.d))best={a,d:Math.max(0,t-.25),head:H}}return best&&best.d<far?best:null}
const m4=new T.Matrix4,qq=new T.Quaternion,up=v3(0,1,0),one=v3(1,1,1);
function draw(cam,me,zoom){PP.draw(S.film??(me||S.plus?.length?[...actors,...(me?[me]:[]),...(S.plus??[])]:actors),cam,zoom);let n=0;for(const a of actors)if(a.veil&&n<60&&!a.hidden){const k=Math.min(1,Math.max(.08,((a.open??1e9)-a.y)/9));chute.setMatrixAt(n++,m4.compose(q0.set(a.x,a.y+.2,a.z),qq.setFromAxisAngle(up,a.yaw),grown.set(k,.45+.55*k,.4+.6*k)))}chute.count=n;chute.visible=n>0;if(n)chute.instanceMatrix.needsUpdate=true}
const clear=()=>{c.propre?.();actors.length=0;for(const q of S.chests?.()??[])q.by=null;asks.length=0;chute.count=0};
/** Fifty-nine people in the plane. */
function crowd(total,teams){clear();const names=NAMES.slice().sort(()=>Math.random()-.5);for(let i=0;i<total;i++){const a=add(pick(['soldat','soldat2','raid','soldat','soldat2']),{team:teams?1+((i+1)>>1):1+i,name:names[i%names.length],state:'avion',hidden:true,brave:Math.random(),wary:R(5,40),tint:[R(.85,1.12),R(.85,1.12),R(.85,1.1)]});const h=pick(HOMES);a.h0=h;a.jump=null}return actors}
/** They jump when the plane passes close to where they want to land. */
function plane(p,d){for(const a of actors){if(a.state!=='avion')continue;const h=a.h0;if(a.jump===null)a.jump=clamp((h.x*d.x+h.z*d.z)-R(20,70),-330,330);if(p.x*d.x+p.z*d.z>=a.jump){const t=pick(h.doors).o;drop(a,p.x+R(-2,2),p.y-3,p.z+R(-2,2),...t)}}}
/** Outside the zone, everybody suffers. */
let gasT=0;function gas(z,d,dt){gasT+=dt;if(gasT<1)return;gasT=0;for(const a of actors)if(a.alive&&a.state!=='avion'&&a.state!=='saut'&&!a.duel&&Math.hypot(a.x-z.x,a.z-z.z)>z.r+Math.max(0,Math.min(1,z.r-1))){a.hp-=d;if(a.hp<=0)kill(a,null)}}
return{straight:(x0,z0,x1,z1)=>{const a=ix(x0,z0),b=ix(x1,z1);return free(a)&&free(b)&&line(a,b)},hips,unstick,slipping,pain,ST,inside,climb,walkTo,shoot,survey,linked,names:()=>NAMES.slice().sort(()=>Math.random()-.5),gas,actors,add,tick,draw,hit,damage,kill,way,nearFree,free,wall,ix,X,Z,sight,drop,crowd,plane,clear,alive,player,arm,place,go,follow,travel,fire,S,HOMES,legs,ang,watch,fight}}
