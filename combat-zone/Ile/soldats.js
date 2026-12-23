// Trained soldiers. They hold ground in groups of five: half of them runs to the next cover while the other half kneels and fires, short bursts, never all reloading together. The bots of the Battle Royale know nothing of this.
import * as T from 'three';
import {v3} from './monde.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),pick=L=>L[Math.random()*L.length|0],ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
/** Weapon, figure, life of each place in a group. */
const ROLE=[{g:0,k:'soldat2'},{g:1,k:'soldat2'},{g:8,k:'raid',hp:1.5,t:[.66,.76,.54]},{g:12,k:'soldat2'},{g:9,k:'soldat2'}],br=new T.Ray,MUR=v3();
export function troupes(c){const{W,AI,PP,V}=c,L=[],GR=[];
/** One more soldier. where: [x,y,z,yaw]; bord(): his seat while he rides. */
function add(g,i,name,{hp=460,armor=120,lv=4,bord,cache}={}){const K=ROLE[i%5],[x,y,z,w]=bord?bord():c.where(),a=AI.add(K.k,{x,y,z,yaw:w,look:w,team:0,ally:true,armee:1,name,hp:Math.round(hp*(K.hp??1)),max:Math.round(hp*(K.hp??1)),armor,sure:1.15,lv,brain,size:1,...(K.t?{tint:K.t}:{tint:[.94,.98,.90].map(v=>v*R(.94,1.06))})});AI.arm(a,K.g);a.s={g,i,bord,post:null,arrive:true,cote:i&1,base:w};a.hidden=!!cache;L.push(a);(GR[g]??=groupe(g)).M.push(a);return a}
const groupe=n=>({n,M:[],x:0,z:0,dir:0,t:R(0,.4),moit:0,mt:0,mode:'camp',set:false});
const foes=()=>AI.actors.filter(a=>a.alive&&a.team==='z'&&a.state!=='saut'&&!a.hidden);
// ---------- The brain ----------
function voit(a){let B=[];for(const z of S.F){const d=Math.hypot(z.x-a.x,z.z-a.z);if(d>62)continue;const p=AI.player,h=p.alive?Math.hypot(z.x-p.x,z.z-p.z):99;B.push([d+(z.vise??0)*3.2-(h<7?11:0)-(d<6?20:0)-(z===a.target?4:0),z])}B.sort((p,q)=>p[0]-q[0]);let t=null;for(let i=0;i<Math.min(3,B.length);i++)if(AI.sight(a,B[i][1])){t=B[i][1];break}if(t!==a.target){a.react=t?R(.10,.3):0;a.burst=0;a.target=t}}
const S={F:[],at:0};
/** Someone near him is changing magazines: he keeps firing and waits for his turn. */
const relais=a=>a.ammo<a.arm.size*.3&&a.ammo>0&&!a.target&&!(a.reload>0)&&!GR[a.s.g].M.some(o=>o!==a&&o.alive&&o.reload>0);
/** Something stands between his barrel and the target: he gets up, then steps aside. */
function mure(a,t){br.origin.set(a.x,a.y+(a.low?.95:1.45),a.z);MUR.set(t.x,t.y+1.1*(t.size??1),t.z).sub(br.origin);const D=MUR.length();br.direction.copy(MUR).divideScalar(D||1);const h=W.shot(br,D);return!!h&&h.distance<D-.5}
function brain(a,dt,near){const s=a.s;a.t=(a.t??0)+dt;
 if(s.bord){const q=s.bord();a.x=q[0];a.y=q[1];a.z=q[2];a.yaw=a.look=q[3];a.sol=a.y;a.v=a.vx=a.vz=0;a.low=true;a.target=null;PP.play(a,'accroupi');return}
 if(s.saut){const q=s.saut;q.t+=dt;const k=Math.min(1,q.t/q.T);a.x=q.a[0]+(q.b[0]-q.a[0])*k;a.z=q.a[2]+(q.b[2]-q.a[2])*k;a.y=q.a[1]+(q.b[1]-q.a[1])*k*k+Math.sin(k*Math.PI)*.42*(1-k*.4);a.sol=a.y;a.low=false;a.yaw+=ang(q.w-a.yaw)*Math.min(1,dt*9);a.look=a.yaw;PP.play(a,'saut');if(k>=1){s.saut=null;a.sol=undefined;c.sound('pas1',{x:a.x,y:a.y,z:a.z},.5,.8)}return}
 if(a.reload>0)a.reload-=dt;if(s.role){s.role(a,dt);fin(a,dt,near);return}
 a.wake-=dt;if(a.wake<0){a.wake=R(.18,.32);voit(a);s.mur=a.target&&mure(a,a.target)?(s.mur??0)+1:0;if(relais(a)){a.reload=a.arm.load*1.1;a.ammo=a.arm.size}}
 const t=a.target,d=t?Math.hypot(t.x-a.x,t.z-a.z):99,p=s.post;a.wx=a.wz=0;let stand=false;
 if(t){a.look=Math.atan2(-(t.x-a.x),-(t.z-a.z));a.aimp=clamp(Math.atan2(t.y+(t.eye??1.5)*.75*(t.size??1)-a.y-(a.low?1:1.42),d),-.9,.9);a.react-=dt}else a.aimp=0;
 const far=p?Math.hypot(p[0]-a.x,p[1]-a.z):0;
 if(p&&!s.arrive&&(!s.tient||far>30)){const run=!t||d>11;if(far<1.1){s.arrive=true;a.path=null}else{if(!a.path&&!a.asked&&(s.re=(s.re??0)-dt)<0){s.re=.8;AI.travel(a,p[0],p[1])}AI.follow(a,run?far>9?5.6:4.6:2.7,dt);if(!a.path&&!a.asked&&far<4)AI.go(a,p[0],p[1],3,dt,.6);if(run&&(a.wx||a.wz)){a.look=Math.atan2(-a.wx,-a.wz);a.aimp=0}stand=true;if(t&&!run)AI.shoot(a,t,d,dt)}}
 else if(t){if(d<3.4){const k=2.7/(d||1),j=AI.ix(a.x-(t.x-a.x)*k*.5,a.z-(t.z-a.z)*k*.5);if(!AI.wall[j]){a.wx=-(t.x-a.x)*k;a.wz=-(t.z-a.z)*k}stand=true}AI.shoot(a,t,d,dt)}
 else if((s.lt=(s.lt??0)-dt)<0){s.lt=R(1.6,3.6);a.look=s.base+R(-.75,.75)}
 if(t&&s.mur>2&&!stand){const q=1/(d||1),m=s.cote?1:-1;a.wx=-(t.z-a.z)*q*m*2.6;a.wz=(t.x-a.x)*q*m*2.6;const j=AI.ix(a.x+a.wx*.4,a.z+a.wz*.4);if(AI.wall[j]){s.cote^=1;a.wx=a.wz=0}stand=true}
 a.low=!stand&&!s.mur&&!(a.reload>0&&d<8)&&(s.genou||far<1.5||!!t&&d>6);fin(a,dt,near)}
function fin(a,dt,near){AI.slipping(a);const k=Math.min(1,dt*9);a.vx+=((a.wx||0)-a.vx)*k;a.vz+=((a.wz||0)-a.vz)*k;a.x+=a.vx*dt;a.z+=a.vz*dt;a.v=Math.hypot(a.vx,a.vz);const X=a.x-a.vx*dt,Z=a.z-a.vz*dt,Y=a.y;AI.place(a,dt,near);/* never up on a vehicle */if(a.sol-Y>.5){a.x=X;a.z=Z;a.y=a.sol=Y;a.vx=a.vz=0;a.path=null}AI.unstick(a,dt,near);a.yaw+=ang(a.look-a.yaw)*Math.min(1,dt*(a.target?10:6));a.pitch+=((a.aimp??0)-a.pitch)*Math.min(1,dt*8);a.eye=a.low?1.05:1.55;AI.legs(a)}
// ---------- The groups ----------
/** Five places round a point, facing the threat: something to hide behind when there is some, never two at the same spot. */
function posts(G,x,z,n){const C=[],Y=W.floor(x,z,(G.y??0)+3);for(let r=2.6;r<9.5;r+=1.15)for(let i=0;i<16;i++){const g=G.dir+i*Math.PI/8+r,X=x+Math.sin(g)*-r,Z=z+Math.cos(g)*-r,j=AI.ix(X,Z);if(!AI.free(j)||AI.wall[j]||!AI.linked(j))continue;const y=W.floor(AI.X(j),AI.Z(j),Y+2);if(Math.abs(y-Y)>1.6)continue;const f=Math.cos(ang(g-G.dir));let cv=0;for(const e of[.9,1.7])if(AI.wall[AI.ix(X-Math.sin(G.dir)*e,Z-Math.cos(G.dir)*e)])cv=1;C.push([cv*3.2+f*1.6-Math.abs(r-5)*.35+Math.random()*.8,AI.X(j),AI.Z(j)])}C.sort((a,b)=>b[0]-a[0]);const O=[];for(const q of C){if(O.length>=n)break;if(O.every(o=>Math.hypot(o[1]-q[1],o[2]-q[2])>2.3)&&!L.some(a=>a.alive&&a.s.g!==G.n&&a.s.post&&Math.hypot(a.s.post[0]-q[1],a.s.post[1]-q[2])<1.8))O.push(q)}while(O.length<n)O.push([0,x+R(-2,2),z+R(-2,2)]);return O.map(o=>[o[1],o[2]])}
/** The group takes new ground: first the ones of one half, the others cover, then they join. */
function avance(G,x,z){const M=G.M.filter(a=>a.alive&&!a.s.bord&&!a.s.role);G.x=x;G.z=z;G.set=true;if(!M.length)return;G.y=M[0].y;const P=posts(G,x,z,M.length);
 // Each takes the nearest free place.
 for(const a of M){let b=0,bd=1e9;P.forEach((p,i)=>{const d=Math.hypot(p[0]-a.x,p[1]-a.z);if(d<bd){bd=d;b=i}});const[p]=P.splice(b,1);Object.assign(a.s,{post:p,arrive:false,tient:a.s.i%2!==G.moit,base:Math.atan2(x-p[0],z-p[1]),re:0});a.path=null}G.moit^=1;G.mt=0;G.bond=true}
function mene(G,dt){const M=G.M.filter(a=>a.alive);if(!M.length)return;if(G.bond){G.mt+=dt;const go=M.filter(a=>!a.s.tient);if(go.every(a=>a.s.arrive)||G.mt>6.5){for(const a of M)a.s.tient=false;if(M.every(a=>a.s.arrive)||G.mt>14)G.bond=false}}
 if((G.t-=dt)>0)return;G.t=R(.45,.7);let sx=0,sz=0,n=0;const cx=M.reduce((s,a)=>s+a.x,0)/M.length,cz=M.reduce((s,a)=>s+a.z,0)/M.length;for(const z of S.F){const d=Math.hypot(z.x-cx,z.z-cz);if(d<55){const k=1/(4+d);sx+=(z.x-cx)*k;sz+=(z.z-cz)*k;n++}}const dir=n?Math.atan2(-sx,-sz):G.dir,turn=Math.abs(ang(dir-G.dir));if(n)G.dir=dir;
 const w=c.but?.(G)??null;if(!w)return;const far=Math.hypot(w[0]-G.x,w[1]-G.z);if(!G.set||far>(w[2]??14)&&!G.bond||turn>1.5&&!G.bond&&(G.tour=(G.tour??0)-1)<0){G.tour=9;avance(G,w[0],w[1])}
 if(!G.bond)for(const a of M)a.s.base=G.dir+(a.s.i-2)*.35}
let count=0;function tick(dt){if(!L.length)return;if((S.at-=dt)<0){S.at=.2;S.F=foes();for(const z of S.F)z.vise=0;for(const a of L)if(a.alive&&a.target)a.target.vise=(a.target.vise??0)+1}for(const G of GR)if(G)mene(G,dt)}
/** Off the vehicle: a small jump to the ground, then he belongs to his group. */
function descend(a,b,w){a.s.saut={t:0,T:.55,a:[a.x,a.y,a.z],b,w};a.s.bord=null;a.hidden=false}
/** They leave the world with their groups: a soldier without a group breaks the pictures. */
function stop(){for(const a of L){const i=AI.actors.indexOf(a);if(i>=0)AI.actors.splice(i,1);a.alive=false}L.length=0;GR.length=0;S.F=[]}
return{L,GR,add,tick,avance,descend,stop,alive:()=>L.reduce((n,a)=>n+(a.alive?1:0),0)}}
