// Five more secrets of the Battle Royale (30 Dec.), made by quetes() (quetes_secretes.js) with the same means: its key E, its dial, its held key, its alarm, its doors.
// 1. LES AFFICHES: four figures painted on four big billboards that stand near one another; they open a safe in the offices of BRAISE-NOIRE.
// 2. MINUIT: a dead door in the metro tunnel; the breaker, 60 m further, gives it power for 14 s. Behind: a forgotten station and its rusty train.
// 3. LE LIVRE ROUGE: in the library of the manor one book in five is the right one (a note on the desk says which); a wine rack slides in the cellar.
// 4. LES ANTENNES: three relays blink; tuned, they call a parcel for you alone.
// 5. LA CARTE: a board in the chapel of the lake shows where to dig.
// The places are written by remplit/secrets4/code_places.py (SECRETS in quetes_places.js).
import * as T from 'three';
import {SECRETS as S} from './quetes_places.js';
const OR='#e8b34a',RO='#ff5140',BL='#8fd0e8',CU='#c98a55',hyp=Math.hypot,COURANT=14,CHUTE=13;
const pt=([x,y,z])=>({x,y:z,z:-y}),rad=a=>a*Math.PI/180,rang=['1er','2e','3e','4e'];
/** The lots of one match: four billboards near one another and their figures, the right book, three relays, the right mound. */
export function tire4(r=Math.random){const mel=L=>{for(let i=L.length-1;i>0;i--){const j=r()*(i+1)|0;[L[i],L[j]]=[L[j],L[i]]}return L},A=S.affiches,o=A[r()*A.length|0],de=q=>hyp(q[0]-o[0],q[1]-o[1]);
 return{affiches:mel(A.map((_,i)=>i).sort((i,j)=>de(A[i])-de(A[j])).slice(0,4)),chiffres:[0,0,0,0].map(()=>r()*10|0),livre:r()*S.labo.livres.length|0,relais:mel(S.relais.map((_,i)=>i)).slice(0,3),terre:r()*S.terres.length|0}}
