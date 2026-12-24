// The eight places of two against two: their lines in the list of the maps. x to the east, y to the north; the edge, the starts and the flag come from the sheet of each place (plus_esc_<id>.json) when one goes there.
const mou=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t)};
/** The ground of the game sinks under the place, which brings its own, and comes back beyond (a, b: from where to where, in metres from the edge). */
const creux=(a,b,bas=-3.2)=>(x,y,h,d)=>d<a?5+bas:5+bas+(h-5-bas)*mou((d-a)/(b-a));
/** nu: nothing of the game round it (no hill, no tree): the place brings all that one sees. y0: how high its main floor stands in the world. bruits: see lieux_esc.js. */
export const ESC=[
 {id:'cloitre',t:'Le Cloître',s:'Forêt de Valsonne · 7 h 20, après la pluie',lim:[[-18.5,-12.5],[18.5,-12.5],[18.5,12],[-18.5,12]],A:[-16.2,-1],B:[16.2,-1],autour:'foret',sol:creux(22,34)},
 {id:'rotonde',t:'La Rotonde',s:'Dépôt de Valmont · 20 h 50, fin août',lim:[[-19,-12],[19,-12],[19,13],[-19,13]],A:[-17.4,-3],B:[17.4,-3],autour:'champs',sol:creux(30,46)},
 {id:'serre',t:'La Grande Serre',s:'Jardin botanique de Clairval · 11 h 10, ciel blanc',lim:[[-18.5,-11.5],[18.5,-11.5],[18.5,12],[-18.5,12]],A:[-16.4,2],B:[16.4,2],autour:'foret',sol:creux(28,42)},
 {id:'toits',t:'Toits Blancs',s:'Vieille ville d’Ormont · 17 h 10, il neige',lim:[[-18.5,-11],[18.5,-11],[18.5,11.5],[-18.5,11.5]],A:[-16.3,-4],B:[16.3,-4],nu:1,y0:15.6,tombe:'Tu es tombé du toit',sol:()=>.6},
 {id:'chai',t:'Le Chai',s:'Domaine de Combe-Rousse · 17 h 40, fin des vendanges',lim:[[-18.5,-12],[18.5,-12],[18.5,12],[-18.5,12]],A:[-16.2,1.5],B:[16.2,1.5],autour:'champs',sol:creux(30,44)},
 {id:'train',t:'Le Rapide de 22 h 10',s:'Ligne des Hautes-Combes · 6 h 20, la nuit s’en va',lim:[[-24.5,-6],[24.5,-6],[24.5,6],[-24.5,6]],A:[-22,-.2],B:[22,-.2],nu:1,tombe:'Tu es tombé du train',sol:()=>.8},
 {id:'palace',t:'Lendemain de Bal',s:'Grand Hôtel des Embruns · 9 h 10, matin d’hiver',lim:[[-18.5,-12],[18.5,-12],[18.5,12],[-18.5,12]],A:[-16.2,3],B:[16.2,3],nu:1,eauLa:1,sol:(x,y,h,d)=>d<16?1.2:-6},
 {id:'theatre',t:'Dernier Acte',s:'Théâtre de Sainte-Orle · 23 h 40, soir de fête',lim:[[-18.5,-12.5],[18.5,-12.5],[18.5,12],[-18.5,12]],A:[-16.4,-2.5],B:[16.4,-2.5],nu:1,sol:()=>1.2}
].map(k=>({mini:0,esc:1,n:4,bord:'rien',terre:.3,plat:1,o:'',semis:[],drapeau:[0,0,0],...k,...k.nu?{autour:'ville',ceinture:[]}:{}}));
