// The weapons of version 1.9, one list for each workshop. One entry says everything about a weapon; the rest of the game reads it from here.
// {fam, arme: line of ARMS (fusils.js), degats, texte: [kind, words], recharge: line of FICHE, main: line of MAIN (recharges.js), cartouches: lines of CART, pieces: lines of PARTS, optiques: lines of OPT (fusils.js), butin: how often on the ground, bots: how often with a bot}
import {L as A} from './neuves_a.js';
import {L as B} from './neuves_b.js';
import {L as C} from './neuves_c.js';
import {L as D26} from './neuves_d.js';
export const NEUVES=[...A,...B,...C,...D26];
/** The same line of every new weapon, by name. */
export const PAR=k=>Object.fromEntries(NEUVES.filter(q=>q[k]!==undefined).map(q=>[q.arme.n,q[k]]));
/** Everything of one kind they bring together. */
export const TOUT=k=>Object.assign({},...NEUVES.map(q=>q[k]??{}));
/** Their numbers in ARMS, as often as their weight says. PREMIER: how many weapons come before them. */
export const PREMIER=18,TIRAGE=(k,f)=>NEUVES.flatMap((q,i)=>!f||f(q)?Array(q[k]??1).fill(PREMIER+i):[]);
/** The families of the ARSENAL page, in order. */
export const FAMILLES=[['assaut','Fusils d’assaut'],['pm','Mitraillettes'],['pompe','Fusils à pompe'],['precision','Précision'],['lourde','Mitrailleuses'],['poing','Armes de poing']];
