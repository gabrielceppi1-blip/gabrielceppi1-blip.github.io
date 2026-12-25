// The air between the planes, for every map: a light veil that keeps things apart, warmer towards the sun. a map may say its own in AIRS: voile [how much at most, metres for two thirds of it], oeil (how much the eye opens in the shade, 1: as everywhere).
const VOILES={ile:[.15,150],ligne:[0,60],nuit:[0,60]};
/** What goes in the numbers read by every material (AIR 16 and 17). a: the words of a map, id: its name or null. */
export function voile(a){const v=a.voile??(a.dens>.012?[0,60]:[.15,70]);return[v[0],1/v[1]]}
/** The words of 2.6 on the maps of air.js. */
export function regles(AIRS){/* by day the sun is stronger; the eye that opens gives the shade back */for(const k in AIRS)if(!/^(nuit|ligne|valbrune)$/.test(k)){const a=AIRS[k];a.force*=1.22;/* a sky that pales slowly towards the horizon, not a blue wall */if(/^(jour|doux)$/.test(a.image))a.haut=[-.02,.44,.93];a.rais=Math.min(1,(a.rais??.4)*1.35)}
 for(const k in VOILES)if(AIRS[k])AIRS[k].voile??=VOILES[k];return AIRS}
