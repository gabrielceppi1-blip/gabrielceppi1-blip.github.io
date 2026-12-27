// Round 21: the army. Three pick-ups drive in, fifteen soldiers jump out, their sergeant speaks and gives what he has; then they fight beside the player and fall one after the other, nobody left after five rounds at most.
import * as T from 'three';
import {v3} from './monde.js';
import {convoi,chemin} from './convoi.js';
import {troupes} from './soldats.js';
import {ARMEE,RADIO,SOLDATS,suite} from './dialogues.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),pick=L=>L[Math.random()*L.length|0],ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
const NAMES=['Sergent Bastide','Caporal Faure','Soldat Lenoir','Soldat Vidal','Soldat Marchal','Caporal Roussel','Soldat Moreau','Soldat Garnier','Soldat Picard','Soldat Meunier','Caporal Blanc','Soldat Renaud','Soldat Colin','Soldat Perrot','Soldat Hamon'];
export const AVANT=20,DERNIERE=25;
/** How many have fallen at the end of each of their rounds: left alone, and when the player stays with them. */
const SEULS=[0,4,8,12,15,15],AIDES=[0,2,5,9,12,15];
/** c: {W, AI, PP, G, V, scene, camera, body, film, say, log, pay, puff, boom, sound, tone, stand(x,y,z,yaw), left() (dead still to come), gift() (what is given besides the money), net, speak}. */
export function armee(c){const{W,AI,G,V,scene,body}=c,S={done:false,on:false,n:0,morts:0,garde:.4,marge:0,cash:0,camp:null,dire:14},CV=convoi({W,AI,scene,puff:c.puff,boom:c.boom,sound:c.sound,log:c.log,perdu:q=>{if(c.net?.on&&!guest())c.net.send({k:'armee',m:q.i})},get camera(){return c.camera}});
const TR=troupes({W,AI,PP:c.PP,V,sound:c.sound,where:()=>[0,0,0,0],but});const guest=()=>!!(c.net?.on&&c.net.guest),crates=[];
/** Where each group goes: the first keeps the vehicles, the second walks with the player, the third with the other player or on the flank. */
function but(g){const C=S.camp;if(!S.on||c.film.on||!C)return C?[C.x,C.z,14]:null;const p=AI.player,m=c.mate?.();if(g.n===0)return[C.x,C.z,14];const q=g.n===2&&m?m:p.alive?p:m;if(!q)return[C.x,C.z,14];if(g.n===1||q===m)return[q.x,q.z,13];const w=TR.GR[1]?.dir??q.yaw;return[q.x+Math.cos(w)*9,q.z-Math.sin(w)*9,17]}
/** The ground of the scene: where the leader stops, and the player a few steps in front of him. */
function lieu(){const K=W.here.K.armee,C=chemin(K.route),[x,z,w]=C.at(C.L),s=(c.net?.on&&c.net.pid)||0;let best=null;for(let d=6.2;d<10&&!best;d+=.8)for(const k of[.55,-.55,.85,-.85,.25,-.25,1.2,-1.2]){const g=w+k,X=x-Math.sin(g)*d,Z=z-Math.cos(g)*d,j=AI.ix(X,Z);if(AI.free(j)&&!AI.wall[j]&&Math.abs(W.floor(X,Z,W.terrain(X,Z)+2)-W.terrain(X,Z))<.5&&!W.shot(new T.Ray(v3(X,W.terrain(X,Z)+1.5,Z),v3(x-X,0,z-Z).normalize()),d-3.2)){best=[X,Z];break}}best??=[x-Math.sin(w)*7,z-Math.cos(w)*7];const side=[0,1.3,-1.3,2.6][s],a=Math.atan2(-(x-best[0]),-(z-best[1]));return{C,x,z,w,p:[best[0]+Math.cos(a)*side,best[1]-Math.sin(a)*side],a}}
function start(remote){const K=W.here?.K.armee;if(!K||S.on||S.done)return false;const P=lieu();Object.assign(S,{on:true,done:true,n:0,morts:0,garde:.4,marge:0,P,camp:{x:P.x,z:P.z},cash:(20+(Math.random()*11|0))*500,remote:!!remote});if(!remote&&c.net?.on)c.net.send({k:'armee'});
 CV.depart(K.route,3);c.sound('pickup_arrive',{x:P.x,y:W.terrain(P.x,P.z)+1,z:P.z},2.6);const y=W.floor(...P.p,W.terrain(...P.p)+2);c.stand(P.p[0],y,P.p[1],P.a);
 if(!remote)for(let i=0;i<15;i++){const q=CV.L[i/5|0],k=i%5,a=TR.add(i/5|0,k,NAMES[i],{bord:()=>CV.siege(q,k),cache:k<2,lv:4,hp:i?460:900});a.shield=d=>d*vuln(a)}
 film(P);return true}
// ---------- The film ----------
const chef=()=>TR.L[0]??AI.actors.find(a=>a.puppet&&a.name===NAMES[0]);
function film(P){const q=CV.L,L=P.C.L,V0=11,tm=Math.max(2,(L*.5+4)/V0),ti=L/V0+2.1,say=suite(ARMEE,W.here.id),w=[],[mx,mz,mw]=P.C.at(L*.5),y=(x,z)=>W.terrain(x,z);
 // The words, one after the other; each group of lines has its picture.
 let t=1.2;const put=(a,b)=>{const t0=t;for(let i=a;i<b;i++){w.push({...say[i],d:say[i].d+.15,t});t+=say[i].d+(say[i].pause??.3)}return[t0,t]};put(0,1);t=Math.max(t,ti-1.6);const S2=put(1,2);const S3=put(2,5),S4=[];for(let i=5;i<9;i++)S4.push([...put(i,i+1),i===7]);const S5=put(9,11),S6=put(11,12),S7=put(12,13),S8=put(13,14);
 const px=P.p[0],pz=P.p[1],py=y(px,pz),f=[-Math.sin(P.a),-Math.cos(P.a)],r=[Math.cos(P.a),-Math.sin(P.a)],B=()=>{const a=chef();return a?[a.x,a.y+1.55,a.z]:[px+f[0]*2,py+1.55,pz+f[1]*2]},J=()=>[px,py+1.58,pz],side=(d,h)=>[mx+Math.cos(mw)*d,y(mx,mz)+h,mz-Math.sin(mw)*d],car=(i,b,h,k=0)=>()=>[q[i].p.x+Math.sin(q[i].yaw)*b+Math.cos(q[i].yaw)*k,q[i].p.y+h,q[i].p.z+Math.cos(q[i].yaw)*b-Math.sin(q[i].yaw)*k];
 const cam=(a,b,h,k)=>[px+f[0]*a+r[0]*b,py+h,pz+f[1]*a+r[1]*b],gap=(a,b)=>Math.max(.4,b-a),fl=[];let u=0;const shot=(to,o)=>{const d=to-u;if(d>.05)fl.push({t:d,...o});u=Math.max(u,to)};
 shot(Math.min(tm+.5,S2[0]-2.6),{de:side(4.4,1.0),a:side(3.8,1.35),vers:car(0,0,1.1),fov:46,fov2:38,secoue:.012,lieu:['MANCHE 21','LES RENFORTS'],noir:true});
 shot(S2[0]-.2,{de:car(2,8.4,3.5,1.2),a:car(2,6.8,2.7,-.9),vers:car(1,-3,1.2),fov:58,lin:true,secoue:.02});
 shot(S3[0]+.2,{de:cam(1.0,2.4,.75),a:cam(1.6,1.5,.95),vers:car(0,-1.2,1.0),fov:52,secoue:.022});
 shot(S4[0][0]-.3,{de:cam(2.5,8.5,3.2),a:cam(6.5,7.4,5.6),vers:[P.x,y(P.x,P.z)+.9,P.z],vers2:car(1,0,.8),fov:60,f:debarque});
 // He speaks, the other answers: each his own picture.
 for(const[a,b,me]of S4)shot(b,me?{de:()=>{const b=B();return[b[0]-r[0]*.55-f[0]*-.55,b[1]+.12,b[2]-r[1]*.55-f[1]*-.55]},vers:J,fov:30,fov2:27}:{de:cam(-.62,.52,1.72),a:cam(-.50,.44,1.70),vers:()=>{const b=B();return[b[0],b[1]-.05,b[2]]},fov:38,fov2:33});
 shot(S5[1]-.2,{de:()=>caisse(2.9,1.25),a:()=>caisse(2.2,.85),vers:()=>caisse(0,.35),fov:46,lieu:['CADEAU DU COMMANDANT','+'+S.cash.toLocaleString('fr-FR')+' $'],f:cadeaux});
 shot(S6[1],{de:cam(-5,-6,2.2),a:cam(-3,-7.5,2.6),vers:[P.x+(P.x-px)*1.8,y(P.x,P.z)+1.6,P.z+(P.z-pz)*1.8],fov:50,secoue:.015,f:position});
 shot(S7[1],{de:cam(-7,5.5,1.25),a:cam(-4.5,6.5,1.15),vers:car(1,0,1),fov:44});
 shot(S8[1]+.5,{de:cam(-.62,.52,1.72),a:cam(-.45,.40,1.68),vers:()=>{const b=B();return[b[0],b[1]-.05,b[2]]},fov:40,fov2:34});
 S.T=u;c.film.play({plans:fl,textes:w,chaque(dt){if(V.wait>0&&!guest())V.wait=Math.max(V.wait,18);CV.tick(dt);S.vu=true},fin})}
/** Everybody off: those of the back jump first, then the cab. */
function debarque(){CV.L.forEach((q,i)=>setTimeout(()=>c.sound('portiere_ouvre',q.p,1.3),i*260+120));setTimeout(()=>CV.L[0]&&c.sound('bottes',CV.L[0].p,.9),700);if(!TR.L.length)return;TR.L.forEach((a,i)=>{const q=CV.L[i/5|0],k=i%5;setTimeout(()=>{if(!a.alive||!a.s?.bord)return;const b=CV.bas(q,k),w=Math.atan2(-(b[0]-q.p.x),-(b[2]-q.p.z));if(a.hidden){const s=CV.siege(q,k);[a.x,a.y,a.z]=[(s[0]+b[0])/2,b[1]+.25,(s[2]+b[2])/2]}TR.descend(a,b,w);if(a===TR.L[0])a.s.role=parle},(i/5|0)*260+k*330+R(0,160))})}
/** The sergeant walks up to the player and stays in front of him. */
function parle(a,dt){const P=S.P,f=[-Math.sin(P.a),-Math.cos(P.a)],x=P.p[0]+f[0]*1.75,z=P.p[1]+f[1]*1.75,d=Math.hypot(x-a.x,z-a.z);a.low=false;a.target=null;a.aimp=0;a.wx=a.wz=0;if(d>.25){if(d>3.5&&!a.path&&!a.asked)AI.travel(a,x,z);if(d>3.5&&a.path)AI.follow(a,3.2,dt);else{a.path=null;AI.go(a,x,z,Math.min(2.2,.8+d),dt,.2)}a.look=Math.atan2(-a.wx,-a.wz)}else a.look=Math.atan2(-(P.p[0]-a.x),-(P.p[1]-a.z))}
const ground=[];function caisse(d,h){const k=S.K??[S.P.x,W.terrain(S.P.x,S.P.z),S.P.z,0];return[k[0]+Math.sin(k[3]+.7)*d,k[1]+h,k[2]+Math.cos(k[3]+.7)*d]}
/** Cases on the ground behind the last vehicle, and everything in the bag. */
function cadeaux(){const q=CV.L[1];if(!q)return;const s=Math.sin(q.yaw),k=Math.cos(q.yaw);let x=q.p.x+k*2.6+s*.6,z=q.p.z-s*2.6+k*.6;if(AI.wall[AI.ix(x,z)]||!AI.free(AI.ix(x,z))){x=q.p.x-k*2.6+s*.6;z=q.p.z+s*2.6+k*.6}S.K=[x,W.floor(x,z,W.terrain(x,z)+2),z,q.yaw];const L=[['caisse',0,0,.2,1],['caisse',.1,-1.05,-.3,.9],['caisse_armee',.95,-.35,1.3,.9],['caisse',.05,-.1,.5,.8,.60]];for(const[n,a,b,w,m,h=0]of L){const o=ground.find(g=>!g.visible&&g.userData.n===n)??(()=>{const g=new T.Group;g.add(W.single(n));g.userData.n=n;g.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});ground.push(g);scene.add(g);return g})();o.visible=true;o.scale.setScalar(m);const X=x+a,Z=z+b;o.position.set(X,W.floor(X,Z,S.K[1]+1)+h,Z);o.rotation.y=w}
 if(!S.donne){S.donne=true;c.pay(S.cash,'Cadeau du commandant');c.gift();c.tone(660,.14,.25);c.tone(990,.12,.4)}}
