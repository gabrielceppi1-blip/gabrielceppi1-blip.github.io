// The graphics card, seen from the page: how the game gets it at the opening, and what it does the day the card lets go.
// A browser may refuse 3D for a while to a page that made the card let go (Chrome: until the PERSON loads the page again, F5; a reload asked by the page itself does not count). So: nothing raw is ever shown, the game asks again quietly, then says what to do; and it only reloads by itself once the browser has shown that it gives 3D again.
import * as T from 'three';
const $=i=>document.getElementById(i),dors=ms=>new Promise(r=>setTimeout(r,ms)),lis=(o,k)=>{try{return window[o][k]}catch{}},mets=(o,k,v)=>{try{window[o][k]=v}catch{}};
/** What happened, for the tests and for a player who sends us a picture. */
export const C3D=window.CZ_3D={refus:0,raison:'',pertes:0,toiles:0};
/** The next opening is lighter (CZ_PRUDENT in page.html): 0, 1, 2. */
const raisonnable=(au=0)=>{const n=Math.min(2,Math.max(au,(+lis('localStorage','cz_prudent')||0)+(au?0:1)));mets('localStorage','cz_prudent',n);return n};
const TEL=()=>!!window.CZ_TEL,F5=()=>TEL()?'Recharge la page.':'Appuie sur F5.',FERME=()=>TEL()?'Si ça revient : ferme le navigateur, puis rouvre le jeu.':'Si ça revient : ferme toutes les fenêtres du navigateur, puis rouvre le jeu.';
let boite=null;
/** The clear screen, above everything: a title, then lines. Without a title it goes away. */
export function ecran(t,...L){if(!t){boite?.remove();boite=null;return}if(!boite){boite=document.createElement('div');boite.id='carte3d';boite.style.cssText='position:fixed;inset:0;z-index:120;display:flex;flex-direction:column;justify-content:center;gap:.7em;padding:0 8vw;background:rgba(16,8,19,.95);color:#f3e9e2;font:500 clamp(18px,2.1vw,34px)/1.35 Affiche,"Segoe UI",Roboto,Arial,sans-serif;text-align:left;cursor:default';document.body.append(boite)}
 boite.replaceChildren(...[t,...L].map((s,i)=>{const e=document.createElement(i?'p':'h2');e.textContent=s;e.style.cssText=i?'margin:0;max-width:34em':'margin:0;font-size:1.9em;line-height:1.1;font-weight:700;color:#f9d0a6';return e}))}
const demande=again=>{const L=['Ton navigateur a coupé la 3D.',F5(),FERME()];if(again)L.push(TEL()?'Toujours rien ? Mets ton navigateur à jour.':'Toujours rien ? Dans les réglages du navigateur, cherche « accélération graphique » : active « Utiliser l’accélération graphique », puis relance le navigateur.');ecran(...L)};
/* a canvas that was refused may stay so: a fresh one takes its place, same name, same place in the page */
const toile=()=>{const a=$('vue'),n=a.cloneNode(false);n.removeAttribute('style');a.replaceWith(n);C3D.toiles++;return n};
/* three.js asks for the same thing on the same canvas: it is given this very context */
const essaie=(c,phone,fort)=>{const f=e=>{C3D.raison=String(e.statusMessage||'').slice(0,200)};c.addEventListener('webglcontextcreationerror',f);try{const g=c.getContext('webgl2',{alpha:true,depth:true,stencil:false,antialias:phone,premultipliedAlpha:true,preserveDrawingBuffer:false,...(fort?{powerPreference:'high-performance'}:{}),failIfMajorPerformanceCaveat:false});return g&&!g.isContextLost()?g:null}catch(e){C3D.raison=String(e?.message??e).slice(0,200);return null}finally{c.removeEventListener('webglcontextcreationerror',f)}};
/** Gives a canvas on which 3D works. Quiet for ten seconds or so, then the clear screen; it goes on asking behind it, and the files go on coming. */
export async function ouvre(phone){const T=[400,700,1000,1400,1900,2200,2400];let g=null,c=$('vue');for(let e=0;;e++){g=essaie(c,phone,e<5||e>7&&e%2);if(g)break;C3D.refus++;if(!e){const t=$('texte');if(t)t.textContent='On réveille ta carte graphique…'}
  /* a refusal is what is left of a card that let go: lighter this time and the next */if(!e)raisonnable(1);
  /* Chrome says so when only the person can lift it: no use waiting any longer */const net=/blocked|caused context loss/i.test(C3D.raison);if(e===(net?2:T.length)){const n=(+lis('sessionStorage','cz_refus')||0)+1;mets('sessionStorage','cz_refus',n);demande(n>1)}else if(e===(net?7:T.length+5))demande(true);await dors(T[e]??5000);c=toile()}
 if(C3D.refus){ecran();mets('sessionStorage','cz_refus',0)}else if(lis('sessionStorage','cz_refus'))mets('sessionStorage','cz_refus',0);return c}
