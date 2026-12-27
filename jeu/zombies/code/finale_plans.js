// The great ending, on paper: how long each shot lasts, what is said and when. The sound of the film (sons/monte_film.py) is laid on the same figures.
/** [name of the shot, seconds]. */
export const PLANS=[['silence',6.5],['routes',6.5],['roues',6],['helicos',3.5],['ciel',7],['terre',5],['elite',6],['horde',4.5],['bombes',12],['base',12],['geant',7.5],['rampe',4.6],['marche',4],['main',5.4],['soleil',5],['fin',8]];
const K='Commandant Keravel',H='Héron Un',C='Chef de groupe',R='Rapace Un',S='Soldat';
/** id of the voice: who, what, how long. */
export const MOTS={gf_1:[K,'À toutes les unités, ici Sémaphore. Il a tenu cent manches.',5.26],gf_1n:[K,'À toutes les unités, ici Sémaphore. Ils ont tenu cent manches.',4.99],gf_2:[K,'Maintenant, c’est notre tour.',2.41],gf_3:[S,'Colonne nord, on arrive !',2],gf_4:[S,'Colonne est, plein gaz !',2.71],gf_5:[H,'Largage ! Largage ! Ils sautent !',3.22],gf_6:[C,'Boucliers en ligne ! Personne ne passe !',2.82],gf_7:[R,'Sémaphore, ici Rapace. Cibles en vue. Bombes larguées.',5.07],gf_8:[R,'Plus rien ne bouge en bas.',1.6],gf_9:[K,'Montez-moi cette base avant que le soleil soit haut.',3.21],gf_10:[C,'Allez, allez ! Les sacs de sable par ici !',2.97],gf_11:[H,'Dégagez le terrain. Le commandant se pose.',2.95],gf_12:[C,'Garde à vous !',1.65],gf_13:[K,'Alors c’est toi, la voix au bout du fil.',2.71],gf_14:['Toi','On devait se serrer la main.',1.41],gf_15:[K,'Je tiens toujours mes promesses.',1.85],gf_16:[K,'À toutes les unités… C’est fini. On a gagné.',3.57]};
/** Shot: [[voice, seconds after its start]]. */
export const DIT={silence:[['gf_1',1.0]],routes:[['gf_2',.15],['gf_3',3.2]],roues:[['gf_4',.7]],ciel:[['gf_5',.6]],elite:[['gf_6',.3]],bombes:[['gf_7',.2],['gf_8',9.6]],base:[['gf_9',.6],['gf_10',6.2]],geant:[['gf_11',.7]],rampe:[['gf_12',.5]],main:[['gf_13',.35],['gf_14',3.25]],soleil:[['gf_15',.1],['gf_16',2.2]]};
/** When the shot starts in the film. */
export const DEBUT={};{let t=0;for(const[n,d]of PLANS){DEBUT[n]=t;t+=d}DEBUT.total=t}
// ---------- Its own chance: the same film for all the players, and again the same when a recording is taken up after a stop ----------
let graine=7;export const semer=n=>{graine=n|0},rnd=()=>{graine=graine+0x6D2B79F5|0;let t=Math.imul(graine^graine>>>15,1|graine);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