/** o: pres, non, pose, bal, complet, doree, dors, alarme, cadran, ferme, tenir, tourne, toile, lueur, net, moi, seul, nous, fait, ACTES (all from quetes()). */
export function secrets4(c,V,o){const{W,G,AI,body}=c,{pres,non,pose,bal,fait,moi,nous}=o,v=new T.Vector3,x4={};
const ST=S.station,LEV=pt(ST.levier),PST=pt(ST.porte),PLA=pt(S.labo.porte),DLA=pt(S.labo.devant),MOT=pt(S.labo.pied),LIV=S.labo.livres.map(q=>pt(q.pied)),REL=S.relais.map(q=>({...pt(q.p),ou:q.ou})),DEV=pt(S.coffre.devant),PCA=pt(S.carte.pied),TER=S.terres.map(pt);
// ---------- What is seen ----------
const O=[],mets=(m,p,tour,loin)=>{const q=pt(p);m.position.set(q.x,q.y,q.z);m.rotation.y=rad(tour);m.visible=false;m.loin=loin;c.scene.add(m);O.push(m);return m};
const peint=(w,h)=>{const t=o.toile(w,h,()=>{});return{t,g:t.image.getContext('2d'),m:new T.MeshStandardMaterial({map:t,transparent:true,roughness:.9,polygonOffset:true,polygonOffsetFactor:-2})}};
const TAG=[0,1,2,3].map(()=>{const p=peint(256,320);p.o=new T.Mesh(new T.PlaneGeometry(1,1.25),p.m);p.o.visible=false;p.o.loin=260;c.scene.add(p.o);O.push(p.o);return p});
const PLAN=peint(1024,720);mets(new T.Mesh(new T.PlaneGeometry(1.62,1.14),PLAN.m),S.carte.p,S.carte.p[3],40);
{const p=peint(1024,176),g=p.g;g.fillStyle=g.strokeStyle='#b3231a';g.shadowColor='#b3231a';g.shadowBlur=7;g.font='700 84px Arial';g.textBaseline='middle';g.fillText('ELLE EXISTE ENCORE',10,88,850);g.lineWidth=14;g.beginPath();g.moveTo(880,88);g.lineTo(1005,88);g.moveTo(960,50);g.lineTo(1005,88);g.lineTo(960,126);g.stroke();p.t.needsUpdate=true;mets(new T.Mesh(new T.PlaneGeometry(2.9,.5),p.m),ST.graffiti,ST.graffiti[3],60)}
const livG=new T.BoxGeometry(.05,.25,.17),livM=new T.MeshStandardMaterial({color:0x9c1f18,roughness:.6}),LV=S.labo.livres.map(q=>mets(new T.Mesh(livG,livM),q.p,q.p[3],25));
const papier=new T.Mesh(new T.PlaneGeometry(.21,.29).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:0xf0e6c8,roughness:.9,emissive:0xf0e6c8,emissiveIntensity:.12}));mets(papier,S.labo.mot,S.labo.mot[3],25);
const feu=(p,k)=>{const l=o.lueur(k,.5,.8);return mets(l,p,0,140)},FEU=[0,1,2].map(()=>feu([0,0,-900],0xff3a28)),VOY=[feu(ST.boite,0xff3a28),feu([ST.porte[0],ST.porte[1],ST.porte[2]+2.55],0xff3a28)];
/** The parcel: a crate under a green cloth, made once. */
const COLIS=new T.Group,VOILE=new T.Group;{const M=(k,r=.9)=>new T.MeshStandardMaterial({color:k,roughness:r,side:T.DoubleSide}),a=(p,g,m,x,y,z)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=true;p.add(q)},b=M(0x55603f),f=M(0x2a2f28);a(COLIS,new T.BoxGeometry(1.2,.8,.8),b,0,.42,0);for(const x of[-.42,.42])a(COLIS,new T.BoxGeometry(.09,.84,.84),f,x,.42,0);a(VOILE,new T.SphereGeometry(2.5,18,7,0,7,0,1.25),M(0x6f7d4c,1),0,3.1,0);for(const x of[-1,1])for(const z of[-1,1]){const g=new T.BufferGeometry().setFromPoints([new T.Vector3(x*.5,.84,z*.35),new T.Vector3(x*1.68,3.9,z*1.68)]);VOILE.add(new T.Line(g,new T.LineBasicMaterial({color:0x2a2f28})))}COLIS.add(VOILE);COLIS.visible=false;COLIS.loin=400;c.scene.add(COLIS);O.push(COLIS)}
/** A figure sprayed in red on a billboard, with its rank in dots. */
function tague(p,n,i){const g=p.g;g.clearRect(0,0,256,320);g.fillStyle=g.strokeStyle='#c01f16';g.shadowColor='#c01f16';g.shadowBlur=9;g.textAlign='center';g.textBaseline='middle';g.font='700 250px Arial';g.fillText(n,128,142);for(let k=0;k<=i;k++){g.beginPath();g.arc(128+(k-i/2)*44,292,13,0,7);g.fill()}for(const x of[92,150])g.fillRect(x,220,5,34+x%7*5);p.t.needsUpdate=true}
/** The map of the treasure: the names around the place, in ink, and a cross. */
function dessine(t){const g=PLAN.g,k=1.35,X=q=>512+(q[1]-t[0])*k,Y=q=>360-(q[2]-t[1])*k;g.fillStyle='#d9c69a';g.fillRect(0,0,1024,720);g.strokeStyle='#5a4426';g.lineWidth=6;g.strokeRect(22,22,980,676);g.textAlign='center';g.textBaseline='middle';
 for(const q of W.PL?.noms??[]){const x=X(q),y=Y(q);if(x<150||x>874||y<70||y>640||hyp(x-512,y-360)<60)continue;g.fillStyle='#4a3820';g.beginPath();g.arc(x,y,9,0,7);g.fill();g.font='700 32px Georgia,serif';g.fillText(q[0],x,y+34);g.setLineDash([12,14]);g.lineWidth=4;g.beginPath();g.moveTo(x,y);g.lineTo(512,360);g.stroke();g.setLineDash([])}
 g.strokeStyle='#b0221a';g.lineWidth=16;for(const s of[-1,1]){g.beginPath();g.moveTo(482,360-30*s);g.lineTo(542,360+30*s);g.stroke()}g.fillStyle='#4a3820';g.font='700 30px Georgia,serif';g.fillText('N',966,64);g.fillText('Sous la terre retournée',512,664);PLAN.t.needsUpdate=true}
