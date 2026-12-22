// Survival against the dead: waves, giants, helicopters, money, guided missile, squad.
import * as T from 'three';
import {v3} from './monde.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
export function survival(c){
const{W,AI,PP,scene,phone,G}=c,V={met:new Set,kind:'',wave:0,left:0,wait:0,kills:0,best:+(localStorage.getItem('cz_vague')??0)},LIVE=phone?16:26;
// ---------- The way to the player, stairs included: spreads from their feet, a little at each picture ----------
const CE=.55,FR=17;let F=null,N=null;const cap=c.body.clone();cap.radius=.25;
const key=(i,j,h)=>(i+2000)*4000+(j+2000)+Math.round(h/1.1+20)*16e6;
function newField(){const p=AI.player,i=Math.round(p.x/CE),j=Math.round(p.z/CE);N={m:new Map,q:[[i,j,p.y]],at:0,x:p.x,y:p.y,z:p.z,rim:[]};N.m.set(key(i,j,p.y),{x:p.x,y:p.y,z:p.z,n:null,d:0})}
function spread(n){if(!N)return;const M=N.m;while(n-->0&&N.at<N.q.length&&M.size<4200){const[i,j,h]=N.q[N.at++],me=M.get(key(i,j,h));if(me.d>4&&AI.free(AI.ix(me.x,me.z)))N.rim.push(me);
   for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=(i+a)*CE,z=(j+b)*CE;if(Math.hypot(x-N.x,z-N.z)>FR)continue;const g=W.under(x,h+.9,z,2.4);if(g>h+.55||g<h-.55||g<-.9)continue;const k=key(i+a,j+b,g);if(M.has(k))continue;cap.start.set(x,g+.62,z);cap.end.set(x,g+1.35,z);if(W.touch(cap)){M.set(k,null);continue}M.set(k,{x,y:g,z,n:me,d:me.d+CE});N.q.push([i+a,j+b,g])}}
  if(N.at>=N.q.length||M.size>=4200){F=N;N=null}}
