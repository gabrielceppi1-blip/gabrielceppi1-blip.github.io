// The way out. At round 100, or sooner when the escape plan is paid for, five helicopters come to the open ground; the army holds it. One gets there, climbs in, and the match is won.
import * as T from 'three';
import {v3} from './monde.js';
import {pose} from './reperes.js';
import {convoi} from './convoi.js';
import {troupes} from './soldats.js';
import {EXFIL,FIN,suite} from './dialogues.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),smooth=k=>{k=clamp(k,0,1);return k*k*(3-2*k)};
const PRIX=[10000,20000,35000,50000,70000],FINALE=100,ATTENTE=78,RESTE=75;
export const PLAN={x_plan:['Plan d’évasion','Carburant, balises, codes, équipages : chaque étape avance le départ de dix manches. Avec les cinq, les hélicos viennent dès la manche 50.',0,PRIX[0],{s:'avion',c:'#6fc0ff'}]},RANGX={x_plan:15};
const NAMES=['Soldat Morel','Soldat Dumas','Soldat Brunet','Caporal Leroux','Soldat Gaillard','Soldat Aubert','Soldat Rey','Caporal Noël','Soldat Caron','Soldat Lacroix','Soldat Fabre','Caporal Masson','Soldat Barbier','Soldat Gauthier','Soldat Lucas','Soldat Mercier','Soldat Benoît','Soldat Guérin','Caporal Hubert','Soldat Tessier'];
const HELI='<path d="M4 9h40v3H26v5h6c8 0 13 6 13 13v3H18l-6-8H3v-4h8l3-4h8v-5H4z"/><path d="M12 38h32v3H12z"/>',PATH=new Path2D('M4 9h40v3H26v5h6c8 0 13 6 13 13v3H18l-6-8H3v-4h8l3-4h8v-5H4zM12 38h32v3H12z');
const CSS=`#sortie{display:none;position:absolute;transform:translate(-50%,-100%);font-size:12px;font-weight:700;color:#fff;text-align:center;white-space:nowrap;text-shadow:0 1px 3px #000}#sortie span{display:grid;place-items:center;width:34px;height:34px;margin:0 auto 3px;color:#0d1a10;background:#7fe08a;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}#exfil{display:none;position:absolute;left:50%;top:2.2%;transform:translateX(-50%);min-width:250px;padding:7px 16px 9px;text-align:center;background:rgba(10,14,16,.74);border-top:3px solid #7fe08a;font-size:13px;font-weight:600}#exfil b{display:block;font-size:22px;font-weight:900;line-height:1.1}#exfil u{display:block;height:4px;margin-top:6px;background:rgba(255,255,255,.2)}#exfil u i{display:block;height:100%;background:#7fe08a}body.achat #sortie,body.achat #exfil,body.film #sortie,body.film #exfil{display:none!important}`;
/** c: like armee.js, and finish(title, won), flot(on), born: see survie.js. */
export function exfil(c){const{W,AI,G,V,scene,body}=c,S={plan:0,apres:0,on:false,phase:'',t:0,bord:[],der:-1,monte:false,vus:{}},H=[],CV=convoi({W,AI,scene,puff:c.puff,boom:c.boom,sound:c.sound,log:null,get camera(){return c.camera}}),TR=troupes({W,AI,PP:c.PP,V,sound:c.sound,where:()=>[0,0,0,0],but});
{const s=document.createElement('style');s.textContent=CSS;document.head.append(s)}const e=document.createElement('div');e.id='sortie';e.innerHTML=`<span><svg viewBox="0 0 48 48" width="19" height="19" fill="currentColor">${HELI}</svg></span><i style="font-style:normal"></i>`;const bar=document.createElement('div');bar.id='exfil';c.$('ath').append(e,bar);
const guest=()=>!!(c.net?.on&&c.net.guest),send=o=>{if(c.net?.on)(c.net.tous??c.net.send)({k:'exfil',...o})},moi=()=>(c.net?.on&&c.net.pid)||0,K=()=>W.here?.K.exfil,due=()=>Math.max(FINALE-10*S.plan,S.apres);
function but(g){const L=S.lieu;if(!L)return null;const a=L.g+g.n*Math.PI/2;return[L.x+Math.sin(a)*(L.r-3.5),L.z+Math.cos(a)*(L.r-3.5),30]}
// ---------- The helicopters ----------
function heli(){const o=new T.Group,near=W.single('attaque'),far=W.single('attaque','far'),rotor=W.single('rotor_attaque'),tail=W.single('rotor_queue_attaque');rotor.position.set(0,3.576,0);tail.position.set(-.197,3.186,9.036);o.add(near,far,rotor,tail);o.rotation.order='YXZ';o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});scene.add(o);return{o,near,far,rotor,tail,p:v3(),v:v3(),yaw:0,pitch:0,roll:0,t:0}}
/** Where the i-th one lands or circles. */
function place(i){const[x,y,d=0]=K().helicos[i];return{x,z:-y,y:W.floor(x,-y,W.terrain(x,-y)+2),yaw:d*Math.PI/180}}
function viennent(){for(let i=0;i<5;i++){const h=H[i]??=heli(),q=place(i),a=(S.lieu.g??0)+.5+(i-2)*.16,d=330+i*34;h.o.visible=true;h.i=i;h.q=q;h.pose=i<3;h.p.set(q.x+Math.sin(a)*d,62+i*5,q.z+Math.cos(a)*d);h.v.set(0,0,0);h.yaw=Math.atan2(-(q.x-h.p.x),-(q.z-h.p.z));h.pitch=h.roll=0;h.a=a;h.sol=0;h.part=0;h.fire=R(1,3);h.burst=0;h.bruit=R(0,1);h.desc=undefined}}
const to=v3(),from=v3();
/** Flies towards what it must do: come, land or circle, leave. */
function vole(h,dt){h.rotor.rotation.y+=dt*31;h.tail.rotation.x+=dt*62;const q=h.q;let tx=q.x,ty=q.y,tz=q.z,top=34,want=h.yaw;const d=Math.hypot(q.x-h.p.x,q.z-h.p.z);
 if(h.part){h.part+=dt;const a=h.a+Math.PI;tx=h.p.x+Math.sin(a)*60;tz=h.p.z+Math.cos(a)*60;ty=Math.min(95,h.p.y+22);top=h.part<3?5+h.part*3:36;want=Math.atan2(-Math.sin(a),-Math.cos(a));if(h.part>22){h.o.visible=false}}
 else if(h.pose){ty=q.y+(d>9?Math.min(46,9+d*.32):h.desc=Math.max(0,(h.desc??8)-dt*2.3));if(d<9)want=q.yaw;else want=Math.atan2(-(q.x-h.p.x),-(q.z-h.p.z));h.sol=d<1.6&&h.p.y-q.y<.25?1:0}
 else{h.a+=dt*.26*(h.i&1?1:-1);tx=S.lieu.x+Math.sin(h.a)*42;tz=S.lieu.z+Math.cos(h.a)*42;ty=S.lieu.y+21+h.i*2;top=d>120?34:13;want=d>120?Math.atan2(-(tx-h.p.x),-(tz-h.p.z)):h.a+(h.i&1?-1:1)*Math.PI/2;tire(h,dt)}
 to.set(tx-h.p.x,ty-h.p.y,tz-h.p.z);const l=to.length();to.multiplyScalar(Math.min(top,l*(h.pose&&d<14?1.4:.8))/Math.max(l,.01));h.v.lerp(to,Math.min(1,dt*(d<14?2.2:1.1)));if(h.sol&&!h.part){h.v.set(0,0,0);h.p.set(q.x,q.y,q.z)}else h.p.addScaledVector(h.v,dt);h.yaw+=ang(want-h.yaw)*Math.min(1,dt*1.7);
 const vf=-Math.sin(h.yaw)*h.v.x-Math.cos(h.yaw)*h.v.z,vs=Math.cos(h.yaw)*h.v.x-Math.sin(h.yaw)*h.v.z,k=h.sol?0:1;h.pitch+=(-clamp(vf*.014,-.2,.3)*k-h.pitch)*Math.min(1,dt*2);h.roll+=(-clamp(vs*.02,-.35,.35)*k-h.roll)*Math.min(1,dt*2);h.o.position.copy(h.p);h.o.rotation.set(h.pitch,h.yaw,h.roll);const D=h.p.distanceTo(c.camera.position);h.near.visible=D<150;h.far.visible=!h.near.visible;
 if((h.bruit-=dt)<0){h.bruit=6.2;if(D<320)c.sound('helico_vol',h.p,h.i<3?1.9:1.2,.96+h.i*.02)}
 // Dust and leaves under the blades.
 const g=h.p.y-W.terrain(h.p.x,h.p.z);if(g<13&&Math.random()<dt*42*(1-g/15)){const a=R(0,6.28),r=R(3,8);c.puff(v3(h.p.x+Math.cos(a)*r,W.terrain(h.p.x,h.p.z)+.3,h.p.z+Math.sin(a)*r),v3(Math.cos(a)*7,R(.3,1.4),Math.sin(a)*7),R(1.2,2.2),R(.9,1.7),0x9a9384)}}
