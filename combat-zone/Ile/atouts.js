// Perks: three to choose, one of each colour, before a match.
export const ATOUTS={
 leger:{r:0,t:'Poids plume',d:'Tu cours et tu marches 8 % plus vite.'},
 mains:{r:0,t:'Mains agiles',d:'Tu recharges un quart plus vite.'},
 pillard:{r:0,t:'Bandoulière',d:'Deux fois plus de munitions et deux grenades de plus au départ.'},
 blinde:{r:1,t:'Blindé',d:'Tu commences chaque vie avec une plaque déjà mise.'},
 demineur:{r:1,t:'Démineur',d:'Les explosions te font deux fois moins mal.'},
 tenace:{r:1,t:'Tenace',d:'Ta vie remonte bien plus tôt après une blessure.'},
 discret:{r:2,t:'Pas de loup',d:'Tes tirs attirent beaucoup moins les ennemis.'},
 sang:{r:2,t:'Sang-froid',d:'Tes balles partent bien plus droit quand tu ne vises pas.'},
 presse:{r:2,t:'Tueur pressé',d:'Chaque récompense de série demande une élimination de moins.'}};
export const COULEURS=[['Bleu','#4a97dd'],['Rouge','#e0523c'],['Vert','#63b94c']];
const D={mine:'<path d="M5 16c12 6 26 6 38 0v17c-12 6-26 6-38 0z"/><path d="M11 34v9M17 36v7M31 36v7M37 34v9" stroke="currentColor" stroke-width="3"/><path d="M20 14V7h8v7z"/><path d="M12 25h24" stroke="#0d1215" stroke-width="2.5"/>',leger:'<path d="M28 4a5 5 0 1 1 0 10 5 5 0 0 1 0-10zM16 16l12-1 6 9 8 2-1 4-10-2-4-5-4 8 8 6-2 13h-5l1-11-9-6-5 10-10 1v-5l8-1 7-16-5 1-4 6-4-2z"/>',mains:'<path d="M17 4h10l3 26-14 3zM15 36l16-3 1 6-16 3z"/><path d="M35 8a18 18 0 0 1 4 24l4 2-10 5-1-11 4 2a14 14 0 0 0-3-19z"/>',pillard:'<path d="M8 14c0-3 1-7 3-10 2 3 3 7 3 10v24H8zM20 14c0-3 1-7 3-10 2 3 3 7 3 10v24h-6zM32 14c0-3 1-7 3-10 2 3 3 7 3 10v24h-6z"/><path d="M6 40h34v4H6z"/>',blinde:'<path d="M24 3l18 6v14c0 11-8 18-18 22C14 41 6 34 6 23V9z"/><path d="M24 10v28c-7-4-11-9-11-16v-8z" fill="#0d1215" opacity=".55"/>',demineur:'<path d="M24 14a13 13 0 1 1 0 26 13 13 0 0 1 0-26zM22 5h4v7h-4zM8 11l3-3 5 5-3 3zM40 11l-3-3-5 5 3 3z"/><path d="M8 42 42 8" stroke="#0d1215" stroke-width="7"/><path d="M8 42 42 8" stroke="currentColor" stroke-width="3"/>',tenace:'<path d="M24 43C10 33 4 26 4 17 4 10 9 6 14 6c4 0 8 2 10 6 2-4 6-6 10-6 5 0 10 4 10 11 0 9-6 16-20 26z"/><path d="M21 15h6v6h6v6h-6v6h-6v-6h-6v-6h6z" fill="#0d1215"/>',discret:'<path d="M17 4c5 0 7 6 7 12 0 5-2 8-2 11h-9c0-4-3-7-3-12C10 9 12 4 17 4zM13 30h9c0 5-1 9-5 9s-5-4-4-9zM33 14c4 0 6 5 6 10s-3 7-3 10h-7c0-3-2-6-2-10 0-5 2-10 6-10zM29 37h7c0 4-1 7-4 7s-4-3-3-7z"/>',sang:'<path d="M24 6a18 18 0 1 0 0 36 18 18 0 0 0 0-36zm0 5a13 13 0 1 1 0 26 13 13 0 0 1 0-26z" fill-rule="evenodd"/><path d="M22 2h4v13h-4zM22 33h4v13h-4zM2 22h13v4H2zM33 22h13v4H33z"/><circle cx="24" cy="24" r="3"/>',presse:'<path d="M27 2 9 27h12l-3 19 20-27H25z"/>'};
export const signe=(k,s=44)=>`<svg viewBox="0 0 48 48" width="${s}" height="${s}" fill="currentColor">${D[k]}</svg>`;
/** The ones in use now. */
export const EN={};
export function choisir(L){for(const k in ATOUTS)EN[k]=(L??[]).includes(k)}