const inField=a=>{if(!F)return null;const i=Math.round(a.x/CE),j=Math.round(a.z/CE);for(const h of[0,.8,-.8]){const e=F.m.get(key(i,j,a.y+h));if(e)return e}for(const[p,q]of[[1,0],[-1,0],[0,1],[0,-1]]){const e=F.m.get(key(i+p,j+q,a.y));if(e)return e}return null};
// ---------- The dead ----------
const RUN={z_marche:.95,z_boite:.9,z_court:2.6,z_sprint:5};
function brain(a,dt,near){a.cry-=dt;if(a.cry<0){a.cry=R(4,11);if(near)c.growl(a,a.boss)}
  a.wake-=dt;if(a.wake<0){a.wake=R(.35,.6);let b=null,bd=1e9;for(const o of[AI.player,...AI.actors]){if(!o.alive||o.team==='z'||o.state==='saut')continue;const d=Math.hypot(o.x-a.x,o.z-a.z)+(o.player?0:3);if(d<bd){bd=d;b=o}}a.target=b}
  const t=a.target,s=a.size;if(!t){a.v=0;PP.play(a,'z_repos');AI.place(a,dt,near);return}const dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz),reach=.75+.45*s;if(a.hit<=0&&gift(a,t,d,dt,near)){if(a.alive)AI.place(a,dt,near);return}
  {const m=.55+.42*s;if(t.player&&d<m&&d>.01&&Math.abs(t.y-a.y)<1.8){a.x-=dx/d*(m-d);a.z-=dz/d*(m-d)}}
  if(a.hit>0){a.hit-=dt;a.look=Math.atan2(-dx,-dz);a.yaw+=ang(a.look-a.yaw)*Math.min(1,dt*8);if(!a.done&&a.hit<a.hitT*.5){a.done=true;if(d<reach+.45&&Math.abs(t.y-a.y)<1.6*s){const h=a.force;if(t.player)c.hurt(h,a);else AI.damage(t,h*1.4,a);if(a.boss&&d<4)c.shake(.12)}}AI.place(a,dt,near);return}
  if(d<reach&&Math.abs(t.y-a.y)<1.5*s){a.hit=a.hitT=a.boss?1.1:.85;a.done=false;a.vx=a.vz=0;PP.play(a,'z_frappe',a.boss?.75:1,true);return}
  let v=a.speed0;if(V.left+V.boss===0&&d>9&&!a.boss)v=Math.max(v,V.few?4.4:2.4);a.old=(a.old??0)+dt;if(a.old>45&&d>14&&hidden(a)){const p=place();if(p){a.old=0;a.x=p.x;a.z=p.z;a.y=p.y;a.path=null;a.sol=undefined}}let wx=0,wz=0,gone=false;if(a.boss){a.rush-=dt;if(a.rush<0){a.rush=R(6,11);a.dash=2.6}a.dash=Math.max(0,(a.dash??0)-dt);if(a.dash>0)v=6.2}
  const cell=t.player||Math.hypot(t.x-AI.player.x,t.z-AI.player.z)<10?inField(a):null;
  if(cell&&cell.d>1.2){a.path=null;const n=cell.n?.n??cell.n??t,q=Math.hypot(n.x-a.x,n.z-a.z)||1;wx=(n.x-a.x)/q;wz=(n.z-a.z)/q}
  else if(d<4&&Math.abs(t.y-a.y)<1){wx=dx/d;wz=dz/d}
  else{a.re-=dt;if(a.re<0){a.re=R(1.4,2.6)+d*.02;let g=t;if(t.player&&F?.rim.length){let b=1e9;for(const e of F.rim){const q=(e.x-a.x)**2+(e.z-a.z)**2+e.d*e.d*.3;if(q<b){b=q;g=e}}}AI.travel(a,g.x,g.z)}
    if(a.path){while(a.pi<a.path.length&&Math.hypot(a.path[a.pi][0]-a.x,a.path[a.pi][1]-a.z)<1.1)a.pi++;const p=a.path[a.pi];if(p){const q=Math.hypot(p[0]-a.x,p[1]-a.z);wx=(p[0]-a.x)/q;wz=(p[1]-a.z)/q}else a.path=null}
    // Somebody out of reach, right above: they climb the wall.
    if(!wx&&!wz&&d<9&&t.y>a.y+1.6){a.up=(a.up??0)+dt;if(a.up>3){a.y+=dt*2.6;a.sol=undefined;a.vy=0;a.x+=dx/Math.max(1,d)*dt*.5;a.z+=dz/Math.max(1,d)*dt*.5;PP.play(a,'z_court',1.2);if(a.y>t.y+.1){a.x+=dx*.8;a.z+=dz*.8;a.up=0}return}}else a.up=0;
    if(!wx&&!wz&&d>2){wx=dx/d;wz=dz/d}}
  const k=Math.min(1,dt*7);a.vx+=(wx*v-a.vx)*k;a.vz+=(wz*v-a.vz)*k;a.x+=a.vx*dt;a.z+=a.vz*dt;a.v=Math.hypot(a.vx,a.vz);if(a.v>.3)a.look=Math.atan2(-a.vx,-a.vz);a.yaw+=ang(a.look-a.yaw)*Math.min(1,dt*6);AI.place(a,dt,near);
  const clip=v>3.8?'z_sprint':v>1.7?'z_court':a.limp?'z_boite':'z_marche';PP.play(a,clip,clamp(Math.max(a.v,.5)/(RUN[clip]*s),.6,1.7));
  // Lost somewhere: comes back from another side, never in sight.
  a.far=d>150?(a.far??0)+dt:0;a.sx??=a.x;a.sz??=a.z;a.lost=(a.lost??0)+dt;if(a.lost>7){if(Math.hypot(a.x-a.sx,a.z-a.sz)<1&&d>12||a.far>6){const p=place();if(p&&hidden(a)){a.x=p.x;a.z=p.z;a.y=p.y;a.path=null}}a.lost=0;a.sx=a.x;a.sz=a.z}}
