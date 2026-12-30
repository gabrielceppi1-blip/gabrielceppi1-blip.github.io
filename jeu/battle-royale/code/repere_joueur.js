// The mark of the player (30 Dec.): one key shows what he looks at (enemy, weapon, plates, money, chest, contract, shop, vehicle, else the place), twice quickly: an enemy there. Three marks at the most, seen through the walls, on the compass and on both maps; his partners who are bots obey. Nothing is looked at while there is none; nothing goes on the network.
const hyp=Math.hypot;
/** t: what is written; k: colour; T: seconds; h: height of the sign over the point. */
export const SORTES={ennemi:{t:'ENNEMI',k:'#ff4a3a',T:6,h:2.3},lieu:{t:'ALLER ICI',k:'#ffffff',T:25,h:1.3},arme:{t:'ARME',k:'#d7dede',T:25,h:.7},plaque:{t:'PLAQUES',k:'#6fb4ea',T:25,h:.7},soin:{t:'SOIN',k:'#e9e6de',T:25,h:.7},munitions:{t:'MUNITIONS',k:'#c9b27a',T:25,h:.7},argent:{t:'ARGENT',k:'#7fd36a',T:25,h:.7},coffre:{t:'COFFRE',k:'#e2a53a',T:25,h:1.1},contrat:{t:'CONTRAT',k:'#e9b949',T:25,h:1.3},shop:{t:'SHOP',k:'#5c9a3a',T:25,h:3},vehicule:{t:'VÉHICULE',k:'#ffd34d',T:25,h:2.4}};
export const REGLES={loin:400,max:3,double:.35,/** s: an enemy is followed, then the mark stays */suit:1,/** s between two enemies told by the partners */allie:12,ordre:60,attend:10,oeil:5};
/** c: G, W, AI, ARMS, CH, CT, T3, MQ (mark of the great map), $, v, ray, tone, log, epingle, nom(item), teinte(item), body, camera(), mode(), where(), yaw(), ride(), cars(), phone. */
export function reperes(c){const{G,W,AI,CH,CT,T3,MQ,$,ray,tone,log}=c,L=[],S={t:-9,der:null,but:null,r:0,at:-99,vu:0};let els=null;
if(c.phone)$('tactile').insertAdjacentHTML('beforeend','<div class="b br" data-b="repere" style="left:132px;top:62px;width:44px;height:44px;font-size:9px">REPÈRE</div>');
/** With friends of the same team each one also sees the last mark of the others: ami, nid, its number there; taken away when they take it away. */
let serie=0;const dis=o=>{const n=c.net;if(n?.on&&n.mode!=='versus')n.send({k:'rep',...o})},f=v=>Math.round(v*100)/100,miens=()=>L.filter(q=>q.ami===undefined);
function recu(o,b){if(!b?.ally)return;const d=L.find(q=>q.ami===b.pid);if(!o.s){if(d?.nid===o.i)ote(d);return}const a=o.a&&c.net.person(o.a),i=o.o&&G.items.find(i=>i.id===o.o);if(!SORTES[o.s]||o.a&&!a?.alive)return;if(d)ote(d);pose({k:o.s,x:o.x,y:o.y,z:o.z,n:o.n,c:o.c,...(a?{a}:{}),...(i?{i}:{}),par:b.name,ami:b.pid,nid:o.i});log(b.name+' montre : '+(o.n??SORTES[o.s].t))}
const peut=()=>G.on&&!G.dead&&!G.spec&&!G.duel&&!G.shop&&!G.end&&!G.survie&&!G.arene&&!/avion|menu|spec|mort|missile/.test(c.mode());
/** How far a point is from the line of the look: under 1, it is the one he shows. r: its size; max: how far it counts. */
function ecart(x,y,z,r,max=1e9){const o=ray.origin,d=ray.direction,X=x-o.x,Y=y-o.y,Z=z-o.z,t=X*d.x+Y*d.y+Z*d.z;return t<.3||t>max?9:Math.sqrt(Math.max(0,X*X+Y*Y+Z*Z-t*t))/(r+t*.022)}
const oeil=()=>{const m=c.camera();ray.origin.copy(m.position);ray.direction.set(0,0,-1).applyQuaternion(m.quaternion)},voit=(x,y,z)=>W.sight(ray.origin,{x,y,z}),rival=a=>a.alive&&!a.ally&&!a.hidden&&a.state!=='avion'&&!(a.remote&&a.team===0);
/** What he looks at: {k, x, y, z, a: the enemy, i: the thing on the ground, o: the chest, the card, the vehicle}; null: the sky. */
function vise(){oeil();let b=null,m=1;for(const a of AI.actors){if(!rival(a))continue;const q=ecart(a.x,a.y+1.1,a.z,.7,REGLES.loin);if(q<m&&(voit(a.x,a.y+1.4,a.z)||voit(a.x,a.y+.6,a.z))){m=q;b={k:'ennemi',x:a.x,y:a.y,z:a.z,a}}}if(b)return b;
 const hit=W.shot(ray,REGLES.loin),far=hit?hit.distance:REGLES.loin;const vu=(k,x,y,z,r,max,o)=>{const q=ecart(x,y+.35,z,r,Math.min(max,far+r+1));/* the small things also behind a glass, never behind a wall */if(q<m&&(r>1||voit(x,y+.45,z))){m=q;b={k,x,y,z,...o}}};
 for(const i of G.items)if(!i.f&&!i.on&&SORTES[i.k])vu(i.k,i.x,i.y,i.z,.45,60,{i,...(i.k==='arme'?{n:c.nom(i),c:c.teinte(i)}:{})});for(const o of CH.all)if(!o.open&&!o.verrou)vu('coffre',o.x,o.y,o.z,.6,60,{o});for(const o of CH.drops)if(!o.open)vu('coffre',o.p.x,o.p.y,o.p.z,1,250,{o,p:o.p,n:'COLIS'});for(const o of CT.V.cartes)if(o.on)vu('contrat',o.x,o.y,o.z,.6,120,{o});
 for(const s of W.PL.shops)vu('shop',s[0],s[2],-s[1],1.8,REGLES.loin,{});for(const o of c.cars())if(!o.dead&&o!==c.ride())vu('vehicule',o.p.x,o.p.y,o.p.z,1.9,250,{o,p:o.p});
 if(b||!hit)return b;const o=ray.origin,d=ray.direction;return{k:'lieu',x:o.x+d.x*far,y:o.y+d.y*far,z:o.z+d.z*far}}
/** main: taken away by hand, the partners stop too. */
function ote(p,main){const i=L.indexOf(p);if(i<0)return;L.splice(i,1);if(p.id)dis({i:p.id});if(p.carte&&MQ.but===p.carte)S.but=MQ.but=null;if(main)for(const a of AI.actors)if(a.rj?.p===p)a.rj=null}
/** par: the partner who puts it; carte: the mark of the great map. */
function pose(p){if(p.a){const d=L.find(q=>q.a===p.a);if(d)ote(d);p.a.rj_t=G.t+REGLES.suit}if(p.ami===undefined){const d=miens().find(q=>q.par);if(p.par&&d)ote(d);const M=miens();if(M.length>=REGLES.max){if(p.par&&!d)return null;ote(M.find(q=>q.par)??M.find(q=>!q.carte)??M[0])}}p.t0=G.t;p.fin=p.carte?1e9:G.t+SORTES[p.k].T;L.push(p);if(p.k==='ennemi'){tone(740,.12,.08);setTimeout(()=>tone(560,.12,.10),90)}else tone(1050,.09,.10);if(!p.par){p.id=++serie;dis({i:p.id,s:p.k,x:f(p.x),y:f(p.y),z:f(p.z),n:p.n,c:p.c,a:p.a&&c.net?.on?c.net.who(p.a):undefined,o:p.i?.id});ordonne(p)}return p}
/** The key. */
function appuie(){if(!peut()||$('carte').className==='grande')return;const deux=G.t-S.t<REGLES.double;S.t=deux?-9:G.t;
 if(deux){const d=L.includes(S.der)?S.der:null;if(d?.k==='ennemi')return;const p=d??vise();S.der=null;if(!p)return;if(d)ote(d,true);S.der=pose({k:'ennemi',x:p.x,y:p.y,z:p.z});return}
 const p=vise();S.der=null;if(p?.k!=='ennemi'){const m=L.find(q=>!q.par&&ecart(q.x,q.y+SORTES[q.k].h/2,q.z,.9)<1);if(m){ote(m,true);tone(420,.07,.08);return}}if(!p){tone(160,.12,.10);return}S.der=pose(p)}
// ---------- The partners who are bots ----------
const equipe=()=>(T3.S.on?T3.S.B.map(b=>b.a):[G.mate]).filter(a=>a?.alive&&a.ally&&!a.remote&&!a.puppet&&!a.brain&&a.state!=='saut');
/** How much he needs it: 0 or less, he does not go. */
const manque=(a,i)=>i.k==='arme'?/MGL|RPG|Minigun/.test(c.ARMS[i.a].n)?0:a.arm?(i.lv??0)-(a.lv??0):9:i.k==='plaque'?6-Math.ceil((a.armor??0)/50)-(a.i_poche??0):0;
function ordonne(p){const E=equipe();if(!E.length||/chute|voile/.test(c.mode()))return;
 if(p.k==='ennemi'){/* they shoot only if they see him themselves */let e=p.a,D=12;if(!e)for(const a of AI.actors){const d=rival(a)?hyp(a.x-p.x,a.z-p.z):99;if(d<D){D=d;e=a}}for(const a of E){if(a.rj?.k!=='va')a.rj={k:'oeil',x:p.x,z:p.z,t:REGLES.oeil,p};a.rj.e=e;a.rj.et=G.t+REGLES.oeil}}
 else if(p.k==='lieu'){const q=AI.player;/* a mark on the map for later: they stay with him */if(p.carte&&hyp(p.x-q.x,p.z-q.z)>REGLES.loin)return;if(hyp(p.x-G.zone.x,p.z-G.zone.z)>G.zone.r-2){log('Ton équipe n’y va pas : c’est hors zone');return}let n=0;E.forEach((a,i)=>{const s=i?-1.5:1.5,j=AI.nearFree(p.x+s,p.z+s*.6);if(j<0)return;n++;a.path=null;a.rj={k:'va',x:AI.X(j),z:AI.Z(j),t:REGLES.ordre,p}});if(n)log(n>1?'Ton équipe y va':E[0].name+' y va')}
 else if(p.i){const a=E.map(a=>[manque(a,p.i),a]).sort((a,b)=>b[0]-a[0])[0];if(a[0]>0){a[1].path=null;a[1].rj={k:'prend',x:p.x,z:p.z,i:p.i,t:30,p};log(a[1].name+' va '+(p.k==='arme'?'la prendre':'les prendre'))}}}
/** What a partner has to do (ia.js, live): true when he is busy. A fight and a fallen friend come first. */
function ordre(a,dt){const o=a.rj;if(!o)return false;const q=AI.player,loin=hyp(q.x-a.x,q.z-a.z),fini=()=>{a.rj=null;a.path=null;return false};if((o.t-=dt)<0||G.duel||o.i&&!G.items.includes(o.i)||T3.S.B.some(b=>b.a===a&&b.but?.k==='releve'))return fini();if(o.e?.alive&&G.t<o.et)a.alarm=o.e;
 if(o.k==='oeil'){if(loin>25)return false;a.wx=a.wz=0;a.look=Math.atan2(a.x-o.x,a.z-o.z);return true}
 if(o.la){if(loin<12)return fini();a.wx=a.wz=0;a.low=true;a.look+=Math.sin(G.t*.8+a.id)*dt*.6;return true}
 if(!T3.va(a,o.x,o.z,6.2,dt,o.k==='prend'?1.2:2))return true;
 if(o.k==='prend'){if(Math.abs(o.i.y-a.y)<1.6)T3.prend(a,T3.S.B.find(b=>b.a===a)??{},o.i);return fini()}
 /* there: he holds the place while the other comes */o.la=1;o.t=Math.min(o.t,REGLES.attend);return true}
/** One of them sees somebody: he shows him. */
function voient(){if(G.t-S.at<REGLES.allie||G.dead||G.duel)return;for(const a of equipe()){const t=a.target;if(!t?.alive||t.ally)continue;S.at=G.t;pose({k:'ennemi',x:t.x,y:t.y,z:t.z,a:t,par:a.name});log(a.name+' voit un ennemi · '+Math.round(hyp(t.x-AI.player.x,t.z-AI.player.z))+' m');return}}
// ---------- Every step, the screen ----------
function tick(dt){if(MQ.but!==S.but){const m=L.find(p=>p.carte);if(m)ote(m,true);S.but=MQ.but;if(S.but)pose({k:'lieu',x:S.but.x,y:W.terrain(S.but.x,S.but.z),z:S.but.z,carte:S.but})}
 if((S.r-=dt)<0){S.r=.5;voient();const q=c.where();for(const p of[...L])if(G.t>p.fin||p.i&&!G.items.includes(p.i)||p.o&&(p.o.open||p.o.dead||p.k==='contrat'&&!p.o.on)||p.a&&!p.a.alive||p.k==='lieu'&&!p.carte&&G.t-p.t0>3&&hyp(p.x-q.x,p.z-q.z)<3)ote(p)}
 for(const p of L){const q=p.p??(p.a&&G.t-p.t0<REGLES.suit?p.a:null);if(q){p.x=q.x;p.y=q.y;p.z=q.z}}}
function hud(){if(!L.length&&!S.vu)return;S.vu=L.length;if(!els){const cap=!c.phone&&$('cap')?.firstElementChild;els=Array.from({length:REGLES.max+3},()=>{const e=document.createElement('div');e.className='ctpin';$('ath').append(e);return{e,B:cap?[0,1,2].map(()=>{const b=document.createElement('b');b.textContent='◆';b.style.cssText='top:calc(20*var(--u));font-size:calc(24*var(--u));text-shadow:0 0 3px #000';cap.append(b);return b}):[]}})}
 const q=c.where(),on=!G.dead&&!G.duel&&!G.shop;els.forEach(({e,B},i)=>{const p=on&&L[i];for(const b of B)b.style.display=p?'':'none';if(!p){e.style.display='none';return}const s=SORTES[p.k],k=p.c??s.k,g=Math.atan2(p.x-q.x,q.z-p.z)*180/Math.PI;c.epingle(e,c.camera(),c.v.set(p.x,p.y+s.h,p.z),k,`${Math.round(hyp(p.x-q.x,p.z-q.z))} m<small>${p.n??s.t}</small>`,true);B.forEach((b,j)=>{b.style.color=k;b.style.left=`calc(${((g+360*j)*5.2).toFixed(1)}*var(--u))`})})}
/** On both maps; the mark of the great map is drawn there already (m2j_carte.js). */
function chart(mp,u,big,yaw){for(const p of L){if(p.carte)continue;const i=W.ic??1,a=(big?8:6)*i;mp.save();mp.translate(u(p.x),u(p.z));mp.rotate((big?0:-yaw)+Math.PI/4);mp.fillStyle=p.c??SORTES[p.k].k;mp.strokeStyle='#10161a';mp.lineWidth=2.5*i;mp.fillRect(-a,-a,2*a,2*a);mp.strokeRect(-a,-a,2*a,2*a);mp.restore()}}
function stop(){L.length=0;S.t=S.at=-99;S.der=S.but=MQ.but=null;AI.S.ordre=null;hud()}
return{L,S,appuie,vise,pose,ote,ordre,tick,hud,chart,stop,begin(){L.length=0;c.net?.listen?.('rep',recu);Object.assign(S,{t:-9,at:-99,der:null,but:null});AI.S.ordre=ordre}}}