// ---------- A match begins ----------
/** X: what the host has told (dit). */
function begin(X){const L=X??tire4();Object.assign(x4,{vus:[],courant:0,garde:false,mot:false,rate:0,regles:0,fait:{},colis:null,lue:false,creuse:{},tresor:false,s:0},L);VOILE.visible=!x4.colis?.sol;
 L.affiches.forEach((k,i)=>{const q=S.affiches[k],p=pt(q),m=TAG[i].o;m.position.set(p.x,p.y,p.z);m.rotation.y=rad(q[3]);m.scale.setScalar(q[4]);tague(TAG[i],L.chiffres[i],i)});L.relais.forEach((k,i)=>FEU[i].position.set(REL[k].x,REL[k].y+3.65,REL[k].z));dessine(S.terres[L.terre])}
const dit=()=>({...x4,rate:0,s:0,...(o.seul()?{vus:[],lue:false}:{})});
function stop(){for(const m of O)m.visible=false;x4.vus=x4.colis=null;x4.courant=0}
// ---------- The key E ----------
const actif=k=>x4.relais.includes(k)&&!x4.fait[k],reste=()=>x4.relais.filter(actif);
function offer(){if(!x4.vus)return null;
 if(!V.affiche&&pres(DEV,1.5))return V.bloque>0?{t:`Coffre bloqué : ${Math.ceil(V.bloque)} s`,hue:RO,f:non}:{t:'Faire le code : 4 chiffres',hue:OR,f(){o.cadran('COFFRE DES AFFICHES',x4.chiffres,DEV,ouvreAffiche);c.log('Les chiffres sont peints sur les grands panneaux')}};
 if(!x4.garde){if(pres(LEV,1.7))return x4.courant>0?null:{t:'Remettre le courant',hue:OR,f:allume};if(!V.station&&(pres(pt(ST.dehors),1.7)||pres(PST,1.7)))return{t:'Porte de service : plus de courant',hue:RO,f(){non();c.log('Le câble file dans le tunnel, vers PLEIN-PHARE')}}}
 if(!V.labo){if(pres(MOT,1.1))return{t:'Lire le mot',hue:OR,f:()=>fait('mot')};
  const i=LIV.findIndex(q=>pres(q,1));if(i>=0)return x4.rate>0?{t:`Rien ne bouge : ${Math.ceil(x4.rate)} s`,hue:RO,f:non}:{t:'Tirer le livre rouge',hue:OR,f:()=>livre(i)};
  if(pres(DLA,1.5))return{t:'Un rail au sol, sous le casier',hue:RO,f(){non();c.log('Il s’ouvre d’ailleurs : va voir la bibliothèque')}}}
 const r=REL.findIndex((q,k)=>actif(k)&&pres(q,1.8));if(r>=0)return V.tient?{t:'Réglage…',f(){}}:{t:'Régler l’antenne : reste appuyé',hue:BL,f:()=>o.tenir('Réglage de l’antenne',()=>pres(REL[r],2.3),()=>regle(r))};
 if(x4.colis?.sol&&pres(x4.colis,2))return{t:'Ouvrir le colis',hue:OR,f:ouvreColis};
 if(!x4.lue&&pres(PCA,1.6))return{t:'Regarder la carte',hue:OR,f:()=>fait('lue')};
 const t=x4.tresor?-1:TER.findIndex((q,k)=>!x4.creuse[k]&&pres(q,1.7));if(t>=0)return V.tient?{t:'Tu creuses…',f(){}}:{t:'Creuser : reste appuyé',hue:CU,f:()=>o.tenir('Tu creuses',()=>pres(TER[t],2.3),()=>creuse(t))};
 return null}
