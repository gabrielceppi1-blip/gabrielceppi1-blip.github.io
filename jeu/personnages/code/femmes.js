// The outfits of the woman, beside those of the man: in the page « Opérateurs », in the shop and in the menus.
import {ELLES} from './femme.js';
import {TEINTES,REF} from './heros.js';
import {TENUES} from './vitrine.js';
import {EUROS} from './persos.js';
/* how bright her cloths are, how much of their own drawing stays under a pattern */Object.assign(REF,{femme:[14,.34],banquise:[50,.4],eclipse:[7,.4]});
/** One man, one woman: Louve stands with the first three, who belong to everybody. */
const suite=Object.entries(TENUES).filter(([k])=>!ELLES[k]);for(const[k]of suite)delete TENUES[k];
const met=([k,e])=>{TEINTES[k]={g:e.g,c:[1,1,1],s:1};TENUES[k]={t:e.t,f:e.f,g:e.g,c:[1,1,1],r:e.r,p:0};if(e.e)EUROS[k]=e.e},L=Object.entries(ELLES);
for(const[k,o]of suite.slice(0,3))TENUES[k]=o;met(L[0]);for(const e of L.slice(1))met(e);for(const[k,o]of suite.slice(3))TENUES[k]=o;
