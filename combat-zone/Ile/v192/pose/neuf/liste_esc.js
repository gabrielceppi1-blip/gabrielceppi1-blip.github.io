// The eight places of two against two: their lines in the list of the maps. x to the east, y to the north; the edge, the starts and the flag come from the sheet of each place (plus_esc_<id>.json) when one goes there.
const mou=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t)};
/** The ground of the game sinks under the place (3.2 m), stays m metres under or over its main floor as far as the ground of the builder goes (west, east, south, north), then becomes the hills again over w metres. */
const creux=(X0,X1,Y0,Y1,w,m=-3.2)=>(x,y,h,d)=>{const g=1.8+(m+3.2)*mou((d-1.5)/4);return g+(h-g)*mou(Math.max(X0-x,x-X1,Y0-y,y-Y1)/w)};
/** nu: nothing of the game round it (no hill, no tree): the place brings all that one sees. y0: how high its main floor stands in the world. bruits: see lieux_esc.js. */
export const ESC=[
 {id:'cloitre',t:'Le Cloître',s:'Forêt de Valsonne · 7 h 20, après la pluie',lim:[[-18.5,-12.5],[18.5,-12.5],[18.5,12],[-18.5,12]],A:[-16.2,-1],B:[16.2,-1],autour:'foret',recul:20,ceinture:[['sapin',220],['arbre_b',44]],sol:creux(-45,45,-41,41,13)},
 {id:'rotonde',t:'La Rotonde',s:'Dépôt de Valmont · 20 h 50, fin août',lim:[[-19,-12],[19,-12],[19,13],[-19,13]],A:[-17.4,-3],B:[17.4,-3],autour:'champs',recul:27,ceinture:[['arbre_a',44],['arbre_b',34],['sapin',24]],sol:creux(-66,66,-92,33,16,-.6)},
 {id:'serre',t:'La Grande Serre',s:'Jardin botanique de Clairval · 11 h 10, ciel blanc',lim:[[-18.5,-11.5],[18.5,-11.5],[18.5,12],[-18.5,12]],A:[-16.4,2],B:[16.4,2],autour:'foret',recul:24,ceinture:[['arbre_a',70],['arbre_b',60],['sapin',50]],sol:creux(-58,58,-58,38,14,-2.3)},
 {id:'toits',t:'Toits Blancs',s:'Vieille ville d’Ormont · 17 h 10, il neige',lim:[[-18.5,-11],[18.5,-11],[18.5,11.5],[-18.5,11.5]],A:[-16.3,-4],B:[16.3,-4],nu:1,y0:15.6,tombe:'Tu es tombé du toit',sol:()=>.6},
 {id:'chai',t:'Le Chai',s:'Domaine de Combe-Rousse · 17 h 40, fin des vendanges',lim:[[-18.5,-12],[18.5,-12],[18.5,12],[-18.5,12]],A:[-16.2,1.5],B:[16.2,1.5],autour:'champs',recul:27,ceinture:[['arbre_a',44],['arbre_b',30],['sapin',30],['botte_ronde',14]],sol:creux(-49,49,-42,45,15)},
 {id:'train',t:'Le Rapide de 22 h 10',s:'Ligne des Hautes-Combes · 6 h 20, la nuit s’en va',lim:[[-24.5,-6],[24.5,-6],[24.5,6],[-24.5,6]],A:[-22,-.2],B:[22,-.2],nu:1,tombe:'Tu es tombé du train',sol:()=>.8},
 {id:'palace',t:'Lendemain de Bal',s:'Grand Hôtel des Embruns · 9 h 10, matin d’hiver',lim:[[-18.5,-12],[18.5,-12],[18.5,12],[-18.5,12]],A:[-16.2,3],B:[16.2,3],nu:1,eauLa:1,sol:(x,y,h,d)=>d<16?1.2:-6},
 {id:'theatre',t:'Dernier Acte',s:'Théâtre de Sainte-Orle · 23 h 40, soir de fête',lim:[[-18.5,-12.5],[18.5,-12.5],[18.5,12],[-18.5,12]],A:[-16.4,-2.5],B:[16.4,-2.5],nu:1,sol:()=>1.2}
].map(k=>({mini:0,esc:1,n:4,bord:'rien',terre:.3,plat:1,o:'',semis:[],drapeau:[0,0,0],...k,...k.nu?{autour:'ville',ceinture:[]}:{}}));
