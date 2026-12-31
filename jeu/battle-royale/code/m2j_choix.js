// The choice between the two maps of the Battle Royale, shown while MONTAMBRE 2 may be seen (m2j_base.js). The menu handles the click (data-ile): alone, the page comes back on the other map; in a room, the host takes everybody along (reseau.js, ile).
import {CHOIX,M2} from './m2j_base.js';
/** ligne: how the menu writes a row of words (affiche.js); hote: false when somebody else chooses. */
export const cartes2=(ligne,hote=true)=>!CHOIX?'':`<div class="m2c"><small>${hote?'La map':'La map, choisie par l’hôte'}</small>${ligne([['Montambre','data-ile="2"',{ici:!M2}],['Montambre 2','data-ile="3"',{ici:M2}]])}</div>`;
export const STYLE2=CHOIX?'#menu .m2c{margin:0 0 6u}#menu .m2c small{display:block;font:600 22u/1.2 Affiche;color:#dccbd2}#menu .m2c .a-ligne{margin:4u 0 10u!important}':'';
