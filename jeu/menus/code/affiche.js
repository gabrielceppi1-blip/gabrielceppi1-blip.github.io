// AFFICHE: the look of the menus from 1.9 on. A film poster: the picture fills the screen, the words lie in it. No box, no line, no card, no capitals everywhere.
// Three sizes: one enormous word (grand), 46 (.a-moyen) and 24 (the rest). Bone white for what is read, mauve for what is said low (.a-voix), light ember for what is clicked (.a-lien), red PAINT behind what is chosen and behind the one main action.
// HOW TO USE IT (the pages): everything goes in the class body.affiche #menu. Start a page with fond('arsenal') when it has a still picture (nothing: the live scene shows), then ombre(), grand('Arsenal'), mots([...]) etc.
//   grand(word,{l,max,b})      the enormous word; it finds its own size: l = width it may take (1010), max = tallest letter size (380), b = its foot counted from the bottom of the screen (345)
//   action(label,data)         the main action of the page, on its stroke of paint (one a page)
//   lien(label,data)           a word one can click
//   mots([[label,data,{ici,note,neuf,hors}],…])   the tall list at the top left
//   ligne([[label,data,{ici,neuf}],…])            choices in a line (families, tabs of a page): the chosen one is underlined with paint
//   objets([[picture,name,data,{ici,note,neuf,hors}],…])   cut-out objects in a line that scrolls (class a-objets, put it where you want)
//   colonnes([[title,html],…]) the columns at the bottom; p(...) = one line of a column
//   suite(html)                the line under the enormous word (action, choices, short sentence)
// The ground itself (jouer.js, the hooks of menu.js, the pictures) is in v19/style_commun: put affiche.js and jouer.js in your neuf/, corr_socle.json BEFORE your own corrections, f/* in your f/, banc.cjs in your banc/. menu.js calls installe() and pose() by itself.
// The chosen thing always has the class « ici »: only what has just been chosen sees its paint pulled (pose() finds out by itself).
import {bytes} from './monde.js';
const F=window.FICHIERS??{};
/** Width of each letter of the enormous face, in hundredths of its size. */
const LARG={A:44,B:43,C:42,D:43,E:32,F:31,G:43,H:43,I:20,J:27,K:43,L:33,M:63,N:48,O:44,P:42,Q:44,R:43,S:41,T:38,U:43,V:44,W:67,X:46,Y:45,Z:35,f:28,i:19,j:21,l:19,m:62,r:30,t:26,w:65,c:39,s:39,z:36,'î':19,'ï':19,'œ':64,'É':32,'È':32,' ':15,'-':21,'.':17,',':15,'’':17,'!':19,'?':32,1:24};
const chasse=t=>{let n=0;for(const c of t)n+=(LARG[c]??41)/100-.012;return n};
const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
/** The enormous word (its text is not HTML). */
export function grand(t,{s=36,b=345,cl='',st=''}={}){t=String(t);const w=78;return`<h1 class="a-grand ${cl}" style="--t:${s};--b:${b};font-stretch:${w.toFixed(0)}%;${st}">${esc(t)}</h1>`}
const neuf=o=>o?.neuf?'<i class="a-neuf"></i>':'',cl=(o,x='')=>[x,o?.ici?'ici':'',o?.hors?'hors':''].filter(Boolean).join(' ');
export const action=(t,d='',cls='')=>`<button class="a-action a-moyen ${cls}" ${d}><span>${t}</span></button>`;
export const lien=(t,d='',cls='')=>`<button class="a-lien ${cls}" ${d}>${t}</button>`;
export const mots=(L,cls='')=>`<nav class="a-mots ${cls}">${L.map(([t,d,o])=>`<button class="a-moyen ${cl(o)}" ${d}><span>${t}</span>${o?.note?`<small>${o.note}</small>`:''}${neuf(o)}</button>`).join('')}</nav>`;
export const ligne=(L,cls='')=>`<div class="a-ligne ${cls}">${L.map(([t,d,o])=>`<button class="${cl(o)}" ${d}>${t}${neuf(o)}</button>`).join('')}</div>`;
export const objets=(L,cls='')=>`<div class="a-objets ${cls}">${L.map(([i,t,d,o])=>`<button class="${cl(o)}" ${d}><span class="a-im"><img src="${i}" alt=""></span><b>${t}</b>${o?.note?`<small>${o.note}</small>`:''}${neuf(o)}</button>`).join('')}</div>`;
export const p=(t,x='')=>`<p>${t}${x?` <b>${x}</b>`:''}</p>`;
export const colonnes=(L,cls='')=>`<section class="a-bas ${cls}">${L.filter(Boolean).map(([t,h,c=''])=>`<div class="${c}"><h4>${t}</h4>${h}</div>`).join('')}</section>`;
export const suite=(h,cls='')=>`<div class="a-suite ${cls}">${h}</div>`;
/** The shade under the words; forte: a page full of text. */
export const ombre=(forte=false)=>`<div class="a-ombre${forte?' forte':''}"></div>`;
/** The still picture of the page (aff_fond_k.webp, and aff_figure_k.webp that stands in front of the word m). It stays from one drawing to the next and melts into the following one. */
export const fond=(k,m='',o={})=>`<i class="a-fond" data-afond="${k}" data-amot="${m?encodeURIComponent(grand(m,o)):''}"></i>`;
// ---------- The still pictures ----------
const urls={},url=n=>F[n]&&!F[n].attend?urls[n]??=URL.createObjectURL(new Blob([bytes(n)],{type:'image/webp'})):'';
let scene=null,vu='',opaque=0;const plans={};
function plan(k,m){let e=plans[k];if(!e){e=plans[k]=document.createElement('div');e.className='a-plan';e.innerHTML='<img class="loin" alt=""><div></div><img class="pres" alt="">'}const[a,w,b]=e.children;/* on Montambre 2 the Battle Royale shows its island, the picture of the loading screen */const ile=k==='royale'&&window.M2?.RN?.m2&&F['entree_1.webp'];if(ile)e.classList.add('ile');for(const[i,n]of[[a,ile?'entree_1.webp':'aff_fond_'+k+'.webp'],[b,ile?'':'aff_figure_'+k+'.webp']])if(!i.getAttribute('src')){const u=url(n);if(u)i.src=u;else if(F[n]?.attend)F[n].attend.then(()=>{const u=url(n);if(u)i.src=u},()=>{});i.style.display=F[n]?'':'none'}if(e.m!==m){e.m=m;w.innerHTML=m}return e}
/** Puts a drawn page in the menu: the pictures stay, and only what is newly chosen gets its paint pulled. */
export function pose(e,h){const nom=b=>(b.className.replace(/\b(ici|a-tire)\b/g,'')+JSON.stringify(b.dataset)).replace(/\s+/g,''),avant=new Set([...e.querySelectorAll('.ici')].map(nom));if(!scene){scene=document.createElement('div');scene.className='a-scene'}
 for(const n of[...e.childNodes])if(n!==scene)n.remove();if(scene.parentNode!==e)e.prepend(scene);scene.insertAdjacentHTML('afterend',h);const L=e.querySelectorAll('.ici');for(const b of L)if(!avant.has(nom(b)))b.classList.add('a-tire');
 montre(e.querySelector('.a-fond')?.dataset.afond??'')}
