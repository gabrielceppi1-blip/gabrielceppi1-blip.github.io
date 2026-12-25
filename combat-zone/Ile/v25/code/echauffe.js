// The warm-up of the Battle Royale: while the match gets ready, one is already on the ground of Montambre, weapon in hand, among the fighters of this match.
// The match itself is off (BR.G.on is false): nothing can count. Whoever falls is back at once.
import {plan} from './attente.js';
const CSS=`#echauffe{position:absolute;inset:0;pointer-events:none;z-index:3}#echauffe .t{position:absolute;left:0;right:0;top:calc(96*var(--u));text-align:center;color:#fff8ee;font:500 calc(26*var(--u))/1.3 Affiche,"Segoe UI",sans-serif;text-shadow:0 0 calc(12*var(--u)) rgba(18,8,20,.9),0 1px 3px rgba(18,8,20,.7)}#echauffe .t b{display:block;font-size:calc(46*var(--u));font-weight:700;line-height:1.15;font-variant-numeric:tabular-nums}#echauffe .t small{display:block;font-size:calc(22*var(--u));color:#ffb48f}#echauffe .t small:empty{display:none}
#echauffe .r{position:fixed;inset:0;box-shadow:inset 0 0 160px rgba(170,24,12,.85);opacity:0}#echauffe_n{position:fixed;inset:0;background:#000;opacity:0;pointer-events:none;z-index:8;transition:opacity .3s}@media(max-height:480px){#echauffe .t{top:34px;font-size:13px}#echauffe .t b{font-size:20px}#echauffe .t small{font-size:12px;pointer-events:auto}}`;
const R=(a,b)=>a+Math.random()*(b-a),now=()=>performance.now(),dors=ms=>new Promise(r=>setTimeout(r,ms));
export function echauffement(c){const{$,W,AI,BR,NET,ENT,phone}=c;const st=document.createElement('style');st.textContent=CSS;document.head.append(st);
const ui=document.createElement('div');ui.id='echauffe';ui.style.display='none';ui.innerHTML='<div class="r"></div><div class="t"><span></span><b></b><span class="n"></span><small></small></div>';$('ath').append(ui);const noir=document.createElement('div');noir.id='echauffe_n';document.body.append(noir);
const[t1,t2,t3]=['.t span','.t b','.t .n'].map(s=>ui.querySelector(s)),t4=ui.querySelector('small'),rouge=ui.querySelector('.r');
const E={on:false,film:false,m:'',vif:false,hp:100,fin:0,morts:0,chutes:0,get Z(){return Z}};let jeton=0,K=null,Z=null,N=[],garde=null,titres=null,sauf=0,coup=0,T=0,retours=[],essor=0;
const J=()=>c.moi(),charge=v=>{const e=$('charge');if(v){titres??=[e.querySelector('h1').textContent,$('sous').textContent];e.querySelector('h1').textContent=c.lieu.t;$('sous').textContent='BATTLE ROYALE · ÉCHAUFFEMENT';e.classList.add('lieu');e.classList.remove('fini');e.style.background='';e.style.display='flex'}else if(titres){e.querySelector('h1').textContent=titres[0];$('sous').textContent=titres[1];titres=null;e.classList.remove('lieu');e.style.display='none'}},dit=(t,p)=>{$('texte').textContent=t+(phone?'':' · Échap pour annuler');$('barre').style.width=p+'%'};
/** A free piece of ground between a and b metres from the middle: dry, joined to the rest, never on top of the player. */
function place(a,b,loin=16){const p=J();for(let i=0;i<60;i++){const g=Math.random()*6.2832,r=R(a,b),j=AI.nearFree(K.x+Math.cos(g)*r,K.z+Math.sin(g)*r);if(j<0||!AI.linked(j))continue;const x=AI.X(j),z=AI.Z(j),h=W.terrain(x,z);if(h<.9||Math.hypot(x-K.x,z-K.z)>b+12||i<45&&Math.hypot(x-p.x,z-p.z)<loin)continue;const y=W.under(x,h+1.5,z);if(!Number.isFinite(y)||Math.abs(y-h)>2.5)continue;return[x,y,z]}return null}
const FUSILS=c.fusils.length?c.fusils:[0];
function entre(i,a=12,b=62){const q=place(a,b);if(!q)return false;const[x,y,z]=q,h=Math.random()*6.2832,o=AI.add(['soldat','soldat2','raid','soldat','femme','femme'][i%6],{x,y,z,team:i+1,name:N[i%N.length],state:'libre',brave:Math.random(),wary:R(5,20),look:h,yaw:h,jump:null,tint:[R(.85,1.12),R(.85,1.12),R(.85,1.1)]});o.ech=i;AI.arm(o,FUSILS[Math.random()*FUSILS.length|0]);return true}
/** The player on his feet, facing the middle. */
function pose(){const q=place(4,40,0)??[c.SOL.depart[0],0,c.SOL.depart[1]];c.pose(q[0],q[2],Math.atan2(q[0]-K.x,q[2]-K.z));E.hp=100;E.vif=true;sauf=now()+2500;coup=0}
const annule=()=>{if(!E.film)return;stop();c.quit()};
addEventListener('keydown',e=>{if(E.film&&e.code==='Escape'){e.preventDefault();e.stopImmediatePropagation();annule()}else if(E.on&&/Enter$/.test(e.code)&&!e.repeat&&!c.dehors()&&now()-E.debut>8000){e.preventDefault();e.stopImmediatePropagation();E.fin=Math.min(E.fin,now()+600)}},true);
{let tenue=false;document.addEventListener('pointerlockchange',()=>{if(document.pointerLockElement)tenue=true;else{if(tenue&&E.film&&document.hasFocus())annule();tenue=false}})}
t4.onclick=()=>{if(E.on)E.fin=Math.min(E.fin,now()+600)};
/** From the click to the ground. clic: when it was asked for, the time of the loading counts. */
E.va=async(m,g,clic=now())=>{if(E.on){/* asked again from the menu: back to it */c.montre();return}if(E.film)return;const n=++jeton,D=plan(m,60).D*1000;Object.assign(E,{film:true,m,g,morts:0,chutes:0});c.son();c.prends();charge(true);dit('Le terrain arrive…',40);c.film($('charge'));
 try{await dors(60);if(n!==jeton)return;await c.travelTo(null,true).catch(e=>console.warn('échauffement',e));if(n!==jeton)return;if(W.here){/* the island did not come */stop();c.quit();c.dit('La map n’a pas pu se charger. Relance la partie.');return}
 charge(true);dit('Les combattants arrivent…',75);await dors(30);if(n!==jeton)return;
 c.neuf(m);AI.S.hu=true;AI.S.arene=null;AI.S.skill=.7;AI.S.dose=1;K={x:c.SOL.depart[0],z:c.SOL.depart[1]};Z=Object.create(BR.G,Object.fromEntries(Object.entries({zone:{x:K.x,z:K.z,r:78},next:null,phase:0,closing:false,left:999,items:[]}).map(([k,v])=>[k,{value:v,writable:true}])));N=AI.names(59).slice(0,59);garde=structuredClone(c.C.a.stats??{});retours=[];
 E.tot=phone?12:c.qualite()>1?22:16;for(let i=0;i<E.tot*.6;i++){entre(i);if(i%3===2){await dors(0);if(n!==jeton)return}}essor=Math.ceil(E.tot*.6);
 dit('Prêt',100);await dors(Math.max(0,1700-(now()-clic)));if(n!==jeton)return;
 pose();E.film=false;E.on=true;E.debut=T=now();E.fin=Math.max(clic+D,E.debut+15000);c.arme(g);ui.style.display='block';montre();c.montre();charge(false)}catch(e){console.error('échauffement',e);if(n===jeton){stop();c.begin(m,g)}}};
function montre(){const s=Math.max(0,Math.ceil((E.fin-now())/1000)),v=AI.alive()+(E.vif?1:0),q=(e,t)=>{if(e.textContent!==t)e.textContent=t};q(t1,'Échauffement');q(t2,`Début dans ${s/60|0}:${String(s%60).padStart(2,'0')}`);q(t3,`${v} combattants sur place · rien ne compte encore`);q(t4,now()-E.debut>8000&&s>3?(phone?'Touche ici pour lancer maintenant':'Entrée : lancer maintenant'):'')}
/** Really over: the ground is empty again, the counters of the account are what they were. */
function stop(){jeton++;const la=E.on||E.film;E.on=E.film=E.vif=false;retours=[];ui.style.display='none';rouge.style.opacity=0;charge(false);if(!la)return;AI.clear();if(garde){Object.assign(c.C.a.stats,garde);garde=null;c.C.save()}}
E.stop=stop;
E.mal=(d,a)=>{if(!E.vif||now()<sauf)return;E.hp-=d*.45;coup=now();if(E.hp>0)return;E.vif=false;E.chutes++;noir.style.opacity=1;const n=jeton;setTimeout(()=>{if(n!==jeton)return;c.leve();pose();c.arme(E.g);noir.style.opacity=0},420)};
E.tombe=(a,by)=>{E.morts++;a.ech_t=now();if(a.ech!==undefined)retours.push([now()+R(1200,2600),a.ech])};
/** Everybody goes to the plane. */
function depart(){const{m,g}=E,n=jeton,L=N;noir.style.opacity=1;setTimeout(()=>{if(n!==jeton){noir.style.opacity=0;return}try{stop();c.begin(m,g);/* the same people */if(m!=='trio')AI.actors.forEach((a,i)=>{if(!a.remote&&L[i])a.name=L[i]})}finally{setTimeout(()=>{noir.style.opacity=0},450)}},380);E.fin=Infinity}
setInterval(()=>{if(!E.on){if(noir.style.opacity==='1'&&!E.film&&now()-T>3000)noir.style.opacity=0;return}const t=now();if(E.fin===Infinity)return;T=t;
 /* under the menu or behind another window the match waits for him */if(c.dehors()||document.hidden){E.fin=Math.max(E.fin,t+2500);return}
 if(t>=E.fin){montre();depart();return}
 if(essor<E.tot&&Math.random()<.16&&entre(essor,40,66))essor++;for(let i=retours.length;i--;)if(t>retours[i][0]){const[,k]=retours[i];if(entre(k,24,66))retours.splice(i,1);else retours[i][0]=t+800}
 for(const a of AI.actors)if(!a.alive&&a.dead<20&&t-(a.ech_t??t)>5000)a.dead=22.5;
 /* somebody who sees nobody walks towards the noise */if(Math.random()<.3){const L=AI.actors.filter(a=>a.alive),a=L[Math.random()*L.length|0];if(a&&!a.target&&!a.last&&!a.inside){let b=null,d=1e9;for(const o of L)if(o!==a){const q=Math.hypot(o.x-a.x,o.z-a.z);if(q<d){d=q;b=o}}if(b)a.last={x:b.x+R(-4,4),y:b.y,z:b.z+R(-4,4),t:6}}}
 const p=J();if(E.vif){if(p.y<W.terrain(p.x,p.z)-9||Math.hypot(p.x-K.x,p.z-K.z)>260)pose();if(t-coup>2500)E.hp=Math.min(100,E.hp+4)}rouge.style.opacity=Math.max(0,1-E.hp/85).toFixed(2);montre()},160);
return E}
