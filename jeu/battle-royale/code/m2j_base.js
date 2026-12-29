// MONTAMBRE 2: is this page on it, and the measures of the match that go with it. Imports only the side of the ground: iles.js reads it first.
import {N as COTE27} from './commun27.js';
const F=window.FICHIERS??{},mem=(k,v)=>{try{if(v===undefined)return localStorage[k];localStorage[k]=v}catch{}},tab=(k,v)=>{try{if(v===undefined)return sessionStorage[k];sessionStorage[k]=v}catch{}};
/** true on the day MONTAMBRE 2 is finished: it takes the place of the first one for everybody, and there is no choice any more (order of 28 Dec). Until then only whoever comes by the address …/#m2 does, for as long as his tab is open. */
export const OUVERTE=!!window.M2_OUVERTE;/* the page of the link says it (outils/lien.py, --normal) */
if(/^#m2/.test(location.hash)&&!tab('cz_m2')){tab('cz_m2','1');/* he came for it: it is the one in place, until he chooses */mem('cz_ile','3')}
/** The files of the map are in this link. */
export const LA=!!F['m2_placements.json'];
/** May the choice be shown? */
export const CHOIX=LA&&!OUVERTE&&tab('cz_m2')==='1';
/** This page is on MONTAMBRE 2. */
export const M2=LA&&OUVERTE||CHOIX&&mem('cz_ile')==='3';
/** 1: the island, 2: Montambre, 3: Montambre 2; what a room says to its guests. */
export const ICI=M2?3:F['hauteur_2.bin']?2:1;
/** The sky of the match, drawn by the host: {graine, t} (seed of the weather, second of the day it began with). The engine reads it (ciel()), the network carries it with the train. */
export const CIEL2={graine:Math.random()*0x7fffffff|0,t0:0};
/** Half a side of the square of the map (metres), points on a side of its heights. */
export const DEMI=M2?(COTE27-1)/2:448,COTE=DEMI*2+1;
/** How much wider than the first MONTAMBRE 2 (768 m); true for the great map of 2048 m. */
export const ECH=M2?DEMI/768:1,GRANDE=ECH>1.05;
/** From metres to the 1024 points of the drawn map. */
export const PX=1024/COTE;
/** Heights, slope where feet slip, height of the plane, of the wall of the zone, of the last roof; where a walk begins; the frame of the great shadow. No square edge: the limit is a line (m2j_zone.js). */
export const SOL2={bas:-16,haut:150,pente:1.32,bord:M2?DEMI:768,ciel:GRANDE?Math.round(300*DEMI/1024):236,mur:GRANDE?280:200,cime:176,depart:[-10,-40,.6],biais:.22,ombre:{left:-790*ECH,right:790*ECH,top:760*ECH,bottom:-700*ECH}};
/** The plane: metres a second; the planes of the drops start from this far. */
export const VOL=GRANDE?45*DEMI/1024:M2?60:48,LARGAGE=GRANDE?1100*DEMI/1024:M2?820:430;
/** [seconds of wait, seconds of closing, radius after it, life lost per second outside]: a wider island, never a wall faster than 8.2 m/s (9 on the first map). */
/* the great map: 9 to 10 minutes from the landing to the last circle; the first two radii follow its real edge (regle) */export const PHASES2=GRANDE?[[65,100,640,2],[45,75,340,4],[40,50,160,7],[35,35,65,11],[25,30,18,16],[10,35,1.5,20]]:[[120,80,500,2],[85,80,300,4],[70,70,165,7],[55,50,75,11],[35,40,20,16],[15,45,1.5,20]];
/** THE GROUND OF THE MATCH (order of the player, 29 Dec: a smaller map), the only place where it is written (applique.py reads it here): middle and radius of the circle in metres (z goes south), side of the square the maps show, how far one may go past the edge during a visit without a zone, and for how many seconds. Beyond it the land stays, to be looked at. */
export const JEU={x:165,z:-70,r:822,cadre:2300,marge:40,delai:12};
/** The great map shows the square round that circle: points of the drawing for a metre, and the metre of its left and top sides. */
export const KG=GRANDE?1024/JEU.cadre:PX,GX=GRANDE?Math.min(DEMI-JEU.cadre,JEU.x-JEU.cadre/2):-DEMI-.5,GZ=GRANDE?JEU.z-JEU.cadre/2:-DEMI-.5;
/** Is this place farther than m metres inside the edge? */
export const loinDuJeu=(x,z,m=0)=>GRANDE&&Math.hypot(x-JEU.x,z-JEU.z)>JEU.r-m;
/** The first zone is the ground of the match. */
export const DEPART=GRANDE?{x:JEU.x,z:JEU.z,r:JEU.r}:M2?{x:-11,z:55,r:826}:{x:0,z:0,r:530};
/** Once the map is read (m2j_zone.js, pose): the first circle is the ground of the match (JEU), the first two closings follow. The first MONTAMBRE 2 keeps its own numbers. */
export function regle(B,depart){if(depart)SOL2.depart.splice(0,3,depart[0],depart[1],depart[2]??.6);if(!GRANDE||!B?.length)return;Object.assign(DEPART,{x:JEU.x,z:JEU.z,r:JEU.r});const P=PHASES2,borne=(v,a,b)=>Math.round(Math.min(b,Math.max(a,v)));P[0][2]=borne(DEPART.r*.62,420,720);P[1][2]=borne(P[0][2]*.53,230,380);P[0][1]=borne(2*(DEPART.r-P[0][2])/8.2,60,130);P[1][1]=borne(2*(P[0][2]-P[1][2])/8.2,45,85)}
/** Plain name of a file → its name in the link when this map is on. */
export const FICHIERS2={'hauteur.bin':'m2_hauteur.bin','placements.json':'m2_placements.json','carte.webp':'m2_plan.webp','ind_signes_col.webp':'m2_signes_col.webp'};
/** Before anybody reads them: the files of MONTAMBRE 2 take the plain names (they are fetched now, and only now). */
export function prend(){if(!M2)return;for(const n in FICHIERS2){const p=F[FICHIERS2[n]];if(!p)continue;window.CZ_PLEIN?.delete(n);if(!p.attend){F[n]=p;continue}F[n]={n,z:p.z,attend:Promise.resolve(p.attend).then(()=>{F[n]=F[FICHIERS2[n]]})};F[n].attend.catch(()=>{})}}
