// The new picture (rendu.js) on the small maps, as they are: walls, floors, objects and country around stay where they stand; the light, the sky, the hour, the rain, the grass and the shadows are the new ones. One recipe for all; what a map asks for of its own is one line of LIEUX (lieux_g2.js). Address: …/#g2 ; the menus and the rules are those of the game.
import * as T from 'three';
import {RN,rendu} from './rendu.js';
import {moment,ciel as cielDe} from './temps.js';
import {G2} from './numero.js';
import {airDe} from './lieux_esc.js';
export {G2};
import {portee} from './heure.js';
import {AIR} from './air.js';
import {CL} from './clarte.js';
import {habille} from './air.js';
import {poids} from './foule.js';
import * as VIT from './vitres.js';
import {VIE} from './decors2.js';
import {recette,lampes,ESCMOUCHE} from './lieux_g2.js';
/** o: what the game lends (jeu.js, end of start). */
export async function brancheMulti(o){const{cz,W,CIEL,NEAR,sun,scene,camera,gl}=o;let R=null,L=null,sauve=null,vuP=0;
 const noir=()=>{const t=new T.DataTexture(new Uint8Array([255,0,0,255]),1,1);t.needsUpdate=true;return{value:t}},uni=noir(),pas={value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))};
 /** When the sun is low, whoever stands in the shade must still be seen: the sky gives more. */
 const lisse=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},clairs=e=>{e.amb*=1+.38*(1-e.nuit)*(1-lisse(.22,.60,e.cap[1]))+.34*e.nuit;/* at night a man on dark asphalt was a shadow on a shadow */const x=1+.16*e.nuit;e.expo*=x;if(e.film)e.film.expo*=x;return e};G2.clairs=clairs;
 /** Heavy maps show their finest shapes from a little closer. */
 const detail=()=>{const k=L?.r.detail;if(!k)return;const d={...W.detail};for(const n of['near','big','inner','tree','prop'])d[n]*=k;W.detail=d};
 /** A new match, or the same map again: the sky of its number. */
 const sorte=()=>{const r=L.r,n=G2.prend();const c=r.ciel?r.ciel(n):cielDe(n,{duree:600});G2.ciel=c;G2.t0=R.t;R.moment=t=>clairs(c.a(Math.max(0,t-G2.t0)));R.regle(R.moment(R.t));RN.portee=portee(R.E);cz.G2=G2};
 /** The shadows of what stands still, as shapes of their own that are only cast in the great shadow: what one sees may then be chosen for the eye alone. */
 const ombres=L=>{const o=new T.Group;o.name='ombres';/* in the picture itself they are never drawn: a plain matter, so that no program is made for nothing */const NUES=new Map,nue=m=>{let q=NUES.get(m);if(!q)NUES.set(m,q=new T.MeshBasicMaterial({map:m.map??null,alphaTest:m.alphaTest??0,side:m.side,shadowSide:m.shadowSide}));return q};const met=(geo,mat,n,arr,prof)=>{const m=new T.InstancedMesh(geo,Array.isArray(mat)?mat.map(nue):nue(mat),n);if(prof)m.customDepthMaterial=prof;m.instanceMatrix=arr;m.frustumCulled=false;m.castShadow=true;m.count=0;m.matrixAutoUpdate=false;m.userData.ombre=1;m.onBeforeRender=()=>{m.count=0};m.onBeforeShadow=(g,o_,c,s)=>{m.count=s===sun.shadow.camera?n:0};m.onAfterShadow=()=>{m.count=0};o.add(m)};
  for(const k of W.kinds){let im=null,S=0;for(let i=0;i<k.count;i++)S=Math.max(S,k.s[i]);/* what is smaller than a hand's breadth casts nothing one could see; a car is a silhouette */const petit=k.r*S<.3,ici=k.layers.filter(l=>l.ms.some(m=>m.castShadow)),mieux=k.auto&&k.has.far?[k.has.far]:ici;for(const l of mieux)for(const m of l.ms){if(l===k.has.far&&k.auto?/glass|vitre/i.test(m.material.name):!m.castShadow)continue;if(petit)continue;im??=new T.InstancedBufferAttribute(k.mats,16);met(m.geometry,m.material,k.count,im,m.customDepthMaterial)}for(const l of ici)for(const m of l.ms)m.castShadow=false}
  const seul=new T.Matrix4;W.extra.updateMatrixWorld(true);W.extra.traverse(m=>{if(!m.isMesh||!m.castShadow||m.userData.vif||m.isSkinnedMesh)return;for(let p=m;p;p=p.parent)if(p.userData.vif||!p.visible)return;m.castShadow=false;if(m.isInstancedMesh){met(m.geometry,m.material,m.count,m.instanceMatrix,m.customDepthMaterial);return}seul.copy(m.matrixWorld);met(m.geometry,m.material,1,new T.InstancedBufferAttribute(new Float32Array(seul.elements),16),m.customDepthMaterial)});o.visible=false;return o};
 const monte=m=>{const K=m.K,r=recette(K);if(!r)return false;R??=RN.R=rendu({gl,scene,camera,sun,suit:NEAR,nat:W.nat,temps:W.temps,oeil:W.eye,niv:cz.ultra?'ultra':'normal'});
  sauve={air:AIR.slice(),hum:W.nat.humide.value,ombre:sun.shadow.mapSize.x,vit:VIT.VU?.nuit?.value,lampes:VIE.lampes.value};
  for(const c of W.chunks)c.traverse(q=>{q.userData.terre=1});for(const k of W.kinds)if(k.tree)for(const l of k.layers)for(const q of l.ms)q.userData.arbre=1;
  scene.traverse(habille);const O=ombres();const siens=new Set([W.extra,...W.chunks]);for(const k of W.kinds)for(const l of k.layers)for(const q of l.ms)siens.add(q);
  const demi=Math.min(110,m.half+(r.marge??26));L={r,O,garde:true,force:r.force??[.74,1.3],grand:v=>{O.visible=v},siens,tout:()=>W.everything(),uSol:W.uSol,uOmbre:uni,uHaut:W.uHaut,pas,eau:-1e3,solh:(x,z)=>W.terrain(x,z),lampes:[],points:r.lampes===false?[]:lampes(m,W),boite:[0,0,demi*2+30],ombre:demi*1.18,dome:()=>{scene.userData.dome=R.dome()}};
  R.moment=()=>moment(12.4,'clair');R.monte(L);R.G.add(O);CIEL.dome.visible=false;detail();return true};
 /* ---------- two against two: the light of the place is cooked for its hour: only the sky is new ---------- */
 let esc=null;const monteEsc=m=>{const K=m.K,q=ESCMOUCHE[K.id];if(!q)return;R??=RN.R=rendu({gl,scene,camera,sun,suit:NEAR,nat:W.nat,temps:W.temps,oeil:W.eye,niv:cz.ultra?'ultra':'normal'});const a=airDe(K),l=Math.hypot(...a.cap),e=moment(q.h,q.w);Object.assign(e,{cap:a.cap.map(v=>v/l),bru:a.brume,cha:a.chaud??e.cha,...q.plus});const d=R.seul(e);esc={e};CIEL.dome.visible=false;scene.userData.dome=d};
 const quitte=()=>{if(esc){esc=null;R.seul(null);CIEL.dome.visible=true;scene.userData.dome=CIEL.dome}if(!L)return;const O=L.O;R.G.remove(O);O.traverse(q=>q.dispose?.());R.quitte();L=null;RN.ici=false;RN.portee=1;CIEL.dome.visible=true;scene.userData.dome=CIEL.dome;AIR.set(sauve.air);W.nat.humide.value=sauve.hum;if(VIT.VU?.nuit)VIT.VU.nuit.value=sauve.vit;VIE.lampes.value=sauve.lampes;for(const s of[sun.shadow]){s.mapSize.set(sauve.ombre,sauve.ombre);s.map?.dispose();s.map=null;s.needsUpdate=true}NEAR&&(NEAR.l.shadow.autoUpdate=true)};
 /* ---------- the game goes from map to map as before ---------- */
 const entre=W.enter,va=CIEL.va,choisit=W.choose,touffes=W.grass;
 W.enter=async(id,m)=>{const la=W.here;if(la&&(la.id??null)!==(id??null))quitte();const r=await entre(id,m);if(r&&!L&&!m){const t=performance.now();try{if(monte(r)){RN.ici=true;G2.cout=[Math.round(performance.now()-t)]}}catch(e){console.error('g2 '+(e.stack||e));try{quitte()}catch{}RN.ici=false}}return r};
 CIEL.va=async id=>{if(!RN.ici){const r=await va(id);if(W.here?.K.esc&&W.here.id===id)try{monteEsc(W.here)}catch(e){console.error('g2 '+(e.stack||e))}return r}const t=performance.now();CIEL.dome.visible=false;R.taille();R.mesure();G2.cout.push(Math.round(performance.now()-t))};
 W.choose=cam=>{choisit(cam);if(RN.ici)R.choisis(cam)};
 W.grass=(...a)=>{if(!RN.ici)return touffes(...a);const n=cz.ultra?'ultra':'normal';if(n!==R.nom)R.niveau(n);else R.herbes();detail()};
 let debut=false;{const b=cz.BR.begin;cz.BR.begin=(...a)=>{debut=true;return b(...a)}}
 const image=RN.image,VRAI=gl.render,vrai=f=>(...a)=>{/* behind the loading screen the game draws once with a brush that does nothing (pret, jeu.js): the sky and its light must be painted for true, else the shade is black */const g=gl.render;gl.render=VRAI;try{return f(...a)}finally{gl.render=g}};RN.image=vrai((dt,cam)=>{if(esc){R.derive(dt,esc.e);return}if(!RN.ici)return;if(debut){/* a match begins: until then it was noon, for the picture of the map */debut=false;sorte()}image.call(RN,dt,cam);const n=R.t;if(n-vuP>.4||n<vuP){vuP=n;RN.portee=portee(R.E);/* a friend who came in the middle: the clock of the match says how long the sky has gone on */const V=cz.BR.AM?.V;if(V?.on&&V.guest&&V.phase==='jeu'&&/^(mme|melee|h24|conf)$/.test(V.mode))G2.cale((V.mode==='melee'?480:600)-V.t)}});
 if(W.here){const h=W.here;if(monte(h)){RN.ici=true;G2.cout=[0];await CIEL.va(h.id)}}
 G2.pret=true}
export const OUTILS=globalThis.window?window.G2_={G2,poids,RN,get R(){return RN.R},moment,CL,AIR,VIT}:{};
