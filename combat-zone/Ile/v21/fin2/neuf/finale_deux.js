// Both great endings behind one handle, the same as the one of finale.js: regles.js keeps its « GF » and knows nothing of it. Without finale2.js: put finale(c) back in regles.js and delete this file.
import {finale} from './finale.js';
import {finale2} from './finale2.js';
/** c: like finale(c), plus quelle(): 1 or 2, the ending the player has chosen (asked each time; 2 when absent). */
export function finales(c){const L=[finale(c),finale2(c)];let i=null;const veut=()=>c.quelle?.()===1?0:1,
 /** The one that is there: chosen until its stage is begun, then it stays until it has given everything back. */
 F=()=>{if(i===null||!L[i].S.on&&!L[i].S.reste&&!L[i].st&&L[i].todo<0)i=veut();return L[i]};
 return{get S(){return F().S},get O(){return F().O},get SHOTS(){return F().SHOTS},get extra(){return F().extra},get st(){return F().st},get todo(){return F().todo},joue:()=>F().joue(),tick:dt=>F().tick(dt),offer:()=>F().offer(),choix:k=>F().choix(k),manette:(b,w)=>F().manette(b,w),
  /** The host says which film: o.n is 2 for the second one, nothing for the first. */
  net(o){if(o.a==='film'){const n=o.n===2?1:0;if(i!==n){if(i!==null)L[i].stop();i=n}}(i===null?F():L[i]).net(o)},
  stop(){for(const f of L)f.stop();i=null}}}