const dir=v3(),eye=v3();
const hidden=p=>{const cam=c.camera;cam.getWorldDirection(dir);eye.set(p.x-cam.position.x,0,p.z-cam.position.z).normalize();return dir.x*eye.x+dir.z*eye.z<.35*Math.hypot(dir.x,dir.z)||!AI.sight({x:cam.position.x,y:cam.position.y,z:cam.position.z,eye:0},{x:p.x,y:p.y,z:p.z,eye:1.6})};
/** A place not too close, on dry land, that nobody can see. */
function place(){const p=AI.player;for(let i=0;i<60;i++){const g=R(0,6.28),d=R(30,58),x=p.x+Math.cos(g)*d,z=p.z+Math.sin(g)*d,j=AI.ix(x,z);if(!AI.free(j)||W.terrain(x,z)<.8)continue;const q={x,z,y:W.floor(x,z,30)};if(hidden(q))return q}return null}
// The different dead: from which wave, how often, body, colour, size, life, speed, force, money.
const Z=['zombie1','zombie2','zombie3','zombie4'],KIN={marcheur:{n:1,w:10,k:Z,hp:1,v:1,f:1,pay:60},coureur:{n:2,w:3,k:['zombie1','zombie2'],hp:.65,v:0,run:[4.8,6.3],f:.8,pay:80,t:[1.15,.86,.80],nom:'Coureur'},cracheur:{n:4,w:1.6,k:['zombie3'],hp:1.1,v:1,f:.8,pay:130,t:[.72,1.32,.55],nom:'Cracheur'},gonfle:{n:6,w:1.1,k:['colosse'],s:1.12,hp:3.4,v:.75,f:1.5,pay:200,t:[.95,1.18,.62],nom:'Gonflé'},charge:{n:5,w:1.2,k:['raid'],hp:.9,v:0,run:[4.200,5.4],f:0,pay:150,t:[.95,.66,.60],nom:'Kamikaze'},blinde:{n:8,w:1.5,k:['raid'],s:1.06,hp:1.4,ar:1,v:1.25,f:1.35,pay:180,t:[.50,.56,.52],nom:'Blindé'},hurleur:{n:9,w:.8,k:['zombie4'],hp:1.5,v:1.3,f:.8,pay:220,t:[1.45,1.4,1.35],nom:'Hurleur'}};
const draft=n=>{if(V.kind&&Math.random()<.8)return V.kind;const L=Object.entries(KIN).filter(([,k])=>n>=k.n);let t=L.reduce((a,[,k])=>a+k.w,0)*Math.random();for(const[id,k]of L)if((t-=k.w)<=0)return id;return'marcheur'};
function born(boss){const p=place();if(!p)return false;const n=V.wave,type=boss?'boss':draft(n),K=KIN[type]??{},r=Math.random(),fast=clamp((n-1)*.09,0,.7),v=boss?1.9+n*.03:K.run?R(...K.run)+Math.min(.9,n*.04):(r<fast*.35?4.2+Math.min(1.6,n*.07):r<fast+.25?2.5+Math.min(1.2,n*.07):1.35+n*.05)*K.v,size=boss?1.6:(K.s??1)*R(.95,1.05);
  if(!boss&&K.nom&&!V.met.has(type)){V.met.add(type);c.say('NOUVEAU : '+K.nom.toUpperCase()+' · '+{coureur:'il court vite',cracheur:'il crache de l’acide de loin',gonfle:'il explose en gaz, reste loin',charge:'il se fait sauter sur toi, tire-lui dessus de loin',blinde:'vise la tête',hurleur:'son cri réveille les autres'}[type],4)}
  AI.add(boss?'colosse':pick(K.k),{...p,team:'z',name:boss?'Mastodonte':K.nom??'Zombie',brain,boss,type,size,hp:boss?1500+n*220:(55+n*14)*K.hp,armor:K.ar?90+n*14:0,speed0:v,force:boss?48:Math.min(38,13+n)*K.f,limp:Math.random()<.4,cry:R(0,5),re:0,rush:R(3,7),hit:0,spit:R(2,4),clip0:'z_repos',tint:boss?[1,1,1]:(K.t??[1,1,1]).map(x=>x*R(.92,1.08)),look:0});if(boss)c.say('MASTODONTE !',3);return true}
