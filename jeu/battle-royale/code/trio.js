// The Battle Royale in teams of three: him and two partners (friends, or bots of ours), against nineteen other teams of three. The partners who are bots follow, shoot, mark what they see, look after themselves, get in the vehicle and come to bring back whoever has fallen; the enemies of one team stay together, help and avenge each other, and bring one of theirs back too.
// The one who holds the match (alone, or the host) decides for the bots; a guest only shows them and asks (word « trio » of the network).
import * as T from 'three';
import {POCHE} from './plaques.js';
import {complet} from './noms.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),hyp=(a,b)=>Math.sqrt(a*a+b*b),pick=a=>a[Math.random()*a.length|0],esc=t=>String(t??'').replace(/[<>&"]/g,m=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;'}[m]));
const HUE=['#7cc4ff','#ffd24a','#7fe39a','#ff9a73'];
/** With friends every computer must know the partner's name before the first message: drawn from the number of the match. */
const PRETES=[['Malo','BZH'],['Karnak',''],['Ines_7',''],['Mistral','NORD'],['Sacha',''],['Grizzly','OURS'],['Naël94',''],['Rafale','VENT'],['Louane',''],['Condor',''],['Yanis_x','K9'],['Zephyr',''],['Ondine','LUNE'],['Kobalt',''],['Tessa',''],['Brutus','RAID'],['Milo13',''],['Quartz',''],['Lynx_','LYN'],['Aurore','']];
export const nomFixe=k=>complet(...PRETES[((k%PRETES.length)+PRETES.length)%PRETES.length]);
/** The level a bot shows: always the same for the same name (as in entree.js). */
export const niveauDe=n=>{let h=7;for(const q of String(n))h=h*31+q.charCodeAt(0)>>>0;return 1+h%54};
const CSS=`#trio{display:none;position:absolute;left:40u;top:calc(398u + var(--dc,0)*1u);width:252u;zoom:var(--ath,1);font-size:22u;line-height:1.15;font-weight:600;pointer-events:none}body.trio #trio{display:block}#trio h5{margin:0;padding:4u 14u 5u;font:inherit;text-transform:uppercase;color:#d7dede;background:rgba(8,11,13,.46);border-left:5u solid var(--li)}#trio div{position:relative;margin-top:5u;padding:5u 14u 8u;background:rgba(8,11,13,.58);border-left:5u solid var(--h)}#trio b{display:flex;justify-content:space-between;gap:8u;font-weight:700;color:var(--h);white-space:nowrap}#trio b span{overflow:hidden;text-overflow:ellipsis}#trio b em{flex:none;font:500 19u/1.3 var(--texte);color:#c9d0d0}#trio u{display:block;height:7u;margin-top:5u;background:rgba(255,255,255,.18)}#trio u i{display:block;height:100%;background:#e9e6de}#trio p{display:grid;grid-template-columns:repeat(3,1fr);gap:4u;margin:4u 0 0}#trio p i{height:5u;background:rgba(255,255,255,.15)}#trio p i::after{content:"";display:block;height:100%;width:var(--p);background:#6fb4ea}#trio .bas b{color:#ff9a84}#trio .bas :is(u,p){display:none}
body.trio #vivants{width:auto;min-width:252u;white-space:nowrap}body.trio #morts{top:674u}body.trio #morts div:nth-child(n+5){display:none}body.film #trio,body.achat #trio,body:has(#carte.grande) #trio{visibility:hidden}
#trois{position:absolute;inset:0;overflow:hidden;pointer-events:none}#trois div{display:none;position:absolute;transform:translate(-50%,-100%);font-weight:700;font-size:13px;color:var(--h);text-align:center;white-space:nowrap;text-shadow:0 0 5px rgba(0,0,0,.9)}#trois u{display:block;width:44px;height:4px;margin:3px auto 0;background:rgba(0,0,0,.45);text-decoration:none}#trois u i{display:block;height:100%;background:var(--h)}#trois div::after{content:"";display:block;width:0;margin:3px auto 0;border:5px solid transparent;border-top-color:var(--h);border-bottom:0}#trois .t::before{content:"";display:block;width:16px;height:16px;margin:0 auto 2px;background:linear-gradient(var(--h),var(--h)) 50%/5px 100% no-repeat,linear-gradient(var(--h),var(--h)) 50%/100% 5px no-repeat}#trois .t u,#trois .e u{display:none}body.film #trois{display:none}
#entree .en-eq{animation:en_mont .5s .18s both;position:absolute;right:96u;bottom:120u;display:flex;flex-direction:column;gap:14u;align-items:flex-end;text-align:right}#entree .en-eq div{border-right:5u solid var(--h);padding:0 18u 2u 0}#entree .en-eq b{display:block;font-size:40u;line-height:1.1;color:#fff8ee}#entree .en-eq small{display:block;margin:0;font:500 24u/1.3 Affiche,var(--texte);letter-spacing:0;text-transform:none;color:#dccbd2;animation:none}#cherche .cli.trois{margin-bottom:18u}
@media(max-height:480px){#trio{top:182px;left:10px;width:118px;font-size:10px}body.trio #morts{top:44px}}`.replace(/(-?[\d.]+)u\b/g,(_,n)=>`calc(${n}*var(--u))`);
/** c: what the rules lend (regles.js). */
export function trio(c){
const{AI,G,W,$,say,log,tone}=c,S={on:false,B:[],moi:null,att:null,gens:null,t:0,sautT:0,film:null},player=AI.player;let e=null,vues=null,tags=[],dernier='';{const s=document.createElement('style');s.textContent=CSS;document.head.append(s)}
const guest=()=>!!(c.net?.on&&c.net.guest),actif=()=>S.on&&G.on&&!G.survie&&!G.arene;
/** The friends on other computers, those who are still in the match. */
const humains=()=>c.net?.on?c.net.others.filter(a=>!a.gone):[];
/** Alive (or still in the plane). */
const vit=b=>b.a?b.a.alive:!b.mort,debouts=()=>S.on?humains().filter(a=>a.alive&&a.up!==false).length+S.B.filter(vit).length:0,tous=()=>debouts()>=2;
/** All those of the team who are not him, for the film of the victory. */
const equipe=()=>[...humains(),...S.B.map(b=>b.a).filter(Boolean)];
/** The names of the two others, for the summary. */
const avec=()=>[...humains().map(a=>a.name),...S.B.map(b=>b.nom)].slice(0,2).join(' et ')||'ton équipe';
const de=a=>S.B.find(b=>b.a===a),couleur=()=>{const p=new Set([c.net?.on?c.net.pid:0,...humains().map(a=>a.pid),...S.B.map(b=>HUE.indexOf(b.hue))]);return HUE[[0,1,2,3].find(i=>!p.has(i))??3]};
/** The names shown while one was waiting are those of the match. */
function noms(L){L=[...L];for(const b of S.B)if(!b.a&&L.length)b.nom=L.shift()}
function neuf(nom){const n=S.B.length;const b={nom,slot:n%2,hue:'',a:null,mort:0,but:null,fait:0,prendT:R(3,6),i:n};b.hue=couleur();S.B.push(b);return b}
/** The partners that are missing, from the names of the match. */
function complete(){const n=2-humains().length;if(guest()&&S.deja)return;if(c.net?.on&&!c.net.others.length&&!S.deja)return;while(S.B.length<n){const k=S.B.length,autre=S.deja&&c.net?.on;const b=neuf(c.net?.on&&!autre?nomFixe(c.net.match*7+k*3):AI.names(1)[0]);if(S.deja&&!guest()){b.tard=1;say(b.nom+' prend la place libre',4)}}S.deja=1}
/** At the start and at the end of every match. */
function begin(on){Object.assign(S,{on:!!on,B:[],moi:null,att:null,t:0,sautT:0,deja:0,eq:null,pvT:0,tombes:[],coffres:0,releves:0});AI.S.trio=on?API:null;G.eq=on?equipe:null;document.body.classList.toggle('trio',!!on);dernier='';for(const t of tags)t.style.display='none';if(!on)return;
 if(!e){e=document.createElement('div');e.id='trio';$('br').append(e);vues=document.createElement('div');vues.id='trois';$('ath').append(vues)}e.innerHTML='';c.net?.listen?.('trio',recoit);if(!c.net?.on)complete()}
// ---------- The partners who are bots ----------
const GENS=['soldat2','raid'],ARME=[0,12];
function corps(b,o){const a=AI.add(GENS[b.slot],{team:0,ally:true,slot:b.slot,name:b.nom,hue:b.hue,hp:100,armor:100,lv:1,tint:b.slot?[1.02,1,.94]:[.95,1,1.05],sure:1.1,...o});if(!a.arm)AI.arm(a,b.arme??ARME[b.slot]);a.lv=Math.max(a.lv??0,b.lv??1);a.i_poche=2;b.kits=3;b.a=a;b.mort=0;b.but=null;b.fait=0;b.monte=null;return a}
const pres=(p,s,d=3)=>{const x=p.x+(s?-d:d),z=p.z+(s?-1.5:d),j=AI.nearFree(x,z);return j>=0?[AI.X(j),AI.Z(j)]:[x,z]};
/** Out of the plane beside him, or from the sky when he comes later. */
function saute(b,p,y){const[x,z]=pres(p,b.slot),a=corps(b);AI.drop(a,p.x+(b.slot?-4:4),Math.max(W.terrain(p.x,p.z)+70,y??p.y??0),p.z+(b.slot?-3:4),x,z);return a}
/** One of ours has fallen: his tag lies there. */
function tombe(a){if(!actif()||a.remote)return false;const b=S.B.find(b=>b.a===a||b.nom===a.name);if(!b)return false;b.a=a;b.lv=a.lv;b.arme=a.arm?.i;b.mort=G.t||.01;b.but=null;c.leaveTag(a);say(b.nom.toUpperCase()+' EST À TERRE : ramasse sa plaque pour le relever',4);return true}
function remet(b,g){const j=AI.nearFree(g.x,g.z),x=j>=0?AI.X(j):g.x,z=j>=0?AI.Z(j):g.z;corps(b,{x,y:W.floor(x,z,(g.y??0)+1.5),z,armor:50});if(G.tag?.a?.name===b.nom)G.tag=null;say(b.nom.toUpperCase()+' EST DEBOUT',2.5);tone(660,.2,.3)}
/** He has held the tag long enough. False: it is a friend on another computer, the rules do it. */
function releve(g){const b=S.B.find(b=>b.a===g.a||b.nom===g.a?.name);if(!S.on||!b)return false;g.a.tag=null;if(guest())c.net.send({k:'trio',a:'releve',n:b.nom},0);else remet(b,g);return true}
/** Paid at the shop: the friends first, then the partner who is a bot. */
function ramene(){if(!S.on)return false;if(humains().some(a=>!a.up&&!a.alive))return false;const b=S.B.find(b=>!vit(b));if(!b)return false;if(guest())c.net.send({k:'trio',a:'saut',n:b.nom},0);else saute(b,c.where(),c.where().y+90);log(b.nom+' revient en parachute');return true}
function recoit(o,de_){if(!actif())return;const b=S.B.find(b=>b.nom===o.n);if(o.a==='releve'&&!guest()&&b&&!vit(b))remet(b,b.a.tag??b.a);else if(o.a==='saut'&&!guest()&&b&&!vit(b))saute(b,de_,(de_.y??0)+90);else if(o.a==='vu'){const a=c.net.person(o.i);if(a)a.t3_vu=G.t+4}else if(o.a==='pv')for(const[n,h,p]of o.L){const b=S.B.find(b=>b.nom===n);if(b?.a){b.a.hp=h;b.a.armor=p}}}
/** The one who held the match has gone: his bots are ours now. */
function herite(){for(const b of S.B){const a=AI.actors.find(a=>a.ally&&!a.remote&&a.alive&&a.name===b.nom);if(a){Object.assign(a,{hue:b.hue,slot:b.slot,armor:b.a?.armor??50});b.a=a}b.but=b.monte=null}S.t=0}
/** Whom the partners follow: him, else a friend who stands. */
const chef=()=>!G.dead&&!G.spec?player:humains().find(a=>a.up&&a.alive)??null;
/** Goes there, by a true way. */
function va(a,x,z,v,dt,r){const d=hyp(x-a.x,z-a.z),la=hyp((a.t3_x??1e9)-x,(a.t3_z??0)-z)<1.5;/* inside a house, behind a wall: he has come as close as one can */if(d<r||la&&a.t3_n>2&&d<13){a.path=null;a.want=null;a.wx=a.wz=0;return true}if(!a.asked&&(!a.path||!la)){a.t3_n=la?(a.t3_n??0)+1:0;a.t3_x=x;a.t3_z=z;AI.travel(a,x,z)}if(!AI.follow(a,v,dt))a.look=Math.atan2(-a.wx,-a.wz);return false}
/** What one of ours does by himself before following (ia.js, live): true when he is busy. */
function mate(a,dt){if(!actif())return false;const b=de(a);if(!b)return false;const m=b.but,q=chef();
 if(m){const y=Math.abs(m.y-a.y);if(m.k==='releve'){if(va(a,m.x,m.z,6.2,dt,1.5)&&(y<3||a.t3_n>2)){a.low=true;a.look=Math.atan2(a.x-m.x,a.z-m.z);if((b.fait+=dt)>=5){b.fait=0;b.but=null;debout(m,a)}}else b.fait=Math.max(0,b.fait-dt*.5);return true}
  if(m.k==='prend'){if((m.t-=dt)<0||!G.items.includes(m.i)){b.but=null;return false}if(va(a,m.x,m.z,5.2,dt,1.2)){b.but=null;if(y<1.6)prend(a,b,m.i)}return true}
  if(m.k==='zone'){if((m.t-=dt)<0||va(a,m.x,m.z,5.4,dt,2.5))b.but=null;return true}}
 if(q)return false;a.wx=a.wz=0;a.low=true;a.look+=Math.sin(G.t*.8+a.id)*dt*.6;return true}
function prend(a,b,i){if(i.k==='arme'){const o=a.arm&&{a:a.arm.i,lv:a.lv??0};AI.arm(a,i.a);a.lv=i.lv??0;if(i.set)a.set=i.set;AI.S.took?.(i,o,a)}else{if(i.k==='plaque')POCHE.trouve(a);else{a.hp=Math.min(100,a.hp+45);b.kits=Math.min(3,(b.kits??0)+1)}AI.S.took?.(i,null,a)}}
/** Somebody is on his feet again thanks to a partner. */
function debout(m,a){if(m.h)c.net.bring(m.h);else if(m.b)remet(m.b,m);else retour(a)}
/** Him: he comes down from the sky, over the partner who called him. */
function retour(a){if(!G.dead||G.spec)return;S.att=null;const q=a?.alive?a:S.B.find(vit)?.a??humains().find(h=>h.up);c.wake();G.back=0;say(q?q.name+' t’a ramené !':'TE REVOILÀ',3);G.lie=0;S.moi=null;c.comeBack(q&&hyp(q.x-G.zone.x,q.z-G.zone.z)<G.zone.r-4&&W.terrain(q.x,q.z)>1?{x:q.x+R(-9,9),z:q.z+R(-9,9)}:null)}
/** He has fallen and somebody of ours still stands (alone on this computer): he watches them come. */
function attend(){if(!S.on||c.net?.on)return false;const p=c.body.start;S.moi??={x:p.x,y:p.y-.28,z:p.z,t:G.t};S.att={t:0};G.back=1;G.dead=1e5;c.watch();document.body.classList.remove('fini');return true}
/** The line of the zone while he waits. */
function attente(){if(!S.att)return'';const b=S.B.find(b=>b.but?.k==='releve'&&b.but.moi);if(!b)return`Ton équipe t’attend · ${Math.max(1,Math.ceil(28-S.att.t))} s`;return b.fait>.2?`${b.nom} te relève · ${Math.ceil(5-b.fait)} s`:`${b.nom} vient te chercher · ${Math.round(hyp(b.a.x-b.but.x,b.a.z-b.but.z))} m`}
/** Somebody who lies in the gas: he goes there only if he can come back alive. */
const GAZ=[2,4,7,11,16,20],creux=f=>hyp(f.x-G.zone.x,f.z-G.zone.z)-G.zone.r,sur=(b,f)=>{const p=creux(f);return p<1||GAZ[Math.min(5,G.phase)]*(p/2.6+6-(b.fait??0))<b.a.hp-25};
/** Who goes to whom: every fallen one gets the closest partner whose hands are free. */
function missions(){const V=S.B.filter(b=>b.a?.alive&&!b.monte&&b.a.state!=='saut'),F=[];if(G.dead&&S.moi&&!G.spec)F.push({moi:1,...S.moi});for(const h of humains())if(!h.up&&!h.alive&&h.tag){h.t3_t??=G.t;F.push({h,x:h.tag.x,y:h.tag.y,z:h.tag.z,t:h.t3_t})}else h.t3_t=undefined;for(const b of S.B)if(b.mort&&!vit(b)&&b.a?.tag)F.push({b,x:b.a.tag.x,y:b.a.tag.y,z:b.a.tag.z,t:b.mort});
 for(const b of V)if(b.but?.k==='releve'&&(!sur(b,b.but)||!F.some(f=>f.moi===b.but.moi&&f.h===b.but.h&&f.b===b.but.b))){b.but=null;b.fait=0}
 const q=chef();for(const f of F){if(S.B.some(b=>b.but?.k==='releve'&&b.but.moi===f.moi&&b.but.h===f.h&&b.but.b===f.b&&b.a?.alive))continue;let m=null,d=f.b?85:1e9;for(const b of V){if(b.but?.k==='releve'||!sur(b,f))continue;const e=hyp(b.a.x-f.x,b.a.z-f.z);if(e<d){d=e;m=b}}if(!m||f.b&&q&&hyp(q.x-f.x,q.z-f.z)>110)continue;/* in the water nobody kneels */if(f.y<-.4&&W.terrain(f.x,f.z)<-.8)continue;m.but={k:'releve',...f};m.fait=0;m.a.path=null}
 // Too far, or in the water: after a while he pays at the shop instead.
 for(const f of F)if(f.h&&G.t-f.t>45&&V.length){f.h.t3_t=G.t;c.net.bring(f.h)}else if(f.moi&&c.net?.on&&G.t-f.t>45&&V.length)retour(V[0].a)}
/** Hurt, and nobody in front of him: he heals himself, like the player with his first aid kits. */
function soigne(b){const a=b.a;if(a.hp>=62||a.target||a.nage||!(b.kits>0)){b.soinT=0;return}if((b.soinT=(b.soinT??0)+.5)<3)return;b.soinT=0;b.kits--;a.hp=Math.min(100,a.hp+55)}
/** For themselves: plates, a first aid kit, a better weapon he does not want. Never under his feet. */
function butin(b){const a=b.a,p=chef();b.prendT=R(1.6,3.2);if(!p||a.target||b.but||a.nage||a.y<-.5||hyp(p.vx??0,p.vz??0)>5||hyp(p.x-a.x,p.z-a.z)>26)return;let m=null,B=15;for(const i of G.items){if(i.f||i.on||Math.abs(i.y-a.y)>1.2)continue;const d=hyp(i.x-a.x,i.z-a.z),u=hyp(i.x-player.x,i.z-player.z);if(d>B||u<3||hyp(i.x-p.x,i.z-p.z)>30||(i.t3_non??0)>G.t)continue;if(i.k==='arme'?!((i.lv??0)>(a.lv??0)+.5&&!/MGL|RPG|Minigun/.test(c.ARMS[i.a].n)&&(!player.alive||G.slots.every(s=>s&&(s.lv??0)>=(i.lv??0)))):i.k==='plaque'?!(G.plates>=2&&POCHE.veut(a)):i.k==='soin'?a.hp>70:true)continue;if(!AI.straight(a.x,a.z,i.x,i.z)){i.t3_non=G.t+8;continue}B=d;m=i}if(m){m.t3_non=G.t+9;b.but={k:'prend',i:m,x:m.x,y:m.y,z:m.z,t:7};a.path=null}}
/** Nobody to follow: at least inside the circle. */
function zone(b){const a=b.a,n=G.next??G.zone;if(b.but||hyp(a.x-n.x,a.z-n.z)<n.r-3)return;const g=R(0,6.28),d=Math.max(1,n.r*.5),j=AI.nearFree(n.x+Math.cos(g)*d,n.z+Math.sin(g)*d);b.but={k:'zone',x:j>=0?AI.X(j):n.x,z:j>=0?AI.Z(j):n.z,y:0,t:60}}
/** What they see, he sees: on the map, and over the head of the enemy. */
function regarde(){for(const b of S.B){const t=b.a?.alive&&b.a.target;if(!t?.alive||t.ally||t.remote&&t.team===0)continue;const neuf=!((t.t3_vu??0)>G.t);t.t3_vu=G.t+4;/* the word and the mark: repere_joueur.js */if(neuf&&c.net?.on)c.net.send({k:'trio',a:'vu',i:t.id})}}
// ---------- In the vehicle ----------
/** The open back of the pick-up: they kneel there and shoot; in the helicopter they sit inside. */
const BANC=[[-.45,.84,.72],[.45,.84,1.72]],e1=new T.Euler(0,0,0,'YXZ'),v1=new T.Vector3;
function assis(b){return(a,dt)=>{const q=b.monte;if(!q||q!==c.ride||q.dead||!a.alive){descend(b);return}const[x,y,z]=(q.auto?.M.banc??BANC)[b.slot];v1.set(x,y,z).applyEuler(e1.set(q.pitch,q.yaw,q.roll));a.x=q.p.x+v1.x;a.y=q.p.y+v1.y;a.z=q.p.z+v1.z;a.sol=undefined;a.air=0;a.vx=-Math.sin(q.yaw)*(q.v??0);a.vz=-Math.cos(q.yaw)*(q.v??0);a.v=0;a.low=true;a.eye=1.05;a.path=null;if(q.kind==='helico'){a.hidden=true;a.look=a.yaw=q.yaw;a.target=null;return}
 a.reload=Math.max(0,(a.reload??0)-dt);if((a.wake-=dt)<=0){a.wake=.3;AI.watch(a)}const t=a.target?.alive?a.target:null;if(t){const dx=t.x-a.x,dz=t.z-a.z,d=hyp(dx,dz)||.1;a.look=Math.atan2(-dx,-dz);a.aimp=clamp(Math.atan2(t.y+1.2-a.y-1,d),-.9,.9);a.react-=dt;a.yaw+=AI.ang(a.look-a.yaw)*Math.min(1,dt*9);a.pitch+=(a.aimp-a.pitch)*Math.min(1,dt*9);AI.shoot(a,t,d,dt)}else{a.look=q.yaw+Math.PI+(b.slot?.7:-.7)+Math.sin(G.t*.7+a.id)*.3;a.yaw+=AI.ang(a.look-a.yaw)*Math.min(1,dt*5);a.pitch*=.9}c.PP.play(a,'accroupi',1)}}
function descend(b){const a=b.a,q=b.monte;b.monte=null;if(!a)return;a.brain=null;a.hidden=false;a.pitch=0;a.low=false;a.path=a.steps=null;a.state='libre';a.jam=0;a.slip=null;a.floorY=undefined;if(!q)return;const g=W.under(q.p.x,q.p.y+.5,q.p.z,300,q.e);if(q.p.y-g>5){const[x,z]=pres(q.p,b.slot);AI.drop(a,q.p.x+(b.slot?-3:3),q.p.y,q.p.z,x,z);return}for(const[x,z]of[[b.slot?-2:2,.6],[b.slot?-2:2,-1.4],[0,3.9],[0,-3.9],[b.slot?2:-2,.6]]){const X=q.p.x+x*Math.cos(q.yaw)+z*Math.sin(q.yaw),Z=q.p.z-x*Math.sin(q.yaw)+z*Math.cos(q.yaw),j=AI.ix(X,Z);if(!AI.wall[j]){a.x=X;a.z=Z;a.y=W.under(X,q.p.y+1.4,Z,4,q.e);return}}const j=AI.nearFree(q.p.x+2,q.p.z+2);if(j>=0){a.x=AI.X(j);a.z=AI.Z(j);a.y=W.floor(a.x,a.z,q.p.y+2)}}
function vehicule(){const q=c.ride;for(const b of S.B){if(b.monte){if(!b.a?.alive||q!==b.monte||!b.a.brain)descend(b);continue}const a=b.a;if(!q||q.dead||q.passager||!/^(pickup|helico)$/.test(q.kind)||!a?.alive||a.brain||a.quad||a.nage||a.state==='saut'||b.but?.k==='releve')continue;const d=hyp(a.x-q.p.x,a.z-q.p.z);if(d<(q.kind==='helico'?14:9)&&Math.abs(q.v??0)<5&&Math.abs(a.y-q.p.y)<3.5){b.monte=q;b.but=a.rj=null;a.target=null;a.path=a.steps=null;a.brain=assis(b)}}}
// ---------- The enemies, three by three ----------
/** Those of his team, all of them. */
const bande=a=>{let L=a.t3_eq;if(!L)L=a.t3_eq=(S.eq??=new Map).get(a.team)??(()=>{const M=AI.actors.filter(b=>b.team===a.team&&!b.ally&&!b.remote);S.eq.set(a.team,M);return M})();return L};
/** The one he stays with (cerveaux.js): the first of the three who still stands; the first looks after the next one. */
const pair=a=>{let m=null;for(const b of bande(a))if(b!==a&&b.alive&&(!m||b.id<m.id))m=b;return m};
/** One of them has fallen: the others come for the one who did it, then for him. */
function mort(a,by){if(!S.on||guest()||a.ally||a.puppet||a.duel)return;const L=bande(a);let n=0;for(const o of L){if(o===a||!o.alive||o.state==='avion'||o.state==='saut')continue;const d=hyp(o.x-a.x,o.z-a.z);if(d<75)n++;if(by&&by.x!==undefined&&d<65&&by.alive!==false&&!o.target){o.alarm=by;o.last={x:by.x+R(-2,2),y:by.y,z:by.z+R(-2,2),t:9};o.bold=R(9,16);o.via=null;if(!o.inside){o.path=null;if(!/^(abri|nage)$/.test(o.state))o.state='libre'}}}
 if(n&&!a.t3_revenu&&G.phase<3&&(L.revenus??0)<2&&a.y>-.3)S.tombes.push({a,L,x:a.x,y:a.y,z:a.z,t:G.t})}
/** Every half second: nobody of a team walks or fights alone, nobody is left lying when it is quiet. */
function bandes(){const B=AI.actors,z=G.next??G.zone;S.tour=(S.tour??0)+1;for(const a of B){if((a.id+S.tour)%6||!a.alive||a.ally||a.remote||!a.arm||a.target||a.last||a.inside||a.brain||a.nage||a.c_but?.t3||!/^(libre|aller)$/.test(a.state))continue;const m=pair(a);if(!m||a.id<m.id||m.inside||/^(avion|saut)$/.test(m.state))continue;const q=m.c_but??m,d=hyp(m.x-a.x,m.z-a.z);if(d>46&&!(a.state==='libre'&&a.c_but&&hyp(a.c_but.x-q.x,a.c_but.z-q.z)<24)){const j=AI.nearFree(q.x+R(-11,11),q.z+R(-11,11));if(j>=0&&AI.linked(j))aller(a,AI.X(j),AI.Z(j),{v:d>80?5.9:5.4,tient:R(3,7)})}}
 for(const a of B){const t=a.alive&&!a.ally&&!a.remote&&a.target;if(!t?.alive||t.nage)continue;for(const o of bande(a)){if(o===a||!o.alive||o.target||o.last||!o.arm||o.inside||o.brain||o.nage||/^(avion|saut|abri|fuite)$/.test(o.state)||Math.random()>.45)continue;const d=hyp(o.x-a.x,o.z-a.z);if(d>62)continue;o.last={x:t.x+R(-4,4),y:t.y,z:t.z+R(-4,4),t:7};o.bold=Math.max(o.bold??0,8);o.via=null;o.path=null;o.state='libre'}}
 for(let i=S.tombes.length;i--;){const q=S.tombes[i],k=q.qui;if(G.t-q.t>70||G.phase>3||hyp(q.x-z.x,q.z-z.z)>z.r+10&&G.closing){S.tombes.splice(i,1);continue}if(G.t-q.t<4)continue;
  if(!k?.alive||k.target||k.last){q.la=0;if(k)k.c_but=k.c_but?.t3===q?null:k.c_but;q.qui=null;let d=75;for(const o of q.L){if(!o.alive||o.target||o.last||o.brain||o.inside||o.nage||!o.arm||!/^(libre|aller)$/.test(o.state)||o.c_but?.t3)continue;const e=hyp(o.x-q.x,o.z-q.z);if(e<d){d=e;q.qui=o}}if(q.qui)aller(q.qui,q.x+.7,q.z,{t3:q,r:1.6,v:5.4,tient:9,bas:1,fin:1e9});continue}
  if(k.c_but?.t3!==q){q.qui=null;continue}if(hyp(k.x-q.x,k.z-q.z)<2.2){k.low=true;k.look=Math.atan2(k.x-q.x,k.z-q.z);if((q.la=(q.la??0)+.5)>=5){S.tombes.splice(i,1);k.c_but=null;const a=q.a,j=AI.nearFree(q.x,q.z),x=j>=0?AI.X(j):q.x,Z=j>=0?AI.Z(j):q.z,n=AI.add(a.kind,{x,y:W.floor(x,Z,q.y+1.5),z:Z,team:a.team,name:a.name,tint:a.tint,size:a.size,hp:80,armor:0,brave:a.brave,wary:a.wary,niv:a.hu?.n,h0:a.h0});n.t3_revenu=1;AI.arm(n,3);n.lv=0;q.L.push(n);n.t3_eq=q.L;q.L.revenus=(q.L.revenus??0)+1;S.releves=(S.releves??0)+1}}}}
const aller=(a,x,z,q)=>{AI.C.de(a);AI.C.va(a,x,z,q)};
/** How many teams still stand, his own too. */
function equipes(){const E=new Set;for(const a of AI.actors)if(a.alive&&!a.ally&&!a.duel&&a.team!==0)E.add(a.team);return E.size}
const place=()=>Math.max(2,equipes()+1),restent=()=>equipes()+(!G.spec&&(!G.dead||debouts())?1:0);
const vainqueurs=()=>AI.actors.filter(a=>a.alive&&!a.ally).map(a=>a.name).slice(0,3).join(', ');
// ---------- Every step ----------
function tick(dt){if(!actif())return;S.t-=dt;complete();
 if(guest()){for(const a of AI.actors){if(!a.puppet||!a.ally||a.remote)continue;let b=S.B.find(b=>b.nom===a.name);if(!b){const v=S.B.find(q=>!q.a);b=v??neuf(a.name);b.nom=a.name}if(b.a!==a&&(a.alive||!b.a)){b.a=a;b.mort=0}a.hue=b.hue}}
 else{/* out of the plane with him, or alone from the sky when he takes a free place */const m=c.mode,p=c.where();for(const b of S.B){if(!b.a){if(b.tard?player.alive&&m!=='avion':/^(chute|voile)$/.test(m)||m!=='avion'&&G.t>30){if((S.sautT-=dt)>0)continue;S.sautT=.45;saute(b,p,b.tard?(p.y??0)+90:undefined)}continue}const a=b.a;if(!a.alive||a.state!=='saut')continue;if(a.y>W.terrain(p.x,p.z)+22&&player.alive&&!b.mort){[a.tx,a.tz]=/^(chute|voile)$/.test(m)?[p.x+(b.slot?-4:4),p.z+(b.slot?-3:4)]:pres(p,b.slot,4)}else if(!b.pose){b.pose=1;const j=AI.nearFree(a.tx,a.tz);if(j>=0){a.tx=AI.X(j);a.tz=AI.Z(j)}}}
  vehicule();if(!G.dead)S.moi=null;else if(!S.moi&&!G.spec){const p=c.body.start;S.moi={x:p.x,y:p.y-.28,z:p.z,t:G.t}}
  if(S.att){S.att.t+=dt;const L=S.B.filter(vit);if(!L.length){S.att=null;G.back=0;c.out()}else if(S.att.t>28&&!L.some(b=>b.fait>1)||S.att.t>45)retour(L[0].a)}
  if(c.net?.on&&(S.pvT-=dt)<0){S.pvT=1;const L=S.B.filter(b=>b.a?.alive).map(b=>[b.nom,Math.ceil(b.a.hp),Math.ceil(b.a.armor)]);if(L.length)c.net.send({k:'trio',a:'pv',L})}
  if(S.t<0){S.t=.5;missions();regarde();bandes();const q=chef();for(const b of S.B)if(b.a?.alive&&b.a.state!=='saut'&&!b.monte){soigne(b);if(!q||b.a.hp<55&&!b.a.target&&hyp(b.a.x-G.zone.x,b.a.z-G.zone.z)>G.zone.r)zone(b);else if((b.prendT-=.5)<0)butin(b)}/* while he opens chests they fill their bags too */if(G.chests-S.coffres>=3){S.coffres=G.chests;for(const b of S.B)if(b.a?.alive){POCHE.trouve(b.a);b.kits=Math.min(3,(b.kits??0)+1);if((b.a.lv??0)<3)b.a.lv=(b.a.lv??0)+1}}}}
 // The tag he can take: the closest one, of a friend or of a bot.
 if(G.busy?.k!=='tag'){let t=null,d=1e9;for(const a of[...humains(),...S.B.map(b=>b.a)])if(a&&!a.alive&&a.tag&&!(a.remote&&a.up)){const e=hyp(a.tag.x-player.x,a.tag.z-player.z);if(e<d){d=e;t=a.tag}}G.tag=t}const L=equipe();G.mate=L.find(a=>!a.alive)??L[0]??null}
// ---------- On the screen ----------
/** The two others: name, life, plates, where they are. */
function panneau(){if(!e)return;const n=restent();let h=`<h5>${n} équipe${n>1?'s':''} en vie</h5>`;const rang=(nom,hue,a,mort)=>{const d=a?Math.round(hyp((mort&&a.tag?a.tag.x:a.x)-player.x,(mort&&a.tag?a.tag.z:a.z)-player.z)):0,sol=c.mode==='sol'||/pickup|helico/.test(c.mode);return`<div style="--h:${hue}"${mort?' class="bas"':''}><b><span>${esc(nom)}</span><em>${mort?'à terre'+(sol&&d<999?' · '+d+' m':''):!a||a.state==='avion'?'dans l’avion':sol&&d>25?d+' m':''}</em></b><u><i style="width:${Math.round(clamp(a?.hp??100,0,100))}%"></i></u><p>${[0,1,2].map(i=>`<i style="--p:${Math.round(clamp(((a?.armor??100)-50*i)*2,0,100))}%"></i>`).join('')}</p></div>`};for(const a of humains())h+=rang(a.name,a.hue,a,!a.alive&&!a.pend);for(const b of S.B)h+=rang(b.nom,b.hue,b.a,!vit(b));if(h!==dernier){dernier=h;e.innerHTML=h}}
const P=new T.Vector3;let nb=0;function marque(cl,hue,x,y,z,t,vie){P.set(x,y,z);const d=P.distanceTo(c.camera.position);P.project(c.camera);const s=tags[nb]??=(()=>{const q=vues.appendChild(document.createElement('div'));q.innerHTML='<span></span><u><i></i></u>';return q})();if(P.z>1)return;nb++;if(s.className!==cl)s.className=cl;s.style.display='block';s.style.setProperty('--h',hue);s.style.left=clamp(P.x*50+50,3,97)+'%';s.style.top=clamp(50-P.y*50,9,92)+'%';const w=t+(d>12||!t?(t?' · ':'')+Math.round(d)+' m':'');if(s.firstChild.textContent!==w)s.firstChild.textContent=w;if(vie!==undefined)s.lastChild.firstChild.style.width=clamp(vie,0,100)+'%'}
function draw(){if(!vues)return;nb=0;if(actif()&&!G.duel&&c.mode!=='menu'){for(const b of S.B){const a=b.a;if(!a)continue;if(a.alive&&!a.hidden&&a!==c.vu?.())marque('',b.hue,a.x,a.y+2.15,a.z,b.nom,a.hp);else if(!a.alive&&a.tag)marque('t','#59e07a',a.tag.x,a.tag.y+1.7,a.tag.z,b.nom)}for(const h of humains())if(!h.alive&&h.tag)marque('t','#59e07a',h.tag.x,h.tag.y+1.7,h.tag.z,h.name);let n=0;for(const a of AI.actors)if(a.t3_vu>G.t&&!(a.rj_t>G.t)&&a.alive&&!a.ally&&!a.hidden&&n<4){n++;marque('e','#ff5a45',a.x,a.y+2.1,a.z,'')}}for(let i=nb;i<tags.length;i++)if(tags[i])tags[i].style.display='none'}
const vu=a=>S.on&&a.t3_vu>G.t,nomTag=()=>G.tag?.a?.name??'ton équipier';
const API={chef:()=>chef(),pair,mate,ose:a=>{const b=de(a)?.but;return b?.k==='releve'&&creux(b)>-2}};
return{S,va,prend,begin,noms,debouts,tous,tombe,releve,ramene,herite,attend,attente,mort,equipes,place,vainqueurs,tick,panneau,draw,vu,nomTag,equipe,avec}}