/** The two that stay in the air clear the edges. */
function tire(h,dt){h.fire-=dt;if(h.fire>0)return;if(h.burst<=0){h.burst=14;h.cible=null;let b=95;for(const a of AI.actors)if(a.alive&&a.team==='z'){const d=Math.hypot(a.x-h.p.x,a.z-h.p.z)+R(0,12),j=AI.player.alive?Math.hypot(a.x-AI.player.x,a.z-AI.player.z):9;if(d<b&&j>3.5&&AI.sight({x:h.p.x,y:h.p.y,z:h.p.z,eye:0},a)){b=d;h.cible=a}}}const a=h.cible;if(!a?.alive){h.burst=0;h.fire=.8;return}h.fire=.07;h.burst--;from.set(h.p.x-Math.sin(h.yaw)*3,h.p.y+.6,h.p.z-Math.cos(h.yaw)*3);const m=R(.1,1.1);to.set(a.x+R(-m,m),a.y+.9,a.z+R(-m,m));c.tracer(from,to,'762');if(h.burst%2)c.sound('tir2',from,.9);if(!guest()&&m<.6)AI.damage(a,40+V.wave*6,TR.L.find(s=>s.alive)??null);if(Math.random()<.5)c.puff(to,v3(0,1.4,0),.4,.9,0x8d7b5d);if(h.burst<=0)h.fire=R(.8,2)}
// ---------- The course of things ----------
function start(remote){const E=K();if(!E||S.on)return false;const[x,y]=E.place,z=-y,r=E.route,n=r.length,b=r[Math.max(0,n-2)];Object.assign(S,{on:true,phase:'appel',t:0,monte:false,bord:[],der:V.wave,vus:{},parti:0,lieu:{x,z,y:W.floor(x,z,W.terrain(x,z)+2),r:E.r??16,g:Math.atan2(b[0]-x,-b[1]-z)}});if(!remote)send({a:'debut'});
 c.film.talk(suite([...(V.wave>=FINALE?EXFIL.cent:[]),...EXFIL.depart],W.here.id));c.say('EXFILTRATION · rejoins le terrain dégagé',5);c.tone(520,.14,.3);c.tone(780,.12,.5);return true}
