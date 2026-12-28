// The air between the planes, for every map: a light veil that keeps things apart, warmer towards the sun. a map may say its own in AIRS: voile [how much at most, metres for two thirds of it], oeil (how much the eye opens in the shade, 1: as everywhere).
const VOILES={ile:[.15,150],ligne:[0,60],nuit:[0,60]};
/** What goes in the numbers read by every material (AIR 16, 17 and 19; 18 is 1 when all this is wanted, 0 on « Rapide »). a: the words of a map, id: its name or null. */
export function voile(a){const v=a.voile??(a.dens>.012?[0,60]:[.15,70]);return[v[0],1/v[1],a.nuages??0]}
/** The words of 2.6 on the maps of air.js. */
export function regles(AIRS){/* by day the sun is stronger; the eye that opens gives the shade back */for(const k in AIRS)if(!/^(nuit|ligne|valbrune)$/.test(k)){const a=AIRS[k];a.force*=1.22;/* a sky that pales slowly towards the horizon, not a blue wall */if(/^(jour|doux)$/.test(a.image))a.haut=[-.02,.27,.93];a.rais=Math.min(1,(a.rais??.4)*1.35);a.nuages??=k==='ile'?.30:.22}
 for(const k in VOILES)if(AIRS[k])AIRS[k].voile??=VOILES[k];return AIRS}
/** The clouds pass between the sun and the ground: wide soft shades, 160 m from one to the next, five steps a second. The time comes back to zero every 1000 s: the two numbers of turns are whole, nothing jumps. */
export const NUAGES=`float nuages(vec3 d){if(airZ[4].z*airZ[4].w<=0.)return 1.;if(airZ[5].w>.5){/* the great map: true patches, 100 to 400 m, that drift with the wind; whole numbers of turns in 1000 s */vec2 q=(cameraPosition.xz+d.xz)*.0112;q.x+=airZ[0].w*.1130973;float a=sin(q.x+1.7*sin(q.y*.63+.4))+sin(q.y*1.13+1.4*sin(q.x*.5+2.1))+.42*sin(q.x*2.+q.y*1.7+1.3*sin(q.y*2.3+.7))+.24*sin(q.x*3.5-q.y*3.1+1.6*sin(q.x*2.+q.y));return 1.-airZ[4].w*smoothstep(.10,.80,a);}vec2 p=(cameraPosition.xz+d.xz)*.039;p.x+=airZ[0].w*.13823;return 1.-airZ[4].w*smoothstep(.15,1.35,sin(p.x+1.7*sin(p.y*.63+.4))+sin(p.y*1.13+1.4*sin(p.x*.5+2.1)));}`;
/** The words of 2.6 on the places of two against two. Le Cloître: a clear morning, not a lead sky over white stone. */
export const LIEUX={cloitre:{eclat:1.35,brume:[.68,.76,.84],chaud:[1.0,.76,.46],teinte:[1.04,1.08,1.06],haut:[-.02,.40,.88]}};
