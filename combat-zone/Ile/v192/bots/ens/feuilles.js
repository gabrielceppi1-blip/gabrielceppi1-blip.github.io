// Nothing of the menus goes down any more on a PC: a page that is too long is cut into sheets, each with its name in a line (options, history), or goes sideways (credits, weapons to keep). A phone keeps its long pages: a finger is made for them.
import {ligne} from './affiche.js';
const root=document.getElementById('menu'),vu={},petit=()=>innerHeight<481;
const RAW=`
/* nothing may push the menu aside: the browser used to slide it when it showed a word that stuck out */
body.affiche #menu{overflow:clip}
#menu .fe-l{margin:16u 0 0;gap:36u}#menu .at-opt .fe-l+h4{padding-top:24u}body.affiche #menu .at-opt .fe-l button::after{top:92%}
body.affiche #menu .at-opt.fe{overflow:visible;-webkit-mask:none;mask:none;padding-bottom:0}body.affiche #menu .at-opt.fe .rg{min-height:calc(var(--rg)*1u);padding:5u 0}
@media(min-height:481px){body.affiche #menu .at-opt.fe-cr{overflow-x:auto;overflow-y:hidden;padding:0;scrollbar-width:none!important;-webkit-mask:linear-gradient(90deg,#000 calc(100% - 90u),transparent);mask:linear-gradient(90deg,#000 calc(100% - 90u),transparent)}body.affiche #menu .at-opt.fe-cr::-webkit-scrollbar{display:none}body.affiche #menu .fe-cr .cred{height:868u;box-sizing:border-box;padding:18u 0 0;column-width:425u;column-gap:52u;column-fill:auto;font-size:21u;line-height:1.5}
/* the challenges of a career: two columns that hold on the screen */
body.affiche.affiche #menu .v-defis .v-longs{left:930u;right:96u;padding:14u 0 0 40u;overflow:visible;-webkit-mask:none;mask:none;display:grid;grid-template-columns:1fr 1fr;gap:0 40u;align-content:start}#menu .v-longs>.fe-t{grid-column:1/-1;display:flex;gap:26u;align-items:baseline;margin:0 0 14u}body.affiche #menu .v-longs>.fe-d{margin:0 0 19u;min-width:0;text-align:left;white-space:nowrap}body.affiche #menu .v-longs .fe-d .a-moyen{font-size:29u;line-height:1.26}body.affiche #menu .v-longs .fe-d p{margin-top:3u;font-size:21u;line-height:1.25;overflow:hidden;text-overflow:ellipsis}body.affiche #menu .v-longs button.fe-d p b{color:var(--braise);font-weight:700}body.affiche #menu .v-longs button.fe-d:hover p b,#menu.clavier .v-longs button.fe-d:focus p b{color:#fff}#menu .v-longs button.fe-d:hover .v-j::after,#menu.clavier .v-longs button.fe-d:focus .v-j::after{filter:brightness(1.28)}#menu .v-longs .fe-d .v-j::before,#menu .v-longs .fe-d .v-j::after{left:-18u;right:-30u}
body.affiche.affiche #menu .v-defis .v-lit{background:linear-gradient(90deg,transparent 700u,rgba(18,9,23,.80) 960u,rgba(18,9,23,.84))}#menu .v-parties .v-col{left:826u;padding-right:4u;-webkit-mask:none;mask:none}#menu .v-parties .v-col .v-tab{row-gap:14u}#menu .v-parties .fe-l{margin:0 0 20u}
/* the weapon one keeps: three rows that turn sideways */
body.affiche #menu .fen.w_prestige .liste4{display:grid;grid-template-columns:none;grid-template-rows:repeat(3,auto);grid-auto-flow:column;grid-auto-columns:220u;gap:20u 34u;width:calc(100vw - 192u);max-width:none;max-height:none;overflow-x:auto;overflow-y:hidden;-webkit-mask:linear-gradient(90deg,#000 calc(100% - 110u),transparent);mask:linear-gradient(90deg,#000 calc(100% - 110u),transparent)}body.affiche #menu .fen.w_prestige{max-width:none}body.affiche #menu .fen.w_prestige .liste4::-webkit-scrollbar{display:none}}
body.affiche.affiche #menu :is(.v-prestige,.w_prestigedeux) .pza{max-height:none;overflow:visible}body.affiche.affiche #menu .pza .fe-p{align-self:center;font:500 22u/1.3 Affiche;color:var(--mauve)}
body.affiche.affiche #menu .v-prestige .pza{gap:14u 18u}body.affiche.affiche #menu .v-prestige .pza img{width:118u;height:52u}#menu .fen textarea#r_t{padding-top:20u}body.affiche #menu .a-suite [data-choisis]{margin-right:16u}
#menu .v-longs button.fe-d{display:block;text-align:left}
/* the titles of the windows are titles */
body.affiche.affiche #menu .fen h3{font-size:46u;line-height:1.15;padding:0 0 .1em}body.affiche.affiche #menu .cree h1{font-size:64u;line-height:1.1}
/* the search: the names come with their level */
#cherche .cro .cli i small{display:inline;margin-left:12u;font:500 20u/1 Affiche;letter-spacing:0;color:#c6b3c1}#cherche .cro .cli i em{font-style:normal}#cherche .cro .n60 i em{display:none}
/* perks: the three columns stand on the same lines */
#menu .ars .ar-at{align-self:start}`;
{const s=document.createElement('style');s.textContent=RAW.replace(/\*1u\b/g,'*var(--u)').replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');document.head.append(s)}
const min=t=>t.charAt(0).toLowerCase()+t.slice(1),noms=L=>L.length<2?L[0]:[L[0],...L.slice(1).map(min)].slice(0,-1).join(', ')+' et '+min(L.at(-1));
/** The names of the sheets, in a line. */
const onglets=(cle,L,k)=>ligne(L.map((t,i)=>[t,`data-feuille="${cle}:${i}"`,{ici:i===k}]),'fe-l');
/** The options: as many families as fit on one screen, never one cut in two; the line that resets the page stays on each sheet. */
export function options(h,page){if(petit())return h;const M='<section class="opt at-opt">',i=h.indexOf(M);if(i<0)return h;const tete=h.slice(0,i),corps=h.slice(i+M.length);if(page==='credits')return tete+M.replace('at-opt"','at-opt fe-cr"')+corps;
 const f=corps.lastIndexOf('<div class="rg"><span>Remettre cette page'),fin=f<0?'':corps.slice(f),S=(f<0?corps:corps.slice(0,f)).split(/(?=<h4>)/).filter(Boolean),n=s=>(s.match(/class="rg"/g)??[]).length,nom=s=>/<h4>(.*?)<\/h4>/.exec(s)?.[1]??'',pied=fin?59:0;
 if(S.reduce((a,s,k)=>a+(k?92:77)+59*n(s),pied)<=870)return h;
 const F=[];for(const s of S){const H=92+59*n(s),d=F.at(-1);if(d&&d.h+H<=800){d.L.push(s);d.h+=H}else F.push({L:[s],h:H+pied})}
 const k=Math.min(vu['o_'+page]??0,F.length-1),q=F[k],seul=q.L.length<2,R=q.L.reduce((a,s)=>a+n(s),fin?1:0),l=Math.max(44,Math.min(59,(835-(seul?20:92*q.L.length))/R));
 return tete+M.replace('at-opt"',`at-opt fe" style="--rg:${l.toFixed(1)}"`)+onglets('o_'+page,F.map(f=>noms(f.L.map(nom))),k)+(seul?q.L[0].replace(/<h4>.*?<\/h4>/,'<div style="height:calc(20*var(--u))"></div>'):q.L.join(''))+fin}
/** A long list, by sheets of n; what stands over it. */
export const part=(cle,L,n)=>petit()||L.length<=n+3?L:L.slice(Math.min(vu[cle]??0,Math.ceil(L.length/n)-1)*n).slice(0,n);
export const titre=(cle,L,n,t)=>petit()||L.length<=n+3?`<h4>${t}</h4>`:onglets(cle,Array.from({length:Math.ceil(L.length/n)},(_,i)=>i?`${i*n+1} à ${Math.min(L.length,(i+1)*n)}`:`Tes ${n} dernières parties`),Math.min(vu[cle]??0,Math.ceil(L.length/n)-1));
/** The great challenges in two columns; e: {t: the sentence, k: how far, quoi: the reward, note, id when it can be taken, fini}. */
export const defi=(e,jauge)=>e.id?`<button class="fe-d" data-prime="${e.id}">${jauge(e.t,1,'a-moyen')}<p><b>Prendre</b> <span class="a-voix">${min(e.quoi)}</span></p></button>`:`<div class="fe-d${e.fini?' fini':''}">${jauge(e.t,e.k,'a-moyen')}<p class="a-voix">${e.note}</p></div>`;
/** Names of modes, written the same everywhere. */
export const dit=t=>String(t??'').replace('Battle royale','Battle Royale').replace(' · ',', ');
root.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.feuille){const[k,i]=b.dataset.feuille.split(':');vu[k]=+i;return}if(b.dataset.tab)for(const k in vu)delete vu[k];if(b.dataset.choisis){/* the browser's own button speaks the language of the browser */e.stopImmediatePropagation();document.getElementById('r_f')?.click()}},true);
root.addEventListener('change',e=>{if(e.target.id!=='r_f')return;const n=e.target.files[0]?.name,b=root.querySelector('[data-choisis]');if(b)b.textContent=n?n.length>28?n.slice(0,25)+'…':n:'Choisir un fichier'});
root.addEventListener('wheel',e=>{const o=e.target.closest?.('.fe-cr,.liste4');if(o&&Math.abs(e.deltaY)>Math.abs(e.deltaX)&&o.scrollWidth>o.clientWidth)o.scrollLeft+=e.deltaY},{passive:true});
