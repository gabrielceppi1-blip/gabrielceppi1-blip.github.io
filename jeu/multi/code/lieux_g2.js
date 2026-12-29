// What each small map asks for of its own in the new picture: nothing, for most of them.
import {moment} from './temps.js';
/** ciel(n): the hours of this map, from the number of the match; marge: metres of country around that the great shadow holds. */
const de=n=>{let s=(n^0x5bd1e995)>>>0;return()=>(s=Math.imul(s^s>>>15,0x2c1b3c6d)+0x6D2B79F5>>>0)/4294967296},lisse=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
/** A long night (zombies): it begins at dusk, the day comes back after three quarters of an hour. brume: how thick the mist is. */
const soir=(h0,brume)=>n=>{const r=de(n),h=h0+r()*.7,v=(3.4+r())/900,b=brume*(.75+.5*r()),q=r(),a=240+r()*900,d=300+r()*400,nu=.30+.35*r();return{numero:n,a(t){const p=q<.6?lisse(a,a+80,t)*(1-lisse(a+d,a+d+80,t)):0;return moment((h+v*t)%24,{nuages:Math.max(nu,.92*p),brume:b*(1-.5*p),pluie:.7*p,neige:0,mouille:Math.max(.45,p),flaques:.7*p})}}};
/** detail: 1 as elsewhere; less: the finest shapes of this map from closer only. */
const LIEUX={valbrune:{ciel:soir(18.3,.22),detail:.52},ligne:{ciel:soir(17.6,.45),detail:.9},bourg:{detail:.55},casse:{detail:.62},marche:{detail:.78},hameau:{detail:.88},fonderie:{force:[1,1.05]},cite:{detail:.82},ruines:{detail:.82},gare:{detail:.9},base:{detail:.9}};
/** The places of two against two say their hour in their name and their light is cooked for it: here is only what the sky shows then. */
export const ESCMOUCHE={cloitre:{h:7.35,w:{nuages:.42,brume:.18}},rotonde:{h:19.95,w:{nuages:.40}},serre:{h:11.2,w:{nuages:.80}},toits:{h:20.7,w:{nuages:.66,neige:.5}},chai:{h:17.9,w:{nuages:.34}},train:{h:6.15,w:{nuages:.36}},palace:{h:9.2,w:{nuages:.45}},theatre:{h:23.6,w:{nuages:.30}}};
/** null: this map keeps the picture it has. */
export const recette=K=>K.esc||/^(valbrune|ligne)$/.test(K.id)?null:LIEUX[K.id]??{};
/** Where the light of each lamp post is, in its own frame [x, height, y]: read once from its shape (the glass, or the end of its arm). */
const BULBES={};
function bulbe(n,A){if(n in BULBES)return BULBES[n];const P=A[n]?.parts?.near;if(!P)return BULBES[n]=null;const v=P.filter(p=>/lampe|lumi|verre|vitre|ampoule|glass|bulb|light/i.test(p.m)),L=v.length?v:P;let o=null;for(const p of L){const h=p.mn[2]+p.sz[2];if(!o||h>o.h)o={h,x:p.mn[0]+p.sz[0]/2,y:p.mn[1]+p.sz[1]/2,z:v.length?p.mn[2]+p.sz[2]/2:h-.12,X:p.mn[0]+p.sz[0],m:p.m}}return BULBES[n]=o}
export function lampes(m,W){const L=[];for(const n in m.inst)if(/^lampadaire/.test(n)){const b=bulbe(n,W.A);if(!b)continue;for(const[x,y,z,d=0,s=1]of m.inst[n]){const a=d*Math.PI/180,u=n==='lampadaire'?1.32:b.x,v=n==='lampadaire'?0:b.y;L.push([x+(u*Math.cos(a)-v*Math.sin(a))*s,z+(n==='lampadaire'?6.05:b.z)*s,-(y+(u*Math.sin(a)+v*Math.cos(a))*s)])}}return L}
export const DIT=()=>BULBES;
