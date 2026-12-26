// The three characters in the page « Opérateurs », in the shop and on the menus: after the soldiers and the women.
import {PERSOS25} from './skins25.js';
import {TEINTES,REF} from './heros.js';
import {TENUES} from './vitrine.js';
import {EUROS} from './persos.js';
import {REMPLACE} from './corps25.js';
import * as T from 'three';
import {made} from './camos.js';
import {bytes} from './monde.js';
/** The sleeves of the player in the first person: a square of the cloth of each skin, read when he is worn. v: how light, be: how many times on the sleeve, gant: shade of the glove. */
const BRAS={braise2_h:[1.15,4.5,[.62,.40,.34]],braise2_f:[1.05,4.5,[.62,.40,.34]],croc_h:[2.3,5.5,[.42,.62,.34]],croc_f:[1.9,5.5,[.34,.60,.56]],ermite_h:[1.2,3,[.72,.52,.36]],ermite_f:[1.25,3,[.72,.52,.36]]};
/* a plain dark cloth until the picture is read, never black */const tissu=g=>{const v=document.createElement('canvas');v.width=v.height=256;const x=v.getContext('2d');x.fillStyle='#5a4a38';x.fillRect(0,0,256,256);const t=new T.CanvasTexture(v);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.MirroredRepeatWrapping;t.anisotropy=4;createImageBitmap(new Blob([bytes(`bras_${g}.webp`)],{type:'image/webp'})).then(i=>{x.drawImage(i,0,0,256,256);t.needsUpdate=true;i.close()}).catch(()=>{});return t};
for(const g in BRAS)if(window.FICHIERS?.[`bras_${g}.webp`]){let t;Object.defineProperty(made,'~'+g,{get:()=>t??=tissu(g),enumerable:false})}
if(window.FICHIERS?.['heros_garde_sable.json'])REMPLACE.soldat2='garde_sable';
if(window.FICHIERS?.['perso_skins25.json'])for(const k in PERSOS25){const{g,t,f,r,e}=PERSOS25[k];TEINTES[k]={g,c:[1,1,1],s:1};if(window.FICHIERS[`bras_${g}.webp`]){const[v,be,gant]=BRAS[g];TEINTES[k].bras={e:1,bras:'~'+g,be,v,gant}};TENUES[k]={t,f,g,c:[1,1,1],r,p:0};EUROS[k]=e;REF[g]=[14,.5]}
