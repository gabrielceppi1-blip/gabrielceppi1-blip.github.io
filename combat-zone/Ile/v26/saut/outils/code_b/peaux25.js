// The surfaces of 2.5 in one table. Each part gives its skin here, and material() of monde.js asks once for each pair (surface, use): nobody else hooks it.
import {mur2} from './murs2.js';
import {vitre} from './vitres.js';
import {peau as peauIndustrie} from './industrie.js';
import {peauDecor} from './decors2.js';
import {peauAuto} from './autos2.js';
import {matiereMag} from './magasin2.js';
/** What shows where the plaster has fallen: brick for these houses, rough stone for all the others. */
const EN_BRIQUE=/^maison_(val_(03|05|14|17|19)|cab_11|epi|ver|vil)/;
/** Two houses in the same plaster share their skin only if the same wall is under it: for the key of material(). */
export const surBrique=(n,a)=>n.startsWith('kit_crepi')&&EN_BRIQUE.test(a);
/** n: the surface, kind: its use (air, in, meuble, hall…), a: the object that wears it. c: {base, A, VW, FR, lumT, temps, neige}. Gives null for the surfaces of the game before 2.5. */
export function peau(n,kind,a,c){
 if(n==='kit_vitre')return vitre();
 const copie=()=>c.base[n].clone();
 if(n.startsWith('dec_'))return peauDecor(copie(),n);
 if(n.startsWith('ind_'))return peauIndustrie(copie(),n,c.neige);
 if(n.startsWith('Auto2'))return peauAuto(copie(),{VW:c.VW,FR:c.FR});
 if(n.startsWith('mag_'))return matiereMag(c.base[n],n,kind,a,{lum:c.lumT[a],asset:c.A[a],temps:c.temps});
 // the walls of the kit: outside, and everywhere in the places that are open to the sky; inside a house the light of the room goes first
 if(n.startsWith('kit_')&&!n.startsWith('kit_enseigne')&&(kind==='air'||c.A[a]?.decor)){const fond=surBrique(n,a)?'kit_brique':'kit_moellon';return mur2(copie(),n,{fond:n.includes('crepi')?c.base[fond]??null:null,fondNom:fond,chute:.5})}
 return null}
