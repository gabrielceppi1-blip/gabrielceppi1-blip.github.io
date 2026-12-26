// The new picture lent to the great map of MONTAMBRE 2: who makes it, when it is there, what time it is. Nothing here when the page is on another map (RN.on false).
import * as T from 'three';
import {RN,rendu} from './rendu.js';
import {moment} from './temps.js';
import {tirage,portee} from './heure.js';
import {CIEL2} from './m2j_base.js';
import {CL} from './clarte.js';
import {US} from './murs.js';
import {ILE} from './ile_m2.js';
/** A whole day in this many seconds. */
export const JOUR=720;
export const M2V=globalThis.window?window.M2={RN,ILE,CIEL2,moment,get R(){return RN.R},fixe:null}:{};
/** o: what the game lends (jeu.js, end of start). */
export function branche(o){const{cz,W,CIEL,NEAR,sun,scene,camera,gl}=o;let R=null,t0=0,fin0=0;/* the island has its own picture maker; the small maps have theirs (g2.js): RN.R is the one in use, RN.ile says one stands on the island */const NV=()=>window.CZ_TEL?'telephone':cz.ultra?'ultra':'normal';
 const h0=()=>7.5+(CIEL2.graine>>>4)%1000/1000*8.5,S=()=>(R?.t??0)-t0,heure=()=>M2V.fixe?.h??(h0()+S()*24/JOUR)%24,temps=()=>{const t=Math.max(0,S());return M2V.fixe?.w??tirage(CIEL2.graine+Math.floor(t/900),{duree:900}).a(t%900).w};CIEL2.s=S;CIEL2.cale=v=>{if(Math.abs(S()-v)>1.6)t0=(R?.t??0)-v};M2V.heure=heure;
 RN.camera=camera;RN.cible=()=>cz.composer?.renderTarget1;RN.fabrique=()=>{fin0=US.fin.value;R=RN.R=rendu({gl,scene,camera,sun,suit:NEAR,nat:W.nat,temps:W.temps,oeil:W.eye,niv:NV()});R.vif=true;R.moment=()=>moment(heure(),temps());return R};
 /** For the pictures of the tests: M2.va(hour, weather) stops the clock there; M2.va() lets it go. */
 M2V.va=(h,w)=>{M2V.fixe=h===undefined?null:{h,w:w||"clair"};R.regle(R.moment())};
 const entre=W.enter,ciel=CIEL.va,choisit=W.choose,touffes=W.grass,ici=v=>{RN.ici=RN.ile=v;R.G.visible=v;CIEL.dome.visible=!v;W.nat.group.visible=true;if(v){RN.R=R;R.monts();W.sea.visible=false}else{US.fin.value=fin0;RN.portee=1;CL.boite.value.w=0;sun.target.position.set(0,0,0);sun.target.updateMatrixWorld()}};
 W.enter=async(id,m)=>{if(id&&RN.ile)ici(false);const r=await entre(id,m);if(!id&&W.bati&&R)ici(true);return r};
 CIEL.va=async id=>{if(id||!R||!W.bati)return ciel(id);ici(true);scene.userData.dome=R.dome();R.taille();R.cadre();R.regle(R.moment())};
 W.choose=cam=>{choisit(cam);if(RN.ile){W.sea.visible=false;R.choisis(cam)}};W.grass=(...a)=>RN.ile?R.herbes():touffes(...a);
 let der=0,vus=0,mini=null,D=[];const images=RN.apres;RN.apres=()=>{images();if(RN.ile)RN.portee=portee(R.E);const n=performance.now(),d=n-der;der=n;/* the quality chosen in the options */if(RN.ile){const v=NV();if(v!==R.nom)R.niveau(v)}
  if(!mini)return;D.push(d);if(D.length>90)D.shift();if(n-vus>400){vus=n;const h=RN.ile?heure():RN.ici?RN.R.E.h??0:0;mini.textContent=`${Math.round(1000*D.length/D.reduce((a,b)=>a+b,0))} images/s, pire ${Math.round(Math.max(...D))} ms, ${RN.ici?RN.R.nom:''}\n${gl.info.render.calls} dessins, ${ILE.charge.size} modèles, ${gl.info.memory.textures} images\n${h|0} h ${String(h%1*60|0).padStart(2,'0')}`}};
 addEventListener('keydown',e=>{if(e.code!=='F8')return;e.preventDefault();if(mini){mini.remove();mini=null}else document.body.append(mini=Object.assign(document.createElement('div'),{style:'position:fixed;left:14px;top:44%;z-index:30;font:500 12px/1.5 "Segoe UI",Arial,sans-serif;color:#fff;text-shadow:0 1px 2px #000;white-space:pre;pointer-events:none'}))},true);M2V.pret=true}