function position(){for(const g of TR.GR)if(g)g.set=false}
function fin(){for(const a of TR.L){if(a.s.bord){const q=CV.L[TR.L.indexOf(a)/5|0];TR.descend(a,CV.bas(q,a.s.i),q.yaw)}a.s.role=null}position();for(const q of CV.L)if(!q.arret){q.s=q.fin;q.v=0}S.donne||cadeaux();c.say('L’ARMÉE EST AVEC TOI',4)}
// ---------- The five rounds ----------
/** How hard a blow is for him: more when they last too long, less when the player defends them. */
function vuln(a){const m=S.marge,p=AI.player,by=p.alive&&Math.hypot(p.x-a.x,p.z-a.z)<16;return(m>1.6?2.6:m>.4?1.4:m>-.8?.6:m>-1.9?.12:0)*(by&&V.wave<DERNIERE?.6:1)}
const at=(L,n)=>L[clamp(n,0,L.length-1)];
function destin(dt){const n=V.wave-AVANT;if(n<1||guest())return;const alive=TR.alive(),near=AI.player.alive&&TR.L.reduce((k,a)=>k+(a.alive&&Math.hypot(a.x-AI.player.x,a.z-AI.player.z)<26?1:0),0)>=Math.min(2,alive);S.garde+=((near?1:0)-S.garde)*Math.min(1,dt/40);const p=V.wait>0?1:clamp(1-c.left()/Math.max(1,V.total),0,1),w=L=>at(L,n-1)+(at(L,n)-at(L,n-1))*p,want=w(SEULS)*(1-S.garde)+w(AIDES)*S.garde;S.morts=15-alive;S.marge=want-S.morts;
 // Nobody attacks them, or the time is over: those the player does not see fall first.
 S.retard=S.marge>1.8||n>=5&&p>.9&&alive?(S.retard??0)+dt:0;if(S.retard>(n>=5?2.2:9)){S.retard=0;let b=null,bd=0;for(const a of TR.L){if(!a.alive)continue;const d=Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z);if(d>bd&&(n>5||!AI.sight({x:c.camera.position.x,y:c.camera.position.y,z:c.camera.position.z,eye:0},a))){bd=d;b=a}}if(b)AI.damage(b,1e5,null)}
 if(!alive&&S.on){S.on=false;S.fini=2.5}}