const say1=(k,ids)=>{if(!S.vus[k]&&!c.film.talking){S.vus[k]=1;c.film.talk(suite(ids,W.here.id));return true}return false};
/** The vehicles stop at the edge of the ground, the helicopters need the middle. */
function colonne(){const E=K();CV.depart(E.route,3,{gap:7.5});for(const q of CV.L)q.fin=Math.max(4,q.fin-(E.r??16)+1);if(guest())return;for(let i=0;i<15;i++){const q=CV.L[i/5|0],k=i%5;TR.add(i/5|0,k,NAMES[i],{bord:()=>CV.siege(q,k),cache:k<2,lv:8+V.wave*.12,hp:900+V.wave*14,armor:300})}}
function debarque(){TR.L.forEach((a,i)=>{if(!a.s.bord||a.s.ordre)return;const q=CV.L[i/5|0];if(!q?.arret)return;a.s.ordre=1;const k=i%5;setTimeout(()=>{if(!a.alive||!a.s?.bord)return;const b=CV.bas(q,k);if(a.hidden){const s=CV.siege(q,k);[a.x,a.y,a.z]=[(s[0]+b[0])/2,b[1]+.25,(s[2]+b[2])/2]}TR.descend(a,b,Math.atan2(-(b[0]-q.p.x),-(b[2]-q.p.z)))},k*280+R(0,140))})}
/** Five more jump from the second helicopter. */
function saut(h){for(let i=0;i<5;i++){const s=i&1?1:-1,k=Math.cos(h.yaw),m=Math.sin(h.yaw),x=h.p.x+s*k*2.2,z=h.p.z-s*m*2.2,a=TR.add(3,i,NAMES[15+i],{bord:()=>[x,h.p.y+.9,z,h.yaw],lv:8+V.wave*.12,hp:900+V.wave*14,armor:300,cache:true});setTimeout(()=>{if(a.alive&&a.s?.bord){const X=x+s*k*1.6,Z=z-s*m*1.6;TR.descend(a,[X,W.floor(X,Z,h.p.y+1),Z],h.yaw)}},300+i*330)}}
function tick(dt){if(!S.on){if(!guest()&&K()&&V.wait>0&&V.wait<25&&V.wave>=due()&&S.der!==V.wave&&!G.dead&&!c.film.on&&!c.film.talking)start();return}
 S.t+=dt;if(c.film.on)return;CV.L.length&&CV.tick(dt);if(!guest()){TR.tick(dt);debarque()}for(const h of H)if(h.o.visible)vole(h,dt);const p=body.start,L=S.lieu,d=Math.hypot(p.x-L.x,p.z-L.z);
 if(S.phase==='appel'){if(!guest())V.wait=Math.max(V.wait,20);if(S.t>13&&!c.film.talking||S.t>20){S.phase='tenir';S.t=0;if(!guest()){V.wait=0;c.flot(true)}c.say('TIENS LE TERRAIN jusqu’à l’arrivée des hélicos',4)}}
 else if(S.phase==='tenir'){if(S.t>20&&!CV.L.length)colonne();if(S.t>ATTENTE-20&&!H[0]?.o.visible)viennent();if(S.t>ATTENTE-13)say1('approche',EXFIL.approche);if(H[0]?.sol){S.phase='pose';S.t=0;c.say('MONTE DANS L’HÉLICO',4);if(!guest())saut(H[1])}}
 else if(S.phase==='pose'){if(S.t>2)say1('montez',EXFIL.montez);if(S.t>RESTE*.6)say1('encore',EXFIL.montez.slice(1,2));if(S.bord.length){if(!guest()&&(S.attend=(S.attend??0)+dt)>(tous()?.6:25))partir()}else if(S.t>RESTE&&!guest())rate()}
 else if(S.phase==='rate'&&S.t>24)fini();}
