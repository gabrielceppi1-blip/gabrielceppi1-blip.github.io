// Three characters of our own, a man and a woman each: the devil under the crust, the crocodile of the marsh, the hermit of the ridges. Same skeleton and same movements as everybody, so a head is still a head for the bullets.
/** Outfit -> body (p_<g>.webp, heros_<g>.json…), name, group, how rare, the price in euros (nothing is sold yet). */
export const PERSOS25={
 braise:{g:'braise2_h',t:'Braise',f:'Ceux du four',r:3,e:4.49},escarbille:{g:'braise2_f',t:'Escarbille',f:'Ceux du four',r:3,e:4.49},
 vasenoire:{g:'croc_h',t:'Vase-Noire',f:'Rôdeurs du marais',r:3,e:4.49},rivemorte:{g:'croc_f',t:'Rive-Morte',f:'Rôdeuses du marais',r:3,e:4.49},
 vieuxgivre:{g:'ermite_h',t:'Vieux-Givre',f:'Ermites des crêtes',r:2,e:3.49},meresorbe:{g:'ermite_f',t:'Mère-Sorbe',f:'Ermites des crêtes',r:2,e:3.49}};
export const GENS25=Object.values(PERSOS25).map(e=>e.g);
/** Their bodies for the matches: the pictures only come when somebody wears them. Without the files, the game goes on as before. */
export function skins25(json,bytes,D={}){const F=window.FICHIERS,R={};if(F?.['heros_garde_sable.json']&&F['perso_corps25.json']&&D.soldat&&D.soldat2)R.soldat2={...D.soldat,base:D.soldat2.base??D.soldat.base,img:'garde_sable',relief:'garde_vert'};/* Garrigue: the body of the green guard, in sand and brown */if(!F?.['perso_skins25.json'])return R;const J=json('perso_skins25.json'),G=J.gens,bin=bytes('perso_skins25.bin'),O=R;if(R.soldat2&&J.sable)R.soldat2.lod=[...R.soldat2.lod.filter(r=>!r.teint),...J.sable.map(r=>({...r,bin}))];for(const n in G){for(const r of G[n].lod)r.bin=bin;O[n]={...G[n],img:n,tard:1}}return O}
