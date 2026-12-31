// The search of a Battle Royale: a strip over the home page while the map really loads (its bar, #barre, says how far), then « Partie trouvée » and the picture of the place. avant.js opens it when the game itself is not there yet, echauffe.js when the map loads.
import {LIGNE} from './ligne.js';
const $=i=>document.getElementById(i),now=()=>performance.now(),TOT=80;
/** How many are in after one more look: never back, never more than the loading allows. p: 0 to 100; carte: the map itself is loading. */
const suivant=(n,p,carte,r=Math.random())=>{const g=carte?Math.min(TOT,TOT*p/60):Math.min(30,p*.3);return n<g?Math.min(TOT,Math.ceil(n+Math.max(1,(g-n)*(.35+r*.2)))):n<TOT-8&&r<.12?n+1:n};
const CSS=`body:has(#charge.quete) #ath{display:none!important}#charge.quete{background:linear-gradient(rgba(15,14,18,.5),rgba(15,14,18,.12) 40%)!important}#charge.quete::before{display:none}#charge.quete>*{visibility:hidden!important}
#charge.lieu.trouve{animation:qt_lieu .35s both}@keyframes qt_lieu{from{opacity:0}}#charge.lieu.trouve h1{font-size:110u;bottom:330u;line-height:1}#charge.lieu.trouve #sous{text-transform:none;font-size:28u;font-weight:600;color:#ffd9c6}
#quete{position:fixed;z-index:9;left:50%;top:128u;width:1120u;margin-left:-560u;box-sizing:border-box;padding:20u 28u 22u;display:flex;align-items:center;gap:26u;border-radius:20u;overflow:hidden;background:rgba(30,21,25,.94);border:1px solid rgba(255,255,255,.14);box-shadow:0 18u 50u rgba(10,6,10,.4);color:#f3e9e2;font:500 22u/1.25 Affiche,"Segoe UI",sans-serif;animation:qt_vient .22s both}@keyframes qt_vient{from{opacity:0;transform:translateY(-18u)}}
#quete .rond{flex:none;width:46u;height:46u;border-radius:50%;border:5u solid rgba(255,255,255,.16);border-top-color:#ef6a3c;animation:qt_tourne .9s linear infinite}@keyframes qt_tourne{to{transform:rotate(1turn)}}#quete.oui .rond{animation:none;border-color:#8fcf6a}
#quete .qt-t{flex:1;min-width:0}#quete .qt-t b{display:block;font-weight:800;font-size:30u;font-stretch:80%;line-height:1.15;color:#fff}#quete .qt-t>*{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#quete .qt-t small{font-size:18u;color:#d8c6cc}
#quete dl{display:flex;gap:28u;margin:0}#quete dl div{min-width:84u}#quete dt{font-size:18u;color:#c6b3c1}#quete dd{margin:0;font-weight:700;font-size:28u;line-height:1.15;color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap}
#quete button{flex:none;height:52u;padding:0 22u;border-radius:14u;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.08);color:#fff;font:700 22u/1 Affiche,"Segoe UI",sans-serif}#quete button:hover{background:rgba(255,255,255,.18)}#quete button kbd{margin-left:10u;font:600 18u/1 Affiche;opacity:.7}
#quete u{position:absolute;left:0;bottom:0;width:100%;height:5u;background:#ef6a3c;transform-origin:0 0;transform:scaleX(.02);transition:transform .4s}#quete.oui u{background:#8fcf6a}
@media(max-height:480px){#quete{top:76u;width:1060u;margin-left:-530u;padding:12u 20u 15u}#quete .qt-t b{font-size:26u}#charge.lieu.trouve h1{font-size:80u;bottom:220u}}`.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');
let Q=null,der=null,e=null;
const p=()=>parseFloat($('barre')?.style.width)||0,mn=s=>(s/60|0)+':'+String(s%60).padStart(2,'0'),ecrit=(k,t)=>{const o=e.querySelector(k);if(o.textContent!==t)o.textContent=t};
function dessine(){ecrit('.qt-s',mn((now()-Q.t0)/1000|0));ecrit('.qt-l',LIGNE.ms?LIGNE.ms+' ms':'…');ecrit('.qt-n',Q.n+' / '+TOT);e.querySelector('u').style.transform=`scaleX(${Q.n/TOT})`}
function pas(){if(!Q||Q.oui)return;Q.n=suivant(Q.n,p(),Q.carte);dessine();if(Q.carte&&Q.n>=TOT)trouvee()}
function trouvee(){const q=Q;q.oui=1;q.n=TOT;dessine();e.className='oui';ecrit('.qt-t b','Partie trouvée');setTimeout(()=>{if(Q!==q)return;q.vu=now();e.style.display='none';const c=$('charge');c.classList.remove('quete');c.classList.add('trouve');q.image?.();q.ok()},550)}
export const quete={
/** t0: the click. m: solo, duo, trio. carte: the map itself is loading now; image: what the picture of the place needs (its film). */
debut(t0,m,{carte=false,image,phone=false}={}){if(!e){const s=document.createElement('style');s.textContent=CSS;document.head.append(s);e=document.createElement('div');e.id='quete';document.body.append(e)}
 if(!Q){Q={t0,n:der?.t0===t0?der.n:1};Q.pret=new Promise(r=>Q.ok=r);Q.h=setInterval(pas,160);window.CZ_QUETE=true;e.className='';e.style.display='';e.innerHTML=`<i class="rond"></i><div class="qt-t"><b>Recherche d’une partie</b><small>Battle Royale ${{solo:'Solo',duo:'Duo',trio:'Trio'}[m]??''} · places libres : bots</small></div><dl><div><dt>Temps</dt><dd class="qt-s"></dd></div><div><dt>Latence</dt><dd class="qt-l"></dd></div><div style="min-width:calc(120*var(--u))"><dt>Combattants</dt><dd class="qt-n"></dd></div></dl><button>Annuler${phone?'':'<kbd>Échap</kbd>'}</button><u></u>`;
  /* whoever waits already listens to Escape (avant.js, echauffe.js) */e.querySelector('button').onclick=()=>dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',cancelable:true}));$('charge').classList.add('quete')}
 Q.carte=carte;Q.image=image;dessine()},
/** The map is there: answers once the picture of the place is on the screen, two seconds after the click at the soonest. */
pret(){if(!Q)return Promise.resolve();if(!Q.oui&&now()-Q.t0>2500)trouvee();return Q.pret},
/** Since when the picture of the place is shown. */get vu(){return Q?.vu??0},
stop(){if(!Q)return;clearInterval(Q.h);der={t0:Q.t0,n:Q.n};Q.ok();Q=null;window.CZ_QUETE=false;e.style.display='none';$('charge').classList.remove('quete','trouve')}};
