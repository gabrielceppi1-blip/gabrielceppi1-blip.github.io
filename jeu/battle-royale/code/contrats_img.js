// The pictures of the contracts: taken in the game itself, graded (map3/img_ct.py), files contrat_*.webp.
import {la} from './avant.js';import {bytes} from './monde.js';
/** Their addresses, once the files are there. */
export const IMG={};
export const image=async k=>{const n='contrat_'+k+'.webp';await la(n);return IMG[k]??=URL.createObjectURL(new Blob([bytes(n)],{type:'image/webp'}))};
