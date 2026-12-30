// The new picture lent to the great map of MONTAMBRE 2: who makes it, when it is there, what time it is. Nothing here when the page is on another map (RN.on false).
import * as T from 'three';
import {RN,rendu} from './rendu.js';
import {moment} from './temps.js';
import {ambiance,portee} from './heure.js';import {AIR} from './air.js';
import {CIEL2} from './m2j_base.js';
import {CL} from './clarte.js';
import {US} from './murs.js';
import {ILE} from './ile_m2.js';
import {DOSE,CHOIX} from './foule.js';
import {HATE} from './horloge.js';
import {demande} from './avant.js';
/** A whole day in this many seconds. */
export const JOUR=720;
export const M2V=globalThis.window?window.M2={RN,ILE,CIEL2,moment,get R(){return RN.R},fixe:null}:{};
/** The counter of whoever tests for us: F8 shows it, F9 copies it in one line. On every map. */
export function compteur({cz,W,gl,heure=()=>RN.ici?RN.R?.E?.h??0:0,modeles=()=>0,souple=()=>0}){let vus=0,mini=null,D=[],tC=0,charge=0,pire=0,tP=0,pireP=0,mode0='';
 const entre=W.enter;W.enter=async(id,m)=>{tC=!W.bati&&demande>0?demande:performance.now();charge=0;return entre(id,m)};
 const carte=()=>{const I=window.CZ_IMAGE;void I?.mot;return I?.carte||'?'},dit=()=>{const h=heure(),s=D.reduce((a,b)=>a+b,0),f=v=>(v/1e6).toFixed(2).replace('.',',')+' M';return[`${Math.round(1000*D.length/Math.max(1,s))} images/s, pire ${Math.round(Math.max(0,pire,...D))} ms, pire de la partie ${Math.round(pireP)} ms`,`${gl.info.render.calls} dessins, ${f(gl.info.render.triangles)} de triangles, ${modeles()} modèles, ${gl.info.memory.textures} images, ${gl.info.programs.length} programmes`,`${carte()}, ${gl.domElement.width} × ${gl.domElement.height}, ${cz.W?.here?.id??(RN.ile?'Montambre 2':'')} ${RN.ici?RN.R.nom:cz.quality===undefined?'':'image '+cz.quality}, réglage souple ${souple()}/8`,`chargement ${charge?charge.toFixed(1).replace('.',','):'?'} s, ${h|0} h ${String(h%1*60|0).padStart(2,'0')}`]};
 const image=(d,n)=>{
  if(tC&&!charge&&cz.mode!=='menu')charge=(n-tC)/1000;if(cz.mode!==mode0){if(mode0==='menu'||mode0==='')pireP=0;mode0=cz.mode}if(!document.hidden&&d<20000){D.push(d);if(D.length>90)D.shift();if(d>pire||n-tP>10000){pire=d;tP=n}if(charge&&d>pireP&&cz.mode!=='menu')pireP=d}
  if(mini&&n-vus>400){vus=n;mini.textContent=dit().join('\n')+'\nF9 : copier cette fiche'}};
 addEventListener('keydown',e=>{if(e.code==='F9'){e.preventDefault();const t='COMBAT ZONE · '+dit().join(' · '),fait=ok=>{if(mini){mini.textContent=ok?'Fiche copiée : colle-la dans un message (Ctrl + V).':t;vus=performance.now()+2500}},vieux=()=>{const a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.append(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch{}a.remove();return ok};window.CZ_FICHE=t;navigator.clipboard?.writeText?navigator.clipboard.writeText(t).then(()=>fait(true),()=>fait(vieux())):fait(vieux());return}
  if(e.code!=='F8')return;e.preventDefault();if(mini){mini.remove();mini=null}else document.body.append(mini=Object.assign(document.createElement('div'),{style:'position:fixed;left:14px;top:44%;z-index:30;font:500 12px/1.5 "Segoe UI",Arial,sans-serif;color:#fff;text-shadow:0 1px 2px #000;white-space:pre;pointer-events:none'}))},true);
 return{image,dit}}
/** o: what the game lends (jeu.js, end of start). */
export function branche(o){const{cz,W,CIEL,NEAR,sun,scene,camera,gl}=o;let R=null,t0=0,fin0=0;/* the island has its own picture maker; the small maps have theirs (g2.js): RN.R is the one in use, RN.ile says one stands on the island */const NV=()=>window.CZ_TEL?'telephone':cz.ultra?'ultra':'normal';
 /* the sky of the match (heure.js, AMBIANCES): drawn with its number, the same for all */let AM=null,AMg=null;const am=()=>{if(AMg!==CIEL2.graine){AMg=CIEL2.graine;AM=ambiance(AMg)}return AM},S=()=>(R?.t??0)-t0,heure=()=>M2V.fixe?.h??am().a(S()).h,temps=()=>M2V.fixe?.w??am().a(S()).w;CIEL2.s=S;CIEL2.cale=v=>{if(Math.abs(S()-v)>1.6)t0=(R?.t??0)-v};M2V.heure=heure;
 RN.camera=camera;RN.cible=()=>cz.composer?.renderTarget1;RN.fabrique=()=>{RN.regle();fin0=US.fin.value;R=RN.R=rendu({gl,scene,camera,sun,suit:NEAR,nat:W.nat,temps:W.temps,oeil:W.eye,niv:NV()});R.vif=true;R.moment=()=>moment(heure(),temps());return R};
 /** For the pictures of the tests: M2.va(hour, weather) stops the clock there; M2.va() lets it go. */
 M2V.va=(h,w)=>{M2V.fixe=h===undefined?null:{h,w:w||"clair"};R.regle(R.moment())};
 const entre=W.enter,ciel=CIEL.va,choisit=W.choose,touffes=W.grass,ici=v=>{RN.ici=RN.ile=v;/* the haze of the great map, and how far the eye goes there (rendu.js, suis) */AIR[23]=v?1:0;if(!v&&camera.far>2600){camera.far=2600;camera.updateProjectionMatrix()}R.G.visible=v;CIEL.dome.visible=!v;W.nat.group.visible=true;if(v){RN.R=R;R.monts();W.sea.visible=false}else{US.fin.value=fin0;RN.portee=1;CL.boite.value.w=0;sun.target.position.set(0,0,0);sun.target.updateMatrixWorld()}};
 W.enter=async(id,m)=>{if(id&&RN.ile)ici(false);const r=await entre(id,m);if(!id&&W.bati&&R)ici(true);return r};
 CIEL.va=async id=>{if(id||!R||!W.bati)return ciel(id);ici(true);scene.userData.dome=R.dome();R.taille();R.cadre();R.regle(R.moment())};
 W.choose=cam=>{choisit(cam);if(RN.ile){W.sea.visible=false;R.choisis(cam)}};/* what the options ask of the island: grass, how far the details go, finesse of the shadows (foule.js, rendu.js) */const regle=RN.regle=()=>{const o=cz.opt??{},n=(v,d)=>Number.isFinite(+v)?+v:d;CHOIX.herbe=Math.max(0,n(o.herbe,1));CHOIX.loin=Math.min(1.9,Math.max(.6,n(o.loin,1)));CHOIX.ombres=Math.min(2,Math.max(0,n(o.ombres,2)|0))};W.grass=(...a)=>{regle();return RN.ile?R.herbes():touffes(...a)};
 let der=0;const images=RN.apres,CO=compteur({cz,W,gl,heure:()=>RN.ile?heure():RN.ici?RN.R.E?.h??0:0,modeles:()=>ILE.charge.size,souple:()=>SO.n});
 /** The machine that does not follow is helped by small steps nobody sees: 0 as chosen, 8 at most. Each one: models a little lighter a little sooner (3 %), a few blades less (4 %), the great shadow less often; from the 6th on, the fine shadow one picture out of two. Only then « Netteté et vitesse » goes down (jeu.js). It climbs back as slowly. */
 const SO=RN.souple={n:0,max:8,encore:true},pose=n=>{SO.n=n;SO.encore=n<SO.max&&!SO.butee;const k=n/8,b=R&&R.nom!=='ultra'?1:0;if(R)R.FOULE.PORTEE.v=1-.24*k;DOSE.v=(b?.92:1)*(1-.32*k);HATE.v=1+1.5*k};
 let sT=0,sN=0,sP=0,bas=0,haut=0,repos=0,patience=8,monte=-1e9,f0=0;const suit=(d,n)=>{const o=cz.opt??{};if(!RN.ile||!o.auto||window.CZ_FIGE||cz.mode==='menu'||document.hidden||!document.hasFocus()){sT=sN=sP=bas=haut=0;if(SO.n&&!o.auto)pose(0);return}if(d>250)return;sT+=d;sN++;sP=Math.max(sP,d);if(sT<1000)return;const f=1000*sN/sT,vise=Math.min(60,o.ipsMax>0?o.ipsMax:60),regulier=sP<1300/f;sT=sN=sP=0;SO.ips=f;if(repos>0){repos--;return}
  if(f<vise*.96){haut=0;if(++bas<3||SO.n>=SO.max||SO.butee)return;bas=0;if(!SO.n)f0=f;/* a screen that shows 50 pictures a second and no more: nothing to gain, the beauty comes back */if(SO.n===4&&f<f0*1.03&&regulier){SO.butee=true;pose(0);return}if(n-monte<9000)patience=Math.min(120,patience*2);pose(SO.n+1);repos=1}
  else{bas=0;if(!SO.n||f<vise*.985){haut=0;return}if(++haut<patience)return;haut=0;monte=n;pose(SO.n-1);repos=1}};SO.pose=pose;
 RN.apres=()=>{images();if(RN.ile)RN.portee=portee(R.E)*(1-.7*RN.brume);const n=performance.now(),d=n-der;der=n;/* the quality chosen in the options */if(RN.ile){const v=NV();if(v!==R.nom||!SO.mis){SO.mis=true;R.niveau(v);pose(SO.n)}}
  if(!document.hidden&&d<20000)suit(d,n);CO.image(d,n)};M2V.fiche=CO.dit;M2V.pret=true}
