// The two great endings of round 100, side by side until the player says which one stays (then: this file and the other ending go away). Whoever asks for « GF » gets the one that is chosen.
import {finale} from './finale.js';
import {finale2} from './finale2.js';
const CLE='cz_fin',lis=()=>{try{return localStorage.getItem(CLE)==='1'?1:2}catch{return 2}};
export function finales(c){const L={1:finale(c),2:finale2(c)};let n=lis();
 const o={/** Which one round 100 will show. */get n(){return n},
  choisit(k,garde=true){k=k===1?1:2;if(k!==n){if(L[n].S.on)return;L[n].stop();n=k}if(garde)try{localStorage.setItem(CLE,k)}catch{}},
  /** Among friends the host's choice counts, for this match only. */
  net(m){if(m.a==='film')o.choisit(m.n===2?2:1,false);L[n].net(m)},
  stop(){L[n].stop();n=lis()}};
 return new Proxy(o,{get:(t,k)=>k in t?t[k]:L[n][k]})}