/** Everybody who still stands is aboard. */
const tous=()=>(G.dead||S.bord.includes(moi()))&&(c.net?.on?c.net.others??[c.net.other].filter(Boolean):[]).every(o=>!o.up||S.bord.includes(o.pid??1));
function offer(){const h=H[0];if(!S.on||S.phase!=='pose'||S.monte||!h?.sol)return null;const p=body.start;return Math.hypot(p.x-h.p.x,p.z-h.p.z)<5.2?{t:'Monter dans l’hélico',f:monter}:null}
function monter(){S.monte=true;G.safe=60;abord(moi());send({a:'monte',p:moi()});c.say(tous()?'DÉCOLLAGE':'Accroche-toi, on attend les autres',3)}
function abord(p){if(!S.bord.length)S.attend=0;if(!S.bord.includes(p))S.bord.push(p)}
function partir(){send({a:'film'});film()}
function rate(){S.phase='rate';S.t=0;S.apres=V.wave+10;send({a:'rate',n:S.apres});for(const h of H)h.part=.01;c.say('LES HÉLICOS SONT REPARTIS · prochain passage manche '+S.apres,5);if(!guest())c.flot(false)}
function fini(){S.on=false;S.phase='';for(const h of H)h.o.visible=false}
// ---------- The last film ----------
function film(){S.phase='film';S.monte=true;if(!guest())c.flot(false);const L=S.lieu,say=suite(FIN,W.here.id),w=[];let t=6.5;for(const o of say){w.push({...o,t,d:o.d+.15});t+=o.d+(o.pause??.4)}const T_=t+3.5,h=H[0],q=i=>H[i],fog=scene.fog,d0=fog.density,far0=W.loin,a=h.a+Math.PI,dx=Math.sin(a),dz=Math.cos(a);
 const near=(i,b,u,k)=>()=>{const h=q(i),s=Math.sin(h.yaw),m=Math.cos(h.yaw);return[h.p.x+s*b+m*k,h.p.y+u,h.p.z+m*b-s*k]},P=[];c.sound('helico_passe',h.p,2);
 P.push({t:6,de:[L.x+Math.cos(L.g)*13,L.y+1.1,L.z-Math.sin(L.g)*13],a:[L.x+Math.cos(L.g)*15,L.y+1.7,L.z-Math.sin(L.g)*15],vers:near(0,0,1.6,0),fov:58,fov2:50,secoue:.02,lieu:['DÉPART','LES SURVIVANTS SONT À BORD'],f(){for(const[i,h]of H.entries())setTimeout(()=>{h.part=.01},i?1500+i*700:500)}});
 const rest=T_-6,k=rest/5;P.push({t:k,de:near(0,9,3.2,7.5),a:near(0,7.5,2,6),vers:near(0,-2,1.4,0),fov:52,lin:true,secoue:.008});
 P.push({t:k,de:near(0,-1,.4,-3.4),vers:()=>[L.x-dx*30,L.y,L.z-dz*30],fov:62,fov2:50,secoue:.008});
 P.push({t:k,de:near(1,17,5,-9),a:near(1,13,4,-7),vers:near(0,-4,0,0),fov:50,lin:true});
 P.push({t:k,de:near(0,-1,.4,-3.4),vers:()=>[L.x-dx*8,L.y,L.z-dz*8],fov:42,fov2:34,secoue:.006});
 P.push({t:k,de:near(0,-13,2.5,5),a:near(0,-17,4.5,8),vers:near(0,0,1.3,0),fov:44,fov2:52,lin:true,lieu:['MISSION ACCOMPLIE','ON RENTRE']});
 c.film.play({plans:P,textes:w,chaque(dt,t){for(const h of H)if(h.o.visible){h.part&&(h.part=Math.min(h.part,20));vole(h,dt)}CV.tick(dt);if(!guest())TR.tick(dt);const u=smooth((t-6)/7);fog.density=d0*(1-.72*u);W.loin=Math.max(far0,60+u*900)},fin(){fog.density=d0;W.loin=far0;fini();c.gagne()}});setTimeout(()=>say1('part',EXFIL.part),900)}
