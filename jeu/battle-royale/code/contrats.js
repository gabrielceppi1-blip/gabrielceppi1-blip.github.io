// Contracts of the Battle Royale: some phones of the map ring. Whoever answers gets a job and is paid for it.
import {PX} from './m2j_base.js';
const CSS=`#contrat{display:none;position:absolute;left:18px;top:228px;width:188px;padding:8px 10px 9px;background:rgba(10,14,16,.72);border-left:3px solid #e2a53a;font-size:12.5px;line-height:1.3}#contrat b{display:block;font-size:13.5px;letter-spacing:.02em}#contrat .l{display:flex;justify-content:space-between;margin-top:5px;font-weight:700;color:#e2a53a}#contrat .j{height:4px;margin-top:6px;background:rgba(255,255,255,.18)}#contrat .j i{display:block;height:100%;background:#e2a53a}#but{display:none;position:absolute;transform:translate(-50%,-100%);font-size:12px;font-weight:700;color:#ffd58a;text-align:center;white-space:nowrap}#but:before{content:'';display:block;width:15px;height:15px;margin:0 auto 7px;border:2px solid #e2a53a;background:rgba(10,14,16,.55);transform:rotate(45deg)}body.arene #contrat,body.arene #but{display:none!important}body.tel #contrat{left:10px;top:162px;width:128px;font-size:10.5px}`;
const mm=s=>(Math.max(0,s)/60|0)+':'+String(Math.max(0,s)%60|0).padStart(2,'0');
/** c: W, G, $, AI, body, camera, tone, say, log, pay, drop, CH, clearing, event. */
export function contracts(c){const{W,G,$,AI,body}=c,V={now:null,phones:[],done:0,ring:0};
{const s=document.createElement('style');s.textContent=CSS;document.head.append(s);const a=document.createElement('div');a.id='contrat';$('ath').append(a);const b=document.createElement('div');b.id='but';$('ath').append(b)}
function begin(){stop();const L=['telephone','cabine_tel','cabine_valcendre'].flatMap(k=>W.PL.inst[k]??[]).map(m=>({x:m[0],y:m[2],z:-m[1],on:true}));
 // About two thirds of them ring, never two side by side.
 for(const p of L.sort(()=>Math.random()-.5))if(V.phones.length<14&&V.phones.every(q=>Math.hypot(q.x-p.x,q.z-p.z)>35))V.phones.push(p);V.done=0}
function stop(){V.now=null;V.phones.length=0;$('contrat').style.display=$('but').style.display='none'}
const near=()=>{const p=body.start;return V.phones.find(q=>q.on&&Math.hypot(q.x-p.x,q.z-p.z)<2.2&&Math.abs(q.y-p.y)<2.2)};
function offer(){if(V.now)return null;const q=near();return q?{t:'Décrocher le téléphone',f:()=>answer(q)}:null}
function answer(q){q.on=false;const p=body.start,L=[];
 const foe=AI.actors.filter(a=>a.alive&&!a.ally&&!a.duel&&!a.boss&&a.state!=='saut').map(a=>[Math.hypot(a.x-p.x,a.z-p.z),a]).filter(a=>a[0]>35&&a[0]<330).sort((a,b)=>a[0]-b[0])[0]?.[1];if(foe)L.push('prime');
 const boxes=c.CH.all.filter(b=>!b.open&&Math.hypot(b.x-p.x,b.z-p.z)<170);if(boxes.length>=4)L.push('coffres');
 const spot=c.clearing(p.x,p.z,65,140);if(spot&&Math.hypot(spot[0]-(G.next??G.zone).x,spot[1]-(G.next??G.zone).z)<(G.next??G.zone).r)L.push('signal');if(!L.length){c.log('Personne au bout du fil');return}
 const k=L[Math.random()*L.length|0],more=1+.25*Math.min(3,V.done);c.tone(620,.14,.12);setTimeout(()=>c.tone(930,.14,.22),130);
 if(k==='prime')V.now={k,t:180,T:180,foe,name:foe.name,n:Math.round(900*more/50)*50,x:foe.x,y:foe.y,z:foe.z,see:0};
 else if(k==='coffres')V.now={k,t:165,T:165,from:G.chests,goal:3,n:Math.round(700*more/50)*50};
 else V.now={k,t:150,T:150,x:spot[0],y:W.terrain(spot[0],spot[1]),z:spot[1],hold:0,n:Math.round(650*more/50)*50};
 c.say({prime:'CONTRAT · élimine '+(foe?.name??''),coffres:'CONTRAT · ouvre 3 coffres',signal:'CONTRAT · va pirater le signal'}[k],3.4)}
function win(t){const N=V.now;V.now=null;V.done++;c.pay(N.n,'Contrat rempli');c.event('contrats');c.say(t??'CONTRAT REMPLI',3);[660,880,1320].forEach((f,i)=>setTimeout(()=>c.tone(f,.16,.3),i*120));const p=body.start,l=Math.random()*6.28,x=p.x+Math.cos(l)*1.1,z=p.z+Math.sin(l)*1.1,y=W.under(x,p.y+.6,z,3);if(y>p.y-1.5)c.drop({k:'plaque',n:1},x,y,z);if(N.k==='signal'&&!c.CH.fly){c.CH.launch(p);c.log('Drone de repérage en l’air')}}
function lose(t){V.now=null;c.say(t,2.6);c.tone(220,.16,.45)}
/** Told by the rules when somebody dies. */
function fell(a,by){const N=V.now;if(N?.k!=='prime'||a!==N.foe)return;if(by?.player||by?.ally)win('PRIME ENCAISSÉE');else{N.n=Math.round(N.n*.4/50)*50;win('CIBLE ÉLIMINÉE PAR UN AUTRE')}}
function tick(dt){if(G.dead||G.spec){if(V.now)V.now=null;return}const p=body.start;
 // Two short rings, then a silence.
 V.ring+=dt;if(V.ring>3.2){V.ring=0;let b=null,d=44;for(const q of V.phones)if(q.on){const e=Math.hypot(q.x-p.x,(q.y-p.y)*2,q.z-p.z);if(e<d){d=e;b=q}}if(b&&!V.now&&c.mode()==='sol'){const v=.085*(1-d/44)**1.6;for(let i=0;i<14;i++)setTimeout(()=>G.on&&c.tone(i%2?1180:1420,v,.07),(i<7?0:620)+i%7*55)}}
 const N=V.now;if(!N)return;N.t-=dt;if(N.t<=0){lose('CONTRAT RATÉ : trop tard');return}
 if(N.k==='prime'){N.see-=dt;if(N.see<=0){N.see=4;N.x=N.foe.x;N.y=N.foe.y;N.z=N.foe.z}if(!N.foe.alive)lose('CONTRAT PERDU')}
 else if(N.k==='coffres'){const g=G.chests-N.from;if(g>=N.goal){win();return}let b=null,d=1e9;for(const q of c.CH.all)if(!q.open){const e=Math.hypot(q.x-p.x,(q.y-p.y)*3,q.z-p.z);if(e<d){d=e;b=q}}if(b){N.x=b.x;N.y=b.y;N.z=b.z}}
 else{const d=Math.hypot(N.x-p.x,N.z-p.z),was=N.hold;if(d<5&&c.mode()==='sol')N.hold+=dt;else N.hold=Math.max(0,N.hold-dt*.4);if((was*2|0)!==(N.hold*2|0)&&N.hold>was)c.tone(700+N.hold*50,.05,.06);if(N.hold>=12)win('SIGNAL PIRATÉ')}}
const set=(e,h)=>{if(e.dataset.h!==h){e.dataset.h=h;e.innerHTML=h}};
function hud(){const e=$('contrat'),b=$('but'),N=V.now;e.style.display=N&&!G.duel?'block':'none';if(!N||G.duel){b.style.display='none';return}const p=c.camera.position,d=Math.round(Math.hypot(N.x-p.x,N.z-p.z));
 const t={prime:['Prime',`Élimine <span>${N.name}</span>`,N.t/N.T],coffres:['Chercheur',`Coffres ouverts : ${G.chests-N.from} / 3`,(G.chests-N.from)/3],signal:['Piratage',N.hold>0?'Reste dans le cercle':'Va au signal et reste à côté',N.hold/12]}[N.k];
 set(e,`<b>${t[0]}</b>${t[1]}<div class="j"><i style="width:${Math.round(Math.max(0,Math.min(1,t[2]))*100)}%"></i></div><div class="l"><span>${mm(N.t)}</span><span>${N.n} $</span></div>`);
 if(N.k==='prime'&&d>60){b.style.display='none';return}const q=c.v3(N.x,N.y+(N.k==='prime'?2.3:1.2),N.z).project(c.camera);if(q.z>1||c.mode()!=='sol'){b.style.display='none';return}b.style.display='block';b.style.left=Math.max(3,Math.min(97,q.x*50+50))+'%';b.style.top=Math.max(9,Math.min(90,50-q.y*50))+'%';set(b,d+' m')}
function chart(mp,u,big,yaw){const k=u(1)-u(0);for(const q of V.phones)if(q.on&&!V.now){const a=big?10:8;mp.save();mp.translate(u(q.x),u(q.z));mp.rotate(big?0:-yaw);mp.fillStyle='#e2a53a';mp.strokeStyle='#10161a';mp.lineWidth=1.500;mp.beginPath();mp.arc(0,0,a,0,7);mp.fill();mp.stroke();mp.strokeStyle='#10161a';mp.lineWidth=a*.34;mp.lineCap='round';mp.beginPath();mp.arc(0,a*.22,a*.52,3.5,5.92);mp.stroke();mp.restore()}
 const N=V.now;if(!N)return;mp.strokeStyle='#ffd58a';mp.fillStyle='rgba(226,165,58,.28)';mp.lineWidth=big?3:2.4;mp.beginPath();mp.arc(u(N.x),u(N.z),N.k==='prime'?32*k:big?11:9,0,7);mp.fill();mp.stroke()}
return{V,begin,stop,offer,answer,fell,tick,hud,chart}}