// ---------- Acid, gas, explosions of the dead ----------
const drops=[],gas=[],late=[],GOO=new T.MeshBasicMaterial({color:new T.Color(.55,1.5,.25)}),ball=new T.SphereGeometry(.13,10,8);
function spit(a,t){const o=new T.Mesh(ball,GOO),d=Math.hypot(t.x-a.x,t.z-a.z),T_=clamp(d/15,.35,1.3),y=a.y+1.55;o.position.set(a.x-Math.sin(a.yaw)*.4,y,a.z-Math.cos(a.yaw)*.4);scene.add(o);drops.push({o,v:v3((t.x+(t.vx??0)*T_*.6-a.x)/T_,(t.y+1.1-y)/T_+4.9*T_,(t.z+(t.vz??0)*T_*.6-a.z)/T_),t:3,a});c.growl(a,false)}
function acid(dt){for(let i=drops.length;i--;){const b=drops[i],p=b.o.position;b.v.y-=9.8*dt;b.t-=dt;p.addScaledVector(b.v,dt);if(Math.random()<dt*40)c.puff(p,v3(0,.2,0),.35,.25,0x7fae35);const q=AI.player,h=q.alive&&Math.hypot(p.x-q.x,p.y-q.y-1,p.z-q.z)<.85,g=p.y<W.under(p.x,p.y+.6,p.z,.9)+.08;if(h||g||b.t<0){if(h)c.hurt(11+V.wave*.7,b.a);if(g&&gas.length<9)gas.push({x:p.x,y:p.y,z:p.z,r:1.5,t:3.2,f:.5});for(let k=0;k<5;k++)c.puff(p,v3(R(-1.5,1.5),R(.5,2),R(-1.5,1.5)),.5,.6,0x86b93a);scene.remove(b.o);drops.splice(i,1)}}
  for(let i=gas.length;i--;){const g=gas[i];g.t-=dt;if(g.t<=0){gas.splice(i,1);continue}if(Math.random()<dt*g.r*5)c.puff(v3(g.x+R(-g.r,g.r)*.7,g.y+R(.1,.9),g.z+R(-g.r,g.r)*.7),v3(R(-.3,.3),.35,R(-.3,.3)),1.3,g.r*.55,0x7c9a3c);const q=AI.player;if(q.alive&&Math.hypot(q.x-g.x,q.z-g.z)<g.r&&Math.abs(q.y-g.y)<2){g.w=(g.w??0)-dt;if(g.w<=0){g.w=.5;c.hurt(g.f*(6+V.wave*.35),{name:'le gaz',x:g.x,z:g.z})}}}
  for(let i=late.length;i--;){const e=late[i];if((e.t-=dt)<=0){late.splice(i,1);c.boom(v3(e.x,e.y+.6,e.z),e.r,e.d,e.by)}}}
/** What each kind does besides walking and biting. True: it has done its turn. */
function gift(a,t,d,dt,near){if(a.type==='cracheur'){a.spit-=dt;if(a.spit<0&&d>4.5&&d<21&&AI.sight(a,t)){a.spit=R(2.8,4.4);a.look=a.yaw=Math.atan2(-(t.x-a.x),-(t.z-a.z));PP.play(a,'z_frappe',1.2,true);a.hit=a.hitT=.8;a.done=true;spit(a,t);return true}}
  else if(a.type==='charge'){if(d<9){a.beep=(a.beep??0)-dt;if(a.beep<0){a.beep=clamp(d*.06,.09,.5);a.flash=1;c.tone?.(1700,.10/(1+d*.2),.05)}}if(d<2.1&&Math.abs(t.y-a.y)<1.6){AI.damage(a,1e5,null,false);return true}}
  else if(a.type==='hurleur'){a.spit-=dt;if(a.spit<0&&d<34){a.spit=R(9,13);PP.play(a,'z_frappe',.7,true);a.hit=a.hitT=1.1;a.done=true;c.growl(a,true);let n=0;for(const o of AI.actors)if(o.alive&&o.team==='z'&&o!==a&&!o.boss&&Math.hypot(o.x-a.x,o.z-a.z)<24){o.speed0=Math.min(6.2,Math.max(o.speed0*1.35,3.6));n++}for(let k=0;k<6;k++)c.puff(v3(a.x,a.y+1.7,a.z),v3(R(-3,3),1,R(-3,3)),.6,1,0xb9b4a4);if(n>4)c.say('LE HURLEUR LES ENRAGE',2);return true}}
  return false}
// ---------- Helicopters that hunt ----------
const sky=[];function hunter(){let h=sky.find(h=>!h.on);if(!h){if(sky.length>2)return;h={o:new T.Group,near:W.single('attaque'),far:W.single('attaque','far'),rotor:W.single('rotor_attaque'),tail:W.single('rotor_queue_attaque'),p:v3(),v:v3()};h.rotor.position.set(0,3.576,0);h.tail.position.set(-.197,3.186,9.036);h.o.add(h.near,h.far,h.rotor,h.tail);h.o.rotation.order='YXZ';scene.add(h.o);sky.push(h)}
  const p=AI.player,a=R(0,6.28);h.p.set(p.x+Math.cos(a)*300,75,p.z+Math.sin(a)*300);h.v.set(0,0,0);Object.assign(h,{on:true,hp:900+V.wave*130,a,s:pick([-1,1]),fire:3,burst:0,down:0,yaw:0,pitch:0,roll:0});h.o.visible=true;c.say('HÉLICOPTÈRE ENNEMI',3)}
