// The raw shapes of the files (460 MB once opened): opened when somebody reads them, and given back when nobody has for a while. The packed file stays in the page, a third of the size:
// whatever is asked for again is there at once, without the network. In a page that is one big file (no packed copy, CZ_PLIES) they stay open, as before.
import {unzlibSync} from 'three/examples/jsm/libs/fflate.module.js';
const F=window.FICHIERS,P=window.CZ_PLIES??new Map,R=new Map;
export const RESERVE={/* opened again in the middle of something, in a hurry (ms), and ahead */hate:[],avance:0,rendus:0,get ouverts(){let s=0;for(const r of R.values())s+=r.b?.byteLength??0;for(const n of P.keys())s+=F[n]?.byteLength??0;return s},get plies(){let s=0;for(const d of P.values())s+=d.byteLength;return s}};
/** The raw shapes of file n, at once; lit(name): how it is read the first time. */
export function brut(n,lit){let r=R.get(n);if(!r)R.set(n,r={b:null,t:0,z:0});const t=r.t=performance.now();if(r.b)return r.b;const p=r.z&&P.get(n+'.bin');if(!p){const b=lit(n+'.bin');r.b=b.byteOffset||b.length!==b.buffer.byteLength?b.slice().buffer:b.buffer;r.z=r.b.byteLength;return r.b}
 r.b=unzlibSync(p,{out:new Uint8Array(r.z)}).buffer;RESERVE.hate.push([n,Math.round(performance.now()-t),window.CZ_TRACE?Error().stack.split('\n').slice(2,9).map(l=>l.trim().split(' ')[1]).join('<'):'']);return r.b}
/** Opened beside the page before they are needed: nothing waits in the middle of the work. */
export const prepare=L=>Promise.all([...new Set(L)].map(async n=>{const r=R.get(n),p=r?.z&&P.get(n+'.bin');if(!p)return;r.t=performance.now();if(r.b)return;try{const b=await new Response(new Blob([p]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();if(b.byteLength===r.z&&!r.b){r.b=b;RESERVE.avance++}r.t=performance.now()}catch(e){/* it will be opened when it is read */console.warn('réserve',n,e)}}));
/** What nobody has read for that long goes back to its packed form. */
export function rend(age=15000){const t=performance.now();for(const[k,d]of P){const n=k.slice(0,-4);let r=R.get(n);if(!r&&F[k]instanceof Uint8Array){/* here and never read: it will be opened the day it is */R.set(n,r={b:null,t,z:F[k].length});delete F[k];RESERVE.rendus++;continue}if(r?.b&&t-r.t>age){r.b=null;RESERVE.rendus++}}}