/** Another still picture (none: the live scene), without drawing the page again. */
export function montre(k){if(!scene)return;if(k){const q=plan(k,'');if(q.parentNode!==scene)scene.append(q);if(k!==vu){scene.append(q);void q.offsetWidth;q.classList.add('la')}else q.classList.add('la')}
 if(k!==vu){const va=vu;vu=k;opaque=k?performance.now()+500:0;/* the one that was there goes when the new one covers it */setTimeout(()=>{for(const n in plans)if(n!==vu)plans[n].classList.remove('la')},k?420:0);if(!k&&va)plans[va]?.classList.remove('la')}}
/** True when a still picture covers everything: the scene behind need not be drawn. */
export const plein=()=>!!vu&&!!opaque&&performance.now()>opaque&&!!plans[vu]?.children[0].complete&&!!plans[vu].children[0].naturalWidth;
// ---------- The look ----------
const RAW=`
body.affiche #menu,body.affiche #cherche{--os:#f3e9e2;--mauve:#c6b3c1;--braise:#ffb48f;--nuit:#120a16;--m:96u;--hh:118u;--ac:#ef6a3c;--acn:#fff8ee;--ac2:rgba(239,106,60,.2);--fd:transparent;--fd2:transparent;--li:transparent;--tx:var(--os);--gr:var(--mauve);--ok:#cfe0a4;--no:#ff8d6e;--titre:Affiche,"Segoe UI",sans-serif;--texte:Affiche,"Segoe UI",sans-serif;color:var(--os);font:500 24u/1.35 Affiche,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
body.affiche #menu *{text-transform:none!important;border-radius:0}body.affiche #menu .ombre{background:linear-gradient(rgba(15,14,18,.86),rgba(15,14,18,.42) 11%,transparent 24%),linear-gradient(0deg,rgba(15,14,18,.94),rgba(15,14,18,.74) 17%,rgba(15,14,18,.18) 34%,transparent 46%),linear-gradient(90deg,rgba(15,14,18,.62),rgba(15,14,18,.30) 32%,transparent 56%)}
body.affiche #menu:has(.a-fond) .ombre,body.affiche #menu:has(.a-ombre) .ombre,body.affiche #menu:has(.a-ombre) .sombre{display:none}body.affiche #menu .sombre{background:rgba(15,14,18,.84)}
#menu .a-ombre{position:absolute;inset:0;pointer-events:none;background:linear-gradient(rgba(15,14,18,.80),rgba(15,14,18,.36) 11%,transparent 22%),linear-gradient(0deg,rgba(15,14,18,.80),rgba(15,14,18,.36) 18%,transparent 32%)}#menu .a-ombre.forte{background:rgba(15,14,18,.84)}
#menu .a-fond{display:none}#menu .a-scene{position:absolute;inset:0;pointer-events:none;overflow:hidden}#menu .a-plan{position:absolute;inset:0;opacity:0;transition:opacity .35s ease;will-change:opacity}#menu .a-plan.la{opacity:1}#menu .a-plan img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform-origin:62% 45%}#menu .a-plan.ile .loin{object-position:70% 42%}#menu .a-plan.la .loin{animation:a_loin 26s cubic-bezier(.3,0,.5,1) infinite alternate}#menu .a-plan.la .pres{animation:a_pres 26s cubic-bezier(.3,0,.5,1) infinite alternate}@keyframes a_loin{to{transform:scale(1.03)}}@keyframes a_pres{to{transform:scale(1.05)}}@media(prefers-reduced-motion:reduce){#menu .a-plan img{animation:none!important}}
/* the enormous word, printed and worn */
#menu .a-grand{position:absolute;left:96u;margin:0;font-family:Affiche;font-weight:700;font-size:calc(var(--t)*var(--u));font-stretch:75%;letter-spacing:-.012em;line-height:.8;white-space:nowrap;color:#fff8ee;z-index:3;padding:0;pointer-events:none;text-shadow:0 0 14u rgba(15,14,18,.85),0 0 4u rgba(15,14,18,.5)}
#menu .a-grand{bottom:calc((var(--b) - 8)*var(--u))}
#menu .a-moyen{font-family:Affiche;font-weight:700;font-stretch:78%;letter-spacing:-.012em;font-size:46u;line-height:1.18}#menu .a-voix{color:var(--mauve)}#menu .a-nb{font-weight:700;color:var(--os)}
#menu :is(.a-voix,.a-ligne,.a-bas,.a-suite,.a-lien,.a-objets){text-shadow:0 0 12u rgba(15,14,18,.7),0 1u 3u rgba(15,14,18,.45)}
#menu .a-neuf{display:inline-block;width:9u;height:9u;margin-left:8u;border-radius:50%!important;background:#ff6a35;vertical-align:.42em;box-shadow:0 0 8u rgba(255,106,53,.8)}
/* paint: pulled from left to right */
@keyframes a_tire{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
#menu .a-mots{position:absolute;z-index:3;left:96u;top:126u;display:flex;flex-direction:column;align-items:flex-start}#menu .a-mots button{position:relative;padding:0 14u 0 0;color:#e8dbd8;text-shadow:0 0 22u rgba(15,14,18,.8),0 0 5u rgba(15,14,18,.35);white-space:nowrap}#menu .a-mots button>*{position:relative}#menu .a-mots small{font:500 24u/1 Affiche;letter-spacing:0;margin-left:16u;color:#dccbd2}
#menu .a-mots button::before{content:"";position:absolute;left:-34u;right:-46u;top:4%;bottom:2%;background:var(--p-mot) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}#menu .a-mots button:is(:hover,.ici)::before,#menu.clavier .a-mots button:focus::before{clip-path:inset(0)}#menu .a-mots button:not(.ici)::before{opacity:.55}#menu.clavier .a-mots .ici:focus::before{filter:brightness(1.3)}#menu .a-mots .a-tire::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-mots button:is(:hover,.ici,:focus){color:#fff8ee}#menu .a-mots .ici small{color:#ffe3d2}#menu .a-mots .hors{opacity:.5}
#menu .a-action{position:relative;padding:9u 62u 11u 30u!important;margin-left:-30u;color:#fff8ee;background:none;white-space:nowrap;text-shadow:0 0 10u rgba(60,10,0,.4)}#menu .a-action span{position:relative}#menu .a-action::before{content:"";position:absolute;inset:0;background:var(--p-long) 0 0/100% 100%;transition:filter .15s}#menu .a-action:hover::before,#menu.clavier .a-action:focus::before{filter:brightness(1.28)}#menu.clavier .a-action:focus::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-action[disabled]{opacity:.45;cursor:default}
#menu .a-lien{position:relative;color:var(--braise);font-weight:600;white-space:nowrap}#menu .a-lien:hover{color:#fff}
#menu .a-ligne{display:flex;gap:34u;white-space:nowrap}#menu .a-ligne button{position:relative;color:#dccfd3;white-space:nowrap}#menu .a-ligne button:hover{color:#fff}#menu .a-ligne .ici{color:#fff;font-weight:700}
#menu :is(.a-ligne button,.a-lien,.a-mince)::after{content:"";position:absolute;left:-6u;right:-16u;top:88%;height:12u;background:var(--p-fin) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1);pointer-events:none}#menu :is(.a-ligne button,.a-lien,.a-mince):hover::after,#menu .a-ligne .ici::after,#menu.clavier :is(.a-ligne button,.a-lien,.a-mince):focus::after{clip-path:inset(0)}#menu .a-ligne .a-tire::after{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu.clavier :is(.a-ligne button,.a-lien,.a-mince):focus{color:#fff}
/* cut-out objects standing in the picture */
#menu .a-objets{display:flex;gap:48u;align-items:flex-end;overflow-x:auto;overflow-y:hidden;scrollbar-width:none!important;padding:10u 40u 14u 26u}#menu .a-objets button{position:relative;flex:none;display:flex;flex-direction:column;align-items:center;color:#dccfd3;font-weight:500;white-space:nowrap}#menu .a-objets .a-im{position:relative;display:grid;place-items:center;height:84u;min-width:150u}#menu .a-objets img{position:relative;max-width:190u;max-height:74u;filter:brightness(1.4) drop-shadow(0 6u 8u rgba(10,4,12,.6))}#menu .a-objets b{font-weight:500}#menu .a-objets small{font-size:20u;line-height:1.2;color:var(--mauve)}
#menu .a-objets .a-im::before{content:"";position:absolute;left:-22u;right:-30u;top:8u;bottom:4u;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}#menu .a-objets button:is(:hover,.ici) .a-im::before,#menu.clavier .a-objets button:focus .a-im::before{clip-path:inset(0)}#menu .a-objets button:not(.ici) .a-im::before{opacity:.5}#menu .a-objets .a-tire .a-im::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-objets :is(.ici,:hover){color:#fff}#menu .a-objets .ici b{font-weight:700}#menu .a-objets .hors img{filter:brightness(.35) saturate(.3)}#menu .a-objets .hors b{color:var(--mauve)}
/* under the word, and the foot of the poster */
#menu .a-suite{position:absolute;z-index:3;left:96u;bottom:232u;display:flex;align-items:center;gap:32u;white-space:nowrap}#menu .a-bas{position:absolute;z-index:3;left:96u;right:96u;bottom:50u;display:flex;justify-content:space-between;gap:40u;line-height:1.35}#menu .a-bas>div{min-width:0}#menu .a-bas h4{font:500 24u/1.35 Affiche!important;letter-spacing:0!important;color:var(--mauve)!important}#menu .a-bas p{margin:0;font:inherit;color:var(--os);white-space:nowrap}#menu .a-bas p i{color:var(--mauve);margin-left:.4em;font-style:normal}#menu .a-bas b{font-weight:700}
`;
export const AFFICHE_CSS=RAW.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');
/** Once, when the menus are made: the look, the letters, the paint. */
export function installe(){const s=document.createElement('style');s.textContent=AFFICHE_CSS;document.head.append(s);document.body.classList.add('affiche');
 const quand=(n,f)=>{if(!F[n])return;if(F[n].attend)F[n].attend.then(()=>f(bytes(n)),()=>{});else try{f(bytes(n))}catch{}};
 quand('police_bricolage.woff2',b=>{const q=new FontFace('Affiche',b,{weight:'200 800',stretch:'75% 100%'});q.load().then(()=>document.fonts.add(q),()=>{})});
 // As data, not as blobs: a mask must be readable even when the page is opened from a folder.
 const data=b=>{let t='';for(let i=0;i<b.length;i+=8192)t+=String.fromCharCode(...b.subarray(i,i+8192));return`url(data:image/webp;base64,${btoa(t)})`};for(const[v,n]of[['--usure','aff_usure'],['--p-mot','aff_trait_mot'],['--p-long','aff_trait_long'],['--p-fin','aff_trait_fin']])quand(n+'.webp',b=>document.documentElement.style.setProperty(v,data(b)))}
