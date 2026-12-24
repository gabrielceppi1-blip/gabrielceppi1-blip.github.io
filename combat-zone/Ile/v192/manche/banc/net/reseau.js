// Up to four players on four computers, in a star. The one who made the room (the host, number 0) runs the world: bots, zone, rounds, things on the ground.
// The others (the guests, 1 to 3) run only their own body and weapon, talk to the host alone, and show what the host tells, fifteen to twenty times a second. What one guest does and the others must see, the host passes on.
//
// THE ROOM (for the lobby screen)
//   N.room = {etat:'rien'|'recherche'|'salon'|'compte'|'partie', prive, carte:'ligne'|'valbrune'|'' (any), mode, code, joueurs:[{pid,nom,niveau,pret,hote,moi,la}], bots, compte, message, libre, hote}
//     joueurs[].la: is in the match that runs; libre: places left; hote: am I the host; message: one French sentence to show as it is, may be ''.
//   N.creer({prive,carte,mode})   N.rejoindre(code)   N.chercher({carte,mode})   N.pret(true/false)   N.regler({carte,mode,bots}) (host)   N.lancer() (host; all ready: goes by itself)   N.quitterSalon()   N.onRoom(f) → f(N.room) at each change (returns the way to stop listening)
//   N.lien() the link to send to a friend; N.ui.veto=room=>true keeps the old « Jouer avec des amis » screen closed for that room.
// THE MATCH
//   N.on, N.host, N.guest, N.pid (my number), N.others = the bodies of the others {pid,name,up,alive,hp,armor,hue,x,y,z…}; N.other = the first one up, else the first alive, else the first; N.count() players still in, N.away nobody else is left.
//   N.send(o, to) o={k:'word',…}: to all the others, whoever I am; with a number, to that player alone (0: the host). N.tous(o): the same as N.send(o). N.listen(k, f(o, body)): hears a word of another module during a match, body = who sent it.
//   N.paid(money, text, whom) pays the player whom (a body), N.near(x,z) distance of the closest other player.
import {glisseur} from './mouvement.js';import * as T from 'three';
import {v3} from './monde.js';
import {hub,WHY} from './lien.js';
import {finder} from './recherche.js';
import {VIFS} from './eclats.js';
import {insigneP} from './insignes.js';
/** 0 to 10, whatever the other page says. */
const rangP=v=>Math.min(10,Math.max(0,Math.round(+v)||0));
import {recu,double} from './noms.js';
const f2=x=>Math.round(x*100)/100,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),MAX=4,ABC='ABCDEFGHJKMNPQRSTUVWXYZ23456789',PRE='combat-ile-';
/** The colour of each player, the same on every screen, and a light tint of the clothes. */
const HUE=['#7cc4ff','#ffd24a','#7fe39a','#ff9a73'],TINT=[[.94,.99,1.10],[1.10,1.02,.84],[.92,1.08,.92],[1.12,.94,.88]];
const TXT={...WHY,plein:'Cette salle est complète (4 joueurs).',partie:'Ils ont déjà commencé. Attends la fin de leur partie, puis réessaie.',version:'Vous n’avez pas la même version du jeu. Rechargez la page tous les deux (ou prenez le dernier fichier).',carte:'Cette salle joue sur une autre carte.',parti:'La salle vient de fermer.',loin:'La salle ne répond pas. Réessaie.'},FIND={net:'Pas d’internet sur ce PC : la recherche de joueurs n’est pas possible. Tu peux jouer seul.',muet:'Le service de recherche ne répond pas. Réessaie dans une minute, ou joue seul.',plein:'Toutes les salles sont complètes. Réessaie dans une minute.',vieux:WHY.vieux};
/** What a guest says for the host alone. Everything else, the words of the other modules too, the host passes on to the other guests as it is. */
const ALONE=new Set(['s','qui','touche','jette','chien','troupe','passe','gel','auto','helico','gagne','paie','monde','objet']);
/** g: what the game lends (read late, it is built after us). */
import {DUR} from './dur.js';
export function network(g){
const N={on:false,host:false,guest:false,mode:'',carte:'',pid:0,others:[],crew:[],ping:0,HUE,roster:false,match:0},EAR={};
let t0=0,ids=new Map,told=new Set,R=null,hostLink=0,last='',need=null,asks=new Map,late='',coming=false;
const body=pid=>N.others.find(a=>a.pid===pid)??null;
Object.defineProperties(N,{other:{get:()=>{const L=N.others;if(L.length<2)return L[0]??null;return L.find(a=>a.up)??L.find(a=>a.alive)??L[0]}},name:{get:()=>N.other?.name??'Ton ami'},away:{get:()=>!N.others.some(a=>!a.muet)},pending:{get:()=>N.others.some(a=>a.pend)},live:{get:()=>!!R&&(R.host?R.J.length>1:true)}});
const hubb=hub({open(){},hand(link){enterBy(link,{}).then(v=>{if(v!=='ok'){R=null;last=TXT[v]}publish()})},message:hear,closed(link,why){const w=asks.get(link);if(w){asks.delete(link);w(null)}if(!R)return;if(R.host){const j=R.J.find(j=>j.link===link);if(j)gone(j,why)}else if(link===hostLink)orphan(why)}});
const linkOf=pid=>R?.J.find(j=>j.pid===pid)?.link,crewLinks=(but=-1)=>R?R.J.filter(j=>j.link&&j.la&&j.pid!==but).map(j=>j.link):[];
/** Somebody whose game says nothing any more though the line is there (page frozen, map that never opens, connection lost): the match goes on without him at once, he is back as soon as he speaks. When it is the host, there is no world any more: a clean end. */
function veille(){const n=performance.now();if(n-(N.guet??0)<500)return;const saute=n-(N.guet??n)>3000;N.guet=n;for(const a of[...N.others]){if(saute||!a.dit)a.dit=n;const d=n-a.dit;if(!a.muet&&d>(a.venu?6000:25000)){a.muet=true;a.up=a.alive=a.pend=false;a.hidden=true;a.dead=9;for(const c of g.cars)if(c.pilot===a.pid)c.other=0;if(g.BR.G.on)g.BR.shout(a.name+' ne répond plus : '+(N.guest&&!a.pid?'on attend encore un peu…':'tu continues sans lui'),4)}if(N.guest&&!a.pid&&d>(a.venu?16000:60000)){const l=hostLink;orphan('Plus de nouvelles');hubb.close(l);return}}}
/** From the host: to all, or to one. From a guest: to the host, or through him to one. */
function send(o,to){if(!R)return;if(R.host){const l=to===undefined?crewLinks():linkOf(to);if(to===undefined?l.length:l)hubb.send(o,l)}else hubb.send(to?{...o,_a:to}:to===0?{...o,_h:1}:o,hostLink)}
const tous=o=>{if(N.on)send(o)};
/** Something wrong in one part of a message: told three times, and the rest goes on. */
const fautes=new Map,sauf=(n,f)=>{try{f()}catch(e){const k=n+e.message,c=fautes.get(k)??0;if(c<3){fautes.set(k,c+1);console.error('['+n+']',e)}}};
// ---------- The bodies of the others ----------
function friend(q){const arene=g.BR.G.arene,same=N.mode!=='versus',a=g.AI.add(q.pid%2?'soldat2':'soldat',{remote:true,brain:ghost,team:same?0:'ami'+q.pid,ally:same,name:q.nom,pid:q.pid,hue:HUE[q.pid],hp:100,armor:0,puppet:N.guest,tint:TINT[q.pid],hidden:true,x:0,y:-50,z:0});a.sol=undefined;N.others.push(a);if(arene)g.BR.AM.mate(a);else if(same)g.BR.G.mate??=a;return a}
/** The words of another computer come in bursts: what they tell is shown a little later, at the pace at which it happened there. One clock for each who speaks. off: from their time to ours by the fastest way; J: how late the others come; r: what is really taken away from our time, it only changes slowly. */
const CLK=new Map;let NOW=0;
function clock(pid,t){const n=performance.now();let c=CLK.get(pid);if(!c||Math.abs(n-t-c.off)>4000)CLK.set(pid,c={off:n-t,J:40,r:n-t+90});const j=n-t-c.off;c.off+=j<0?j:Math.min(j,.12);c.J=Math.max(Math.min(j,220),c.J*.996);return c}
function clocks(dt){const n=performance.now();NOW+=dt*1000;const e=n-NOW;NOW=Math.abs(e)>60?n:NOW+e*.1;for(const c of CLK.values()){const d=c.off+clamp(55+c.J,80,265)-c.r;c.r=Math.abs(d)>450?c.r+d:c.r+clamp(d,-dt*90,dt*160)}}
/** o.fil: the last things that were said of o, [time, x, y, z, yaw, pitch, roll]. */
function note(o,c,t,s){const q=o.fil??=[];if(o.clk!==c){o.clk=c;q.length=0}s[0]=t;const l=q[q.length-1];if(l){if(!(t>l[0]))return;if(Math.hypot(s[1]-l[1],s[3]-l[3])>(o.saut_??14)||Math.abs(s[2]-l[2])>12)q.length=0}if(!q.length){o.tard=false;o.err=[0,0,0];o.pas_=[0,0]}q.push(s);if(q.length>40)q.shift()}
/** Where o is now: between two things that were said of it; a little farther when the line is late, and no leap when it speaks again. Without the correction o.err, to be added. */
function lis(o,dt){const q=o.fil;if(!q?.length)return null;const r=NOW-o.clk.r;while(q.length>2&&q[1][0]<=r)q.shift();const p=q[0],n=q[1]??p,D=n[0]-p[0],x=r-n[0],late=x>0,k=!D?0:late?1+210*(1-Math.exp(-x/210))/D:Math.max(0,(r-p[0])/D),a=Math.min(1,k),O=o.ou??=[0,0,0,0,0,0],E=o.err,ang=g.AI.ang,X=p[1]+(n[1]-p[1])*k,Y=p[2]+(n[2]-p[2])*a,Z=p[3]+(n[3]-p[3])*k;
 /* the leap between where it was thought to go and where it went is made up for in a few steps */if(o.tard&&!late){E[0]+=O[0]+o.pas_[0]*dt-X;E[1]+=O[1]-Y;E[2]+=O[2]+o.pas_[1]*dt-Z}const l=Math.hypot(E[0],E[1],E[2]);if(l){const f=l>8?0:1-Math.min(1-Math.exp(-dt*6),dt*(3+Math.hypot(o.vitx??0,o.vitz??0))/l);E[0]*=f;E[1]*=f;E[2]*=f}const q0=o.pas_??=[0,0];if(dt>0){q0[0]=(X-O[0])/dt;q0[1]=(Z-O[2])/dt}o.tard=late;O[0]=X;O[1]=Y;O[2]=Z;O[3]=p[4]+ang(n[4]-p[4])*a;O[4]=p[5]+(n[5]-p[5])*a;O[5]=p.length>6?p[6]+ang(n[6]-p[6])*a:0;const v=D&&k&&x<210?1000/D:0;o.vitx=(n[1]-p[1])*v;o.vitz=(n[3]-p[3])*v;return O}
/** Goes smoothly from one message to the next. */
function glide(a,dt){const O=lis(a,dt);if(!O)return;const E=a.err;a.x=O[0]+E[0];a.y=O[1]+E[1];a.z=O[2]+E[2];a.yaw+=g.AI.ang(O[3]-a.yaw)*Math.min(1,dt*22);a.pitch+=(O[4]-a.pitch)*Math.min(1,dt*18)}
function aimAt(a,x,y,z,yaw,pitch,c,t){if(!Number.isFinite(x+y+z+yaw+pitch+t))return;note(a,c,t,[0,x,y,z,yaw,pitch]);if(a.fil.length===1){a.x=x;a.y=y;a.z=z;a.yaw=yaw}}
function ghost(a,dt){glide(a,dt);const s=a.st;if(!s)return;a.sol=s.fly||a.nage?undefined:a.y;if(s.fly){g.PP.play(a,'voile',1);a.veil=s.fly===2}else{a.veil=false;if(a.mordu)g.BR.AM.X.marche(a,dt);else (a.glisse&&!a.nage&&glisseur(a,g.PP)||g.AI.legs(a))}a.noise=Math.max(0,(a.noise??0)-dt)}
const MODE=['sol','avion','chute','voile','pickup','helico','tyro','missile','mort','spec'];
/** I may still come back by the duel: nobody has won yet. */
const duelling=()=>{const G=g.BR.G;return G.duel||N.mode==='versus'&&G.dead>0&&!G.duelDone&&!G.spec?1:0};
/** What I am doing, for the others. */
function mine(){const G=g.BR.G,s=g.self(),up=G.on&&!G.dead&&!G.duel&&!G.spec&&s.mode!=='spec'&&s.mode!=='mort';return[f2(s.x),f2(s.y),f2(s.z),f2(s.yaw),f2(clamp(s.pitch,-1.1,1.1)),MODE.indexOf(s.mode),s.gun,up?1:0,f2(s.vx),f2(s.vz),s.ride,(s.low?1:0)|(s.reload?2:0)|(s.aim?4:0)|((s.nage??0)<<3)|(s.siege?64:0)|(s.glisse?128:0),Math.ceil(G.hp),Math.ceil(G.armor),duelling(),...(s.peau?['v:'+s.peau]:[])]}
function theirs(a,m,c,t){if(!a||!Array.isArray(m))return;a.dit=performance.now();if(a.muet){a.muet=false;if(g.BR.G.on)g.BR.shout(a.name+(a.venu?' est revenu':' est arrivé'),3)}a.venu=true;const[x,y,z,yaw,pitch,md,gun,up,vx,vz,ride,fl,hp,ar,duel]=m,mode=MODE[md];a.pend=!!duel;a.seat=ride;{const k=m.find(q=>typeof q==='string'&&q.startsWith('v:'))?.slice(2);a.peau=k&&VIFS[k]?k:''}if(!up){a.up=false;if(duel&&mode!=='mort'||mode==='spec'){a.hidden=true;if(a.alive){a.alive=false;a.dead=9}}return}
 if(!a.alive||!a.up){a.alive=true;a.dead=0;a.fil=null;a.clip='';a.tag=null;g.PP.play(a,'repos');a.up=true}aimAt(a,x,y,z,yaw,pitch,c,t);a.hidden=mode==='avion'||ride!==-1&&car(ride)?.kind!=='quad';a.ride=ride!==-1;a.nage=fl>>3&7;a.siege=fl>>6&1;a.glisse=fl>>7&1;a.vx=vx;a.vz=vz;a.v=Math.hypot(vx,vz);a.low=!!(fl&1);a.vise=fl&4?1:0;a.reload=fl&2?1:0;a.target=fl&4?a:null;a.eye=a.low?1.05:1.5;a.hp=hp;a.armor=ar;a.st={fly:mode==='chute'||mode==='missile'?1:mode==='voile'?2:0};if(gun>=0){const w=g.ARMS[gun];if(w&&a.arm!==w){a.arm=w;a.gun=w.n}}else a.arm=a.gun=null;if(a.target===a)a.target=a.v<.5?a:null}
// ---------- What the host tells ----------
/** A name for anybody, the same on every computer: P0 to P3 for the players, else the number the host gave. */
const CL=()=>N.clips??=Object.keys(g.PP.clips),who=a=>a===g.AI.player?'P'+N.pid:a?.remote?'P'+a.pid:(N.host?a?.id:a?.net)??0;
const person=id=>{if(typeof id==='string'){const p=+id.slice(1);return p===N.pid?g.AI.player:body(p)}return N.host?g.AI.actors.find(a=>a.id===id):ids.get(id)};
/** Far from every guest (or still in the plane) somebody is told one time out of three. */
let tour=0;const loin=a=>a.state==='avion'||N.others.every(o=>o.up&&Math.hypot(a.x-o.x,a.z-o.z)>150);
function snapshot(){const A=[],fresh=[],G=g.BR.G,V=g.BR.SV.V;tour++;for(const a of g.AI.actors){if(a.remote||a.duel||!a.alive)continue;if(!told.has(a.id)){told.add(a.id);fresh.push([a.id,a.kind,a.name,a.team,f2(a.size),a.tint.map(f2),a.type??0,a.boss?1:0,a.ally?1:0,a.owner?.pid??0])}else if((a.id+tour)%3&&loin(a))continue;
   A.push([a.id,f2(a.x),f2(a.y),f2(a.z),f2(a.yaw),f2(a.pitch),CL().indexOf(a.clip),f2(a.speed),(a.hidden?1:0)|(a.veil?2:0)|(a.low?4:0)|(a.state==='saut'?8:0)|(a.state==='avion'?16:0)|(a.type==='garde'&&(a.bris>0||a.hit>0)?32:0),a.arm?a.arm.i:-1,a.cuts??0,Math.ceil(a.hp)])}
 const z=G.zone,n=G.next,o={k:'s',t:Math.round(performance.now()),m:mine(),a:A,tr:[f2(g.TR.s),f2(g.TR.wait)]};if(fresh.length)o.n=fresh;
 // What each guest does, for the other guests.
 const P=N.others.filter(a=>a.m&&a.mt!==a.mz);if(P.length&&N.others.length>1)o.p=P.map(a=>[a.pid,a.m,a.mz=a.mt]);
 if(G.survie)o.hc=[V.heli,V.dogs0];if(G.arene)o.v=g.BR.AM.state();else if(G.survie)o.bu=g.BR.BU.state(),o.w=[V.wave,V.left,V.boss,f2(V.wait),V.total,f2(V.alone??0),V.kind,...g.BR.SV.sky.map(h=>h.on?[f2(h.p.x),f2(h.p.y),f2(h.p.z),f2(h.yaw),f2(h.pitch),f2(h.roll),h.down?1:0]:0)];else o.z=[f2(z.x),f2(z.z),f2(z.r),n?[f2(n.x),f2(n.z),f2(n.r)]:0,G.phase,f2(G.left),G.closing?1:0,G.end?1:0];return o}
function apply(o,c){const G=g.BR.G,t=performance.now();for(const[id,kind,name,team,size,tint,type,boss,ally,own]of o.n??[]){const old=ids.get(id);if(old?.alive&&g.AI.actors.includes(old))continue;const a=g.AI.add(kind,{name,team,size,tint,type:type||undefined,boss:!!boss,ally:!!ally,owner:ally?person('P'+(own??0)):undefined,puppet:true,brain:puppet,hidden:true,cry:Math.random()*5,clip0:kind==='chien'?'c_repos':team==='z'?'z_repos':'repos'});ids.set(id,a);a.net=id}
 const here=new Set;for(const[id,x,y,z,yaw,pitch,clip,speed,fl,gun,cuts,hp]of o.a){here.add(id);const a=ids.get(id);if(!a?.alive)continue;aimAt(a,x,y,z,yaw,pitch,c,o.t);const m=CL()[clip];if(m&&(a.clip!==m||a.cuts0!==cuts))g.PP.play(a,m,speed,a.cuts0!==undefined&&a.cuts0!==cuts);a.speed=speed;a.cuts0=cuts;a.hidden=!!(fl&1);a.veil=!!(fl&2);a.low=!!(fl&4);if(fl&32)a.bris=.25;a.state=fl&16?'avion':fl&8?'saut':'libre';a.sol=fl&24?undefined:0;a.eye=a.low?1.05:1.55;a.hp=hp;if(gun>=0){const w=g.ARMS[gun];a.arm=w;a.gun=w.n}}
 // Somebody one has never been told about (the map was still opening): asks who it is.
 if(t-(N.ask??0)>500){const all=new Set(g.AI.actors),L=[...here].filter(id=>{const a=ids.get(id);return!a||a.alive&&!all.has(a)});if(L.length){N.ask=t;send({k:'qui',L})}}
 // Somebody the host no longer speaks of has gone.
 for(const[id,a]of ids)if(!here.has(id)){if((a.miss=(a.miss??0)+1)>6&&a.alive){a.alive=false;a.hidden=true;a.dead=30}else if(a.miss>900)ids.delete(id)}else a.miss=0;
 N.seen=t;N.roster=N.roster||o.a.length>0;if(o.tr){const[s0,w]=o.tr,s=s0+Math.max(0,t-o.t-c.off)*.001*(g.TR.SPEED??0);if(w>0){if(g.TR.wait<=0)g.TR.wait=w}else if(g.TR.wait>0||Math.abs(g.TR.s-s)>2.2)g.TR.s=s}
 if(o.z){const[x,z,r,n,ph,left,cl,end]=o.z,was=G.closing,p=G.phase;G.zone={x,z,r};G.next=n?{x:n[0],z:n[1],r:n[2]}:null;G.phase=ph;G.left=left;G.closing=!!cl;G.end=!!end;if(!was&&cl)g.BR.shout('La zone se referme !');else if(ph>p&&n)g.BR.shout('Nouvelle zone sur la carte')}
 if(o.w)g.BR.SV.mirror(o.w);if(o.bu)g.BR.BU.mirror(o.bu);if(o.hc)[g.BR.SV.V.heli,g.BR.SV.V.dogs0]=o.hc;if(o.v&&G.arene)g.BR.AM.mirror(o.v)}
/** Somebody of the host's world, on the guest's screen. */
function puppet(a,dt,near){glide(a,dt);if(a.sol!==undefined)a.sol=a.y;a.vx=a.vitx??0;a.vz=a.vitz??0;a.v=Math.hypot(a.vx,a.vz);if(a.team!=='z')g.AI.hips(a);a.noise=Math.max(0,(a.noise??0)-dt);if(a.team==='z'){a.cry-=dt;if(a.cry<0){a.cry=4+Math.random()*7;if(near)g.growl(a,a.boss)}}}
// ---------- Cars ----------
const car=i=>g.cars.find(c=>c.id===i);
function carsOut(dt){const o=[];for(const c of g.cars){c.other=Math.max(0,(c.other??0)-dt);const me=c===g.ride();if(c.other>0&&!me)continue;const move=Math.abs(c.v)>.05||c.vel.lengthSq()>.02||c.air||c.rpm>.02;if(me||move||c.dirty>0||N.host&&c.dead){if(!me&&!move)c.dirty=Math.max(0,(c.dirty??0)-1);else c.dirty=6;if(me||move||c.dirty%2===0||N.host&&(c.dead*4|0)%4===0)o.push([c.id,f2(c.p.x),f2(c.p.y),f2(c.p.z),f2(c.yaw),f2(c.pitch),f2(c.roll),f2(c.v),f2(c.rpm),Math.ceil(c.hp),c.dead?Math.ceil(c.dead):0,me||c.bot?1:0])}}return o}
/** pilot: whose computer runs these cars now. */
function carsIn(L,pilot,k,t){for(const[i,x,y,z,yaw,pitch,roll,v,rpm,hp,dead,busy]of L){const c=car(i);if(!c||c===g.ride())continue;c.other=.6;c.pilot=pilot;c.busy=!!busy;c.saut_=40;if(Number.isFinite(x+y+z+yaw+pitch+roll+t))note(c,k,t,[0,x,y,z,yaw,pitch,roll]);c.spd=v;c.rpm=rpm;if(dead&&!c.dead)g.char(c,dead);else if(!dead&&c.dead)g.mend(c);c.hp=hp}}
/** Moves the cars driven by the other one. */
function carsMove(dt){for(const c of g.cars){if(!(c.other>0)||c===g.ride())continue;const O=lis(c,dt);if(!O)continue;const E=c.err,k=Math.min(1,dt*20);c.p.set(O[0]+E[0],O[1]+E[1],O[2]+E[2]);c.yaw+=g.AI.ang(O[3]-c.yaw)*k;c.pitch+=(O[4]-c.pitch)*k;c.roll+=g.AI.ang(O[5]-c.roll)*k;c.v=0;c.vel.set(0,0,0);g.spin(c,c.spd??0,dt)}}
// ---------- Things on the ground ----------
const flat=i=>{const{on,l,f,...o}=i;for(const k of['x','y','z'])o[k]=f2(o[k]);o.r=f2(o.r);if(on){o.on=g.TR.cars.indexOf(on);o.l=[f2(l.x),f2(l.y),f2(l.z)]}return o};
const back=o=>{if(o.on!==undefined){o.on=g.TR.cars[o.on];o.l=v3(...o.l)}return o};
const world=()=>{const G=g.BR.G;return{k:'monde',pt:g.portes?.all.filter(d=>d.open).map(d=>d.id),items:G.items.map(flat),coffres:g.BR.CH.all.map(q=>[f2(q.x),f2(q.y),f2(q.z),q.b?1:0,f2(q.r),q.open?1:0]),avion:g.planeOf(),moi:(s=>[s.x,s.y,s.z])(g.self()),co:G.survie?g.BR.CO.S.src:undefined,el:G.survie&&g.BR.CO.S.on?1:0,pose:g.BR.K.L.map(q=>({t:q.k,p:[f2(q.p.x),f2(q.p.y),f2(q.p.z)],a:f2(q.yaw),d:f2(q.t),l:q.lv??0}))}};
// ---------- What comes in ----------
/** Words of the room: heard at any time. The others only count during the match. */
const ROOM=new Set(['toc','etat','salut','bienvenue','non','salle','ile','charge','oui','regle','go','pret','fini','parti','encore','vote','voix','elu']);
function hear(o,link){const w=asks.get(link);if(w){asks.delete(link);w(o);return}if(!R)return stranger(o,link);let from=0;if(R.host){const j=R.J.find(j=>j.link===link);if(!j)return stranger(o,link);from=j.pid}else if(link!==hostLink)return;
 if(ROOM.has(o.k)){room(o,from);return}if(!N.on)return;
 if(R.host){if(o._a!==undefined){const to=o._a;delete o._a;if(to){o._p=from;send(o,to);return}}else if(o._h)delete o._h;else if(!ALONE.has(o.k)){delete o._t;o._p=from;const L=crewLinks(from);if(L.length)hubb.send(o,L)}}else if(o._p!==undefined)from=o._p;
 const a=body(from);if(a)sauf('mot '+o.k,()=>play(o,a,from))}
/** o: the message, a: the body of the one who sent it. */
function play(o,a,from){const G=g.BR.G;if(EAR[o.k]){if(G.on)EAR[o.k](o,a);return}switch(o.k){
 case'porte':g.portes?.from(o.i,o.o);break;
 case'monde':for(const i of o.pt??[])g.portes?.from(i,1);if(!N.guest||!G.on)break;G.items.length=0;for(const i of o.items)G.items.push(back(i));g.BR.CH.all.length=0;for(const[x,y,z,b,r,op]of o.coffres)g.BR.CH.all.push({x,y,z,b,r,o:op,open:!!op,g:op?9:0});for(const q of o.pose??[])g.BR.K.ghost(q);if(G.arene)break;if(o.avion)g.planeIs(o.avion);else g.near(o.moi,N.pid);if(o.co)g.BR.CO.begin(o.co);if(o.el)g.BR.CO.start(true);break;
 case's':{a.dit=performance.now();if(!G.on||!Number.isFinite(o.t))break;const c=clock(from,o.t);if(N.host){a.m=o.m;a.mt=Math.round(o.t+c.off);sauf('ami',()=>theirs(a,o.m,c,o.t));if(o.c){sauf('voitures',()=>carsIn(o.c,from,c,o.t));a.c=o.c;a.ct=a.mt}break}sauf('hôte',()=>{theirs(a,o.m,c,o.t);for(const[p,m,t]of o.p??[])if(p!==N.pid)theirs(body(p),m,c,t??o.t)});sauf('voitures',()=>{if(o.c)carsIn(o.c,0,c,o.t);for(const[p,L,t]of o.cg??[])if(p!==N.pid)carsIn(L,p,c,t??o.t)});if(o.a){N.ici=[c,o.t];sauf('monde',()=>apply(o,c))}break}
 case'qui':if(N.host&&Array.isArray(o.L))for(const i of o.L)told.delete(i);break;
 case'tir':{const s=person(o.i);if(!G.on||!s&&!o.p)break;if(N.salve!==NOW){N.salve=NOW;N.coups=0}if(!s?.remote&&++N.coups>10)break;const p=o.p?v3(...o.p):g.muzzle(s),q=v3(...o.q);if(s)g.tir?.(s,p,q,o.c,o.s,s.peau);g.tracer(p,q,o.c,o.p?'':s?.peau);if(!s){if(o.s)g.sound(o.s,p,1);break}if(o.s&&s.sT!==performance.now())g.sound(o.s,p,.8);s.noise=1.6;s.recul=1;if(s.remote)s.shown=1;break}
 case'touche':{const z=person(o.i);if(N.host&&z&&!z.remote&&z.alive&&!(G.arene&&g.BR.AM.V.phase!=='jeu')){g.AI.S.boum=o.b?1:0;g.AI.damage(z,o.d,a,o.h);g.AI.S.boum=0}break}
 case'mal':{if(!G.on)break;const s=person(o.i);g.BR.hurt(o.d,'Éliminé par '+(s?.name??o.q??a.name),false,s&&s!==g.AI.player?s:undefined);break}
 case'mort':{const d=person(o.i),by=person(o.b);if(!d||!G.on||d===g.AI.player)break;if(d.remote){d.pend=!!o.p;d.hidden=false;d.up=false;if(d.alive)g.AI.kill(d,by===d?null:by,o.h);break}if(N.guest&&d.alive){g.AI.S.boum=o.x?1:0;g.AI.kill(d,by,o.h);g.AI.S.boum=0}break}
 case'objet':if(N.guest&&G.on)g.BR.lay(back(o.o),o.de,o.j);break;
 case'jette':if(N.host&&G.on)g.BR.drop(o.o,o.o.x,o.o.y,o.o.z,o.de,o.j);break;
 case'pris':{const i=G.items.findIndex(i=>i.id===o.i);if(i>=0)G.items.splice(i,1);break}
 case'coffre':{const q=g.BR.CH.all[o.i];if(q){q.open=true;q.h=o.h;q.by=null;if(o.far){q.o=1;q.g=9}else g.sound('pompe',q,.5,.6)}break}
 case'colis':if(G.on){const c=g.BR.CH.parcel(o.x,o.z,false);c.nid=o.i;c.theirs=o.own&&N.mode!=='versus';if(!o.own)g.BR.shout('COLIS EN APPROCHE : suis la fumée rouge',4)}break;
 case'colisouvert':{const c=g.BR.CH.drops.find(c=>c.nid===o.i);if(c)c.open=true;break}
 case'boum':if(G.on)g.boomFrom(v3(...o.p),o.r,o.d,person(o.b));break;
 case'grenade':if(G.on)g.ghostNade(v3(...o.p),v3(...o.v),o.t);break;
 case'renfort':if(G.on)g.BR.K.ghost(o);break;case'renfortfin':if(G.on)g.BR.K.off(o);break;
 case'chien':if(G.on){const d=person(o.i);if(N.host){if(d)d.hold=0}else if(d&&!g.BR.SV.BT.pin(d)){send({k:'chien',i:o.i});g.BR.hurt(12,'Éliminé par '+d.name,false,d)}}break;case'troupe':if(G.on&&N.host&&a.alive&&!g.BR.SV.friends(o.q,a))g.BR.SV.squad(o.q,a);break;case'courant':if(G.on)g.BR.CO.start(true);break;case'passe':if(G.on&&N.host)g.BR.SV.skip();break;case'gel':{const z=person(o.i);if(N.host&&z?.alive&&!z.remote)z.gel=2.5;break}
 case'crache':if(G.on)g.BR.SV.acidFrom(v3(...o.p),v3(...o.v));break;
 case'auto':{const c=car(o.i);if(!c)break;if(N.host&&c.other>0&&c.pilot&&c.pilot!==from){send(o,c.pilot);break}c.other=0;c.dirty=6;N.force=true;g.wreck(c,o.d,a);N.force=false;break}
 case'helico':{const h=g.BR.SV.sky[o.i];if(N.host&&h?.on)g.BR.SV.hurtHeli(h,o.d,a);break}
 case'manche':g.BR.Z.his({w:+o.w||0,k:+o.n||0,h:+o.h||0,d:+o.d||0,e:+o.e||0,p:+o.p||0,r:+o.r||0,g:+o.g||0},from,a.name);break;
 case'paie':if(G.on&&N.guest)g.BR.pay(clamp(+o.n||0,0,20000),o.t);break;
 case'atome':if(G.on&&!G.survie)g.BR.atom(a.name,a.ally);break;case'gagne':if(N.host&&G.on&&G.arene)g.BR.AM.win(o.w);break;
 case'revient':if(G.on)g.BR.brought();break}}
// ---------- Leaving ----------
/** A player goes away in the middle of the match: the others go on. */
function retire(pid,why){const a=body(pid);need?.delete(pid);N.crew=N.crew.filter(c=>c.pid!==pid);if(!a||!N.on)return;N.others=N.others.filter(o=>o!==a);a.gone=true;a.alive=a.up=false;a.hidden=true;const i=g.AI.actors.indexOf(a),G=g.BR.G;if(i>=0)g.AI.actors.splice(i,1);if(G.tag?.a===a)G.tag=null;if(G.mate===a)G.mate=N.others[0]??null;for(const c of g.cars)if(c.pilot===pid)c.other=0;if(!G.on)return;if(N.host&&G.arene)g.BR.AM.left('',pid);g.BR.Z.his(null,pid);g.BR.shout(a.name+(why||' a quitté la partie'),4)}
/** Host: a guest's link is cut. */
function gone(j){g.vote?.part(j.pid);hubb.close(j.link);R.J=R.J.filter(q=>q!==j);if(R.etat==='partie'&&j.la){hubb.send({k:'parti',i:j.pid,c:1},crewLinks());retire(j.pid,' a perdu la connexion')}publish();if(R.etat==='partie')ripe();else count()}
/** Guest: the host is no longer there. The match ends for everybody. */
function orphan(why){const q=R.prive?null:{mode:R.mode,carte:R.want??''},out=R.out,nom=R.J.find(j=>!j.pid)?.nom??'L’hôte',was=N.on;hostLink=0;R=null;hubb.reset();N.guest=N.host=false;const t=was?/nouvelles|coup/.test(why)?'Connexion perdue avec '+nom+' : c’est lui qui tenait la partie.':nom+' est parti : c’est lui qui tenait la partie.':nom+' a fermé la salle.';if(was){N.on=false;N.others=[];late=t;if(g.BR.G.on&&!(N.seul=g.BR.releve(nom,/nouvelles|coup/.test(why)?' ne répond plus':undefined)))g.BR.over(false,t)}
 if(q&&!was&&!out&&!g.BR.G.on){last='L’hôte est parti. Je cherche une autre salle…';publish();setTimeout(()=>{if(!R)chercher(q)},300+Math.random()*900)}else{last=t;publish()}}
// ---------- The room ----------
/** Without a length: the name of a player, his clan of four letters in front. */
const clean=(t,n)=>n===undefined?recu(t):String(t??'').replace(/[<>&"'`]/g,'').trim().slice(0,n)||'Joueur';
const me=()=>({pid:0,nom:clean(g.name()),niveau:g.level?.()??1,pz:rangP(g.prestige?.()),pret:false,la:false}),roomy=()=>!!R&&R.host&&(R.etat==='salon'||R.etat==='compte'&&!R.force)&&R.J.length<MAX;
function view(){const r=R;if(!r)return{etat:'rien',prive:true,carte:'',mode:'',code:'',joueurs:[],bots:0,compte:0,message:last,libre:MAX,hote:false};const J=r.J.map(j=>({pid:j.pid,nom:j.nom,niveau:j.niveau,pz:j.pz??0,pret:!!j.pret,hote:j.pid===0&&r.etat!=='recherche',moi:j.pid===r.me,la:!!j.la}));return{etat:r.out&&r.etat==='partie'?'salon':r.etat,prive:r.prive,carte:r.carte,mode:r.mode,dur:!!r.dur,code:r.code,joueurs:J,bots:r.bots,compte:r.compte,message:r.out&&r.etat==='partie'?'Leur partie continue. Tu pourras rejouer avec eux quand elle sera finie.':r.message,libre:MAX-J.length,hote:r.host}}
N.room=view();const ears=new Set;
/** The room has changed: tells the guests, then the screens. */
function publish(){if(R?R.etat==='salon':g.vote?.on&&g.vote.S.o.amis)g.vote?.ferme();if(R?.host){const L=R.J.filter(j=>j.link).map(j=>j.link);if(L.length)hubb.send({k:'salle',r:{e:R.etat,p:R.prive?1:0,c:R.carte,m:R.mode,d:R.dur?1:0,k:R.code,b:R.bots,t:R.compte,s:R.message,a:R.ami?1:0,i:g.ile??1,j:R.J.map(j=>[j.pid,j.nom,j.niveau,j.pret?1:0,j.la?1:0,j.pz??0])}},L)}N.room=view();for(const f of ears)try{f(N.room)}catch(e){console.error(e)}UI.draw()}
function told_(r){if(!r)return;if(/^(duo|versus)$/.test(r.m)&&r.i&&r.i!==(g.ile??1)&&r.k&&r.e!=='partie'&&!(N.seul&&g.BR.G.on)){if(hostLink)hubb.send({k:'charge'},hostLink);g.va(r.i,{code:r.k});return}if(/^(duo|versus)$/.test(r.m)&&r.i&&r.i!==(g.ile??1)){quitterSalon('Cette salle joue sur l’autre map.');return}Object.assign(R,{etat:r.e,prive:!!r.p,carte:r.c,mode:r.m,dur:!!r.d,code:r.k,bots:r.b,compte:r.t,message:r.s,ami:!!r.a,J:r.j.slice(0,MAX).map(([pid,nom,niveau,pret,la,pz])=>({pid,nom:clean(nom),niveau:+niveau||1,pz:rangP(pz),pret,la}))});if(R.etat!=='partie')R.out=false;publish();if(R.ami&&!N.on&&!g.BR.G.on&&R.etat==='salon'&&R.mode&&R.vu!==R.mode)UI.invite();R.vu=R.mode}
/** Somebody at the door. */
function stranger(o,link){if(o.k!=='toc'&&o.k!=='salut'){hubb.close(link);return}const bye=w=>{hubb.send({k:'non',w},link);setTimeout(()=>hubb.close(link),1500)};if(!R?.host||R.etat==='recherche')return bye('parti');
 const c=clean(o.c,20),fits=!o.c||!R.carte||R.prive||c===R.carte;if(o.k==='toc'){hubb.send({k:'etat',libre:roomy()&&fits&&!R.prive?1:0,n:R.J.length,c:R.carte},link);if(!R.prive)find.called(o.moi);return}
 if(o.v!==g.version){hubb.send({k:'salut',v:g.version,n:clean(g.name())},link);setTimeout(()=>hubb.close(link),60000);return}
 if(R.etat==='partie'||R.etat==='compte'&&R.force)return bye('partie');if(!roomy())return bye('plein');if(!R.prive&&!fits)return bye('carte');
 const pid=[1,2,3].find(p=>!R.J.some(j=>j.pid===p));let nom=clean(o.n);for(let i=pid+1;R.J.some(j=>j.nom===nom);i+=3)nom=double(nom,i);R.J.push({pid,nom,niveau:clamp(Math.round(+o.l||1),1,1000),pz:rangP(o.pz),pret:false,la:false,link});R.J.sort((a,b)=>a.pid-b.pid);if(!R.prive&&!R.carte&&o.c)R.carte=c;hubb.send({k:'bienvenue',p:pid},link);R.absents?.delete(nom);R.message=nom+' est arrivé';attend();g.ding?.();count();publish();if(R.J.length>=MAX&&!R.prive){hubb.shutDoor()}}
/** Goes in by a link that is open: 'ok' or a word of TXT. */
async function enterBy(link,q={}){const o=await answerTo(link,{k:'salut',v:g.version,n:clean(g.name()),l:g.level?.()??1,pz:rangP(g.prestige?.()),c:q.carte||undefined},9000);if(o?.k==='bienvenue'){for(const j of R?.host?R.J:[])if(j.link)hubb.close(j.link);hostLink=link;const m=me();m.pid=o.p;R={host:false,me:o.p,etat:'salon',prive:!q.mode,want:q.carte||'',carte:'',mode:q.mode||'',code:'',bots:0,compte:0,message:'',J:[m]};N.host=false;N.guest=true;N.pid=o.p;return'ok'}hubb.close(link);return o?.k==='salut'?'version':TXT[o?.w]?o.w:'loin'}
/** Says something on a link that is not yet in the room, and waits for the answer. */
const answerTo=(link,o,ms)=>new Promise(r=>{const t=setTimeout(()=>{if(asks.delete(link))r(null)},ms);asks.set(link,a=>{clearTimeout(t);r(a)});hubb.send(o,link)});
const visit=async(id,q)=>{const l=await hubb.visit(id);if(typeof l!=='number')return l;const v=await enterBy(l,q);if(v==='ok')hubb.shutDoor();return v};
const find=finder({hub:hubb,ver:version(),maps:m=>m==='survie'?g.zmaps?.()??['ligne','valbrune']:[],count:()=>R?.J.length??1,carte:()=>R?.carte??'',alone:()=>!!R?.host&&R.J.length===1,waiting:()=>!!R?.host&&!R.prive&&R.etat==='salon',visit,async ask(id,o){const l=await hubb.visit(id,7000);if(typeof l!=='number')return null;const a=await answerTo(l,o,4000);hubb.close(l);return a},
 host(q){const j=me();j.pret=!!R?.J[0]?.pret;R=fresh({host:true,etat:'salon',prive:false,carte:q.carte,mode:q.mode,message:'Recherche de joueurs…'});R.J=[j];N.host=true;N.guest=false;N.pid=0;publish()},fail(w){quitterSalon(FIND[w]??FIND.muet)},say(t){if(R&&R.message!==t){R.message=t;publish()}}});
/** The version in few letters: only the same game meets. */
function version(){let h=7;for(const c of g.version)h=(h*31+c.charCodeAt(0))>>>0;return h.toString(36)}
const fresh=o=>({host:true,me:0,etat:'salon',prive:true,carte:'',mode:'',code:'',bots:0,compte:0,message:'',J:[me()],ami:false,...o});
async function creer({prive=true,carte='',mode='survie',ami=false,code=''}={}){if(!prive)return chercher({carte,mode});quitterSalon('',true);const r=R=fresh({carte,mode,ami,message:'Création de la salle…'});N.host=true;N.guest=false;N.pid=0;publish();
 for(let i=0;i<(code?12:4);i++){if(i&&code)await new Promise(r=>setTimeout(r,1500));const c=code&&i<11?code:Array.from(crypto.getRandomValues(new Uint8Array(5)),x=>ABC[x%ABC.length]).join(''),w=await hubb.open(PRE+c);if(R!==r)return false;if(w==='ok'){r.code=c;r.message='En attente de tes amis : envoie-leur le lien ou le code.';if(c===code)attend();else r.absents=null;publish();return true}if(w!=='pris'){r.absents=null;r.message=(TXT[w]??TXT.muet)+(w==='net'?' Tu peux jouer seul, ou utiliser « Sans internet ».':'');publish();return false}}return false}
async function rejoindre(code){const c=String(code??'').trim().toUpperCase();quitterSalon('',true);if(!/^[A-Z0-9]{5}$/.test(c)){last='Le code a 5 lettres.';publish();return false}const r=R=fresh({host:false,etat:'recherche',code:c,message:'Je cherche la salle…'});publish();let w='';for(let i=0;i<3;i++){w=await visit(PRE+c,{});if(R!==r||!/^(sourd|muet|loin)$/.test(w)||i>1)break;r.message='Connexion difficile, j’essaie encore…';publish();await new Promise(q=>setTimeout(q,900));if(R!==r)return false}if(R!==r&&w!=='ok')return false;if(w==='ok'){publish();return true}R=null;hubb.reset();last=TXT[w]??TXT.muet;publish();return false}
async function chercher({carte='',mode='survie'}={}){quitterSalon('',true);R=fresh({host:false,etat:'recherche',prive:false,carte,mode,message:'Recherche d’une partie…'});publish();await find.seek({carte,mode});return!!R}
/** I am ready, or not any more. */
function pret(b=true){if(!R||R.etat==='partie')return;g.audio?.();const j=R.J.find(j=>j.pid===R.me);if(j)j.pret=!!b;if(R.host){if(!b)R.force=false;count()}else if(hostLink)hubb.send({k:'oui',b:b?1:0},hostLink);publish()}
/** The host chooses. A new map or mode: everybody says again that they are ready. */
function regler(o={}){if(!R?.host||R.etat==='partie')return;let c=false;if(!R.prive&&R.J.length===1&&o.carte!==undefined&&o.carte!==R.carte){chercher({mode:R.mode,...o});return}if(o.carte!==undefined&&o.carte!==R.carte){R.carte=o.carte;c=true}if(o.mode!==undefined&&o.mode!==R.mode){R.mode=o.mode;c=true}if(o.dur!==undefined)R.dur=!!o.dur;if(o.bots!==undefined)R.bots=clamp(o.bots|0,0,MAX-1);if(c)for(const j of R.J)j.pret=false;count();publish()}
/** 4, 3, 2, 1: by itself when all are ready (two at least), or because the host has said so. */
function count(force){if(!R?.host||!R.mode)return;const all=R.J.length>1&&R.J.every(j=>j.pret)&&!attend();if(R.etat==='compte'){if(force)R.force=true;if(!R.force&&!all){R.etat='salon';R.compte=0;clearTimeout(R.tic);R.message=''}return}
 if(R.etat!=='salon'||!all&&!force)return;const r=R;Object.assign(r,{force:!!force,etat:'compte',compte:4,message:''});const step=()=>{if(R!==r||r.etat!=='compte')return;if(r.compte<=0){go();return}publish();r.tic=setTimeout(()=>{r.compte--;step()},1000)};step()}
/** The host goes to the other map: the guests load it too, and everybody meets again in the same room. */
function ile(i){const c=R?.host&&R.prive?R.code:'';const L=c?R.J.filter(j=>j.link):[];if(L.length)hubb.send({k:'ile',i,c},L.map(j=>j.link));setTimeout(()=>g.va(i,{hote:c&&[c,...L.map(j=>j.nom)]}),c?300:0)}
/** Those whose page loads the other map: the match waits for them, 90 s at most, and the screen says so. */
const attend=()=>{const L=[...R?.absents??[]];if(L.length)R.message=L.join(', ')+(L.length>1?' chargent':' charge')+' la map, encore un instant…';return L.length>0},absent=nom=>{const r=R;(r.absents??=new Set).add(nom);attend();setTimeout(()=>{if(R===r&&r.absents?.delete(nom)&&r.etat==='salon'){attend()||(r.message='');count();publish()}},9e4)};
/** h: the code, then the names of those who were there. */
const rouvre=h=>{const[code,...L]=[h].flat(),p=creer({mode:'',ami:true,code});L.forEach(absent);UI.open();return p};
const lancer=()=>{if(R?.host&&R.J.length<2&&attend()){publish();return}if(R?.host&&R.mode&&R.etat!=='partie'){g.audio?.();count(true)}};
/** Out of the room, and of the match if there is one. */
function quitterSalon(why='',quiet){const was=R;if(N.on&&g.BR.G.on)g.BR.quit();clearTimeout(R?.tic);find.stop();if(was&&!was.host&&hostLink)hubb.send({k:'fini',x:N.match,q:1},hostLink);R=null;hostLink=0;asks.clear();need=null;N.on=false;N.host=N.guest=false;N.others=[];N.crew=[];N.pid=0;setTimeout(()=>{if(!R)hubb.reset()},was&&!quiet?60:0);if(quiet)hubb.reset();last=why||'';if(was||!quiet)publish()}
/** Words of the room. from: the number of the one who speaks. */
function room(o,from){if(/^(vote|voix|elu)$/.test(o.k)){scrutin(o,from);return}if(R.host){const j=R.J.find(j=>j.pid===from);switch(o.k){
  case'charge':absent(j.nom);break;
  case'encore':R.encore=1;R.message=j.nom+' relance…';publish();setTimeout(relance,1300);break;
  case'oui':if(R.etat!=='partie'){j.pret=!!o.b;count();publish()}break;
  // A guest of the « with friends » screen may choose too: it is the host who decides, and everybody clicks.
  case'regle':if(R.ami&&R.etat==='salon'&&NOMS[o.m]){regler({dur:o.d,mode:o.m,carte:clean(o.c||'',20).replace('Joueur','')});j.pret=true;R.message=j.nom+' a choisi le jeu.';count();publish();UI.invite()}break;
  case'pret':if(o.x!==N.match)break;j.la=true;hubb.patience(20);if(need){need.delete(from);ripe()}else if(N.on&&g.BR.G.on)send(world(),from);break;
  case'fini':if(o.q){gone(j);break}if(R.etat!=='partie'||o.x!==N.match||!j.la||g.BR.G.arene&&g.BR.AM.V.phase==='bilan')break;j.la=false;hubb.send({k:'parti',i:from},crewLinks());retire(from);publish();ripe();break}return}
 switch(o.k){case'salle':told_(o.r);break;case'ile':if(N.seul&&g.BR.G.on)quitterSalon();else g.va(o.i,{code:o.c});break;
  case'go':if(g.BR.G.on&&!N.on&&N.seul){/* I am finishing the last one alone */N.match=o.x;R.out=true;hubb.send({k:'fini',x:o.x},hostLink);publish();break}N.mode=o.m;N.dur=!!o.d;N.carte=o.c;N.match=o.x;N.crew=o.L.map(([pid,nom])=>({pid,nom:clean(nom)}));R.bots=o.b|0;enter();break;
  case'parti':if(N.on)retire(o.i,o.c?' a perdu la connexion':'');break;
  case'fini':if(!N.on||o.x!==N.match)break;if(!g.BR.G.on){/* my map is still opening */N.on=false;N.others=[];late=o.w||'La partie est finie.';break}/* he leaves in the middle: his friend goes on */if(o.f&&(N.seul=g.BR.releve(N.others.find(a=>!a.pid)?.name??'L’hôte'))){N.on=false;N.others=[];R.out=true;publish();break}{const n=N.match;setTimeout(()=>{if(N.on&&g.BR.G.on&&N.match===n)g.BR.over(o.g,o.w,o.t)},o.g||o.f?0:900)}break}}
// ---------- Start and end ----------
/** Host: everybody loads the map; when they are all there, the match begins. */
/** Two against two and nobody has chosen the place: the host draws two of them, everybody votes, then the match begins. The bots of the vote are only there to be seen. */
const urnes=(but=-1)=>R?.host?R.J.filter(j=>j.link&&j.pid!==but).map(j=>j.link):[];
function voter(m){const r=R,n=Math.max(2,R.J.length),bots=g.AI.names().slice(0,(m==='tournoi'?16:2*n)-R.J.length),q=g.vote.prepare(m,R.J.map(j=>({nom:j.nom,pid:j.pid,niveau:j.niveau})),bots);Object.assign(R,{etat:'compte',force:true,compte:0,message:'On vote pour la map…'});publish();UI.hide();hubb.send({k:'vote',m,q},urnes());montre(m,q,{fin(id){if(R!==r)return;r.elu=id;g.vote.rangs=bots;go()},dit(i){hubb.send({k:'elu',i},urnes())},voix(i){hubb.send({k:'voix',i,p:0},urnes())}})}
const montre=(m,q,o)=>g.vote.montre(q,{amis:1,moi:R.me,camps:[Math.max(2,q.G.length),2],up:NOMS[m],quitte:()=>quitterSalon(),...o});
function scrutin(o,from){if(R.host){if(o.k==='voix'){g.vote.recoit(from,o.i|0);hubb.send({k:'voix',i:o.i|0,p:from},urnes(from))}return}if(o.k==='vote'){UI.hide();montre(o.m,o.q,{voix(i){hubb.send({k:'voix',i},hostLink)}})}else if(o.k==='voix')g.vote.recoit(o.p|0,o.i|0);else g.vote.elu(o.i|0)}
function go(){const m=R.mode;const elu=R.elu;if(!elu&&g.vote?.faut(m,R.carte)){voter(m);return}R.elu='';g.vote?.ferme();R.etat='partie';R.loaded=R.force=false;R.compte=0;find.stop();if(!R.prive)hubb.shutDoor();N.match=N.match%1e6+1;for(const j of R.J){j.la=true;j.pret=false}N.mode=m;N.dur=!!R.dur;N.carte=m==='survie'?g.zom(R.carte):g.small(m)?elu?elu:R.carte&&R.carte!=='tout'?R.carte:g.draw(m):'';N.crew=R.J.map(j=>({pid:j.pid,nom:j.nom}));hubb.patience();need=new Set(R.J.filter(j=>j.link).map(j=>j.pid));R.message=need.size?'Chargement de la carte…':'';
 hubb.send({k:'go',m,d:N.dur?1:0,c:N.carte,x:N.match,b:R.bots,L:N.crew.map(c=>[c.pid,c.nom])},crewLinks());publish();UI.hide();
 if(!need.size){need=null;enter();return}const r=R;if(g.BR.G.on)g.BR.stop();Promise.resolve(g.load?.(m==='duo'||m==='versus'?null:N.carte)).then(()=>{r.loaded=true;ripe();setTimeout(()=>{if(R===r&&need){need.clear();ripe()}},45000)}).catch(e=>{console.error('[carte]',e);if(R!==r||!need)return;const q=g.$('charge');if(q)q.style.display='none';g.stay?.();lache();r.message='La carte ne s’est pas ouverte. Relancez la partie.';publish()})}
function ripe(){if(!need||!R?.loaded)return;if(need.size){R.message='On attend '+R.J.filter(j=>need.has(j.pid)).map(j=>j.nom).join(', ')+'…';publish();return}need=null;R.loaded=false;R.message='';enter();publish()}
/** Opens the match, on each computer. Alone, it is an ordinary match: nothing is sent, nothing costs. */
function enter(){g.vote?.ferme();const n=N.match,alone=N.crew.length<2;N.on=R.solo=false;if(g.BR.G.on)g.BR.FV.S.on?g.BR.FV.fini():g.BR.stop();g.finir?.();ids.clear();told.clear();EARS_();N.others=[];hubb.patience();CLK.clear();N.guet=0;N.seul=false;coming=true;N.on=!alone;R.solo=alone;R.out=false;late='';N.roster=false;N.last=performance.now();t0=0;UI.hide();
 g.begin(g.small(N.mode)?N.mode:N.mode==='survie'?'survie':N.mode==='versus'?'solo':'duo',()=>{if(N.match!==n||!alone&&!N.on){if(R?.out&&!late)return;const w=late||'La partie est finie.';setTimeout(()=>{if(g.BR.G.on)g.BR.over(false,w)},0);return}g.enter?.();if(alone||N.host){if(R?.bots&&g.BR.G.survie)g.BR.SV.recruit?.(Math.min(R.bots,MAX-N.crew.length))}if(alone)return;for(const q of N.crew)if(q.pid!==N.pid)friend(q);coming=false;if(N.host)setTimeout(()=>{if(N.on)send(world())},60);else hubb.send({k:'pret',x:n},hostLink)},N.carte)}
const EARS_=()=>{for(const c of g.cars){c.other=0;c.pilot=0}};
/** My match has just ended, in any way. The host's end is everybody's. */
function over(won,why){if(!R||!g.BR.G.on)return;if(!N.on){if(R.solo){R.solo=false;home()}return}const G=g.BR.G,t=G.result?.t??'';
 if(N.host){const end=G.arene?g.BR.AM.V.phase==='bilan':/^(VICTOIRE|ÉLIMINÉS|VOUS AVEZ|EXFILTRATION|LA GUERRE)/.test(t)||/^ÉLIMINÉ$/.test(t)&&g.AI.alive()<=1||N.fin;send({k:'fini',x:N.match,g:won&&N.mode!=='versus'?1:0,t:end?t:'',f:end?0:1,w:end?why??'':R.J[0].nom+' est parti : c’est lui qui tenait la partie.'});N.on=false;N.others=[];home()}
 else{N.on=false;N.others=[];R.out=true;hubb.send({k:'fini',x:N.match},hostLink);publish();UI.again()}N.fin=false}
/** One more with the same people: at once if nobody plays any more, or as soon as the match is over for everybody. */
function relance(){if(!R?.host||!R.encore||R.etat!=='salon'||g.BR.G.on)return;R.encore=0;R.mode=N.mode;R.dur=!!N.dur;go()}
function encore(){if(!R)return;if(R.host){R.encore=1;R.message='Ça relance…';publish();relance()}else hubb.send({k:'encore'},hostLink)}
/** Leaves while the map is still opening: the others must know it, and nothing may start here any more. */
function lache(){if(!R||g.BR.G.on||R.out||!N.on&&!(R.host&&R.etat==='partie'))return;coming=false;if(R.host){hubb.send({k:'fini',x:N.match,g:0,t:'',f:1,w:R.J[0].nom+' est parti : c’est lui qui tenait la partie.'},crewLinks());need=null;R.loaded=false;N.on=false;N.others=[];home()}else{N.on=false;N.others=[];R.out=true;hubb.send({k:'fini',x:N.match},hostLink);publish()}}
/** Host: back to the room, for another one. */
function home(){if(R.encore)setTimeout(relance,1300);for(const j of R.J)j.pret=j.la=false;R.etat='salon';R.compte=0;R.message=R.prive?'':'Recherche de joueurs…';if(R.ami)R.mode='';if(!R.prive){R.carte=find.q?.carte||R.carte;if(R.J.length<MAX)find.reopen()}publish();UI.again()}
function tick(dt){if(!N.on)return;const G=g.BR.G;clocks(dt);sauf('guet',veille);if(!N.on)return;if(G.duo&&G.on){let b=null,d=1e9;const p=g.AI.player;for(const a of N.others)if(!a.up&&a.tag){const e=Math.hypot(a.tag.x-p.x,a.tag.z-p.z);if(e<d){d=e;b=a.tag}}G.tag=b;G.mate=N.others.find(a=>!a.up&&!a.alive)??N.others[0]??null}
 carsMove(dt);t0-=dt;if(t0>0)return;const n=N.others.length,rate=n<2?.05:n<3?.06:.07;t0=rate;if(N.host&&!n)return;if(N.host?crewLinks().every(hubb.full):hubb.full(hostLink))return;const o=N.host?snapshot():{k:'s',m:mine()},c=carsOut(rate);if(c.length)o.c=c;if(N.host){const L=N.others.filter(a=>a.c);if(L.length){if(n>1)o.cg=L.map(a=>[a.pid,a.c,a.ct]);for(const a of L)a.c=null}hubb.send(o,crewLinks(),true)}else{o.t=Math.round(performance.now());hubb.send(o,hostLink,true)}}
// ---------- What the rest of the game tells us ----------
const P3=p=>[f2(p.x),f2(p.y),f2(p.z)];
Object.assign(N,{moi:()=>g.self().mode,tick,over,lache,note:(o,s)=>{if(N.ici)note(o,...N.ici,s)},lis,send,tous,hub:hubb,person,body,creer,rejoindre,chercher,ile,rouvre,pret,regler,lancer,encore,quitterSalon,lien:()=>UI.link(),onRoom(f){ears.add(f);return()=>ears.delete(f)},listen(k,f){EAR[k]=f},
 count:()=>!N.on?1:coming?N.crew.length:1+N.others.length,ups:()=>N.others.reduce((n,a)=>n+(a.alive&&a.ally?1:0),0),
 /** Somebody who lives on another computer is hit. True: it is taken care of. */
 damage(a,d,by,head){if(!N.on)return false;if(a.remote){if(!a.gone)send({k:'mal',d:f2(d),i:who(by),q:by?.name},a.pid);return true}if(a.puppet){send({k:'touche',i:a.net,d:f2(d),h:head?1:0,b:g.AI.S.boum?1:0});return true}return false},
 stats(o){if(N.on)send({...o,k:'manche',n:o.k})},
 killed(a,by,head){if(!N.on||N.guest||a.remote||a.duel)return;send({k:'mort',i:a.id,b:who(by),h:head?1:0,x:g.AI.S.boum?1:0})},
 died(by){if(N.on)send({k:'mort',i:'P'+N.pid,b:who(by),p:N.mode==='versus'&&!g.BR.G.duelDone?1:0})},
 dropped(i,from,j){if(N.on&&N.host)send({k:'objet',o:flat(i),de:from?{x:f2(from.x),y:f2(from.y),z:f2(from.z)}:undefined,j})},
 give(o,from,j){send({k:'jette',o:flat(o),de:from?{x:f2(from.x),y:f2(from.y),z:f2(from.z)}:undefined,j})},
 taken(i){if(N.on&&i.id!==undefined)send({k:'pris',i:i.id})},
 chest(q,far){if(N.on)send({k:'coffre',i:g.BR.CH.all.indexOf(q),h:f2(q.h??0),far:far?1:0})},
 parcel(c,own){if(!N.on)return;c.nid='c'+N.pid+'_'+(N.np=(N.np??0)+1);send({k:'colis',x:f2(c.p.x),z:f2(c.p.z),own:own?1:0,i:c.nid})},
 porte(i,o){if(N.on)send({k:'porte',i,o})},
 parcelOpen(c){if(N.on&&c.nid)send({k:'colisouvert',i:c.nid})},
 shot(p,q,cal,snd){if(N.on)send({k:'tir',i:'P'+N.pid,q:P3(q),c:cal,s:snd,...(p?{p:P3(p)}:{})})},
 /** A shot of the host's world, for those near enough to see it. */
 botShot(a,p,q,cal,snd){if(!N.on||!N.host)return;const o={k:'tir',i:a?.id??0,p:P3(p),q:P3(q),c:cal,s:snd};for(const b of N.others)if(Math.hypot(p.x-b.x,p.z-b.z)<230)send(o,b.pid)},
 boom(p,r,d,by){if(N.on)send({k:'boum',p:P3(p),r,d:f2(d),b:who(by)})},
 nade(p,v,t){if(N.on)send({k:'grenade',p:P3(p),v:P3(v),t})},
 troupe(q){if(N.on)send({k:'troupe',q})},
 passe(){if(N.on)send({k:'passe'})},
 froid(a){if(N.on&&N.guest)send({k:'gel',i:a.net})},
 /** A dog of the host's world throws this player down. */
 pin(a,t){if(N.on&&N.host)send({k:'chien',i:a.id},(t??N.other)?.pid)},
 spit(p,v){if(N.on&&N.host)send({k:'crache',p:P3(p),v:P3(v)})},
 car(c,d){if(!N.on||N.force)return false;if(c===g.ride())return false;if(c.other>0||N.guest){send({k:'auto',i:c.id,d:f2(d)},N.host?c.pilot:undefined);return true}c.dirty=6;return false},
 heli(h,d){if(!N.on||N.host)return false;send({k:'helico',i:g.BR.SV.sky.indexOf(h),d:f2(d)});return true},
 /** whom: the player, or the soldier who works for one. */
 paid(n,t,whom){const p=whom?.remote?whom:whom?.owner??N.other;if(N.on&&p?.pid&&!p.gone)send({k:'paie',n,t},p.pid)},
 /** A fallen friend comes back. a: which one, else the first fallen. */
 bring(a){a??=N.others.find(a=>!a.up&&!a.alive);if(a&&N.on)send({k:'revient'},a.pid);return a?.name??''},
 /** The closest eye of the other players. */
 near(x,z){if(!N.on||!N.host)return 1e9;let d=1e9;for(const a of N.others)if(a.up)d=Math.min(d,Math.hypot(a.x-x,a.z-z));return d}});
// ---------- The screen « play with friends » and the names above the heads ----------
const NOMS={esc:'Escarmouche',tournoi:'Tournoi d’escarmouche',conf:'Kill confirmé',inf:'Infecté',mme:'Match à mort par équipe',h24:'24/7 mini-cartes',duo:'Battle Royale · en équipe',versus:'Battle Royale · chacun pour soi',survie:'Zombies ensemble'};
const UI=(()=>{const css=document.createElement('style');css.textContent=`#salon{display:none;position:fixed;inset:0;z-index:20;background:linear-gradient(rgba(8,12,14,.86),rgba(8,12,14,.94));color:#eef0ee;font:500 17px/1.45 Inter,Segoe UI,Arial,sans-serif;overflow:auto}#salon .sb{width:min(980px,92vw);margin:6vh auto}#salon h1{font-weight:300;font-size:34px;margin:0 0 4px}#salon p{margin:6px 0;color:#b9c3c6}#salon .d{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:22px}#salon section{background:rgba(24,31,35,.95);border-top:3px solid #5aa9e6;padding:20px 22px}#salon section h2{margin:0 0 6px;font-size:20px}#salon button{font:700 17px Inter,Segoe UI,Arial;color:#fff;background:#2c3940;border:1px solid #56666e;padding:13px 20px;cursor:pointer;width:100%;margin-top:10px;text-align:left}#salon button:hover{border-color:#fff;filter:brightness(1.2)}#salon button.g{background:#2f7d3c;border-color:#59b369;text-align:center;font-size:20px}#salon button small{display:block;font-weight:500;font-size:14px;color:#c6d0d3}#salon .code{font:800 46px/1.1 Consolas,monospace;letter-spacing:.18em;text-align:center;background:#0c1113;border:1px dashed #5aa9e6;padding:14px 0 14px .18em;margin:12px 0}#salon input,#salon textarea{box-sizing:border-box;width:100%;background:#0c1113;border:1px solid #56666e;color:#fff;font:800 34px Consolas,monospace;letter-spacing:.14em;text-align:center;padding:12px;text-transform:uppercase}#salon textarea{font:500 13px Consolas,monospace;letter-spacing:0;height:92px;text-align:left;text-transform:none}#salon .e{min-height:26px;font-weight:700;color:#ffcf6a;margin-top:16px}#salon .e.non{color:#ff8a76}#salon .x{position:fixed;right:26px;top:20px;width:auto}#salon .ok{border-top-color:#59b369}#salon details{margin-top:20px;background:rgba(24,31,35,.6);padding:12px 18px}#salon summary{cursor:pointer;font-weight:700}#salon .m{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}#salon .m button{height:128px;background-size:cover;background-position:center;display:flex;flex-direction:column;justify-content:flex-end;text-shadow:0 1px 4px #000,0 0 12px #000}#salon .m button.veut{outline:3px solid #e8a733}#salon .q{display:grid;grid-template-columns:14px 1fr auto;gap:12px;align-items:center;padding:9px 4px;border-top:1px solid rgba(255,255,255,.12);font-weight:700}#salon .q:first-of-type{border-top:0}#salon .q i{width:12px;height:12px;border-radius:50%;background:var(--h)}#salon .q small{font-weight:500;color:#9fb0b6;margin-left:8px}#salon .q span:last-child{font-size:14px;color:#9fb0b6}#salon .q span.o{color:#8fe39c!important}#salon .d:has(.tout){grid-template-columns:1fr 2fr}#salon .sb:has(.tout){width:min(calc(1680*var(--u)),94vw)}#salon .q.vide{color:#7d8b90;font-weight:500}#salon .q.vide i{background:none;border:1px dashed #56666e;box-sizing:border-box}#salon .n{font:800 120px/1 Inter,Arial;text-align:center;margin:10px 0}#paye.large{width:clamp(450px,40vw,760px)}#paye.large td:not(:first-child){white-space:nowrap}body.tel #paye.large{width:min(400px,56vw);right:250px}#amis{position:absolute;inset:0;overflow:hidden;pointer-events:none}#amis div{display:none;position:absolute;transform:translate(-50%,-100%);font-weight:700;font-size:13px;color:var(--h);text-align:center;white-space:nowrap}#amis u{display:block;width:44px;height:4px;margin:3px auto 0;background:rgba(0,0,0,.45);text-decoration:none}#amis u i{display:block;height:100%;background:var(--h)}#amis div:after{content:'';display:block;width:0;margin:3px auto 0;border:5px solid transparent;border-top-color:var(--h);border-bottom:0}`;document.head.append(css);
 const e=document.createElement('div');e.id='salon';document.body.append(e);const over_=document.createElement('div');over_.id='amis';g.$('ath').append(over_);let want='',carte='',off='',ans='',hand=false,note='',tags=[];
 const LIEN=/^https/.test(location.protocol)?location.href.split('#')[0]:'https://gabrielceppi1-blip.github.io/combat/',link=()=>N.room.code?LIEN+'#ami='+N.room.code:'';
 const tile=(m,im,d)=>`<button data-m="${m}" class="${want===m?'veut':''}" style="background-image:linear-gradient(transparent,rgba(0,0,0,.8)),url(${im})">${NOMS[m]}<small>${d}</small></button>`;
 const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])),shown=()=>e.style.display==='block',veto=()=>!!U.veto?.(N.room);
 const list=r=>[0,1,2,3].map(p=>{const j=r.joueurs.find(j=>j.pid===p);return j?`<div class="q" style="--h:${HUE[p]}"><i></i><span>${esc(j.nom)}${j.moi?' (toi)':''}<small>niveau ${j.niveau} ${insigneP(j.pz)}</small></span><span class="${j.pret?'o':''}">${j.pret?'PRÊT':j.la&&r.etat==='partie'?'en jeu':j.hote?'hôte':''}</span></div>`:`<div class="q vide"><i></i><span>Place libre</span><span></span></div>`}).join('');
 const line=t=>`<div class="e${/^(Pas d|Le relais|Le code|Aucune|Vous n|Cette|Ils ont|La salle (est|ne|vient)|Ce )/.test(t)?' non':''}">${esc(t)}</div>`;
 function draw(){if(!shown())return;const r=N.room,me=r.joueurs.find(j=>j.moi),inside=r.etat==='salon'||r.etat==='compte'||r.etat==='partie';if(inside)hand=false;let h='<button class="x" data-s="ferme">Fermer</button><div class="sb"><h1>Jouer avec des amis</h1>';
  if(inside){const chosen=NOMS[r.mode]&&NOMS[r.mode]+(r.dur&&g.small(r.mode)?' · Hardcore':''),wait=r.joueurs.filter(j=>!j.pret&&!j.moi);h+=`<p>Jusqu’à 4 joueurs. ${r.joueurs.length>1?'N’importe qui choisit le jeu, les autres n’ont plus qu’à cliquer.':'Choisis le jeu quand tes amis sont là.'}</p><div class="d"><section><h2>Dans la salle · ${r.joueurs.length} / 4</h2>${list(r)}${r.code&&r.joueurs.length<4&&r.etat==='salon'?`<button class="g" data-s="lien">${navigator.share?'ENVOYER LE LIEN':'COPIER LE LIEN'}</button><p>Ou donne le code :</p><div class="code">${r.code}</div>`:''}</section>`;
   if(r.etat==='compte')h+=`<section class="ok"><h2>${chosen}</h2><div class="n">${r.compte}</div></section></div>`;else if(r.etat==='partie')h+=`<section class="ok"><h2>${chosen??''}</h2><p>${esc(r.message||'La partie commence…')}</p></section></div>`;
   else if(chosen&&!me?.pret)h+=`<section class="ok"><h2>${chosen}</h2><button class="g" data-s="oui">CLIQUE ICI POUR ENTRER</button><button data-s="non">Pas maintenant</button></section></div>`;
   else if(chosen)h+=`<section class="ok"><h2>${chosen}</h2><p>${wait.length?'On attend '+esc(wait.map(j=>j.nom).join(', '))+'.':r.joueurs.length<2||/ la map, encore/.test(r.message)?'On attend tes amis.':'C’est parti !'}</p>${r.hote?'<button class="g" data-s="force">COMMENCER SANS ATTENDRE</button>':''}<button data-s="non">Annuler</button></section></div>`;
   else h+=`<section class="ok"><h2>On joue à quoi ?</h2><div class="m tout">${tile('mme',g.map('base'),'Vous et des alliés contre 6')}${tile('h24',g.map('cale'),'Mini-cartes, action non-stop')}${tile('esc',g.map('depot9'),'Toi et ton ami contre 2, armes au hasard')}${tile('tournoi',g.map('usine'),'8 équipes, une seule gagne')}${tile('conf',g.map('cale'),'Ramassez les plaques des ennemis')}${tile('inf',g.map('ruines'),'Survivez, ou changez de camp')}${tile('duo',g.pic('carte.webp'),'Votre équipe contre tous')}${tile('versus',g.pic('carte.webp'),'60 joueurs, un seul gagnant')}${tile('survie',g.pic('menu_zombies.webp'),'Celui qui tombe revient à la manche suivante')}</div></section></div>`;
   h+=line(r.etat==='partie'?'':r.message)+'<button data-s="coupe" style="width:auto">Quitter la salle</button>'}
  else if(r.etat==='recherche')h+=`<section class="ok"><h2>${esc(r.message)}</h2><button data-s="coupe">Annuler</button></section>`;
  else{h+=`<p>Jusqu’à 4 joueurs. Il faut la même version du jeu partout, et internet (sur la même box, c’est le mieux). PC et téléphone peuvent jouer ensemble.</p><div class="d"><section><h2>Inviter</h2><p>Tu reçois un lien à envoyer à tes amis.</p><button class="g" data-s="cree">CRÉER UNE SALLE</button></section><section><h2>Rejoindre</h2><p>Tu as reçu un code ? Tape-le ici.</p><input id="s_code" maxlength="5" placeholder="CODE" autocomplete="off" spellcheck="false"><button class="g" data-s="rejoint">REJOINDRE</button></section></div>${line(note||r.message)}`}
  // Without internet: the one who makes the code is the host; he may do it again for each friend.
  if(!inside&&r.etat==='rien'||inside&&r.hote&&!r.code&&r.joueurs.length<4||hand)h+=`<details ${off||ans||hand?'open':''}><summary>Sans internet (les PC sur la même box)</summary><p>Il faut s’envoyer deux longs codes, par clé USB par exemple. À recommencer pour chaque ami.</p><div class="d"><section><h2>PC n° 1</h2>${off?`<p>1. Copie ce code sur l’autre PC :</p><textarea readonly id="s_off">${off}</textarea><button data-s="copie" data-de="s_off">Copier</button><p>3. Colle ici sa réponse :</p><textarea id="s_rep"></textarea><button data-s="fin">Connecter</button>`:'<button data-s="offre">Fabriquer le code</button>'}</section>${inside?'':`<section><h2>L’autre PC</h2>${ans?`<p>2. Copie cette réponse sur le PC n° 1 :</p><textarea readonly id="s_ans">${ans}</textarea><button data-s="copie" data-de="s_ans">Copier</button>`:'<p>Colle ici le code du PC n° 1 :</p><textarea id="s_in"></textarea><button data-s="repond">Fabriquer la réponse</button>'}</section>`}</div></details>`;
  const keep=['s_code','s_in','s_rep'].map(i=>[i,g.$(i)?.value]);e.innerHTML=h+'</div>';for(const[i,v]of keep)if(v&&g.$(i))g.$(i).value=v}
 const show=()=>{if(veto())return;e.style.display='block';draw()},say=t=>{note=t;draw()};
 /** Anybody chooses the game: the host decides, the others click. */
 const choose=(m,k)=>{if(R?.host){regler({mode:m,carte:k||'',dur:DUR.veut});pret(true)}else if(R)hubb.send({k:'regle',m,d:DUR.veut?1:0,c:k||''},hostLink)};
 e.addEventListener('keydown',k=>{k.stopPropagation();if(k.key==='Enter'&&k.target.id==='s_code')e.querySelector('[data-s=rejoint]').click()});for(const k of['mousedown','mouseup','keyup','wheel'])e.addEventListener(k,x=>x.stopPropagation());
 e.addEventListener('click',async q=>{q.stopPropagation();const b=q.target.closest('button');if(!b)return;if(b.dataset.m){choose(b.dataset.m,b.dataset.m===want?carte:'');return}const v=i=>g.$(i)?.value.trim()??'';note='';switch(b.dataset.s){case'ferme':e.style.display='none';break;case'cree':off=ans='';creer({mode:'',ami:true});break;case'lien':{const t=link(),b2=b;if(navigator.share)navigator.share({title:'Combat Zone',text:'Viens jouer avec moi :',url:t}).catch(()=>{});else(navigator.clipboard?.writeText(t)??Promise.reject()).then(()=>{b2.textContent='LIEN COPIÉ : colle-le à tes amis'},()=>{const i=document.createElement('input');i.value=t;i.style.cssText='font-size:14px;letter-spacing:0;text-transform:none';b2.after(i);i.select()});break}
  case'rejoint':rejoindre(v('s_code'));break;case'coupe':off=ans='';hand=false;quitterSalon();break;case'oui':pret(true);break;case'non':if(R?.host)regler({mode:''});pret(false);break;case'force':pret(true);lancer();break;
  case'offre':hand=true;if(!R?.host){quitterSalon('',true);R=fresh({mode:'',ami:true});N.host=true;N.guest=false;publish()}off='';say('Fabrication…');off=await hubb.offer();say('');break;case'repond':try{hand=true;quitterSalon('',true);ans=await hubb.answer(v('s_in'));R=fresh({host:false,etat:'recherche',message:'Copie la réponse sur le PC n° 1.'});say('Copie la réponse sur le PC n° 1.')}catch{say('Ce code n’est pas complet. Recopie-le en entier.')}break;case'fin':try{await hubb.accept(v('s_rep'));off='';say('Connexion…')}catch{say('Cette réponse n’est pas complète.')}break;case'copie':g.$(b.dataset.de).select();navigator.clipboard?.writeText(g.$(b.dataset.de).value).catch(()=>document.execCommand('copy'));b.textContent='Copié';break}});
 const U={veto:null,draw,link,
  /** The group plays this: from the pages of the menu. */
  play(m,k){want=m;carte=k||'';e.style.display='block';choose(m,carte);draw()},
  /** One key: the room is made at once. m: the mode that was being looked at. */
  create(m,k){want=NOMS[m]?m:'';carte=k||'';e.style.display='block';if(R)draw();else creer({mode:'',ami:true})},
  /** The link of a friend was opened. */
  async come(c){e.style.display='block';while(!await rejoindre(c)&&performance.now()<(N.patient??0)&&!R){say('Ton ami charge la map, on réessaie…');await new Promise(r=>setTimeout(r,3000))}},open(){e.style.display='block';draw()},hide(){e.style.display='none'},invite(){if(!shown())g.ding();show()},again(){if(R?.ami||R&&!R.host)setTimeout(()=>{if(R&&!N.on&&!g.BR.G.on&&R.ami)show()},1400)},
  /** The names of the friends, above their heads, each in their colour. */
  mark(cam){const on=N.on&&g.BR.G.on&&!g.BR.G.duel;for(let i=0;i<3;i++){const a=on?N.others[i]:null,t=tags[i];const p=a&&a.ally&&(a.up||a.ride)?v3(a.x,a.y+2.15,a.z):null,d=p?p.distanceTo(cam.position):0;if(p)p.project(cam);if(!p||p.z>1){if(t)t.style.display='none';continue}const s=t??(tags[i]=over_.appendChild(document.createElement('div')));if(!t)s.innerHTML='<span></span><u><i></i></u>';s.style.display='block';s.style.setProperty('--h',a.hue);s.style.left=clamp(p.x*50+50,3,97)+'%';s.style.top=clamp(50-p.y*50,9,92)+'%';const w=`${a.name}${d>12?' · '+Math.round(d)+' m':''}`,[n,u]=s.children;if(n.textContent!==w)n.textContent=w;u.firstChild.style.width=clamp((a.hp??100)*(DUR.on?100/DUR.vie:1),0,100)+'%'}}};return U})();
N.ui=UI;return N}