/** What to stop and to keep when the card lets go: the menu of the opening and the match add themselves here. */
export const PERTE={on:false,avant:[]};
/** Would the browser give 3D again, now? */
const permis=()=>{const c=document.createElement('canvas');c.width=c.height=8;const g=essaie(c,false,true);if(!g)return false;g.getExtension('WEBGL_lose_context')?.loseContext();return true};
/** From the first second to the last: loading, menu, match. */
export function veille(c){let rendu=0;c.addEventListener('webglcontextrestored',()=>{rendu=1});c.addEventListener('webglcontextlost',async e=>{e.preventDefault();if(PERTE.on)return;PERTE.on=true;C3D.pertes++;mets('localStorage','cz_lache',Date.now());mets('localStorage','cz_perte',[Math.round(performance.now()/1000)+' s',(window.cz?.gl?.info.programs.length??'?')+' matières',window.CZ_ETAPE??'',e.statusMessage??'','prudence '+(window.CZ_PRUDENT??0)].join(', '));
  for(const f of PERTE.avant)try{f()}catch(x){console.warn('[carte]',x)}
  raisonnable();const t=Date.now(),vieux=t-(+lis('sessionStorage','relance_t')||0)>9e5,n=vieux?0:+lis('sessionStorage','relance')||0;mets('sessionStorage','relance',n+1);mets('sessionStorage','relance_t',t);
  const garde='Ta progression est gardée.';ecran('Ta carte graphique a redémarré.','On relance le jeu. '+garde,'S’il ne revient pas tout seul : '+(TEL()?'recharge la page.':'appuie sur F5.'));await dors(2500);
  /* the browser gives the picture back by itself, or gives another one: then, and only then, a reload asked by the page is not refused. What the card held is gone, the files are on this computer: a new page is quicker and surer than mending this one */
  for(let i=0;;i++){if((rendu||i>1||i===0)&&n<2&&permis()){location.reload();return}
   if(i===3||n>1&&!i)ecran('Ta carte graphique a lâché.',F5()+' '+garde,n>1?'Ça revient ? Ferme les autres programmes et toutes les fenêtres du navigateur, puis rouvre le jeu.':FERME());if(n>1)return;await dors(i<4?1500:5000)}})}