/** What they shout; never two at once. */
function crie(dt){if((S.dire-=dt)>0)return;S.dire=R(13,24);if(c.film.talking||V.wait>0)return;const p=AI.player,a=TR.L.filter(a=>a.alive&&a.target&&Math.hypot(a.x-p.x,a.z-p.z)<30);if(a.length){const o=suite([pick(SOLDATS.combat.filter(k=>k!=='s_c4'))],W.here.id)[0];c.film.talk([{...o,qui:pick(a).name}])}}
function tick(dt){if(S.fini>0&&!c.film.talking&&(S.fini-=dt)<=0)c.film.talk(suite(RADIO.perdus,W.here.id));if(!c.film.on&&CV.L.length)CV.tick(dt);
 if(!S.on){if(!S.done&&!guest()&&V.wave===AVANT&&V.wait>0&&V.wait<25&&!G.dead&&!c.film.on&&W.here?.K.armee)start();if(!TR.L.length)return}
 if(guest())return;TR.tick(dt);if(c.film.on)return;destin(dt);if(S.on)crie(dt);
 for(const a of TR.L)if(!a.alive&&!a.s.tombe){a.s.tombe=true;const p=AI.player;if(Math.hypot(a.x-p.x,a.z-p.z)<26&&!c.film.talking&&Math.random()<.45){const k=pick(SOLDATS.chute);if(k!=='s_m5'||a.name.includes('Moreau'))c.film.talk([{...suite([k],W.here.id)[0],qui:a.name}])}}
 // With the last soldier the last vehicles go too.
 if(!S.on&&CV.L.some(q=>!q.mort)&&(S.reste=(S.reste??0)+dt)>14){S.reste=0;CV.saute(CV.L.find(q=>!q.mort))}}
function stop(){CV.stop();TR.stop();for(const o of ground)o.visible=false;Object.assign(S,{on:false,done:false,fini:0,donne:false,K:null,camp:null,reste:0,retard:0,dire:14})}
return{S,CV,TR,start,tick,stop,net(o){if(o.m>=0){if(CV.L[o.m])CV.saute(CV.L[o.m],true)}else start(true)},get:()=>S.done&&V.wave>AVANT?1:0,set(v){S.done=!!v}}}
