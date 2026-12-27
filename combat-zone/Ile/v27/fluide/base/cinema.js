// Small films played inside the match: black bars, a camera that moves, words at the bottom. Nobody can act or be hurt meanwhile.
import * as T from 'three';
import {v3} from './monde.js';
const smooth=k=>{k=Math.min(1,Math.max(0,k));return k*k*(3-2*k)};
const CSS=`#cine{display:none;position:fixed;inset:0;z-index:6;pointer-events:none;color:#fff;font-family:Inter,Roboto,"Segoe UI",Arial,sans-serif;text-shadow:0 1px 4px #000}#cine:before,#cine:after{content:'';position:absolute;left:0;right:0;height:11.5vh;background:#000;transition:transform .7s cubic-bezier(.2,.8,.2,1)}#cine:before{top:0;transform:translateY(-100%)}#cine:after{bottom:0;transform:translateY(100%)}#cine.la:before,#cine.la:after{transform:none}
#cine .qui{position:absolute;left:0;right:0;bottom:13.5vh;text-align:center;padding:0 12vw;font-size:clamp(15px,2.5vh,27px);font-weight:600;line-height:1.35}#cine .qui b{color:#e2b04a;font-weight:800}#cine .lieu{position:absolute;left:5vw;top:15vh;font-size:clamp(13px,2vh,22px);font-weight:700;opacity:0;transition:opacity .6s}#cine .lieu.v{opacity:1}#cine .lieu strong{display:block;font-size:2.1em;font-weight:900;line-height:1.05}#cine .noir{position:absolute;inset:0;background:#000;opacity:0;transition:opacity .45s}
body.film #ath{visibility:hidden}#radio{position:absolute;left:50%;bottom:21%;transform:translateX(-50%);max-width:min(760px,74vw);padding:9px 18px 10px;background:rgba(10,14,16,.74);border-left:4px solid #e2b04a;font-size:clamp(14px,2.1vh,20px);font-weight:600;line-height:1.35;display:none}#radio b{display:block;font-size:.8em;color:#e2b04a}body.film #radio{display:none!important}body.tel #radio{bottom:34%}`;
/** c: {W, camera, body, $, phone, tick of the sounds…}. */
export function cinema(c){
const{$}=c,S={on:false,t:0,L:[],i:-1,w:[],end:null,free:false};{const s=document.createElement('style');s.textContent=CSS;document.head.append(s)}
const e=document.createElement('div');e.id='cine';e.innerHTML='<div class="noir"></div><div class="lieu"></div><div class="qui"></div>';document.body.append(e);const[noir,lieu,qui]=e.children,radio=document.createElement('div');radio.id='radio';$('ath').append(radio);
const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])),pt=p=>typeof p==='function'?p():p;
/** plans: the shots, one after the other. Each: {t: seconds, de:[x,y,z], a:[x,y,z] (where the camera ends), vers:[x,y,z] or a function (what it looks at), vers2 (at the end), fov, fov2, secoue: shaking, lieu:['small','BIG'], f(): called once at the start, noir: true = starts from black}.
 *  textes: [{t: when, d: how long, qui, dit, voix}]. fin(): called once at the end. chaque(dt,t): every picture. */