const from=v3(),to=v3();
function fly(h,dt){const p=AI.player;h.rotor.rotation.y+=dt*30;h.tail.rotation.x+=dt*60;
  if(h.down>0){h.down+=dt;h.v.y-=9*dt;h.p.addScaledVector(h.v,dt);h.yaw+=dt*(2+h.down*2);h.roll+=dt*.5;if(Math.random()<dt*30)c.puff(h.p,v3(R(-1,1),2,R(-1,1)),1.6,5,0x2a2825);if(h.p.y<Math.max(0,W.floor(h.p.x,h.p.z,h.p.y))+1.2||h.down>9){h.on=false;h.o.visible=false;c.boom(h.p,11,260,AI.player)}}
  else{h.a+=h.s*dt*.24;const r=48,g=Math.max(0,W.terrain(h.p.x,h.p.z)),tx=p.x+Math.cos(h.a)*r,tz=p.z+Math.sin(h.a)*r,ty=Math.max(g,p.y)+25+Math.sin(h.a*3)*4;to.set(tx-h.p.x,ty-h.p.y,tz-h.p.z);const l=to.length();to.multiplyScalar(Math.min(26,l*.8)/Math.max(l,.01));h.v.lerp(to,Math.min(1,dt*1.3));h.p.addScaledVector(h.v,dt);
    const want=Math.atan2(-(p.x-h.p.x),-(p.z-h.p.z)),d=Math.hypot(p.x-h.p.x,p.z-h.p.z);h.yaw+=ang(want-h.yaw)*Math.min(1,dt*2);const vf=-Math.sin(h.yaw)*h.v.x-Math.cos(h.yaw)*h.v.z,vs=Math.cos(h.yaw)*h.v.x-Math.sin(h.yaw)*h.v.z;h.pitch+=(-clamp(vf*.02+.12,-.3,.35)-h.pitch)*Math.min(1,dt*2);h.roll+=(-clamp(vs*.022,-.4,.4)-h.roll)*Math.min(1,dt*2);
    h.fire-=dt;if(h.fire<0&&d<75&&p.alive){if(h.burst<=0){h.burst=16;h.see=AI.sight({x:h.p.x,y:h.p.y,z:h.p.z,eye:0},p)}if(h.see){h.fire=.075;h.burst--;from.set(h.p.x-Math.sin(h.yaw)*5.4,h.p.y+.4,h.p.z-Math.cos(h.yaw)*5.4);const hit=Math.random()<(Math.hypot(p.vx,p.vz)>5?.10:.2),m=hit?.2:1.8;to.set(p.x+R(-m,m),p.y+(hit?1.2:0),p.z+R(-m,m));c.tracer(from,to,'762');c.sound('tir2',from,1.2);if(hit)c.hurt(8+V.wave*.4,{name:'l’hélicoptère',x:h.p.x,z:h.p.z});else if(Math.random()<.5)c.puff(to,v3(0,1.5,0),.5,1.2,0x8d7b5d)}else{h.burst=0;h.fire=1.2}if(h.burst<=0)h.fire=R(2.2,3.8)}}
  h.o.position.copy(h.p);h.o.rotation.set(h.pitch,h.yaw,h.roll);const q=h.p.distanceTo(c.camera.position);h.near.visible=q<(phone?70:140);h.far.visible=!h.near.visible}