// ---------- What each one gives, once in a match ----------
const arme=a=>({k:'arme',a,lv:4,set:o.complet(a),n:c.ARMS[a].base.size}),plaques=n=>Array.from({length:n},()=>({k:'plaque',n:1})),fric=n=>({k:'argent',n});
Object.assign(o.ACTES,{
 affiche(_,de,chef){if(V.affiche)return false;V.affiche=true;if(V.cadran?.dev===DEV)o.ferme();o.tourne('affiche',1);c.sound('porte_fer2',DEV,.9,.8);if(chef){const g=c.gun(2,.3,4);pose([fric(3500),g,...plaques(3),fric(1500),...bal(g.a)],S.coffre.butin)}o.alarme(DEV,120,chef);if(nous(de))c.say('LE COFFRE EST OUVERT · l’alarme sonne',4)},
 vu(i,de){if(!nous(de)||x4.vus[i]!=null)return;x4.vus[i]=x4.chiffres[i];c.tone(880,.10,.1);c.log(`Un chiffre peint : ${x4.chiffres[i]}, le ${rang[i]} sur 4`)},
 courant(_,de){if(x4.garde||x4.courant>0)return false;x4.courant=COURANT;V.station=true;o.tourne('station',1);c.sound('porte_fer',LEV,.8,1.3);if(nous(de))c.say(`COURANT REMIS · la porte tient ${COURANT} secondes, cours !`,4)},
 minuit(_,de,chef){if(x4.garde)return false;x4.garde=true;x4.courant=0;V.station=true;if(chef){const[a,b]=o.dors();pose([o.doree(a),o.doree(b??a),fric(2500),...plaques(4),...bal(a),...bal(b??a)],ST.butin)}o.alarme(PST,140,chef);if(nous(de))c.say('STATION MINUIT · fermée depuis longtemps',5)},
 mot(_,de){if(!nous(de))return;x4.mot=true;c.tone(700,.06,.05);c.say(`« Le livre rouge. Celui ${S.labo.livres[x4.livre].ou}. »`,6)},
 labo(_,de,chef){if(V.labo)return false;V.labo=true;o.tourne('labo',1);c.sound('porte_fer',PLA,1,.6);if(de===moi())c.shake?.(.03);if(chef){const a=o.dors()[0];pose([o.doree(a),...[1,2,3].map(()=>({k:'soin',n:1})),...plaques(5),fric(1500),...bal(a)],S.labo.butin)}o.alarme(PLA,120,chef);if(nous(de))c.say('ÇA A BOUGÉ SOUS LE MANOIR · descends à la cave',5)},
 /* r: the relay; c: where the parcel comes down, once the third is tuned (the host chooses, near the one who tuned it) */
 antenne(i,de,chef){if(!actif(i.r))return false;x4.fait[i.r]=true;x4.regles++;const L=reste();if(chef&&!L.length)i={...i,c:largue(de===moi()?body.start:o.net()?.body(de)??body.start)};if(i.c){x4.colis={...i.c,h:85,sol:false};VOILE.visible=true;o.alarme(x4.colis,160,chef)}
  if(nous(de)){[880,1175].forEach((f,i)=>setTimeout(()=>c.tone(f,.12,.15),i*120));if(i.c)c.say('LIAISON RÉTABLIE · un colis tombe pour toi',5);else{const p=body.start,q=L.map(k=>({...REL[k],d:hyp(REL[k].x-p.x,REL[k].z-p.z)})).sort((a,b)=>a.d-b.d)[0];c.say(`ANTENNE ${x4.regles}/3 RÉGLÉE`,3);c.log(`La plus proche : ${q.ou}, ${Math.round(q.d)} m`)}}return i},
 colis(_,de,chef){const q=x4.colis;if(!q)return false;x4.colis=null;x4.pris=true;c.sound('porte_fer2',q,.7,1.2);if(!chef)return;const[a,b]=o.dors(),y=q.y+.1;[arme(a),arme(b??a),fric(2000),...plaques(4),...bal(a),...bal(b??a)].forEach((k,i,L)=>c.drop(k,q.x+Math.cos(i/L.length*6.283)*1.1,y,q.z+Math.sin(i/L.length*6.283)*1.1))},
 lue(_,de){if(!nous(de)||x4.lue)return;x4.lue=true;c.tone(700,.06,.05);c.say('UNE CROIX ROUGE · elle est sur ta carte',4)},
 terre(k,de,chef){if(x4.creuse[k]||x4.tresor)return false;x4.creuse[k]=true;if(k!==x4.terre){if(de===moi()){non();c.say('RIEN · juste de la terre',2.5)}return}x4.tresor=true;if(chef){const q=TER[k],a=o.dors()[0];[o.doree(a),fric(2500),fric(2500),...plaques(2),...bal(a)].forEach((t,i,L)=>c.drop(t,q.x+Math.cos(i/L.length*6.283)*.9,q.y+.2,q.z+Math.sin(i/L.length*6.283)*.9))}if(!nous(de))return;[523,659,784,1047].forEach((f,i)=>setTimeout(()=>c.tone(f,.13,.2),i*110));c.say('LE TRÉSOR DU LAC',4)}});