function play({plans,textes=[],fin,chaque}){if(S.on)stop(false);Object.assign(S,{on:true,t:0,i:-1,L:plans,w:textes.slice().sort((a,b)=>a.t-b.t),end:fin,chaque,T:plans.reduce((n,p)=>n+p.t,0)});e.style.display='block';void e.offsetWidth;e.classList.add('la');document.body.classList.add('film');qui.innerHTML='';lieu.className='lieu';noir.style.opacity=0;c.still?.();step(0)}
const casse=e=>{console.warn('film',e);if(!S.on)X.vol=null;try{stop(true)}catch{}},step=dt=>{try{pas(dt)}catch(e){casse(e)}},view=cam=>{try{return vue(cam)}catch(e){casse(e);return false}};
function pas(dt){if(!S.on)return;S.t+=dt;let u=S.t,k=0;while(k<S.L.length&&u>=S.L[k].t){u-=S.L[k].t;k++}if(k>=S.L.length){stop(true);return}
 if(k!==S.i){for(let i=S.i+1;i<=k;i++)S.L[i].f?.();if(!S.on)return;S.i=k;const p=S.L[k];if(p.lieu){lieu.innerHTML=esc(p.lieu[0])+`<strong>${esc(p.lieu[1])}</strong>`;lieu.className='lieu v'}else lieu.className='lieu';if(p.noir){noir.style.transition='none';noir.style.opacity=1;void noir.offsetWidth;noir.style.transition='';noir.style.opacity=0}}
 S.u=u;const p=S.L[k],q=S.L[k+1];if(q?.noir&&p.t-u<.45)noir.style.opacity=1;S.chaque?.(dt,S.t);
 while(S.w.length&&S.w[0].t<=S.t){const w=S.w.shift();S.now={...w,to:w.t+(w.d??3.5)};qui.innerHTML=(w.qui?`<b>${esc(w.qui)}</b> : `:'')+esc(w.dit);if(w.voix)c.voice?.(w.voix)}
 if(S.now&&S.t>S.now.to){S.now=null;qui.innerHTML=''}}
function stop(done){if(!S.on)return;S.on=false;S.now=null;e.classList.remove('la');document.body.classList.remove('film');qui.innerHTML='';lieu.className='lieu';noir.style.opacity=0;setTimeout(()=>{if(!S.on)e.style.display='none'},750);const f=S.end;S.end=null;if(done)f?.()}
const A=v3(),B=v3(),L=v3();
/** Puts the camera where the film wants it. True: it has done it. */
function vue(cam){if(!S.on&&X.vol){const q=X.vol();cam.position.set(...q.p);cam.up.set(0,1,0);cam.lookAt(...q.v);S.fov=q.f;return true}if(!S.on||S.i<0)return false;const p=S.L[S.i],k=p.lin?Math.min(1,S.u/p.t):smooth(S.u/p.t),a=pt(p.de),b=pt(p.a??p.de),l=pt(p.vers),m=pt(p.vers2??p.vers);A.set(...a);B.set(...b);A.lerp(B,k);const g=c.W.terrain(A.x,A.z)+.25;if(A.y<g)A.y=g;cam.position.copy(A);L.set(...l);B.set(...m);L.lerp(B,k);cam.up.set(0,1,0);cam.lookAt(L);const s=p.secoue??0;if(s){cam.position.x+=(Math.random()-.5)*s;cam.position.y+=(Math.random()-.5)*s;cam.rotation.z+=(Math.random()-.5)*s*.25}S.fov=(p.fov??55)+((p.fov2??p.fov??55)-(p.fov??55))*k;return true}
// ---------- Words heard on the radio while one goes on playing ----------
let said=[],until=0,clock=0;
/** L: [{qui, dit, voix, d}], one after the other. fin(): after the last one. */
function talk(L,fin){/* somebody is saying what matters: these words wait for the end of it */if(S.after&&!fin){said.push(...L);return}const f=S.after;said=L.slice();until=0;S.after=fin;f?.()}
function hush(){said=[];until=0;S.after=null;radio.style.display='none'}
function words(dt){clock+=dt;if(clock<until)return;if(!said.length){if(radio.style.display!=='none')radio.style.display='none';if(S.after){const f=S.after;S.after=null;f()}return}const w=said.shift();until=clock+(w.d??Math.max(2.2,w.dit.length*.062))+(w.pause??.25);radio.innerHTML=(w.qui?`<b>${esc(w.qui)}</b>`:'')+esc(w.dit);radio.style.display='block';if(w.voix)c.voice?.(w.voix)}
/** vol: a flight over the map, for the menus: a function that gives {p: where, v: towards, f: field}. */
const X={vol:null,S,play,stop,step,view,talk,hush,words,get on(){return S.on},get fov(){return S.fov},get talking(){return!!(said.length||clock<until)}};return X}
