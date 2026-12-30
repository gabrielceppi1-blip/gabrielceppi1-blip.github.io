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
export const PREMIER=18,TIRAGE=(k,f)=>NEUVES.flatMap((q,i)=>enService(q.arme.n)&&(!f||f(q))?Array(q[k]??1).fill(PREMIER+i):[]);
/** THE ONLY LIST of the weapons in service (30 December): loot, chests, bots, shops, arsenal, classes. To bring one back: its name here, and its line out of VOISINE. The three last ones: quests, zombies and shop only. */
export const ARMES_BR=new Set(['M4A1','AK-47','SCAR-L','AUG A3', 'MP5','Vector','UMP45', 'M870','M1014','Saiga-12', 'M249','PKM','RPK-74M', 'SVD','M14','VSS Vintorez', 'M2010','L96A1','VKS', 'M9','M1911','Desert Eagle','Magnum 357', 'Minigun','MGL','RPG']);
/** Out of service (their models stay): the one that takes their place in the classes a player has saved. */
export const VOISINE={FAMAS:'AUG A3',HK416:'M4A1',G36C:'M4A1','FN FAL':'SCAR-L',M16A4:'M4A1','AK-12':'AK-47','AKS-74U':'AK-47',MP9:'Vector','Scorpion EVO':'MP5',Thompson:'UMP45',KS7:'M870','SPAS-12':'M1014',M60:'PKM',MG42:'M249',Ballista:'L96A1','Glock 19':'M9','CZ 75 Auto':'M9','Five-seveN':'M9',USP45:'M1911'};
export const enService=n=>ARMES_BR.has(n);
/** The families of the ARSENAL page, in order. */
export const FAMILLES=[['assaut','Fusils d’assaut'],['pm','Mitraillettes'],['pompe','Fusils à pompe'],['precision','Précision'],['lourde','Mitrailleuses'],['poing','Armes de poing']];