/** A modest card: those inside the processor, and the old ones. 2: no card at all, the processor draws. */
export function modeste(gl){let s='';try{const x=gl.getExtension('WEBGL_debug_renderer_info');s=String(gl.getParameter(x?x.UNMASKED_RENDERER_WEBGL:gl.RENDERER))}catch{}C3D.carte=s;return juge(s)}
/** Firefox does not say the true name: « GeForce GTX 980, or similar » stands for every recent NVIDIA card, an RTX 4070 too, and « Radeon R9 200 Series, or similar » for the AMD ones. */
const cachee=s=>/or similar/i.test(s)&&/GTX 980|R9 200/i.test(s);
export const juge=s=>cachee(s)?0:/SwiftShader|llvmpipe|Basic Render|WARP/i.test(s)?navigator.webdriver?0:2:/Intel/i.test(s)&&!/\bArc\b/i.test(s)||/Radeon(\(TM\)|™)? ?(\(TM\) )?(Graphics|HD|R[2-9]\b|(RX )?Vega (3|5|6|7|8|9|10|11)\b|\d{3}M\b)/i.test(s)||/GeForce (GT\b|MX|G?\d{3}M?X?\b|GTX? ?[4-9]\d\d(M|\b)|GTX 1050)|Quadro (K|M|P)\d{3}\b|Adreno|Mali|Apple M1\b(?! (Pro|Max|Ultra))/i.test(s)?1:0;
/** A strong card is never left in the careful picture (CZ_PRUDENT) because a page was once closed badly, the computer switched off, or two pages were open: only when the card truly let go in the last day, or when this very page has just died. Seen on 28 Dec: an RTX 4070 played with the poorest picture for days. */
export const forte=s=>/\bRTX\b|GTX 1(06|07|08|66)0|RX ?[679]\d{3}\b|\bArc\b|Apple M[2-9]/i.test(s);
/** Where the picture begins: 2 a strong card, 1 most of them, 0 a modest one. */
export const force=s=>{s=String(s??'');if(juge(s))return 0;return/\bRTX (?!(2050|3050|A?[2-5]00)\b)|GTX 10[78]0|RX ?(5[67]00|6[6-9]\d\d|7[6-9]\d\d|9\d{3})\b|\bArc\b.*\b[AB][57]\d0\b|Apple M(\d+ (Pro|Max|Ultra)|[3-9])/i.test(s)?2:1};
export function confiance(){/* 28 Dec: the reason why the cards let go is mended (places, avant.js): what was held against them is forgotten, once */if(lis('localStorage','cz_carte')!=='28b'){mets('localStorage','cz_carte','28b');mets('localStorage','cz_lache',0);mets('localStorage','cz_prudent',0);mets('sessionStorage','relance',0)}const mort=lis('sessionStorage','cz_vivant');mets('sessionStorage','cz_vivant',1);addEventListener('pagehide',()=>{try{delete sessionStorage.cz_vivant}catch{}});return forte(C3D.carte??'')&&!mort&&Date.now()-(+lis('localStorage','cz_lache')||0)>864e5}
/** Waits until the card has done what it was asked so far: nothing more is piled on it before. A browser that never answers is not waited for more than a second and a half. */
export async function digere(gl,ms=1500){const x=gl.getContext(),t=performance.now(),f=x.fenceSync?.(x.SYNC_GPU_COMMANDS_COMPLETE,0);if(!f)return;x.flush();do await dors(document.hidden?0:4);while(performance.now()-t<ms&&!PERTE.on&&x.getSyncParameter(f,x.SYNC_STATUS)!==x.SIGNALED);x.deleteSync(f)}
const connues=new WeakSet;
/** What a shape costs the card: bytes, when it does not have it yet, and triangles. */
export function poids(o){const g=o.geometry;if(!g)return[0,0];let b=0;if(!connues.has(g)){connues.add(g);const A=[...Object.values(g.attributes),g.index],V=new Set;for(const a of A){const t=a&&(a.data?.array??a.array);if(t&&!V.has(t)){V.add(t);b+=t.byteLength}}}const n=g.drawRange.count===1/0?g.index?.count??g.attributes.position?.count??0:g.drawRange.count;return[b,n/3*(o.isInstancedMesh?o.count:1)]}
/** The same, for a picture. */
export const poidsImage=t=>t.mipmaps?.length?t.mipmaps.reduce((s,m)=>s+(m.data?.byteLength??0),0):(t.image?.width??0)*(t.image?.height??0)*4*(t.source?.data?1:0);
/** The great shadow, by handfuls, one over the other: the card never gets more than TRI triangles in one go. L: what may cast it; cam: a camera that sees nothing; lights: whose shadows. */
export const TRI=5e6;
export function tranche(gl,scene,cam,lights,l,premiere){for(const o of l)o.layers.enable(31);for(const o of lights)o.shadow.needsUpdate=true;const c=gl.clear;if(!premiere)gl.clear=()=>{};try{gl.render(scene,cam)}finally{gl.clear=c;for(const o of l)o.layers.disable(31)}}
export const lots=(L,max=5)=>{const R=[];let l=[],b=0,n=0;for(const o of L){const[x,y]=poids(o);if(l.length&&(l.length>=max||b+x>8e6||n+y>TRI)){R.push({l,b,n});l=[];b=n=0}l.push(o);b+=x;n+=y}if(l.length)R.push({l,b,n});return R};
const versees=new WeakSet;let quad=null;
const envoie=(gl,r,l)=>{const av=gl.getRenderTarget(),D=l.map(({g})=>({...g.drawRange}));quad.s.clear();for(const{g}of l){g.setDrawRange(0,0);const m=new T.Mesh(g,quad.m);m.frustumCulled=false;quad.s.add(m)}try{gl.setRenderTarget(r);gl.render(quad.s,quad.c)}finally{l.forEach(({g},k)=>g.setDrawRange(D[k].start,D[k].count));quad.s.clear();gl.setRenderTarget(av)}};
/** The same while one plays: no more than max bytes at a picture (entre: waits for the next one). The great sheets of the crowds (foule.js) send what has just been written in them. */
export async function glisse(gl,L,entre,max=7e5){const G=[],vu=new Set;for(const o of L){const g=o.geometry;if(!g||vu.has(g)||!g.attributes?.position)continue;vu.add(g);const A=[...Object.values(g.attributes),g.index].filter(a=>a?.updateRanges),du=A.reduce((s,a)=>s+a.updateRanges.reduce((q,r)=>q+r.count*a.array?.BYTES_PER_ELEMENT,0),0);if(o.isBatchedMesh){if(versees.has(g)&&!du)continue}else if(versees.has(g)||g.morphAttributes&&Object.keys(g.morphAttributes).length)continue;G.push({g,b:versees.has(g)?du:A.reduce((s,a)=>s+(a.array?.byteLength??0),0)});versees.add(g)}
 if(!G.length||PERTE.on)return;quad??={s:new T.Scene,c:new T.Camera,m:new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,depthTest:false})};const r=new T.WebGLRenderTarget(8,8);try{for(let i=0;i<G.length&&!PERTE.on;){const l=[];let q=0;do{q+=G[i].b;l.push(G[i++])}while(i<G.length&&l.length<12&&q+G[i].b<max);await entre();envoie(gl,r,l)}}finally{r.dispose()}}
/** The shapes of L (objects) go to the card a few at a time, before the first picture that shows them: nothing is drawn, only sent, and the card is waited for every 16 MB. */
export async function verse(gl,L){const G=[];for(const o of L){const g=o.geometry;if(!g||versees.has(g)||!g.attributes?.position||g.morphAttributes&&Object.keys(g.morphAttributes).length)continue;versees.add(g);G.push({g,b:poids(o)[0]})}
 if(!G.length)return 0;quad??={s:new T.Scene,c:new T.Camera,m:new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,depthTest:false})};const r=new T.WebGLRenderTarget(8,8);let i=0,b=0,tot=0;
 try{while(i<G.length&&!PERTE.on){const l=[];let q=0;do{q+=G[i].b;l.push(G[i++])}while(i<G.length&&l.length<40&&q+G[i].b<8e6);envoie(gl,r,l);b+=q;tot+=q;if(b>16e6){b=0;await digere(gl)}}}finally{r.dispose()}return tot}
