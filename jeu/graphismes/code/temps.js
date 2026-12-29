// The one command for the hour and the weather. Whoever makes the match draws a number (tire); everybody else receives that number and has the same sky, to the second.
import {etat,tirage,TEMPS_CLAIR} from './heure.js';
/** The five weathers. A word is enough: 'clair', 'nuages', 'brume', 'pluie', 'neige'. */
export const TEMPS={clair:{},/* the four skies of the great map, for the pictures (heure.js, AMBIANCES) */matin:{nuages:.35},dore:{nuages:.51},rose:{nuages:.45},voile:{nuages:.31,brume:.34},nuages:{nuages:.66},brume:{nuages:.30,brume:.75},pluie:{nuages:.95,pluie:.85,mouille:1,flaques:.9},neige:{nuages:.90,neige:.80,manteau:.9}};
/** What the picture needs, for an hour (0 to 24) and a weather: a word, or numbers. force: 0 to 1, how strong. */
export function moment(heure,temps='clair',force=1){const w=typeof temps==='string'?TEMPS[temps]:temps;if(!w)throw Error('temps '+temps);const m={...TEMPS_CLAIR};for(const k in w)m[k]=k==='nuages'?m[k]+(w[k]-m[k])*force:w[k]*force;return etat(heure,m)}
/** By the one who makes the match: a whole number, sent to the others with the map. */
export const tire=(hasard=Math.random)=>hasard()*0x7fffffff|0;
/** By everybody: the sky of this match. o: {duree, avance, neige} (heure.js). Gives a(t): the moment at t seconds of the match; heure, temps: to say it in a word; force: imposes an hour or a weather (private match, tests). */
export function ciel(numero,o={}){const p=tirage(numero,o),im={heure:null,temps:null};return{numero,a(t){const x=p.a(t);return moment(im.heure??x.h,im.temps??x.w)},impose(heure,temps=null){im.heure=heure;im.temps=temps},dit(t){const{h,w}=im.heure===null?p.a(t):{h:im.heure,w:im.temps??{}};return`${h|0} h ${String((h%1)*60|0).padStart(2,'0')}, `+(w.pluie>.05?'pluie':w.neige>.05?'neige':w.brume>.15?'brume':w.nuages>.55?'nuages':'clair')}}}
