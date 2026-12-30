// What one bullet takes, in the Battle Royale: the player (jeu.js), the bots (ia.js) and the tables (essai_degats.mjs) read it here.
// The rule: 100 of life and 150 of plates; every bullet in the chest, an automatic weapon takes 0.60 to 0.80 s, a bolt rifle two bullets in the body or one in the head, a pump two shells at close range.
import {PAR} from './armes_neuves.js';
export const DAMAGE={'M4A1':20,'AK-47':25,'M2010':135,'M9':22,'Desert Eagle':45,'Magnum 357':66,'Vector':14,'M870':16,'M249':18,'MP5':17,'UMP45':24,'L96A1':125,'SCAR-L':23,'AUG A3':20,'M1014':10,'Minigun':15,'MGL':90,'RPG':160,...PAR('degats')};
/** The head counts more. The rest of the body: POIDS (touche.js), 0.95 for the arms down to 0.80 for the feet. */
export const tete=a=>a.shot?1.4:1.6;
/** What the level of a weapon adds: grey, green, blue, orange, gold. */
export const POUVOIR=[1,1.04,1.08,1.12,1.2];
/** What is left of a bullet at d metres: full up close, then a little less each metre. */
export const portee=(a,d)=>{const r=a.range??1,near=(a.shot?8:a.cal==='9'?18:a.hand2||a.loin?200:38)*r,long=(a.shot?22:a.cal==='9'?55:160)*r;return 1-Math.min(a.shot?.88:a.cal==='9'?.6:.45,Math.max(0,(d-near)/long))};
/** One bullet (one pellet) of the player on somebody of flesh, before the plates and the level. */
export const balle=(a,d,head,poids=1)=>a.hand2&&head?9999:DAMAGE[a.n]*(head?tete(a):poids)*portee(a,d)*(a.shot||a.hand2?1:JOUEUR);
/** The player's bullets take more than those of the bots (30 Dec, « 3 or 4 bullets less »): 10 instead of 13 with an M4A1 on full plates. Pumps and bolt rifles already kill in two. */
const JOUEUR=1.35;
/** Bots among themselves: their fights last as long as before the tables of the 30th of December. */
export const ENTRE=1.3;