const ouvreAffiche=()=>fait('affiche'),allume=()=>fait('courant'),entre=de=>fait('minuit',undefined,de),regle=r=>fait('antenne',{r}),creuse=k=>fait('terre',k),ouvreColis=()=>{if(x4.colis?.sol)fait('colis')};
function livre(i){if(V.labo||x4.rate>0)return;c.tone(300,.10,.08);if(i===x4.livre){fait('labo');return}x4.rate=8;non();c.say('RIEN NE BOUGE',2.5)}
/** Where the parcel comes down, near p: under the open sky, never on a roof. */
function largue(p){let x,y,z;for(let i=0;i<12;i++){const g=Math.random()*6.283,j=AI.nearFree(p.x+Math.cos(g)*14,p.z+Math.sin(g)*14);x=j>=0?AI.X(j):p.x;z=j>=0?AI.Z(j):p.z;y=W.under(x,p.y+1.5,z,60);if(Math.abs(W.under(x,p.y+60,z,120)-y)<.5)break}return{x,y,z}}
// ---------- Each picture ----------
function tick(dt){if(!x4.vus)return;x4.rate=Math.max(0,x4.rate-dt);const e=c.camera.position,bip=(x4.s-=dt)<=0;if(bip)x4.s=1;
 if(x4.courant>0){if((x4.courant|0)!==((x4.courant-=dt)|0))c.tone(760,.10,.08);const l=q=>hyp(q.x-PST.x,q.z-PST.z)<1.9&&Math.abs(q.y-PST.y)<2;const q=!o.net()?.guest&&(!G.dead&&l(body.start)?body:AI.actors.find(a=>(a.ally||a.remote)&&a.alive&&l(a)));if(q)entre(q.pid);else if(x4.courant<=0){V.station=false;o.tourne('station',0);c.say('PLUS DE COURANT · la porte s’est refermée',3)}}
 const q=x4.colis;if(q&&!q.sol&&(q.h-=dt*85/CHUTE)<=0){q.h=0;q.sol=true;VOILE.visible=false;c.sound('porte_fer',q,.8,.5)}
 if(!bip)return;/* once a second is enough for the rest */
 x4.affiches.forEach((k,i)=>{if(x4.vus[i]!=null||V.affiche)return;const p=TAG[i].o.position,d=v.set(p.x-e.x,p.y-e.y,p.z-e.z).length(),m=TAG[i].o.rotation.y;if(d>45||(v.x*Math.sin(m)+v.z*Math.cos(m))/d>-.25||v.divideScalar(d).dot(c.camera.getWorldDirection(new T.Vector3))<.9)return;fait('vu',i)});
 const son=(p,r,f,g)=>{const k=1-hyp(p.x-e.x,p.y-e.y,p.z-e.z)/r;if(k>0)c.tone(f,g*k,.12)};if(!x4.garde&&x4.courant<=0)son(LEV,34,110,.12);for(const k of reste())son(REL[k],45,1900,.05)}
