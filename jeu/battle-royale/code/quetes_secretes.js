// The secret quests of the Battle Royale (idea of the player, 29 Dec).
// 1. LA CAVE DU NUMÉRO 6: access cards lie in the towns around (one alone, two for a team of two or three); they open the steel door under a house of CLAIR-ALLÉE.
//    Opening rings an alarm heard 200 m away and shows the place on the map for 20 s. Inside: a minigun, two golden weapons with golden tracers.
// 2. LA CLÉ ROUILLÉE: somewhere in BÉTON-FRAIS; it opens a hidden shelter in the forest.
// 3. LA CABINE QUI SONNE: once, between the 3rd and the 6th minute, a phone box rings; the voice gives the three figures of the safe of the bank.
// On line: the host draws the lots and decides everything (ACTES); in one team the finds are for all, each for himself they are for whoever is first.
// The places are written by quetes/donnees/pose.py (quetes_places.js); the doors are those of the houses (portes.js), kept locked from here.
import * as T from 'three';
import {epingle} from './contrats.js';
import {PARTS,fits} from './fusils.js';
import {PLACES} from './quetes_places.js';
import {secrets4} from './secrets4.js';
const OR='#e8b34a',RO='#ff5140',CU='#c98a55',VE='#7fd35a',hyp=Math.hypot,TENIR=3,ALARME=20,ENTEND=200,SONNE=120,BLOQUE=10;
const pt=([x,y,z])=>({x,y:z,z:-y});/* metres of the map -> metres of the game */
const DOR=['M4A1','AK-47','SCAR-L','M249','Vector','MP5'];
/** The lots of one match: where the cards are (0, 1, 2: three towns), where the key is, the figures of the safe, when the phone rings. */
export function tire(equipe,r=Math.random){const L=[0,1,2];for(let i=2;i>0;i--){const j=r()*(i+1)|0;[L[i],L[j]]=[L[j],L[i]]}return{cartes:L.slice(0,equipe>1?2:1),cle:r()*PLACES.cles.length|0,code:[0,0,0].map(()=>r()*10|0),sonne:180+r()*180}}
const U=/(-?\d*\.?\d+)u\b/g,CSS=`
#qtsac{position:absolute;left:530u;bottom:104u;display:flex;gap:12u;color:#f3f5f4}#qtsac>div{display:flex;align-items:center;gap:14u;padding:9u 20u 9u 14u;background:rgba(8,11,13,.80);border-left:5u solid var(--k);font-size:27u;font-weight:600;line-height:1;white-space:nowrap}#qtsac b{color:var(--k);font-weight:700;font-variant-numeric:tabular-nums}
#qtsac i{display:block;width:40u;height:26u;border-radius:3u;background:linear-gradient(90deg,rgba(0,0,0,0) 12%,#e8dcb4 12%,#e8dcb4 34%,rgba(0,0,0,0) 34%),linear-gradient(180deg,#3d4a50 0 62%,#e8b34a 62% 78%,#3d4a50 78%)}#qtsac i.c{width:16u;height:30u;border-radius:8u 8u 2u 2u;background:radial-gradient(circle at 50% 26%,rgba(8,11,13,1) 0 3u,transparent 3.4u),linear-gradient(180deg,#b7793f 0 42%,transparent 42%),linear-gradient(90deg,transparent 36%,#b7793f 36% 64%,transparent 64%)}#qtsac i.t{width:30u;height:30u;border-radius:50%;background:radial-gradient(circle,#cfd6d4 0 5u,#20292b 5.4u 10u,#cfd6d4 10.4u)}
#qtbar{display:none;position:absolute;left:50%;top:67%;width:340u;margin-left:-170u;text-align:center;font-size:25u;font-weight:600;color:#f3f5f4}#qtbar div{height:11u;margin-top:9u;background:rgba(8,11,13,.72)}#qtbar div i{display:block;height:100%;background:#e8b34a}
#qtcad{display:none;position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);padding:24u 34u 22u;background:linear-gradient(180deg,rgba(15,21,24,.94),rgba(10,14,16,.90));border-top:6u solid #7fa08a;color:#f3f5f4;text-align:center;text-shadow:none}#qtcad small{display:block;font-size:25u;font-weight:600;color:#bfc9ca;margin-bottom:14u}
#qtcad .d{display:flex;gap:16u;justify-content:center}#qtcad .d b{width:92u;height:116u;line-height:116u;font-size:84u;font-weight:700;background:#0b0f11;border-bottom:5u solid #39464a;font-variant-numeric:tabular-nums}#qtcad .d b.on{border-color:#e8b34a;color:#ffe2a0}#qtcad p{margin:16u 0 0;font-size:22u;font-weight:500;color:#bfc9ca}
#qtcad button{display:none}body.tel #qtcad{pointer-events:auto}body.tel #qtcad button{display:inline-block;margin-top:14u;padding:12u 40u;font:inherit;font-size:30u;font-weight:700;color:#14191b;background:#e8b34a;border:0}body.tel #qtcad p{display:none}body.tel #qtsac{left:10px;bottom:auto;top:118px}body.tel #qtsac>div{font-size:22u}
body.arene :is(#qtsac,#qtbar,#qtcad){display:none!important}`.replace(U,'calc($1*var(--u))');
/** c: W, G, $, AI, PT, body, camera, scene, tone, sound, son, agit, say, log, drop, gun, ARMS, net, mode. */
export function quetes(c){const{W,G,$,AI,body,ARMS}=c;
const V={on:false,besoin:1,sac:0,cartes:[],cle:null,aCle:false,cave:false,abri:false,coffre:false,code:[0,0,0],su:false,sonne:0,cabine:null,fini:false,tient:null,cadran:null,bloque:0,alarme:null,montre:false,t:0};
{const s=document.createElement('style');s.textContent=CSS;document.head.append(s)}
const mets=(id,cl)=>{const a=document.createElement('div');if(id)a.id=id;if(cl)a.className=cl;$('ath').append(a);return a},SAC=mets('qtsac'),BAR=mets('qtbar'),CAD=mets('qtcad'),PIN=mets('','ctpin'),v=new T.Vector3,qi=new T.Quaternion,set=(e,h)=>{if(e.dataset.h!==h){e.dataset.h=h;e.innerHTML=h}};
const LEC=pt(PLACES.cave.lecteur),PORTE=pt(PLACES.cave.porte),ABRI=pt(PLACES.abri.porte),DEV=pt(PLACES.coffre.devant),LEDS=PLACES.cave.voyants.map(pt);
// ---------- What is seen: the card, the key, the little lamps of the steel door ----------
const toile=(w,h,f)=>{const q=document.createElement('canvas');q.width=w;q.height=h;f(q.getContext('2d'),w,h);const t=new T.CanvasTexture(q);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
const halo=toile(64,64,g=>{const d=g.createRadialGradient(32,32,0,32,32,32);d.addColorStop(0,'rgba(255,255,255,1)');d.addColorStop(.3,'rgba(255,255,255,.42)');d.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=d;g.fillRect(0,0,64,64)});
const lueur=(k,s,o)=>{const m=new T.Sprite(new T.SpriteMaterial({map:halo,color:k,transparent:true,opacity:o,depthWrite:false,blending:T.AdditiveBlending,fog:false}));m.scale.set(s,s,1);return m};
const face=toile(512,320,(g,w,h)=>{g.fillStyle='#3d4a50';g.fillRect(0,0,w,h);g.fillStyle=OR;g.fillRect(0,206,w,44);g.fillStyle='#e8dcb4';g.fillRect(44,62,92,72);g.strokeStyle='#8c7a45';g.lineWidth=4;g.strokeRect(44,62,92,72);for(const x of[74,106]){g.beginPath();g.moveTo(x,62);g.lineTo(x,134);g.stroke()}g.fillStyle='#f2efe4';g.font='700 56px Arial';g.fillText('ACCÈS',182,104);g.font='600 30px Arial';g.fillText('SOUS-SOL',184,146);g.font='700 30px Arial';g.fillStyle='#20292c';g.fillText('N° 6',44,240);g.fillStyle='#aab6b8';g.font='22px Arial';g.fillText('0427 · 1187 · 06',44,290)});
const carteM=new T.MeshStandardMaterial({map:face,emissive:0xffffff,emissiveMap:face,emissiveIntensity:.28,roughness:.45}),bordM=new T.MeshStandardMaterial({color:0x2a3336,roughness:.6}),carteG=new T.BoxGeometry(.34,.215,.010);
const carte=()=>{const o=new T.Group,m=new T.Mesh(carteG,[bordM,bordM,bordM,bordM,carteM,carteM]);o.add(m,lueur(0xffc860,.95,.40));o.m=m;return o};
const cleM=new T.MeshStandardMaterial({color:0x9a5a30,roughness:.7,metalness:.55,emissive:0x4a2208,emissiveIntensity:.55}),cle=()=>{const o=new T.Group,m=new T.Group,a=(g,x,y)=>{const q=new T.Mesh(g,cleM);q.position.set(x,y,0);m.add(q)};a(new T.TorusGeometry(.055,.016,8,20),0,.15);a(new T.CylinderGeometry(.014,.014,.24,8),0,-.02);a(new T.BoxGeometry(.060,.022,.016),.036,-.115);a(new T.BoxGeometry(.045,.022,.016),.030,-.075);a(new T.BoxGeometry(.034,.012,.03),0,.085);o.add(m,lueur(0xffa860,.75,.34));o.m=m;return o};
const OBJ={cartes:[0,1,2,3].map(carte),cle:cle()};for(const o of[...OBJ.cartes,OBJ.cle]){o.visible=false;c.scene.add(o)}
const ledM=new T.MeshBasicMaterial({color:0xff2a1c,toneMapped:false}),led=LEDS.map(p=>{const o=new T.Group;o.add(new T.Mesh(new T.SphereGeometry(.022,10,8),ledM),lueur(0xff3a28,.34,.75));o.position.set(p.x,p.y,p.z);o.visible=false;c.scene.add(o);return o});
// ---------- The three doors ----------
const NOMS={cave:'qt_porte_blindee',abri:'qt_porte_rouille',coffre:'qt_porte_coffre',station:'s4_porte_fer',labo:'s4_porte_casier',affiche:'qt_porte_coffre'},POR={};let vues=null,combien=-1;
/** The game door of a quest, when the big map has made it. */
function porte(k){if(vues!==W.doors||combien!==W.doors?.length){vues=W.doors;combien=vues?.length??-1;const O={cave:PORTE,abri:ABRI,coffre:DEV,...S4.PORTES};for(const n in NOMS)POR[n]=vues?.filter(d=>d.q.m===NOMS[n]).sort((a,b)=>hyp(a.cx-O[n].x,a.cz-O[n].z)-hyp(b.cx-O[n].x,b.cz-O[n].z))[0]??null}return POR[k]}
/** Locked all the time for everybody; only the quest moves it. */
function tourne(k,o){const d=porte(k);if(!d||!c.PT)return false;c.PT.arrive();d.lock=0;if(d.open!==o)c.PT.toggle(d,o,!o);d.lock=1;return true}
const range=()=>{for(const k in NOMS){const d=porte(k);if(!d)continue;if(!!d.open!==!!V[k])tourne(k,V[k]?1:0);d.lock=1}};
// ---------- A match begins, a match ends ----------
const equipe=()=>G.duo===3?3:G.duo?2:1;
function begin(){stop();c.net?.listen?.('qt',recu,dit);const n=equipe(),L=tire(n);Object.assign(V,{on:true,besoin:n>1?2:1,sac:0,aCle:false,cave:false,abri:false,coffre:false,su:false,cabine:null,fini:false,t:0,code:L.code,sonne:L.sonne,bloque:0});if(!net()?.guest){/* a guest is told, with the rest of the world */V.cartes=L.cartes.map(i=>({...pt(PLACES.cartes[i].p),ville:PLACES.cartes[i].ville,on:true}));V.cle={...pt(PLACES.cles[L.cle].p),ou:PLACES.cles[L.cle].ou,on:true};S4.begin()}range()}
function stop(){V.on=false;for(const k in NOMS)V[k]=false;S4.stop();V.tient=null;V.alarme=null;V.cartes=[];V.cle=null;V.sac=0;V.aCle=false;V.cabine=null;ferme();for(const a of AI.actors)a.i_qt=null;for(const o of[...OBJ.cartes,OBJ.cle,...led])o.visible=false;SAC.style.display=BAR.style.display=PIN.style.display='none'}
// ---------- With friends ----------
const net=()=>c.net?.on?c.net:null,moi=()=>net()?.pid??0,seul=()=>net()?.mode==='versus',nous=de=>!seul()||de===moi();
/** Carried by this one: all that the team has found, or each for himself. */
const aux=de=>q=>!!q&&!q.on&&!q.use&&(!seul()||q.de===de),compte=()=>{V.sac=V.cartes.filter(aux(moi())).length;V.aCle=aux(moi())(V.cle)};
/** What can be done, once each. ACTES[k](i, de, chef): i what about, de the number of the player who did it, chef: I hold the world, I alone lay the reward and call the bots. false: too late, somebody has done it. What it answers replaces i for the others. */
const ACTES={
 carte(i,de){const q=V.cartes[i];if(!q?.on)return false;q.on=false;q.de=de;compte();if(!nous(de))return;[660,990].forEach((f,i)=>setTimeout(()=>c.tone(f,.14,.2),i*90));c.sound('recharge0',body.start,.5,1.5);c.say(V.sac>=V.besoin?`CARTE D’ACCÈS ${V.sac}/${V.besoin} · trouve la porte blindée`:`CARTE D’ACCÈS ${V.sac}/${V.besoin} · il en manque une`,4)},
 cle(_,de){if(!V.cle?.on)return false;V.cle.on=false;V.cle.de=de;compte();if(!nous(de))return;c.tone(520,.14,.2);c.sound('recharge0',body.start,.5,1.2);c.say('CLÉ ROUILLÉE · elle ouvre quelque chose dans la forêt',4)},
 cave(_,de,chef){if(V.cave)return false;V.cave=true;V.cartes.filter(aux(de)).slice(0,V.besoin).forEach(q=>q.use=1);compte();if(V.tient?.fin===ouvreCave)V.tient=null;tourne('cave',1);c.sound('porte_fer',PORTE,1,.55);if(chef)pose(tresor(),PLACES.cave.butin);alarme(PORTE,ENTEND,chef);if(de===moi())c.shake?.(.03);c.say('PORTE BLINDÉE OUVERTE · toute la map le sait',4.5)},
 abri(_,de,chef){if(V.abri||!aux(de)(V.cle))return false;V.abri=true;V.cle.use=1;compte();tourne('abri',1);c.sound('porte_fer',ABRI,.9,.8);if(chef){const g=c.gun(1,.2,Math.random()<.25?4:3);pose([g,{k:'plaque',n:1},{k:'plaque',n:1},{k:'plaque',n:1},{k:'argent',n:600},...bal(g.a)],PLACES.abri.butin)}if(nous(de))c.say('UN ABRI OUBLIÉ',3)},
 coffre(_,de,chef){if(V.coffre)return false;V.coffre=true;if(V.cadran?.dev===DEV)ferme();tourne('coffre',1);c.sound('porte_fer2',DEV,.9,.8);if(chef){const g=c.gun(2,.3,3);pose([{k:'argent',n:2500},g,{k:'argent',n:1500},...bal(g.a)],PLACES.coffre.butin)}if(!nous(de))return;[523,784,1047].forEach((f,i)=>setTimeout(()=>c.tone(f,.13,.22),i*110));c.say('LE COFFRE EST OUVERT',3)},
 /* the phone rings (i: which box), then somebody answers */
 sonne(i,de,chef){V.fini=true;if(chef){const L=cabines(),z=G.zone,D=G.sansZone?L:L.filter(q=>hyp(q.x-z.x,q.z-z.z)<z.r-15),P=D.length?D:L;if(!P.length)return false;i=P[Math.random()*P.length|0]}V.cabine={...i,s:0};return i},
 repond(_,de){if(!V.cabine)return false;V.cabine=null;if(!nous(de))return;V.su=true;c.tone(420,.10,.06);setTimeout(()=>c.tone(300,.08,.3),160);c.say(`« Le coffre de la banque… ${V.code.join(' … ')} »`,7);c.log('Banque de CENT-MARCHES : '+V.code.join(' '))},
 /* he falls: what he carried lies there; he has left the match: it is back where he found it */
 sol(i,de){const L=V.cartes.filter(aux(de)),k=aux(de)(V.cle);if(!L.length&&!k)return false;L.forEach((q,n)=>Object.assign(q,{x:i.x+(n?-.7:.7),y:i.y,z:i.z+.6,ville:'au sol',on:true}));if(k)Object.assign(V.cle,{x:i.x,y:i.y,z:i.z-.8,ou:'au sol',on:true});compte()},
 rend(_,de){for(const q of[...V.cartes,V.cle])if(aux(de)(q))q.on=true;compte()}};
/** The host does it and tells it; a guest asks the host. */
function fait(a,i,de=moi()){const n=net();if(n?.guest){n.send({k:'qt',a,i},0);return}const r=ACTES[a](i,de,true);if(r!==false)n?.send({k:'qt',a,i:r??i,de})}
function recu(o,b){if(!V.on)return;if(o.T){Object.assign(V,o.T);S4.begin(o.X);compte();range()}else if(!Object.hasOwn(ACTES,o.a))return;else if(net()?.guest)ACTES[o.a](o.i,o.de,false);else fait(o.a,o.i,b.pid)}
/** Everything, for the one who comes in. */
const dit=()=>V.on&&{k:'qt',T:{...Object.fromEntries(['cartes','cle','cave','abri','coffre','code','cabine','fini','affiche','station','labo'].map(k=>[k,V[k]])),su:V.su&&!seul()},X:S4.dit()};
// ---------- The key E ----------
const pres=(q,r,h=1.5)=>{const p=body.start;return hyp(q.x-p.x,q.z-p.z)<r&&Math.abs(q.y-(p.y-.28))<h},non=()=>c.tone(160,.15,.18);
function offer(){if(!V.on)return null;if(V.cadran)return{t:'Valider le chiffre',f:()=>chiffre(V.cadran.d[V.cadran.i])};
 for(const q of V.cartes)if(q.on&&pres(q,1.5))return{t:'Prendre la carte d’accès',hue:OR,f:()=>prend(q)};
 if(V.cle?.on&&pres(V.cle,1.5))return{t:'Prendre la clé rouillée',hue:CU,f:prendCle};
 if(!V.cave&&(pres({...LEC,y:PORTE.y},1.35)||pres(PORTE,1.6))){if(V.tient)return{t:'Ouverture…',f(){}};if(V.sac>=V.besoin)return{t:(V.besoin>1?'Passer les 2 cartes':'Passer la carte')+' : reste appuyé',hue:OR,f:()=>tenir('Lecture de la carte',()=>pres({...LEC,y:PORTE.y},2)||pres(PORTE,2.1),ouvreCave)};return{t:`Porte blindée : carte d’accès ${V.sac}/${V.besoin}`,hue:RO,f(){non();c.say(V.besoin>1?`IL FAUT 2 CARTES D’ACCÈS · tu en as ${V.sac}`:'IL FAUT UNE CARTE D’ACCÈS',3);c.log('Cherche à BRAISE-NOIRE, DERNIER-RANG, VENT-DEBOUT')}}}
 if(!V.abri&&pres(ABRI,1.9))return V.aCle?{t:'Ouvrir avec la clé rouillée',hue:CU,f:ouvreAbri}:{t:'Fermé : il faut une clé',hue:RO,f(){non();c.say('VIEILLE PORTE FERMÉE À CLÉ',3);c.log('Sur la serrure : « chantier BÉTON-FRAIS »')}};
 if(V.cabine&&pres(V.cabine,2.2,2))return{t:'Décrocher',hue:OR,f:decroche};
 if(!V.coffre&&pres(DEV,1.5))return V.bloque>0?{t:`Coffre bloqué : ${Math.ceil(V.bloque)} s`,hue:RO,f:non}:{t:'Faire le code du coffre',hue:OR,f:()=>cadran('COFFRE DE LA BANQUE',V.code,DEV,ouvreCoffre)};return S4.offer()}
/** A key held for TENIR seconds while ok() is true, then fin(). */
function tenir(mot,ok,fin){V.tient={t:0,main:!!c.agit?.(),mot,ok,fin};c.tone(1250,.10,.09)}
function cadran(nom,code,dev,ouvre){V.cadran={d:code.map(()=>0),i:0,nom,code,dev,ouvre};c.tone(900,.08,.05)}
const prend=q=>fait('carte',V.cartes.indexOf(q)),prendCle=()=>fait('cle');
// ---------- What lies behind the doors: once in a match ----------
const pose=(L,P)=>L.forEach((o,i)=>{const q=pt(P[i%P.length]);c.drop(o,q.x,q.y,q.z)}),bal=(a,n=1)=>Array.from({length:n},()=>({k:'munitions',cal:ARMS[a].cal}));
/** Every attachment a weapon can carry, one for each place on it. */
function complet(a){const A=ARMS[a],s={};for(const k in PARTS){const p=PARTS[k];if(k==='sans_crosse'||!fits(A,k)||p.scope>=6&&!A.hand2)continue;if(!s[p.p]||k==='grand'||p.p!=='optique'&&p.p!=='chargeur')s[p.p]=k}return s}
/** A golden weapon with golden tracers: tr is only a coat (and a hair more damage, forge.js); meant for the packs later on. */
function doree(a){const s=complet(a),A=ARMS[a];return{k:'arme',a,lv:4,set:s,ca:'or',tr:1,n:s.chargeur==='grand'?A.big||Math.round(A.base.size*1.5):A.base.size}}
const dors=()=>DOR.map(n=>ARMS.findIndex(a=>a.n===n)).filter(i=>i>=0).sort(()=>Math.random()-.5);
function tresor(){const L=dors(),a=L[0],b=L[1]??L[0],m=ARMS.findIndex(q=>q.n==='Minigun');return[{k:'arme',a:m,lv:4,set:{},n:300,used:1},doree(a),doree(b),...Array.from({length:6},()=>({k:'plaque',n:1})),{k:'argent',n:3000},{k:'soin',n:1},...bal(a),...bal(b)]}
const ouvreCave=()=>fait('cave'),ouvreAbri=()=>fait('abri'),ouvreCoffre=()=>fait('coffre');
/** Rings at q for 20 s; the bots nearer than r come and look. */
function alarme(q,r,chef){V.alarme={x:q.x,y:q.y,z:q.z,t:ALARME,s:0,n:0};if(chef)for(const a of AI.actors)if(a.alive&&!a.hidden&&!a.ally&&!a.duel&&!a.i_ct&&!a.i_lar&&hyp(a.x-q.x,a.z-q.z)<r){a.i_qt={t:50,s:0,p:V.alarme};a.path=null}}
// ---------- The phone, the safe ----------
const cabines=()=>(W.PL.inst?.mo_cabine??[]).map(q=>({x:q[0],y:q[2],z:-q[1]}));
const appelle=()=>fait('sonne'),decroche=()=>fait('repond');
/** The bell of an old phone box, at its place in space. */
function sonnerie(q){const A=c.son,a=A?.audio,e=c.camera.position,d=hyp(q.x-e.x,(q.y-e.y)*1.5,q.z-e.z),k=1-d/SONNE;if(k<=0)return;if(!a||!A.sortie){c.tone(1050,.12*k,.5);return}const t=a.currentTime,g=a.createGain(),m=a.createGain(),l=a.createOscillator(),lg=a.createGain(),f=a.createBiquadFilter(),p=a.createStereoPanner();v.set(q.x-e.x,q.y+1.6-e.y,q.z-e.z).applyQuaternion(qi.copy(c.camera.quaternion).invert());p.pan.value=Math.max(-.9,Math.min(.9,v.x/Math.max(2,d)));f.type='lowpass';f.frequency.value=900+6500*k*k;m.gain.value=.5;l.type='square';l.frequency.value=23;lg.gain.value=.5;l.connect(lg).connect(m.gain);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(.30*k**1.4+.012,t+.02);g.gain.setValueAtTime(.30*k**1.4+.012,t+1.15);g.gain.exponentialRampToValueAtTime(.0005,t+1.5);for(const[h,n]of[[1046,.6],[1318,.5],[2637,.16]]){const o=a.createOscillator(),b=a.createGain();o.type='triangle';o.frequency.value=h;b.gain.value=n;o.connect(b).connect(m);o.start(t);o.stop(t+1.55)}m.connect(f).connect(p).connect(g).connect(A.sortie);l.start(t);l.stop(t+1.55)}
function ferme(){V.cadran=null;CAD.style.display='none'}
/** One figure is set; after the third the safe answers. */
function chiffre(n){const q=V.cadran;if(!q)return;q.d[q.i]=n;q.i++;c.tone(1150+60*n,.09,.05);if(q.i<q.code.length)return;ferme();if(q.d.every((x,i)=>x===q.code[i]))q.ouvre();else{V.bloque=BLOQUE;c.tone(180,.18,.5);c.say('MAUVAIS CODE · attends 10 secondes',3)}}
const molette=s=>{const q=V.cadran;if(q){q.d[q.i]=(q.d[q.i]+s+10)%10;c.tone(1450,.04,.03)}},avale=e=>{e.stopImmediatePropagation();e.preventDefault?.()};
addEventListener('keydown',e=>{if(!V.cadran)return;const n=/^(?:Digit|Numpad)(\d)$/.exec(e.code)?.[1];if(n!==undefined){avale(e);if(!e.repeat)chiffre(+n)}else if(e.code==='Backspace'){avale(e);V.cadran.i=Math.max(0,V.cadran.i-1)}else if(e.code==='Escape')ferme()},true);
addEventListener('wheel',e=>{if(!V.cadran)return;e.stopImmediatePropagation();molette(e.deltaY>0?-1:1)},{capture:true,passive:true});
CAD.addEventListener('click',e=>{if(!V.cadran)return;if(e.target.tagName==='BUTTON')chiffre(V.cadran.d[V.cadran.i]);else if(e.target.dataset.n)molette(1)});
// ---------- The player dies: what he carried lies where he fell ----------
function mort(){if(!V.on)return;V.tient=null;ferme();if(!seul()&&net()?.others.some(o=>o.up&&o.alive))return;/* his friends go on with it */const p=body.start,y=Math.max(-.5,W.under(p.x,p.y+.3,p.z,60));if(V.sac)c.log(V.sac>1?'Tes 2 cartes d’accès sont au sol':'Ta carte d’accès est au sol');if(V.sac||V.aCle)fait('sol',{x:p.x,y,z:p.z})}
// ---------- Each picture ----------
function tick(dt){if(!V.on)return;V.t+=dt;S4.tick(dt);range();V.bloque=Math.max(0,V.bloque-dt);if(!net()?.guest){if(!V.fini&&G.t>=V.sonne)appelle();if(seul()){const q=[...V.cartes,V.cle].find(q=>q&&!q.on&&!q.use&&q.de!==moi()&&!net().body(q.de));if(q)fait('rend',null,q.de)}}
 if(V.cabine&&(V.cabine.s-=dt)<=0){V.cabine.s=3.4;sonnerie(V.cabine)}
 if(V.cadran&&(G.dead||!pres(V.cadran.dev,2.3)))ferme();
 const q=V.tient;if(q){if(G.dead||!q.ok()||q.main&&!c.agit?.()){V.tient=null;c.tone(240,.10,.15)}else{const a=q.t;q.t+=dt;if((a/.5|0)!==(q.t/.5|0))c.tone(1100+q.t*160,.07,.07);if(q.t>=TENIR){V.tient=null;q.fin()}}}
 const A=V.alarme;if(A){A.t-=dt;if((A.s-=dt)<=0){A.s=.55;const e=c.camera.position,k=1-hyp(A.x-e.x,A.z-e.z)/ENTEND;if(k>0)c.tone(A.n++%2?760:980,.05+.17*k*k,.46)}if(A.t<=0)V.alarme=null}}
/** Told by ia.js, as for the contracts: those who heard the alarm come and look round the house. */
function mission(a,dt){const m=a.i_qt;if(!m)return false;if(!V.on||!a.alive||a.nage||a.duel||(m.t-=dt)<0||!G.sansZone&&hyp(a.x-G.zone.x,a.z-G.zone.z)>G.zone.r-3){a.i_qt=null;a.path=null;return false}if(a.inside||/entrer|sortir/.test(a.state))return false;if(!m.vu){m.vu=1;a.path=a.home=null;a.state='libre'}
 if(!m.ou){const g=Math.random()*6.283,j=AI.nearFree(m.p.x+Math.cos(g)*11,m.p.z+Math.sin(g)*11);m.ou=j>=0?[AI.X(j),AI.Z(j)]:[m.p.x,m.p.z];a.path=null}
 const l=hyp(m.ou[0]-a.x,m.ou[1]-a.z);if(l<1.4){a.path=null;a.wx=a.wz=0;a.look=(a.look??0)+Math.sin(V.t*.8+(a.id??0))*dt*.9;if((m.s-=dt)<=0){m.s=3+Math.random()*4;m.ou=null}return true}
 a.low=false;if(!a.path&&!a.asked)AI.travel(a,...m.ou);AI.follow(a,l>14?5.3:3.2,dt);if(a.wx||a.wz)a.look=Math.atan2(-a.wx,-a.wz);return true}
let h=0;const flotte=(o,q,on,e)=>{const d=q?hyp(q.x-e.x,q.y-e.y,q.z-e.z):1e9;o.visible=on&&!!q?.on&&d<60;if(o.visible){o.position.set(q.x,q.y+.95+Math.sin(h*1.7+q.x)*.05,q.z);o.m.rotation.y=h*1.1+q.x}};
function draw(dt,film){h+=dt;const e=c.camera.position,on=V.on&&G.on&&!film&&!G.duel&&!G.survie&&!G.arene;OBJ.cartes.forEach((o,i)=>flotte(o,V.cartes.filter(q=>q.on)[i],on,e));flotte(OBJ.cle,V.cle,on,e);S4.draw(dt,on);
 const l=V.on&&G.on&&!film&&hyp(PORTE.x-e.x,PORTE.z-e.z)<80,k=V.cave?1:V.tient&&h*5%1<.5?2:0,C=[0xff2a1c,0x37d65a,0xffb03a][k];ledM.color.setHex(C);led.forEach(o=>{o.visible=l;o.children[1].material.color.setHex(C);o.children[1].material.opacity=k===1?.7:.55+.25*Math.sin(h*3.2)})}
function hud(){const voir=V.on&&!G.dead&&!G.duel&&!G.spec;let s='';if(voir&&!V.cave&&V.sac)s+=`<div style="--k:${OR}"><i></i><span>CARTE D’ACCÈS <b>${V.sac}/${V.besoin}</b></span></div>`;if(voir&&V.aCle)s+=`<div style="--k:${CU}"><i class="c"></i><span>CLÉ ROUILLÉE</span></div>`;if(voir&&V.su&&!V.coffre)s+=`<div style="--k:${VE}"><i class="t"></i><span>COFFRE DE LA BANQUE <b>${V.code.join(' ')}</b></span></div>`;if(voir)s+=S4.sac();set(SAC,s);SAC.style.display=s?'flex':'none';
 const q=V.tient;BAR.style.display=q?'block':'none';if(q){set(BAR,q.mot+'<div><i></i></div>');BAR.querySelector('i').style.width=Math.min(100,q.t/TENIR*100)+'%'}
 const d=V.cadran;CAD.style.display=d?'block':'none';if(d)set(CAD,`<small>${d.nom}</small><div class="d">${d.d.map((n,i)=>`<b data-n="1"${i===d.i?' class="on"':''}>${i<=d.i?n:'·'}</b>`).join('')}</div><p>Tape les ${d.code.length} chiffres, ou molette puis ${c.keyName?.('KeyE')??'E'}</p><button>OK</button>`);
 const A=V.alarme;if(A&&voir&&c.mode()==='sol'){const e=c.camera.position;epingle(PIN,c.camera,v.set(A.x,A.y+5.5,A.z),RO,`${Math.round(hyp(A.x-e.x,A.z-e.z))} m<small>ALARME</small>`,true)}else PIN.style.display='none'}
function chart(mp,u,big,yaw){if(!V.on)return;const i=W.ic??1,ecrit=(t,x,y,col)=>{mp.font=`700 ${15*i}px Affiche,Cz,Arial`;mp.textAlign='center';mp.textBaseline='middle';mp.lineJoin='round';mp.lineWidth=4.5*i;mp.strokeStyle='rgba(16,22,26,.92)';mp.strokeText(t,x,y);mp.fillStyle=col;mp.fillText(t,x,y)};
 const A=V.alarme;if(A){const x=u(A.x),y=u(A.z),b=(V.t*1.1)%1;mp.strokeStyle=RO;mp.fillStyle='rgba(255,81,64,.42)';mp.lineWidth=3*i;mp.beginPath();mp.arc(x,y,(big?11:8)*i,0,7);mp.fill();mp.stroke();mp.globalAlpha=1-b;mp.beginPath();mp.arc(x,y,(big?11:8)*i*(1+b*2.4),0,7);mp.stroke();mp.globalAlpha=1;if(big)ecrit('ALARME',x,y-24*i,RO)}
 for(const p of V.montre?places():S4.marques()){const x=u(p.x),y=u(p.z);mp.fillStyle=p.k;mp.strokeStyle='#10161a';mp.lineWidth=2.5*i;mp.beginPath();mp.arc(x,y,(big?8:6)*i,0,7);mp.fill();mp.stroke();if(big)ecrit(p.nom,x,y-17*i,p.k)}}
/** For the test menu (key O): where everything is in this match. */
function places(){const L=V.cartes.filter(q=>q.on).map(q=>({nom:'Carte '+q.ville,k:OR,...q}));if(V.cle?.on)L.push({nom:'Clé : '+V.cle.ou,k:CU,...V.cle});L.push({nom:'Cave du 6',k:RO,...PORTE,...{x:pt(PLACES.cave.lecteur).x,z:pt(PLACES.cave.lecteur).z}},{nom:'Abri',k:CU,...pt(PLACES.abri.devant??PLACES.abri.porte)},{nom:'Coffre '+V.code.join(''),k:VE,...DEV});for(const q of V.cabine?[V.cabine]:cabines().slice(0,1))L.push({nom:V.cabine?'Cabine qui sonne':'Cabine',k:'#8fd0e8',...q});return L.concat(S4.places())}
const S4=secrets4(c,V,{pres,non,pose,bal,complet,doree,dors,alarme,cadran,ferme,tenir,tourne,toile,lueur,net,moi,seul,nous,fait,ACTES});
return{V,S4,begin,stop,offer,mort,tick,mission,draw,hud,chart,places,tresor,ouvreCave,ouvreAbri,ouvreCoffre,chiffre,molette,appelle,porte,/** the heavy gun makes one walk slowly (Battle Royale only) */lent:a=>!!a?.spin&&G.on&&!G.survie&&!G.arene}}
