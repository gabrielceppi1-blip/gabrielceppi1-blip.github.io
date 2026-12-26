// The second great ending, on paper: how long each shot lasts, what is said and when. The sound of the film is laid on the same figures.
import {rnd,semer} from './finale_plans.js';
import {MOTS2} from './finale2_mots.js';
export {rnd,semer};
/** [name of the shot, seconds]. */
export const PLANS=[['silence',3],['encercle',5],['phares',3.5],['percee',4.5],['debout',6.5],['chars',3.5],['armee',7.5],['essaim',6],['cordes',2.5],['ciel',2.5],['colosse',6.5],['feu',5.5],['rapaces',8],['calme',4],['base',2.5],['geant',5],['rampe',2.5],['marche',3],['main',5.5],['depart',4],['retour',6],['poursuite',9],['prise',6],['ordre',5],['bombe',4],['eclair',2],['champignon',7.5],['onde',6],['escorte',5],['fin',6.5]];
/** id of the voice: who, what, how long. */
export const MOTS=MOTS2;
/** Shot: [[voice, seconds after its start]]. Few words: one short line in a shot, sixteen in all. A line whose id has a brother with « n » is said that way when there are several players. */
export const DIT={encercle:[['g2_1',2.65]],phares:[['g2_2',1.2]],debout:[['g2_5',.5]],essaim:[['g2_7',.6]],feu:[['g2_13',.1],['g2_15',3.6]],rampe:[['g2_18',.3]],main:[['g2_21',2.7]],depart:[['g2_22',.1]],retour:[['g2_26',1.6]],poursuite:[['g2_27',.3]],prise:[['g2_29',2.2]],ordre:[['g2_30',.8]],bombe:[['g2_31',.7]],onde:[['g2_32',.2]],escorte:[['g2_33',.2]]};
/** When the shot starts in the film. */
export const DEBUT={};{let t=0;for(const[n,d]of PLANS){DEBUT[n]=t;t+=d}DEBUT.total=t}
