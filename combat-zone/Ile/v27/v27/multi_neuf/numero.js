// The number of the sky of a match: drawn by who makes it, sent to the others with the map (reseau.js), read when the match begins (g2.js).
import {RN} from './rendu.js';
import {tire} from './temps.js';
export const G2={on:/^#g2/.test(globalThis.location?.hash??''),num:0,t0:0,veut:null,
 /** By who makes the match: a new number, sent with the map. */envoie(){return G2.on?G2.veut=tire():undefined},
 /** By the others. */recoit(n){if(G2.on&&n!==undefined)G2.veut=n|0},
 /** When a match begins. */prend(){const n=G2.veut??tire();G2.veut=null;return G2.num=n},
 /** Seconds since the beginning of this match. */get age(){return RN.R?RN.R.t-G2.t0:0},
 /** A friend who arrives in the middle is told by the clock of the match how long it has lasted. */cale(s){if(RN.R&&s>0&&Math.abs(G2.age-s)>12)G2.t0=RN.R.t-s}};