// ---------- Screen ----------
const mm=s=>(Math.max(0,s)/60|0)+':'+String(Math.max(0,Math.ceil(s))%60|0).padStart(2,'0');let was='';
function hud(){const L=S.lieu,on=S.on&&!G.dead&&S.phase!=='rate'&&S.phase!=='film';if(!on){if(was){was='';e.style.display=bar.style.display='none'}return}was='x';const p=body.start,h=H[0]?.sol?H[0].p:null,x=h?.x??L.x,z=h?.z??L.z,d=Math.hypot(x-p.x,z-p.z),[t,b,k]=S.phase==='appel'?['Exfiltration','Rejoins le terrain',0]:S.phase==='tenir'?['Les hélicos arrivent dans',mm(ATTENTE-S.t),S.t/ATTENTE]:S.monte?['À bord','On attend les autres',1]:S.bord.length?['Ils t’attendent','Monte dans l’hélico',1-(S.attend??0)/25]:['Monte dans l’hélico',mm(RESTE-S.t),1-S.t/RESTE],H_=`${t}<b>${b}</b><u><i style="width:${Math.round(clamp(k,0,1)*100)}%"></i></u>`;if(bar.dataset.h!==H_){bar.dataset.h=H_;bar.innerHTML=H_}bar.style.display=G.shop?'none':'block';
 if(d<5||G.shop||c.mode!=='sol'){e.style.display='none';return}const v=v3(x,L.y+3.4,z).project(c.camera),out=v.z>1;if(out){v.x*=-1;v.y=-1}const X=clamp(out?v.x>0?92:23:v.x*50+50,23,92),Y=clamp(50-v.y*50,24,X<30||X>70?64:74);pose(e,X,Y,11,6);const T_=Math.round(d)+' m';if(e.lastChild.textContent!==T_)e.lastChild.textContent=T_;e.style.display='block'}
