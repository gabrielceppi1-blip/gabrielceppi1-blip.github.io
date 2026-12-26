// Our two small maps of V2.6: their lines in the list of the maps. Shapes: deux_data.js (made by outils/cartes.py).
import {DEUX,FICHES} from './deux_data.js';
const Y0=5,doux=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t)};
/** The ground of the game under the place: flat, a few cm under our floor, then the country again; under the water of the mill it goes down. */
const sol=(eau,X,Y)=>(x,y,h,d)=>{if(eau&&Math.abs(x)<2.7&&Math.abs(y)<Y+.6)return Y0-1.2;return d<3?Y0-.04:Y0-.04+(h-Y0+.04)*doux((d-3)/9)};
const PLUS={
 fonderie:{/* no grass under the hall */nues:[['x',0,0,34,34]],autour:'industrie',terre:.8,recul:8,sol:sol(false,16,16)},
 moulin:{nues:[['x',-11,1,10.6,15.6],['x',13,-3.5,13,16],['x',0,0,5.2,35],['x',-12,11.1,21,4],['x',12,11.1,21,4],['x',-4,-5,4.6,4.6],['x',4,-5,4.6,4.6]],autour:'champs',terre:.3,recul:6,sol:sol(true,22.5,17),ceinture:[['arbre_a',90],['arbre_b',70],['sapin',40],['ferme_blanche',2],['botte_ronde',12],['rocher_2',10]],
  /* knee deep: slower, and the steps are loud */gue:(x,z,y)=>Math.abs(x)<2&&y<Y0-.12?.62:1}};
export const DEUX_CARTES=FICHES.map(k=>({...k,mini:1,partout:1,etages:1,deux:1,bord:'rien',plat:1,y0:Y0,o:DEUX[k.id].o,semis:[],...PLUS[k.id]}));
