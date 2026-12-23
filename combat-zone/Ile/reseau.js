// Two players on two computers. The one who made the room (the host) runs the world: bots, zone, waves, things on the ground.
// The other one (the guest) runs only their own body and weapon, and shows what the host tells, twenty times a second.
import * as T from 'three';
import {v3} from './monde.js';
import {thread} from './lien.js';
const f2=x=>Math.round(x*100)/100,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),RATE=1/20;
/** g: what the game lends (read late, it is built after us). */
export function network(g){
const N={live:false,on:false,host:false,guest:false,name:'Ton ami',mode:'',other:null,pending:false,wait:false,ping:0},say=t=>UI.say(t);
let t0=0,ids=new Map,told=new Set,wake=null;
const L=thread({open(){N.live=true;UI.state('');L.send({k:'salut',v:g.version,n:g.name()});UI.draw()},message:hear,closed(why){const was=N.on;if(N.wait)g.stay();N.live=false;N.wait=N.invite=false;if(was)gone(why||'Ton ami est parti');N.host=N.guest=false;UI.draw(why)},state:(t,bad)=>UI.state(t,bad)});
const send=o=>L.send(o);
// ---------- The body of the other one ----------
function friend(){const arene=g.BR.G.arene;const same=N.mode!=='versus',a=g.AI.add('soldat2',{remote:true,brain:ghost,team:same?0:'ami',ally:same,name:N.name,hp:100,armor:0,puppet:N.guest,tint:[1.02,1,.94],hidden:true,x:0,y:-50,z:0});a.sol=undefined;N.other=a;if(arene)g.BR.AM.mate(a);else if(same)g.BR.G.mate=a;return a}
/** Goes smoothly from one message to the next. */
function glide(a,dt){a.gt=Math.min(1.6,(a.gt??1)+dt/(a.gT??.06));const k=Math.min(1.15,a.gt);if(a.p1){a.x=a.p0[0]+(a.p1[0]-a.p0[0])*k;a.y=a.p0[1]+(a.p1[1]-a.p0[1])*k;a.z=a.p0[2]+(a.p1[2]-a.p0[2])*k;a.yaw+=g.AI.ang(a.p1[3]-a.yaw)*Math.min(1,dt*16);a.pitch+=(a.p1[4]-a.pitch)*Math.min(1,dt*14)}}
function aimAt(a,x,y,z,yaw,pitch){const t=performance.now()/1000,T0=clamp(t-(a.gl??t),.03,.25);a.gl=t;const jump=!a.p1||Math.hypot(x-a.x,z-a.z)>14||Math.abs(y-a.y)>12;a.p0=jump?[x,y,z]:[a.x,a.y,a.z];if(jump){a.x=x;a.y=y;a.z=z;a.yaw=yaw}a.p1=[x,y,z,yaw,pitch];a.gT=(a.gT??.06)*.7+T0*.3;a.gt=0}
function ghost(a,dt){glide(a,dt);const s=a.st;if(!s)return;a.sol=s.fly?undefined:a.y;if(s.fly){g.PP.play(a,'voile',1);a.veil=s.fly===2}else{a.veil=false;g.AI.legs(a)}a.noise=Math.max(0,(a.noise??0)-dt)}
const MODE=['sol','avion','chute','voile','pickup','helico','tyro','missile','mort','spec'];
/** I may still come back by the duel: nobody has won yet. */
const duelling=()=>{const G=g.BR.G;return G.duel||N.mode==='versus'&&G.dead>0&&!G.duelDone&&!G.spec?1:0};
/** What I am doing, for the other one. */
function mine(){const G=g.BR.G,s=g.self(),up=G.on&&!G.dead&&!G.duel&&!G.spec&&s.mode!=='spec'&&s.mode!=='mort';return[f2(s.x),f2(s.y),f2(s.z),f2(s.yaw),f2(clamp(s.pitch,-1.1,1.1)),MODE.indexOf(s.mode),s.gun,up?1:0,f2(s.vx),f2(s.vz),s.ride,(s.low?1:0)|(s.reload?2:0)|(s.aim?4:0),Math.ceil(G.hp),Math.ceil(G.armor),duelling()]}
function theirs(m){const a=N.other;if(!a)return;const[x,y,z,yaw,pitch,md,gun,up,vx,vz,ride,fl,hp,ar,duel]=m,mode=MODE[md];N.pending=!!duel;N.ride=ride;if(!up){a.up=false;if(duel&&mode!=='mort'||mode==='spec'){a.hidden=true;if(a.alive){a.alive=false;a.dead=9}}return}
 if(!a.alive||!a.up){a.alive=true;a.dead=0;a.p1=null;a.clip='';g.PP.play(a,'repos');a.up=true}aimAt(a,x,y,z,yaw,pitch);a.hidden=mode==='avion'||ride!==-1;a.ride=ride!==-1;a.vx=vx;a.vz=vz;a.v=Math.hypot(vx,vz);a.low=!!(fl&1);a.reload=fl&2?1:0;a.target=fl&4?a:null;a.eye=a.low?1.05:1.5;a.hp=hp;a.armor=ar;a.st={fly:mode==='chute'||mode==='missile'?1:mode==='voile'?2:0};if(gun>=0){const w=g.ARMS[gun];if(a.arm!==w){a.arm=w;a.gun=w.n}}else a.arm=a.gun=null;if(a.target===a)a.target=a.v<.5?a:null}
// ---------- What the host tells ----------
const CL=()=>N.clips??=Object.keys(g.PP.clips),who=a=>a===g.AI.player?(N.host?'H':'G'):a?.remote?(N.host?'G':'H'):a?.id??0;
const person=id=>id===(N.host?'H':'G')?g.AI.player:id===(N.host?'G':'H')?N.other:N.host?g.AI.actors.find(a=>a.id===id):ids.get(id);
function snapshot(){const A=[],fresh=[],G=g.BR.G,V=g.BR.SV.V;for(const a of g.AI.actors){if(a.remote||a.duel||!a.alive)continue;if(!told.has(a.id)){told.add(a.id);fresh.push([a.id,a.kind,a.name,typeof a.team==='number'?a.team:a.team,f2(a.size),a.tint.map(f2),a.type??0,a.boss?1:0,a.ally?1:0])}
   A.push([a.id,f2(a.x),f2(a.y),f2(a.z),f2(a.yaw),f2(a.pitch),CL().indexOf(a.clip),f2(a.speed),(a.hidden?1:0)|(a.veil?2:0)|(a.low?4:0)|(a.state==='saut'?8:0)|(a.state==='avion'?16:0)|(a.type==='garde'&&(a.bris>0||a.hit>0)?32:0),a.arm?a.arm.i:-1,a.cuts??0,Math.ceil(a.hp)])}
 const z=G.zone,n=G.next,o={k:'s',m:mine(),a:A,tr:[f2(g.TR.s),f2(g.TR.wait)]};if(fresh.length)o.n=fresh;
 if(G.arene)o.v=g.BR.AM.state();else if(G.survie)o.w=[V.wave,V.left,V.boss,f2(V.wait),V.total,f2(V.alone??0),V.kind,...g.BR.SV.sky.map(h=>h.on?[f2(h.p.x),f2(h.p.y),f2(h.p.z),f2(h.yaw),f2(h.pitch),f2(h.roll),h.down?1:0]:0)];else o.z=[f2(z.x),f2(z.z),f2(z.r),n?[f2(n.x),f2(n.z),f2(n.r)]:0,G.phase,f2(G.left),G.closing?1:0,G.end?1:0];return o}
function apply(o){const G=g.BR.G,t=performance.now();for(const[id,kind,name,team,size,tint,type,boss,ally]of o.n??[]){const old=ids.get(id);if(old?.alive&&g.AI.actors.includes(old))continue;const a=g.AI.add(kind,{name,team,size,tint,type:type||undefined,boss:!!boss,ally:!!ally,puppet:true,brain:puppet,hidden:true,cry:Math.random()*5,clip0:kind==='chien'?'c_repos':team==='z'?'z_repos':'repos'});ids.set(id,a);a.net=id}
 const here=new Set;for(const[id,x,y,z,yaw,pitch,clip,speed,fl,gun,cuts,hp]of o.a){here.add(id);const a=ids.get(id);if(!a?.alive)continue;aimAt(a,x,y,z,yaw,pitch);const c=CL()[clip];if(c&&(a.clip!==c||a.cuts0!==cuts))g.PP.play(a,c,speed,a.cuts0!==undefined&&a.cuts0!==cuts);a.speed=speed;a.cuts0=cuts;a.hidden=!!(fl&1);a.veil=!!(fl&2);a.low=!!(fl&4);if(fl&32)a.bris=.25;a.state=fl&16?'avion':fl&8?'saut':'libre';a.sol=fl&24?undefined:0;a.eye=a.low?1.05:1.55;a.hp=hp;if(gun>=0){const w=g.ARMS[gun];a.arm=w;a.gun=w.n}}
 // Somebody one has never been told about (the map was still opening): asks who it is.
 if(t-(N.ask??0)>500){const all=new Set(g.AI.actors),L=[...here].filter(id=>{const a=ids.get(id);return!a||a.alive&&!all.has(a)});if(L.length){N.ask=t;send({k:'qui',L})}}
 // Somebody the host no longer speaks of has gone.
 for(const[id,a]of ids)if(!here.has(id)){if(a.alive&&(a.miss=(a.miss??0)+1)>6){a.alive=false;a.hidden=true;a.dead=30}}else a.miss=0;
 N.seen=t;N.roster=N.roster||o.a.length>0;if(o.tr){const[s,w]=o.tr;if(w>0){if(g.TR.wait<=0)g.TR.wait=w}else if(g.TR.wait>0||Math.abs(g.TR.s-s)>2.2)g.TR.s=s}
 if(o.z){const[x,z,r,n,ph,left,cl,end]=o.z,was=G.closing,p=G.phase;G.zone={x,z,r};G.next=n?{x:n[0],z:n[1],r:n[2]}:null;G.phase=ph;G.left=left;G.closing=!!cl;G.end=!!end;if(!was&&cl)g.BR.shout('La zone se referme !');else if(ph>p&&n)g.BR.shout('Nouvelle zone sur la carte')}
 if(o.w)g.BR.SV.mirror(o.w);if(o.v&&G.arene)g.BR.AM.mirror(o.v)}
/** Somebody of the host's world, on the guest's screen. */
function puppet(a,dt,near){glide(a,dt);if(a.sol!==undefined)a.sol=a.y;a.v=a.p1&&a.p0?Math.hypot(a.p1[0]-a.p0[0],a.p1[2]-a.p0[2])/Math.max(.03,a.gT):0;a.vx=a.p1?(a.p1[0]-a.p0[0])/Math.max(.03,a.gT):0;a.vz=a.p1?(a.p1[2]-a.p0[2])/Math.max(.03,a.gT):0;if(a.team!=='z')g.AI.hips(a);a.noise=Math.max(0,(a.noise??0)-dt);if(a.team==='z'){a.cry-=dt;if(a.cry<0){a.cry=4+Math.random()*7;if(near)g.growl(a,a.boss)}}}
// ---------- Cars ----------
const car=i=>g.cars.find(c=>c.id===i);
function carsOut(dt){const o=[];for(const c of g.cars){c.other=Math.max(0,(c.other??0)-dt);const me=c===g.ride();if(c.other>0&&!me)continue;const move=Math.abs(c.v)>.05||c.vel.lengthSq()>.02||c.air||c.rpm>.02;if(me||move||c.dirty>0||N.host&&c.dead){if(!me&&!move)c.dirty=Math.max(0,(c.dirty??0)-1);else c.dirty=6;if(me||move||c.dirty%2===0||N.host&&(c.dead*4|0)%4===0)o.push([c.id,f2(c.p.x),f2(c.p.y),f2(c.p.z),f2(c.yaw),f2(c.pitch),f2(c.roll),f2(c.v),f2(c.rpm),Math.ceil(c.hp),c.dead?Math.ceil(c.dead):0,me?1:0])}}return o}
function carsIn(L){for(const[i,x,y,z,yaw,pitch,roll,v,rpm,hp,dead,busy]of L){const c=car(i);if(!c||c===g.ride())continue;c.other=.6;c.busy=!!busy;c.to=[x,y,z,yaw,pitch,roll];c.spd=v;c.rpm=rpm;if(dead&&!c.dead)g.char(c,dead);else if(!dead&&c.dead)g.mend(c);c.hp=hp}}
/** Moves the cars driven by the other one. */
function carsMove(dt){for(const c of g.cars){if(!(c.other>0)||!c.to||c===g.ride())continue;const k=Math.min(1,dt*13),[x,y,z,w,p,r]=c.to;if(Math.hypot(x-c.p.x,z-c.p.z)>15)c.p.set(x,y,z);c.p.x+=(x-c.p.x)*k;c.p.y+=(y-c.p.y)*k;c.p.z+=(z-c.p.z)*k;c.yaw+=g.AI.ang(w-c.yaw)*k;c.pitch+=(p-c.pitch)*k;c.roll+=(r-c.roll)*k;c.v=0;c.vel.set(0,0,0);g.spin(c,c.spd??0,dt)}}
// ---------- Things on the ground ----------
const flat=i=>{const{on,l,f,...o}=i;for(const k of['x','y','z'])o[k]=f2(o[k]);o.r=f2(o.r);if(on){o.on=g.TR.cars.indexOf(on);o.l=[f2(l.x),f2(l.y),f2(l.z)]}return o};
const back=o=>{if(o.on!==undefined){o.on=g.TR.cars[o.on];o.l=v3(...o.l)}return o};
// ---------- What comes in ----------
const START_=()=>{const G=g.BR.G;return{k:'monde',items:G.items.map(flat),coffres:g.BR.CH.all.map(q=>[f2(q.x),f2(q.y),f2(q.z),q.b?1:0,f2(q.r),q.open?1:0]),avion:g.planeOf(),moi:(s=>[s.x,s.y,s.z])(g.self()),co:G.survie?g.BR.CO.S.src:undefined}};
function hear(o){const G=g.BR.G;if(!N.on&&!/^(salut|lance|debut|pret)$/.test(o.k))return;switch(o.k){
 case'salut':N.name=String(o.n||'Ton ami').slice(0,16);if(o.v!==g.version){UI.state('Vous n’avez pas la même version du jeu. Prenez tous les deux le dernier fichier.',true);N.bad=true}else N.bad=false;UI.draw();break;
 case'lance':N.mode=o.m;N.carte=o.c;N.invite=true;UI.invite();break;
 case'debut':break;case'pret':if(N.host&&N.wait){N.wait=false;enter()}break;
 case'monde':if(!N.guest||!G.on)break;G.items.length=0;for(const i of o.items)G.items.push(back(i));g.BR.CH.all.length=0;for(const[x,y,z,b,r,op]of o.coffres)g.BR.CH.all.push({x,y,z,b,r,o:op,open:!!op,g:op?9:0});if(G.arene)break;if(o.avion)g.planeIs(o.avion);else g.near(o.moi);if(o.co)g.BR.CO.begin(o.co);break;
 case's':N.last=performance.now();if(!G.on||!N.on)break;if(o.m)theirs(o.m);if(o.c)carsIn(o.c);if(o.a&&N.guest)apply(o);break;
 case'qui':if(N.host&&Array.isArray(o.L))for(const i of o.L)told.delete(i);break;
 case'tir':{const a=person(o.i);if(!a||!G.on)break;const p=o.p?v3(...o.p):g.muzzle(a),q=v3(...o.q);g.tracer(p,q,o.c);if(o.s&&a.sT!==performance.now())g.sound(o.s,p,.8);a.noise=1.6;a.recul=1;if(a.remote)a.shown=1;break}
 case'touche':{const a=person(o.i);if(N.host&&a&&a!==N.other&&a.alive){g.AI.S.boum=o.b?1:0;g.AI.damage(a,o.d,N.other,o.h);g.AI.S.boum=0}break}
 case'mal':{if(!G.on)break;const a=person(o.i);g.BR.hurt(o.d,'Éliminé par '+(a?.name??N.name),false,a&&a!==g.AI.player?a:undefined);break}
 case'mort':{const a=person(o.i),by=person(o.b);if(!a||!G.on)break;if(a===N.other){N.pending=!!o.p;a.hidden=false;a.up=false;if(a.alive)g.AI.kill(a,by===a?null:by,o.h);break}if(N.guest&&a.alive){g.AI.S.boum=o.x?1:0;g.AI.kill(a,by,o.h);g.AI.S.boum=0}break}
 case'objet':if(N.guest&&G.on)g.BR.lay(back(o.o),o.de,o.j);break;
 case'jette':if(N.host&&G.on)g.BR.drop(o.o,o.o.x,o.o.y,o.o.z,o.de,o.j);break;
 case'pris':{const i=G.items.findIndex(i=>i.id===o.i);if(i>=0)G.items.splice(i,1);break}
 case'coffre':{const q=g.BR.CH.all[o.i];if(q){q.open=true;q.h=o.h;q.by=null;if(o.far){q.o=1;q.g=9}else g.sound('pompe',q,.5,.6)}break}
 case'colis':if(G.on){const c=g.BR.CH.parcel(o.x,o.z,false);c.nid=o.i;c.theirs=o.own&&N.mode!=='versus';if(!o.own)g.BR.shout('COLIS EN APPROCHE : suis la fumée rouge',4)}break;
 case'colisouvert':{const c=g.BR.CH.drops.find(c=>c.nid===o.i);if(c)c.open=true;break}
 case'boum':if(G.on)g.boomFrom(v3(...o.p),o.r,o.d,person(o.b));break;
 case'grenade':if(G.on)g.ghostNade(v3(...o.p),v3(...o.v),o.t);break;
 case'renfort':if(G.on)g.BR.K.ghost(o);break;case'renfortfin':if(G.on)g.BR.K.off(o);break;
 case'chien':if(G.on){const a=person(o.i);if(N.host){if(a)a.hold=0}else if(a&&!g.BR.SV.BT.pin(a)){send({k:'chien',i:o.i});g.BR.hurt(12,'Éliminé par '+a.name,false,a)}}break;case'troupe':if(G.on&&N.host&&N.other?.alive&&!g.BR.SV.friends(o.q))g.BR.SV.squad(o.q,N.other);break;case'courant':if(G.on)g.BR.CO.start(true);break;case'passe':if(G.on&&N.host)g.BR.SV.skip();break;case'gel':{const a=person(o.i);if(N.host&&a?.alive&&a!==N.other)a.gel=2.5;break}
 case'crache':if(G.on)g.BR.SV.acidFrom(v3(...o.p),v3(...o.v));break;
 case'auto':{const c=car(o.i);if(c){c.other=0;c.dirty=6;N.force=true;g.wreck(c,o.d,N.other);N.force=false}break}
 case'helico':{const h=g.BR.SV.sky[o.i];if(h?.on)g.BR.SV.hurtHeli(h,o.d,N.other);break}
 case'manche':g.BR.Z.his({w:+o.w||0,k:+o.n||0,h:+o.h||0,d:+o.d||0,e:+o.e||0,p:+o.p||0,r:+o.r||0,g:+o.g||0});break;
 case'paie':if(G.on)g.BR.pay(o.n,o.t);break;
 case'atome':if(G.on&&G.arene)g.BR.atom(N.name);break;case'gagne':if(N.host&&G.on&&G.arene)g.BR.AM.win(o.w);break;
 case'revient':if(G.on)g.BR.brought();break;
 case'fini':if(!N.on)break;if(N.guest&&G.on){const n=N.match;setTimeout(()=>{if(N.on&&g.BR.G.on&&N.match===n)g.BR.over(o.g,o.w)},o.g?0:900)}if(N.host&&G.on&&!(G.arene&&g.BR.AM.V.phase==='bilan')){N.pending=false;if(G.arene)g.BR.AM.left();if(N.other){if(N.other.alive)g.AI.kill(N.other,null);N.other.hidden=true}N.away=true;G.tag=null;g.BR.shout(N.name+' a quitté la partie',4)}break}}
function gone(why){const G=g.BR.G;N.on=false;N.pending=false;if(!G.on)return;if(N.guest)g.BR.over(false,why);else{const a=N.other;if(a){a.alive=false;a.hidden=true;a.dead=30}G.mate=null;if(G.arene)g.BR.AM.left(why);g.BR.shout(why,4);if(G.dead>1e6&&!G.spec)g.BR.over(false,why)}}
// ---------- Start and end ----------
/** The host has chosen: both must click, then it starts together. */
function propose(m,carte){if(!N.live||N.bad)return;N.host=true;N.guest=false;N.mode=m;N.carte=m==='survie'?g.zom(carte):g.small(m)?carte||g.draw(m):'';N.wait=true;g.gesture();UI.waiting();send({k:'lance',m,c:N.carte})}
function accept(){if(!N.invite)return;N.invite=false;N.host=false;N.guest=true;g.gesture();UI.hide();enter();}
/** Both: opens the match. */
function enter(){N.on=false;if(g.BR.G.on)g.BR.stop();N.match=(N.match??0)+1;ids.clear();told.clear();N.on=true;N.roster=false;N.pending=false;N.away=false;N.other=null;N.seen=N.last=performance.now();t0=0;UI.hide();g.begin(g.small(N.mode)?N.mode:N.mode==='survie'?'survie':N.mode==='versus'?'solo':'duo',()=>{friend();if(N.host){const go=()=>{if(N.on)send(START_())};setTimeout(go,60)}else send({k:'pret'})},N.carte)}
function over(won,why){if(!N.on||!g.BR.G.on)return;N.on=false;N.pending=false;send({k:'fini',g:won&&N.mode!=='versus'?1:0,w:why??''});N.other=null;UI.again()}
function tick(dt){if(!N.on)return;carsMove(dt);t0-=dt;if(t0>0)return;t0=RATE;const o=N.host?snapshot():{k:'s',m:mine()},c=carsOut(RATE);if(c.length)o.c=c;send(o)}
// ---------- What the rest of the game tells us ----------
Object.assign(N,{moi:()=>g.self().mode,tick,propose,accept,over,send,thread:L,person,
 /** Somebody who lives on the other computer is hit. True: it is taken care of. */
 damage(a,d,by,head){if(!N.on)return false;if(a.remote){if(N.other!==a)return true;send({k:'mal',d:f2(d),i:who(by)});return true}if(a.puppet){send({k:'touche',i:a.net,d:f2(d),h:head?1:0,b:g.AI.S.boum?1:0});return true}return false},
 stats(o){if(N.on)send({...o,k:'manche',n:o.k})},
 killed(a,by,head){if(!N.on||N.guest||a.remote||a.duel)return;send({k:'mort',i:a.id,b:who(by),h:head?1:0,x:g.AI.S.boum?1:0})},
 died(by){if(N.on)send({k:'mort',i:N.host?'H':'G',b:who(by),p:N.mode==='versus'&&!g.BR.G.duelDone?1:0})},
 dropped(i,from,j){if(N.on&&N.host)send({k:'objet',o:flat(i),de:from?{x:f2(from.x),y:f2(from.y),z:f2(from.z)}:undefined,j})},
 give(o,from,j){send({k:'jette',o:flat(o),de:from?{x:f2(from.x),y:f2(from.y),z:f2(from.z)}:undefined,j})},
 taken(i){if(N.on&&i.id!==undefined)send({k:'pris',i:i.id})},
 chest(q,far){if(N.on)send({k:'coffre',i:g.BR.CH.all.indexOf(q),h:f2(q.h??0),far:far?1:0})},
 parcel(c,own){if(!N.on)return;c.nid=(N.host?'h':'g')+(N.np=(N.np??0)+1);send({k:'colis',x:f2(c.p.x),z:f2(c.p.z),own:own?1:0,i:c.nid})},
 parcelOpen(c){if(N.on&&c.nid)send({k:'colisouvert',i:c.nid})},
 shot(p,q,cal,snd){if(N.on)send({k:'tir',i:N.host?'H':'G',q:[f2(q.x),f2(q.y),f2(q.z)],c:cal,s:snd,...(p?{p:[f2(p.x),f2(p.y),f2(p.z)]}:{})})},
 botShot(a,p,q,cal,snd){if(N.on&&N.host&&N.other&&Math.hypot(a.x-N.other.x,a.z-N.other.z)<230)send({k:'tir',i:a.id,p:[f2(p.x),f2(p.y),f2(p.z)],q:[f2(q.x),f2(q.y),f2(q.z)],c:cal,s:snd})},
 boom(p,r,d,by){if(N.on)send({k:'boum',p:[f2(p.x),f2(p.y),f2(p.z)],r,d:f2(d),b:who(by)})},
 nade(p,v,t){if(N.on)send({k:'grenade',p:[f2(p.x),f2(p.y),f2(p.z)],v:[f2(v.x),f2(v.y),f2(v.z)],t})},
 troupe(q){if(N.on)send({k:'troupe',q})},
 passe(){if(N.on)send({k:'passe'})},
 froid(a){if(N.on&&N.guest)send({k:'gel',i:a.net})},
 pin(a){if(N.on&&N.host)send({k:'chien',i:a.id})},
 spit(p,v){if(N.on&&N.host)send({k:'crache',p:[f2(p.x),f2(p.y),f2(p.z)],v:[f2(v.x),f2(v.y),f2(v.z)]})},
 car(c,d){if(!N.on||N.force)return false;if(c===g.ride())return false;if(c.other>0||N.guest){send({k:'auto',i:c.id,d:f2(d)});return true}c.dirty=6;return false},
 heli(h,d){if(!N.on||N.host)return false;send({k:'helico',i:g.BR.SV.sky.indexOf(h),d:f2(d)});return true},
 paid(n,t){if(N.on)send({k:'paie',n,t})},bring(){send({k:'revient'})},
 /** The closest eye of the two players. */
 near(x,z){const a=N.other;return N.on&&N.host&&a?.up?Math.hypot(a.x-x,a.z-z):1e9}});
// ---------- The room ----------
const UI=(()=>{const css=document.createElement('style');css.textContent=`#salon{display:none;position:fixed;inset:0;z-index:20;background:linear-gradient(rgba(8,12,14,.86),rgba(8,12,14,.94));color:#eef0ee;font:500 17px/1.45 Inter,Segoe UI,Arial,sans-serif;overflow:auto}#salon .sb{width:min(980px,92vw);margin:6vh auto}#salon h1{font-weight:300;font-size:34px;margin:0 0 4px}#salon p{margin:6px 0;color:#b9c3c6}#salon .d{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:22px}#salon section{background:rgba(24,31,35,.95);border-top:3px solid #5aa9e6;padding:20px 22px}#salon section h2{margin:0 0 6px;font-size:20px}#salon button{font:700 17px Inter,Segoe UI,Arial;color:#fff;background:#2c3940;border:1px solid #56666e;padding:13px 20px;cursor:pointer;width:100%;margin-top:10px;text-align:left}#salon button:hover{border-color:#fff;filter:brightness(1.2)}#salon button.g{background:#2f7d3c;border-color:#59b369;text-align:center;font-size:20px}#salon button small{display:block;font-weight:500;font-size:14px;color:#c6d0d3}#salon .code{font:800 58px/1.1 Consolas,monospace;letter-spacing:.18em;text-align:center;background:#0c1113;border:1px dashed #5aa9e6;padding:14px 0 14px .18em;margin:12px 0}#salon input,#salon textarea{box-sizing:border-box;width:100%;background:#0c1113;border:1px solid #56666e;color:#fff;font:800 34px Consolas,monospace;letter-spacing:.14em;text-align:center;padding:12px;text-transform:uppercase}#salon textarea{font:500 13px Consolas,monospace;letter-spacing:0;height:92px;text-align:left;text-transform:none}#salon .e{min-height:26px;font-weight:700;color:#ffcf6a;margin-top:16px}#salon .e.non{color:#ff8a76}#salon .x{position:fixed;right:26px;top:20px;width:auto}#salon .ok{border-top-color:#59b369}#salon details{margin-top:20px;background:rgba(24,31,35,.6);padding:12px 18px}#salon summary{cursor:pointer;font-weight:700}#salon .m{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}#salon .m button{height:128px;background-size:cover;background-position:center;display:flex;flex-direction:column;justify-content:flex-end;text-shadow:0 1px 4px #000,0 0 12px #000}#salon .m button.veut{outline:3px solid #e8a733}#ami{display:none;position:absolute;transform:translate(-50%,-100%);font-weight:700;font-size:13px;color:#8fd0ff;text-align:center;white-space:nowrap}#ami:after{content:'';display:block;width:0;margin:2px auto 0;border:6px solid transparent;border-top-color:#8fd0ff;border-bottom:0}`;document.head.append(css);
 const e=document.createElement('div');e.id='salon';document.body.append(e);const tag=document.createElement('div');tag.id='ami';g.$('ath').append(tag);let code='',mode='',msg='',bad=false,off='',ans='';
const NOMS={mme:'Match à mort par équipe',h24:'24/7 mini-cartes',duo:'Battle Royale · en équipe',versus:'Battle Royale · l’un contre l’autre',survie:'Zombies ensemble'},LIEN=/^https/.test(location.protocol)?location.href.split('#')[0]:'https://gabrielceppi1-blip.github.io/combat/',invite=()=>LIEN+'#ami='+code;let want='',carte='';
 const tile=(m,im,d)=>`<button data-m="${m}" class="${want===m?'veut':''}" style="background-image:linear-gradient(transparent,rgba(0,0,0,.8)),url(${im})">${NOMS[m]}<small>${d}</small></button>`;
 const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
 function draw(why){if(why!==undefined&&why){msg=why;bad=true}if(!N.live&&why!==undefined){code='';mode='';off=ans=''}if(e.style.display!=='block')return;const line=`<div class="e${bad?' non':''}">${esc(msg)}</div>`;let h='<button class="x" data-s="ferme">Fermer</button><div class="sb"><h1>Jouer avec un ami</h1>';
  if(N.invite)h+=`<p>${esc(N.name)} a lancé la partie.</p><section class="ok"><h2>${NOMS[N.mode]??''}</h2><button class="g" data-s="accepte">CLIQUE ICI POUR ENTRER</button></section>`;
  else if(N.wait)h+=`<section class="ok"><h2>C’est lancé !</h2><p>On attend que ${esc(N.name)} clique sur « Clique ici pour entrer » sur son PC.</p><button data-s="annule">Annuler</button></section>`;
  else if(N.live)h+=`<p>Connecté avec <b style="color:#8fe39c">${esc(N.name)}</b>. Un de vous deux choisit le jeu, l’autre reçoit l’invitation.</p>${N.bad?'':`<section class="ok"><h2>On joue à quoi ?</h2><div class="m">${tile('mme',g.map('base'),'Vous deux et 4 alliés contre 6')}${tile('h24',g.map('cale'),'Mini-cartes, action non-stop')}${tile('duo',g.pic('carte.webp'),'Vous deux contre 58')}${tile('versus',g.pic('carte.webp'),'Chacun pour soi, 60 joueurs')}${tile('survie',g.pic('menu_zombies.webp'),'Si l’un tombe, il revient à la manche suivante')}</div></section>`}${line}<button data-s="coupe" style="width:auto">Se déconnecter</button>`;
  else{h+=`<p>Il faut la même version du jeu des deux côtés, et internet (sur la même box, c’est le mieux). PC et téléphone peuvent jouer ensemble.</p><div class="d"><section><h2>Inviter</h2>${mode==='cree'?code?`<p>Envoie ce lien à ton ami. Il l’ouvre, et il est avec toi :</p><button class="g" data-s="lien">${navigator.share?'ENVOYER LE LIEN':'COPIER LE LIEN'}</button><p>Ou donne-lui le code :</p><div class="code">${code}</div><p>Garde cette fenêtre ouverte, elle change toute seule quand il arrive.</p>`:'<p>Création…</p>':'<p>Tu reçois un lien à envoyer à ton ami.</p><button class="g" data-s="cree">CRÉER UNE PARTIE</button>'}</section><section><h2>Rejoindre</h2><p>Tu as reçu un code ? Tape-le ici.</p><input id="s_code" maxlength="5" placeholder="CODE" autocomplete="off" spellcheck="false"><button class="g" data-s="rejoint">REJOINDRE</button></section></div>${line}
   <details ${off||ans||mode==='main'?'open':''}><summary>Sans internet (les deux PC sur la même box)</summary><p>Il faut s’envoyer deux longs codes, par clé USB par exemple.</p><div class="d"><section><h2>PC n° 1</h2>${off?`<p>1. Copie ce code sur le PC n° 2 :</p><textarea readonly id="s_off">${off}</textarea><button data-s="copie" data-de="s_off">Copier</button><p>3. Colle ici sa réponse :</p><textarea id="s_rep"></textarea><button data-s="fin">Connecter</button>`:'<button data-s="offre">Fabriquer le code</button>'}</section><section><h2>PC n° 2</h2>${ans?`<p>2. Copie cette réponse sur le PC n° 1 :</p><textarea readonly id="s_ans">${ans}</textarea><button data-s="copie" data-de="s_ans">Copier</button>`:'<p>Colle ici le code du PC n° 1 :</p><textarea id="s_in"></textarea><button data-s="repond">Fabriquer la réponse</button>'}</section></div></details>`}
  const keep=g.$('s_code')?.value;e.innerHTML=h+'</div>';if(keep&&g.$('s_code'))g.$('s_code').value=keep}
 const state=(t,b)=>{msg=t;bad=!!b;if(b&&!N.live)mode=mode==='cree'&&code?mode:'';draw()};
 const make=()=>{mode='cree';code='';state('');L.create(c=>{code=c;state('En attente de ton ami…')})};
 e.addEventListener('keydown',k=>{k.stopPropagation();if(k.key==='Enter'&&k.target.id==='s_code')e.querySelector('[data-s=rejoint]').click()});for(const k of['mousedown','mouseup','keyup','wheel'])e.addEventListener(k,x=>x.stopPropagation());
 e.addEventListener('click',async q=>{q.stopPropagation();const b=q.target.closest('button');if(!b)return;if(b.dataset.m){propose(b.dataset.m,b.dataset.m===want?carte:'');return}const v=i=>g.$(i)?.value.trim()??'';switch(b.dataset.s){case'ferme':e.style.display='none';break;case'cree':make();break;case'lien':{const t=invite(),b2=b;if(navigator.share)navigator.share({title:'Combat Zone',text:'Viens jouer avec moi :',url:t}).catch(()=>{});else(navigator.clipboard?.writeText(t)??Promise.reject()).then(()=>{b2.textContent='LIEN COPIÉ : colle-le à ton ami'},()=>{const i=document.createElement('input');i.value=t;i.style.cssText='font-size:14px;letter-spacing:0;text-transform:none';b2.after(i);i.select()});break}
  case'rejoint':if(v('s_code').length!==5){state('Le code a 5 lettres.',true);break}mode='';state('Je cherche ton ami…');L.join(v('s_code'));break;case'coupe':L.close();msg='';draw();break;case'accepte':accept();break;case'annule':N.wait=false;N.host=false;send({k:'lance',m:''});g.stay();draw();break;
  case'offre':mode='main';state('Fabrication…');off=await L.offer();state('');break;case'repond':try{mode='main';ans=await L.answer(v('s_in'));state('Copie la réponse sur le PC n° 1.')}catch{state('Ce code n’est pas complet. Recopie-le en entier.',true)}break;case'fin':try{await L.accept(v('s_rep'));state('Connexion…')}catch{state('Cette réponse n’est pas complète.',true)}break;case'copie':g.$(b.dataset.de).select();navigator.clipboard?.writeText(g.$(b.dataset.de).value).catch(()=>document.execCommand('copy'));b.textContent='Copié';break}});
 return{draw,state,say:state,
  /** One key: the room is made at once. m: the mode that was being looked at. */
  create(m,k){want=NOMS[m]?m:'';carte=k||'';e.style.display='block';if(N.live||mode==='cree'&&code)draw();else make()},
  /** The link of a friend was opened. */
  come(c){e.style.display='block';mode='';state('Je rejoins ton ami…');L.join(c)},open(){e.style.display='block';draw()},hide(){e.style.display='none'},waiting(){msg='';e.style.display='block';draw()},invite(){N.invite=!!N.mode;msg='';e.style.display='block';draw();g.ding()},again(){if(N.live)setTimeout(()=>{if(N.live&&!N.on&&!g.BR.G.on){e.style.display='block';draw()}},1400)},
  /** The name of the friend, above their head. */
  mark(cam){const a=N.other,p=a&&N.on&&a.ally&&(a.up||a.ride)&&g.BR.G.on&&!g.BR.G.duel?v3(a.x,a.y+2.15,a.z):null;if(!p){tag.style.display='none';return}const d=p.distanceTo(cam.position);p.project(cam);if(p.z>1){tag.style.display='none';return}tag.style.display='block';tag.style.left=clamp(p.x*50+50,3,97)+'%';tag.style.top=clamp(50-p.y*50,9,92)+'%';const t=`${N.name}${d>12?' · '+Math.round(d)+' m':''}`;if(tag.textContent!==t)tag.textContent=t}}})();
N.ui=UI;return N}
