// MONTAMBRE 2: is this page on it, and the measures of the match that go with it. Imports nothing: iles.js reads it first.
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
export const DEMI=M2?768:448,COTE=DEMI*2+1;
/** From metres to the 1024 points of the drawn map. */
export const PX=1024/COTE;
/** Heights, slope where feet slip, height of the plane, of the wall of the zone, of the last roof; where a walk begins; the frame of the great shadow. No square edge: the limit is a line (m2j_zone.js). */
export const SOL2={bas:-16,haut:150,pente:1.32,bord:768,ciel:236,mur:200,cime:176,depart:[-10,-40,.6],biais:.22,ombre:{left:-790,right:790,top:760,bottom:-700}};
/** The plane: metres a second; the planes of the drops start from this far. */
export const VOL=M2?60:48,LARGAGE=M2?820:430;
/** [seconds of wait, seconds of closing, radius after it, life lost per second outside]: a wider island, never a wall faster than 8.2 m/s (9 on the first map). */
export const PHASES2=[[120,80,500,2],[85,80,300,4],[70,70,165,7],[55,50,75,11],[35,40,20,16],[15,45,1.5,20]];
/** The first zone holds the whole island. */
export const DEPART=M2?{x:-11,z:55,r:826}:{x:0,z:0,r:530};
/** Plain name of a file → its name in the link when this map is on. */
export const FICHIERS2={'hauteur.bin':'m2_hauteur.bin','placements.json':'m2_placements.json','carte.webp':'m2_plan.webp','ind_signes_col.webp':'m2_signes_col.webp'};
/** Before anybody reads them: the files of MONTAMBRE 2 take the plain names (they are fetched now, and only now). */
export function prend(){if(!M2)return;for(const n in FICHIERS2){const p=F[FICHIERS2[n]];if(!p)continue;window.CZ_PLEIN?.delete(n);if(!p.attend){F[n]=p;continue}F[n]={n,z:p.z,attend:Promise.resolve(p.attend).then(()=>{F[n]=F[FICHIERS2[n]]})};F[n].attend.catch(()=>{})}}