const o1=v3();
/** A bullet against the helicopters. */
function shot(ray,far){for(const h of sky){if(!h.on||h.down)continue;o1.copy(h.p).sub(ray.origin);o1.y+=1.6;const t=o1.dot(ray.direction);if(t<0||t>far+4)continue;for(const k of[-3.4,-.6,2.2,5.5]){to.set(h.p.x+Math.sin(h.yaw)*k,h.p.y+1.7,h.p.z+Math.cos(h.yaw)*k).sub(ray.origin);const u=to.dot(ray.direction);if(to.lengthSq()-u*u<(k>5?.5:2.2))return{h,d:u}}}return null}
function hurtHeli(h,d){h.hp-=d;if(h.hp<=0&&!h.down){h.down=.01;h.v.y=1;c.pay(900,'Hélicoptère abattu');V.kills++}}
function blast(p,r,d){for(const h of sky)if(h.on&&!h.down&&h.p.distanceTo(p)<r+5)hurtHeli(h,d)}
// ---------- Waves ----------
function next(){V.wave++;const n=V.wave;V.left=Math.min(150,5+n*5);V.kind=n>4&&n%5===3?'coureur':n>7&&n%5===2?'charge':n>9&&n%5===4?'blinde':'';V.boss=n%5===0?1+Math.floor(n/10):0;V.heli=n>=4&&(n%3===1||n%5===0)?1+Math.floor(n/12):0;V.gap=0;V.total=V.left+V.boss;c.say(`VAGUE ${n} · `+(n%5===0?'MASTODONTES':V.kind?{coureur:'ILS COURENT TOUS',charge:'KAMIKAZES',blinde:'BLINDÉS'}[V.kind]:V.total+' zombies'),3.5);c.drum()}
function begin(){Object.assign(V,{wave:0,left:0,wait:12,boss:0,heli:0,kills:0,heads:0,total:0,turrets:0});F=N=null;for(const h of sky){h.on=false;h.o.visible=false}AI.S.skill=1.25;c.say('SURVIE : tiens le plus longtemps possible',4)}
function squad(){const p=AI.player;for(let i=0;i<5;i++){const g=i*1.26,x=p.x+Math.cos(g)*5,z=p.z+Math.sin(g)*5,j=AI.nearFree(x,z),a=AI.add(pick(['soldat','soldat2','raid']),{team:0,ally:true,slot:i,name:'Escouade '+(i+1),hp:420,armor:100,lv:Math.min(6,V.wave*.35)});AI.arm(a,i===4?2:i%2);const tx=j>=0?AI.X(j):x,tz=j>=0?AI.Z(j):z;AI.drop(a,tx+R(-6,6),95+i*6,tz+R(-6,6),tx,tz)}c.say('L’ESCOUADE ARRIVE',3)}
const count=()=>AI.actors.reduce((n,a)=>n+(a.alive&&a.team==='z'?1:0),0),friends=()=>AI.actors.reduce((n,a)=>n+(a.alive&&a.ally?1:0),0);
function tick(dt){const p=AI.player;if(p.alive){if(!N&&(!F||Math.hypot(F.x-p.x,F.z-p.z)>1.1||Math.abs(F.y-p.y)>.7))newField();spread(phone?70:220)}
  acid(dt);for(const h of sky)if(h.on)fly(h,dt);const n=count(),live=Math.min(phone?16:34,LIVE-6+V.wave);
  V.few=n<=3;if(V.wait>0){V.wait-=dt;if(V.wait<=0)next();return}
  V.gap-=dt;if(V.gap<=0&&n<live&&p.alive){if(V.left>0){if(born())V.left--;V.gap=Math.max(.16,1.1-V.wave*.07)}else if(V.boss>0){if(born(true))V.boss--;V.gap=2}}if(V.heli>0&&V.left<V.total*.7){V.heli--;hunter()}
  if(!V.left&&!V.boss&&!n&&!sky.some(h=>h.on)){const g=250+V.wave*60;c.pay(g,'Vague '+V.wave+' terminée');c.event('vagues');V.wait=15;if(V.wave>V.best){V.best=V.wave;try{localStorage.setItem('cz_vague',V.best)}catch{}}for(const a of AI.actors)if(a.ally)a.hp=Math.min(420,a.hp+150)}}
function fell(a,by,head){if(a.team!=='z'){if(a.ally)c.log(a.name+' est tombé');return}V.kills++;if(a.type==='charge')late.push({x:a.x,y:a.y,z:a.z,r:6.5,d:260,t:.09,by:by??a});if(a.type==='gonfle'){gas.push({x:a.x,y:a.y,z:a.z,r:4.2,t:8,f:1});for(let k=0;k<14;k++)c.puff(v3(a.x,a.y+1,a.z),v3(R(-4,4),R(1,4),R(-4,4)),1.1,1.6,0x86a83c)}if(by&&(by.player||by.ally)){c.pay((a.boss?900:KIN[a.type]?.pay??60)+(head?40:0));if(by.player)c.event('zombies')}}
const skip=()=>{if(V.wait>1.5&&V.wave>=0)V.wait=1.5};
function stop(){for(const b of drops)scene.remove(b.o);drops.length=gas.length=late.length=0;for(const h of sky){h.on=false;h.o.visible=false}F=N=null}
return{V,begin,tick,shot,hurtHeli,blast,fell,squad,count,friends,stop,skip,sky}}