function chart(mp,u,big,yaw){if(!S.on||!S.lieu)return;const a=big?15:13,k=a*1.5/48,L=S.lieu;mp.save();mp.translate(u(L.x),u(L.z));mp.scale(W.ic,W.ic);mp.rotate(big?0:-yaw);mp.fillStyle='#7fe08a';mp.strokeStyle='#10161a';mp.lineWidth=2;mp.beginPath();mp.arc(0,0,a,0,7);mp.fill();mp.stroke();mp.fillStyle='#0d1a10';mp.scale(k,k);mp.translate(-24,-24);mp.fill(PATH);mp.restore()}
function net(o,b){if(o.a==='debut')start(true);else if(o.a==='monte'){abord(o.p);if(o.p!==moi())c.log((b?.name??'Ton équipier')+' est à bord')}else if(o.a==='film')film();else if(o.a==='rate'){S.apres=o.n;S.phase='rate';S.t=0;for(const h of H)h.part=.01}else if(o.a==='plan'){S.plan=o.n;c.log('Plan d’évasion : départ à la manche '+due())}}
/** The escape plan at the armoury. */
const plan={price:()=>PRIX[Math.min(4,S.plan)],no:()=>S.plan>=5?'Le plan est complet.':'',buy(){S.plan++;send({a:'plan',n:S.plan});c.say('DÉPART AVANCÉ · manche '+due(),3.5)},lv:()=>S.plan,max:5,now:()=>'Départ manche '+due(),next:()=>S.plan<5?'Départ manche '+Math.max(FINALE-10*(S.plan+1),S.apres):''};
function stop(){CV.stop();TR.stop();for(const h of H)h.o.visible=false;Object.assign(S,{plan:0,apres:0,on:false,phase:'',t:0,bord:[],der:-1,monte:false,vus:{},lieu:null});e.style.display=bar.style.display='none';was=''}
return{S,H,CV,TR,plan,due,start,tick,offer,hud,chart,net,stop,film,get:()=>({plan:S.plan,apres:S.apres}),set(o){S.plan=o?.plan??0;S.apres=o?.apres??0}}}
