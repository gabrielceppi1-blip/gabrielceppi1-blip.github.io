// The characters of the shop, with their price in euros, and the clan of the player. Nothing is sold here: the window says so, and he can be seen on the soldier for free.
import {TENUES} from './vitrine.js';
import {RARE,RARES} from './camos.js';
import {EXPLOITS} from './exploits.js';
import {clan,mien,nu} from './noms.js';
/** Fixed prices, the rarest the dearest. */
export const EUROS={foret:1.99,nuit:1.99,neige:2.99,brique:3.19,acier:3.50,ocre:3.99};
export const euro=k=>EUROS[k]?EUROS[k].toFixed(2).replace('.',',')+' €':'';
const RAW=`
#menu .bqp{position:absolute;left:var(--m);right:var(--m);top:calc(var(--hh) + 184u);bottom:84u;display:grid;grid-template-columns:repeat(6,1fr);gap:12u}
#menu .bqp button{position:relative;overflow:hidden;text-align:left;background:radial-gradient(circle at 50% 34%,rgba(96,111,118,.95),rgba(18,23,26,.97) 72%);border:1px solid var(--li);border-bottom:6u solid var(--r)!important}#menu .bqp button:hover{border-color:#fff}
#menu .bqp img{position:absolute;left:50%;top:2%;height:86%;transform:translateX(-50%);filter:brightness(1.12);transition:transform .5s cubic-bezier(.2,.8,.2,1)}#menu .bqp button:hover img{transform:translateX(-50%) scale(1.035)}
#menu .bqp span{position:absolute;left:0;right:0;bottom:0;padding:70u 18u 16u;background:linear-gradient(0deg,rgba(7,9,10,.97) 58%,transparent)}#menu .bqp small{display:block;font-size:18u;line-height:1.2;color:#c5cdce}#menu .bqp b{display:block;font-weight:700;font-size:40u;line-height:1;text-transform:uppercase}
#menu .bqp em{display:inline-block;margin:12u 0 10u;padding:5u 16u 7u;font-style:normal;font-weight:700;font-size:30u;line-height:1;background:var(--ac);color:var(--acn)}#menu .bqp em.a{background:none;padding:5u 0 7u;color:var(--ok)}
#menu .fen .prixe{margin:0;color:#fff;font-weight:700;font-family:var(--titre);font-size:46u;line-height:1}#menu .fen .lot.pe{background:radial-gradient(circle at 50% 34%,rgba(96,111,118,.95),rgba(18,23,26,.97) 72%)}#menu .fen .lot.pe img{left:0;width:100%;top:3%;height:97%}
#menu .cl{font-style:normal;color:var(--ac)}/* one more line on the card: the others stand closer */#menu .profil h2 .lg{display:block;font-size:37u;line-height:1.05}#menu .profil .ident{margin-top:12u;padding:7u 0}#menu .profil .maspe{margin-top:8u;padding:9u 0!important}#menu .profil .pb .bt{min-height:0;height:46u;padding:0 4u;font-size:20u;white-space:nowrap}#menu .profil .champ{margin-top:0;border-top:0}#menu .champ input{width:150u;height:42u;margin:0;padding:0 12u;font:700 26u var(--titre,inherit);letter-spacing:.12em;text-transform:uppercase;text-align:center;color:#fff;background:rgba(0,0,0,.45);border:1px solid rgba(255,255,255,.34)}#menu .champ input::placeholder{color:rgba(255,255,255,.32)}#menu .champ input:focus{border-color:var(--ac);outline:none}#menu .champ small{flex:1;font-size:18.5u;line-height:1.15;text-align:right}#menu .champ small.non{color:#ff8f7c}
@media(max-height:480px){#menu .bqp{top:calc(var(--hh) + 74u);bottom:10u}#menu .bqp b{font-size:28u}#menu .bqp em{font-size:24u;margin:6u 0}#menu .bqp span{padding:40u 10u 8u}#menu .bqp small{font-size:15u}#menu .champ input{height:36u}}
`;
const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
/** The name of the player, his clan in colour. */
export const nomBeau=(me,sinon='Joueur')=>{const c=clan(me.clan);return`<span class="nomc${(c?c.length+3:0)+(me.nom?.length??0)>14?' lg':''}">${c?`<i class="cl">[${c}]</i> `:''}${esc(me.nom||sinon)}</span>`};
/** The field of the clan, on the page of the player's card. */
export const champClan=me=>`<div class="ident champ"><span>Clan</span><input type="text" id="c_clan" maxlength="4" placeholder="CLAN" autocomplete="off" spellcheck="false" value="${clan(me.clan)}"><small>4 lettres au plus, devant ton nom</small></div>`;
/** X: what the menu lends; PASS: the steps of the pass. */
export function persos(X){const{me,V,C,root,title,pills,bas,NAV,PASS,left}=X;
{const s=document.createElement('style');s.textContent=RAW.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');document.head.append(s)}
/** Where he can be won without paying. */
const gratuit=k=>{const i=PASS.findIndex(p=>p[0]==='t'&&p[1]===k);if(i>=0)return'palier '+(i+1)+' du passe de combat';for(const q of EXPLOITS)for(const[m,r]of q.p)if(r[0]==='t'&&r[1]===k)return{niveau:'niveau '+m,kills:m.toLocaleString('fr-FR').replace(/\u202f/g,' ')+' éliminations',vague:'manche '+m+' en zombies'}[q.id]??'un défi de carrière';return''};
root.addEventListener('input',e=>{const i=e.target;if(i.id!=='c_clan')return;const p=i.selectionStart,v=i.value.normalize('NFD').replace(/[^a-z0-9]/gi,'').toUpperCase().slice(0,4);if(i.value!==v){i.value=v;i.setSelectionRange(p,p)}me.clan=clan(v);const non=v&&!me.clan,s=i.nextElementSibling;s.className=non?'non':'';s.textContent=non?'Pas celui-là, choisis-en un autre':me.clan?'Enregistré : tes amis le verront':'Pas de clan';for(const n of root.querySelectorAll('.nomc'))n.outerHTML=nomBeau(me);C.save()});
return{
 page:cachets=>'<div class="sombre"></div>'+title('Boutique','','Le paiement arrive avec la sortie du jeu')+cachets+`<section class="bqp">${Object.keys(EUROS).map(k=>{const o=TENUES[k],own=me.tenues.includes(k),g=gratuit(k);return`<button ${own?`data-essayer="${k}"`:`data-euro="${k}"`} style="--r:${RARE[o.r]}"><img src="${V.bust(k)}" alt=""><span><small>${o.f} · ${RARES[o.r]}</small><b>${o.t}</b><em class="${own?'a':''}">${own?'Acquis':euro(k)}</em><small>${own?'Il est à toi':g?'Gratuit : '+g:''}</small></span></button>`}).join('')}</section>`+bas(NAV),
 /** No form, no card, no purchase. */
 fen(k){const o=TENUES[k],g=gratuit(k);if(!EUROS[k])return'';return`<h3>${o.t}</h3><div class="lot pe"><img src="${V.bust(k)}" alt=""></div><p class="prixe">${euro(k)}</p><p><b>Le paiement arrive avec la sortie du jeu.</b> En attendant, tu peux l’essayer sur ton soldat, sans rien payer.${g?` Tu peux aussi le gagner : ${g}.`:''}</p><button class="bt bleu" data-essayer="${k}">Essayer</button>`}}}
export{mien,nu};