let h=0;function draw(dt,on){h+=dt;const e=c.camera.position;if(!x4.vus||!on){for(const m of O)m.visible=false;return}for(const m of O)m.visible=hyp(m.position.x-e.x,m.position.z-e.z)<m.loin;
 x4.relais.forEach((k,i)=>{FEU[i].visible&&=!x4.fait[k]&&h*1.3%1<.55});const vert=x4.garde||x4.courant>0;for(const m of VOY){m.material.color.setHex(vert?0x37d65a:0xff3a28);m.visible&&=vert||h*2%1<.6}LV.forEach((m,i)=>{const q=S.labo.livres[i],p=pt(q.p),k=V.labo&&i===x4.livre?.09:0;m.position.set(p.x+Math.sin(m.rotation.y)*k,p.y,p.z+Math.cos(m.rotation.y)*k)});
 const q=x4.colis;COLIS.visible=!!q&&COLIS.visible;if(q){COLIS.position.set(q.x,q.y+q.h,q.z);COLIS.rotation.set(0,h*.12,q.sol?0:Math.sin(h*1.1)*.05);COLIS.visible=true}}
const ligne=(k,t,b='')=>`<div style="--k:${k}"><i class="t"></i><span>${t} <b>${b}</b></span></div>`;
/** What the player knows, for the row of quetes(). */
function sac(){if(!x4.vus)return'';let s='';if(!V.affiche&&x4.vus.length)s+=ligne(OR,'BRAISE-NOIRE, COFFRE',[0,1,2,3].map(i=>x4.vus[i]??'_').join(' '));if(x4.regles&&x4.regles<3)s+=ligne(BL,'ANTENNES',x4.regles+'/3');if(x4.courant>0)s+=ligne(RO,'PORTE DU TUNNEL',Math.ceil(x4.courant)+' s');return s}
/** What the player has found out, for the map: the cross, the relays left once one is tuned, the parcel. */
function marques(){const L=[];if(!x4.vus)return L;if(x4.lue&&!x4.tresor)L.push({nom:'CROIX',k:RO,...TER[x4.terre]});if(x4.regles)for(const k of reste())L.push({nom:'ANTENNE',k:BL,...REL[k]});if(x4.colis)L.push({nom:'COLIS',k:OR,x:x4.colis.x,y:x4.colis.y,z:x4.colis.z});return L}
/** For the test menu: everything. */
const places=()=>!x4.vus?[]:[...x4.affiches.map((k,i)=>({nom:`Affiche ${rang[i]} : ${x4.chiffres[i]}`,k:OR,...pt(S.affiches[k])})),{nom:'Coffre des affiches '+x4.chiffres.join(''),k:OR,...DEV},{nom:'Disjoncteur',k:RO,...LEV},{nom:'Station MINUIT',k:RO,...pt(ST.dehors)},{nom:'Livre rouge',k:CU,...LIV[x4.livre]},{nom:'Labo',k:CU,...DLA},...x4.relais.map(k=>({nom:'Relais',k:BL,...REL[k]})),{nom:'Carte au trésor',k:OR,...PCA},{nom:'Trésor',k:OR,...TER[x4.terre]}];
return{x4,begin,dit,stop,offer,tick,draw,sac,marques,places,allume,entre,livre,regle,ouvreColis,creuse,ouvreAffiche,PORTES:{station:PST,labo:PLA,affiche:pt(S.coffre.porte)}}}
