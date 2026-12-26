// The shop and the soldiers, in the look « affiche » (affiche.js): the live scene, one thing in front of it, one enormous word, the others free in a line at the foot.
// menu.js lends its state and its actions (X); the buttons keep the data it knows (data-achat, data-tenue, data-palier…). Those that only change what is looked at begin with data-vt.
import {grand,action,lien,mots,ligne,objets,p,colonnes,suite as sous} from './affiche.js';
import {LOTS,IDS,duJour,prixDe} from './packs.js';
import {MONTRES,MODELES} from './montres.js';
import {CAMOS,RARES} from './camos.js';
import {TENUES} from './vitrine.js';
import {PARTS,PLACES} from './fusils.js';
import {FONDS} from './boutique.js';
import {EXPLOITS} from './exploits.js';
import {EUROS,euro} from './persos.js';
const RAW=`
/* the line at the foot, from one edge of the screen to the other */
#menu .vt-l{position:absolute;z-index:3;left:0;right:0;bottom:26u;padding:12u 96u 8u!important;gap:44u;height:auto}#menu .vt-l button[data-k=t] .a-im{height:112u;min-width:128u;align-items:end}#menu .vt-l button[data-k=t] img{max-height:none;height:126u;width:132u;max-width:none;object-fit:cover;object-position:50% 0;-webkit-mask:linear-gradient(#000 72%,transparent);mask:linear-gradient(#000 72%,transparent)}
#menu .vt-l button:is([data-k=e],[data-k=m]) .a-im{height:104u;min-width:104u}#menu .vt-l button:is([data-k=e],[data-k=m]) img{height:96u;max-height:96u;width:96u;object-fit:contain}#menu .vt-l button[data-k=e] img{filter:drop-shadow(0 6u 8u rgba(10,4,12,.6))}
/* a paint is shown as a stroke of it, a card as a torn strip */
#menu .vt-l button:is([data-k=c],[data-k=f]) .a-im{height:98u;min-width:206u}#menu .vt-l button:is([data-k=c],[data-k=f]) img{width:206u;height:78u;max-width:none;max-height:none;object-fit:cover;-webkit-mask:var(--p-long) 0 0/100% 100%;mask:var(--p-long) 0 0/100% 100%;filter:brightness(1.25)}#menu .vt-l button:is([data-k=c],[data-k=f]) .a-im::before{left:-14u;right:-20u;top:-2u;bottom:-6u}#menu .vt-l button[data-k=f] .a-im{min-width:270u}#menu .vt-l button[data-k=f] img{width:270u;filter:none}
#menu .vt-l [data-vif] img{animation:vt_vive 14s ease-in-out infinite alternate}@keyframes vt_vive{from{object-position:0 10%}to{object-position:100% 90%}}
#menu .vt-gros{gap:84u}
#menu .vt-h{position:absolute;z-index:3;display:flex;align-items:baseline;gap:18u;white-space:nowrap}#menu .vt-hl{left:96u;bottom:208u;color:var(--mauve);text-shadow:0 0 12u rgba(18,8,20,.7)}#menu .vt-hl:empty{display:none}#menu .vt-d{right:96u;top:150u}
body.affiche #menu:has(.vt-l) .vt-s:not(.vt-q *){bottom:262u}body.affiche #menu .vt-s .a-lien{margin-right:0}
#menu .a-action small{margin-left:12u;font:500 26u/1 Affiche;letter-spacing:0;color:#ffe3d2}#menu .a-action s{opacity:.65}
/* before paying: the page goes dark, the soldier stays */
#menu .fen.a-page{background:none;border:0;padding:0}#menu .vt-q .vt-im{position:absolute;right:150u;bottom:0;height:78%;-webkit-mask:linear-gradient(#000 70%,transparent 96%);mask:linear-gradient(#000 70%,transparent 96%);pointer-events:none}#menu .vt-q .vt-li{position:absolute;left:96u;top:150u;font-size:24u;line-height:1.5}#menu .vt-q .vt-li .a-moyen{display:block;margin-bottom:10u}
@media(max-height:480px){#menu .vt-l{bottom:0;padding:6u 44u 2u!important;gap:26u}#menu .vt-hl{display:none}body.affiche #menu:has(.vt-l) .vt-s:not(.vt-q *){bottom:166u}#menu:has(.vt-l) .a-grand{--b:270!important;font-size:calc(min(var(--t),150)*var(--u))}#menu:has(.vt-s) .a-mots{flex-flow:column wrap;max-height:164u;column-gap:70u}#menu .vt-d{right:44u;top:80u}#menu .vt-q .vt-li{left:44u;top:70u}}
`;
const esc=t=>String(t??'').replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])),bas1=t=>t.charAt(0).toLowerCase()+t.slice(1);
const RAYONS=[['','À la une'],['packs','Packs'],['persos','Personnages'],['vives','Peintures'],['emblemes','Emblèmes'],['montres','Montres'],['fonds','Cartes']];
/** The main action, or a plain word when it is already done. */
const mets=(on,fait,t,d)=>on?`<span class="a-moyen">${fait}</span>`:action(t,d);
const suite=h=>sous(h,'vt-s'),voix=t=>t?`<span class="a-voix">${t}</span>`:'',haut=(t,c='')=>`<div class="vt-h ${c}">${t}</div>`;
/** X: what the menu lends; S: its state, always read afresh. */
export function pages(X){const{me,C,c,V,F,url,fr,emb,EMB,things,PASS,BQ,S}=X;let per='',peint='',arme='',fac='',objet={},montre=null;
{const s=document.createElement('style');s.textContent=RAW.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');document.head.append(s)}
const svg=k=>'data:image/svg+xml,'+encodeURIComponent(emb(k).replace('<svg','<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"')),fichier=n=>F[n]?url(n):'',LISSE='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="4" height="2"><rect width="4" height="2" fill="#4a5258"/></svg>');
/** The cut-out picture of a thing: kind (as in things) and name. */
const im=(k,v)=>k==='t'?V.bust(v):k==='e'?svg(v):k==='m'?fichier(`montre_${v}.webp`):k==='f'?BQ.fond(v):v==='usine'?LISSE:X.tile(v).slice(4,-1).replace(/["']/g,''),nom=(k,v)=>things[k].t(v),possede=(k,v)=>(me[things[k].own]??[]).includes(v),lot=(k,v)=>LOTS[v]&&(k!=='c'||CAMOS[v]?.lot)&&(k!=='t'||TENUES[v]?.lot)?v:'';
/** What it costs, in a few words. */
const cout=(k,v)=>{if(possede(k,v))return'à toi';if(k==='t'&&EUROS[v])return euro(v);if(lot(k,v))return'avec un pack';const n=things[k].p(v);return n?fr(n)+' pièces':'à gagner'};
const passe=(k,v)=>{const i=PASS.findIndex(q=>q[0]===k&&q[1]===v);return i>=0?`palier ${i+1} du passe`:''};
/** Where it can be won without paying. */
const gratuit=(k,v)=>{const q=passe(k,v);if(q)return q;for(const e of EXPLOITS)for(const[m,r]of e.p)if(r[0]===k&&r[1]===v)return`défi « ${bas1(e.t.replace(/[.…]+$/,''))} », ${fr(m)}`;return''};
const chose=(k,v,d,o={})=>[im(k,v),nom(k,v),`${d} data-k="${k}"${k==='c'&&CAMOS[v]?.v?' data-vif="1"':''}`,{note:cout(k,v),...o}],pied=(L,c='')=>objets(L,'pal vt-l '+c);
const pack=(k,d,o={})=>[V.bust(k),LOTS[k].t,`${d} data-k="t"`,{note:BQ.acquis(k)?'à toi':fr(prixDe(k,duJour(me)))+' pièces',...o}];
const prixPack=k=>{const J=duJour(me),n=prixDe(k,J);return`Acheter le pack <small>${n<LOTS[k].p?`<s>${fr(LOTS[k].p)}</s> `:''}${fr(n)} pièces</small>`};
const guns=()=>[...new Set([...me.classe,'M4A1','AK-47','Vector','M2010'])].filter(n=>c.ARMS.some(a=>a.n===n)).slice(0,5),enMain=()=>{const L=guns();return L.includes(arme)?arme:L[0]};
// ---------- The shop ----------
const rayons=(cur)=>mots(RAYONS.map(([k,t])=>[t,`data-vtr="${k}"`,{ici:k===cur,note:k===''?'encore '+X.left().split(' ').slice(0,2).join(' '):''}]));
function boutique(){me.vu.boutique=me.jour;const s=S.sous;
 if(s==='pack')return voir();if(s==='packs')return lots();if(s==='persos')return persos();if(s==='vives'||s==='camos')return peintures(rayons('vives'));if(s==='emblemes')return etale('e',rayons(s));if(s==='montres')return etale('m',rayons(s));if(s==='fonds')return etale('f',rayons(s));
 const J=duJour(me),own=BQ.acquis(J);BQ.pick=J;return rayons('')+grand(LOTS[J].t,{l:1060,max:250,b:374})+suite((own?mets(BQ.porte(J),'Tout est mis','Tout mettre',`data-toutporter="${J}"`):action(prixPack(J),`data-lot="${J}"`))+lien('Voir','data-apercu="0"')+voix(own?'Le pack du jour est déjà à toi':`Pack du jour, vingt pour cent de moins`))
 +haut('Aujourd’hui seulement','vt-hl')+pied(X.vitrine().map(([k,v])=>chose(k,v,`data-achat="${k}:${v}"`)))}
const contenu=k=>{const n=LOTS[k].a.length;return`${n} armes, le personnage, la peinture, une montre, un emblème et une carte`};
function lots(){const k=LOTS[BQ.pick]?BQ.pick:BQ.pick=duJour(me),own=BQ.acquis(k);return rayons('packs')+grand(LOTS[k].t,{l:1060,max:250,b:374})+suite((own?mets(BQ.porte(k),'Tout est mis','Tout mettre',`data-toutporter="${k}"`):action(prixPack(k),`data-lot="${k}"`))+lien('Voir','data-apercu="0"')+voix(LOTS[k].s))+haut(contenu(k),'vt-hl')+pied(IDS.map(q=>pack(q,`data-pack="${q}"`,{ici:q===k})))}
const GENRES={arme:'arme',camo:'peinture',tenue:'personnage',montre:'montre',embleme:'emblème',fond:'carte de joueur'};
/** One pack, thing by thing, in 3D. */
function voir(){const k=BQ.pick,L=LOTS[k],I=BQ.objets(k),own=BQ.acquis(k);BQ.vue=Math.max(0,Math.min(BQ.vue,I.length-1));const o=I[BQ.vue],on=BQ.mis(k,o),col=[];
 if(o.g==='arme'){const A=PLACES.filter(([q])=>o.set[q]).map(([q])=>PARTS[o.set[q]].t);col.push([`${A.length} accessoire${A.length>1?'s':''}, déjà monté${A.length>1?'s':''}`,p('',A.slice(0,2).join(', '))+(A.length>2?p('',A.slice(2,4).join(', ')):'')+(A.length>4?p('',A.slice(4).join(', ')):'')])}
 if(o.g==='montre')col.push(['Modèle',p('',MODELES[MONTRES[k].m])],['À ton poignet gauche',p('Elle donne le vrai temps de la partie')]);if(o.g==='tenue')col.push([TENUES[k].f,p('En jeu, tu vois ses couleurs sur ton bras')]);if(o.g==='camo')col.push(['Peinture',p('Elle va sur toutes tes armes')]);if(o.g==='embleme')col.push(['Emblème',p('Brodé sur ton gilet, et à côté de ton nom')]);if(o.g==='fond')col.push(['Carte de joueur',p('L’image derrière ton nom')]);
 col.push([`Pack ${L.t}`,p(own?'Il est à toi':contenu(k).replace(', la peinture','<br>la peinture'))]);
 return mots(I.map((q,i)=>[q.t===L.t||q.t===LOTS[k].t?GENRES[q.g].replace(/^./,m=>m.toUpperCase()):q.t,`data-vue="${i}"`,{ici:i===BQ.vue}]))+grand(o.t,{l:900,max:225,b:330})+suite((own?mets(on,'C’est mis','Mettre',`data-porter1="${BQ.vue}"`):action(prixPack(k),`data-lot="${k}"`))+(o.g==='arme'?lien('Essayer au stand',`data-essaie="${BQ.vue}"`):'')+lien('Retour aux packs','data-vtr="packs"'))+colonnes(col)}
function persos(){const L=Object.keys(EUROS),k=L.includes(per)?per:per=L.find(q=>!possede('t',q))??L[0],o=TENUES[k],own=possede('t',k),g=gratuit('t',k);return rayons('persos')+grand(o.t,{l:900,max:250,b:374})+suite((own?mets(me.tenue===k,'C’est ton soldat','Prendre',`data-porter="${k}"`):action(`Acheter <small>${euro(k)}</small>`,`data-euro="${k}"`))+voix(own?o.f:'Le paiement arrive avec la sortie du jeu'))
 +haut(own?'':g?'Ou sans payer : '+g:'','vt-hl')+pied(L.map(q=>chose('t',q,`data-vtper="${q}"`,{ici:q===k})),'vt-gros')}
/** The paints, the moving ones first. */
function peintures(M){const V1=Object.keys(CAMOS).filter(k=>CAMOS[k].v),L=[...V1,...Object.keys(CAMOS).filter(k=>!CAMOS[k].v)],k=CAMOS[peint]?peint:peint=V1[0]??L.find(q=>!possede('c',q))??L[0],n=enMain(),o=CAMOS[k],own=possede('c',k),on=own&&C.gun(n).camo===k,g=gratuit('c',k);
 return M+haut(ligne(guns().map(q=>[q,`data-vtarme="${q}"`,{ici:q===n}])),'vt-d')+grand(o.t,{l:900,max:250,b:374})+suite((own?mets(on,`Sur ton ${n}`,`Peindre ton ${n}`,`data-vtpeint="${n}"`)+lien('Peindre toute la classe','data-vtpeint="*"'):action(o.lot?'Voir le pack':`Acheter <small>${fr(o.c)} pièces</small>`,`data-achat="c:${k}"`))+lien('Essayer au stand','data-vtstand="1"')+voix(o.v?'Elle bouge, et tes balles prennent sa couleur':own?'':g?'Ou sans payer : '+g:''))
 +pied(L.map(q=>chose('c',q,`data-vtpnt="${q}"`,{ici:q===k})),'vt-p')}
const SORTE={e:{cur:'embleme',mettre:'Porter',mis:'Tu le portes',d:k=>`data-emb="${k}"`,L:()=>Object.keys(EMB)},m:{cur:'montre',mettre:'Mettre',mis:'À ton poignet',d:k=>`data-montre="${k}"`,L:()=>Object.keys(MONTRES)},f:{cur:'fond',mettre:'Choisir',mis:'Derrière ton nom',d:k=>`data-fond="${k}"`,L:()=>Object.keys(FONDS)}};
/** One thing in front, the others in a line: emblems, watches, cards. */
function etale(q,M){const Z=SORTE[q],L=Z.L(),k=L.includes(objet[q])?objet[q]:objet[q]=L.includes(me[Z.cur])?me[Z.cur]:L[0],own=possede(q,k),on=me[Z.cur]===k,g=gratuit(q,k);
 return M+grand(nom(q,k),{l:920,max:250,b:374})+suite((own?mets(on,Z.mis,Z.mettre,Z.d(k)):lot(q,k)?action('Voir le pack',`data-achat="${q}:${k}"`):things[q].p(k)?action(`Acheter <small>${fr(things[q].p(k))} pièces</small>`,`data-achat="${q}:${k}"`):'')+voix(own?q==='m'?MONTRES[k].s??'':'':lot(q,k)?`Dans le pack ${LOTS[k].t}`:g?'Sans payer : '+g:'')+(q==='m'&&me.montre!=='aucune'?lien('Poignet nu','data-montre="aucune"'):''))
 +pied(L.map(v=>chose(q,v,`data-vtobj="${q}:${v}"`,{ici:v===k})))}
// ---------- The soldiers ----------
const GROUPES=[['','Tous',()=>true],['moi','Les tiens',q=>possede('t',q)],['euro','À acheter',q=>!possede('t',q)&&!!EUROS[q]],['pack','Dans un pack',q=>!possede('t',q)&&!!lot('t',q)]];
function operateurs(){const k=S.pick,o=TENUES[k],own=possede('t',k),T=Object.keys(TENUES),L=T.filter(GROUPES.find(q=>q[0]===fac)[2]),g=gratuit('t',k);
 return mots(GROUPES.map(([f,t,z])=>[t,`data-vtfac="${f||'*'}"`,{ici:f===fac,note:T.filter(z).length+(f?'':' personnages')}]).filter(q=>!/>?^0/.test(q[2].note)))+grand(o.t,{l:900,max:370,b:374})+suite((own?mets(me.tenue===k,'C’est ton soldat','Prendre',`data-porter="${k}"`):lot('t',k)?action('Voir le pack',`data-achat="t:${k}"`):action(`Acheter <small>${euro(k)}</small>`,`data-euro="${k}"`))+voix(own?o.f:lot('t',k)?`${o.f}, dans le pack ${LOTS[k].t}`:g?'Ou sans payer : '+g:o.f)+lien('Son emblème','data-tab="caserne" data-col="emblemes"'))+pied(L.map(q=>chose('t',q,`data-tenue="${q}"`,{ici:q===k,note:me.tenue===q?'en service':cout('t',q)})))}
// ---------- Before paying ----------
/** The window of a pack, and the honest one of a character: no form, no card, nothing is sold yet. */
function fenetre(w){const f=(h,i)=>`<div class="a-voile" data-win=""></div><section class="fen a-page vt-q"><img class="vt-im" src="${V.bust(i)}" alt="">${h}${lien('Fermer','data-win=""','a-ferme')}</section>`,k=w.slice(w.indexOf(':')+1);
 if(/^lot:/.test(w)&&LOTS[k]){const n=prixDe(k,duJour(me)),no=me.argent<n;return f(`<div class="vt-li"><span class="a-moyen">Tout ça est à toi, pour toujours</span>${BQ.objets(k).map(o=>`<div>${o.t} ${voix(GENRES[o.g])}</div>`).join('')}</div>`+grand(LOTS[k].t,{l:1000,max:250})+suite(action(`Acheter <small>${fr(n)} pièces</small>`,`data-prendre="${k}" data-prix="${n}"${no?' disabled':''}`)+(no?`<span class="a-voix">Il te manque ${fr(n-me.argent)} pièces, elles se gagnent en jouant</span>`:voix(`Il te restera ${fr(me.argent-n)} pièces`))),k)}
 if(/^euro:/.test(w)&&EUROS[k]){const g=gratuit('t',k);return f(`<div class="vt-li"><span class="a-moyen">Le paiement arrive avec la sortie du jeu</span><div>Tu ne peux rien payer pour l’instant.</div><div>En attendant, tu peux l’essayer sur ton soldat, sans rien payer.</div>${g?`<div>Tu peux aussi le gagner : ${g}.</div>`:''}</div>`+grand(TENUES[k].t,{l:900,max:330})+suite(action('Essayer',`data-essayer="${k}"`)+voix(euro(k)+' à la sortie')),k)}
 return''}
// ---------- What the scene behind shows ----------
const nus=()=>V.equipe([]).catch?.(()=>{}),soldat=(k,n=me.classe[0],set=C.gun(n).set,camo=C.gun(n).camo)=>{V.view='operateurs';V.side=[.25,1.08];V.wear(k,n,set,camo);nus()},fusil=(n,camo,d=.17)=>{V.view='arme';V.side=[d,1.16];V.weapon(n,C.gun(n).set,camo??C.gun(n).camo)};
function tient(g,k,d){V.view='arme';V.side=[d,1.02];try{const b=BQ.modele(g,k);V.chose(b.g);montre=b.w;montre?.tick(null)}catch{}}
/** True when the page has said itself what stands behind it. */
function scene(){montre=null;const t=S.tab,s=S.sous;if(t==='operateurs'){soldat(S.pick);return true}
 if(t==='boutique'){if(s==='pack'){const o=BQ.objets(BQ.pick)[Math.max(0,BQ.vue)],K=BQ.pick;if(!o)return false;if(o.g==='arme'){V.view='arme';V.side=[.17,1.2];V.weapon(o.n,o.set,K)}else if(o.g==='camo')fusil(me.classe[0],K);else if(o.g==='tenue')soldat(K,LOTS[K].a[0][0],LOTS[K].a[0][1],K);else tient(o.g,K,.22);return true}
  if(s==='persos'){soldat(per||Object.keys(EUROS).find(q=>!possede('t',q))||'foret');return true}if(s==='vives'||s==='camos'){fusil(enMain(),CAMOS[peint]?peint:Object.keys(CAMOS).find(k=>CAMOS[k].v)??Object.keys(CAMOS).find(q=>!possede('c',q)));return true}
  const q={emblemes:'e',montres:'m',fonds:'f'}[s];if(q){const Z=SORTE[q];tient(Z.cur,objet[q]??(me[Z.cur]==='aucune'?'service':me[Z.cur]),.22);return true}const K=s==='packs'&&LOTS[BQ.pick]?BQ.pick:duJour(me);soldat(K,LOTS[K].a[0][0],LOTS[K].a[0][1],K);return true}
 return false}
setInterval(()=>{if(montre&&!document.hidden&&document.getElementById('menu')?.style.display!=='none')montre.tick(null)},500);
const PAGES={operateurs,boutique};
/** The buttons that only belong to these pages; true when nothing else has to be done. */
function clic(d){if(d.vtr!==undefined){X.aller('boutique',d.vtr);X.draw();return true}if(d.vtper){per=d.vtper;X.draw();return true}if(d.vtpnt){peint=d.vtpnt;X.draw();return true}if(d.vtarme){arme=d.vtarme;X.draw();return true}
 if(d.vtobj){const i=d.vtobj.indexOf(':');objet[d.vtobj.slice(0,i)]=d.vtobj.slice(i+1);X.draw();return true}if(d.vtfac){fac=d.vtfac==='*'?'':d.vtfac;X.draw();return true}
 if(d.vtpeint){if(possede('c',peint)){for(const n of d.vtpeint==='*'?me.classe:[d.vtpeint])C.gun(n).camo=peint;X.mine();C.save();c.ding();X.say(CAMOS[peint].t+' : c’est peint')}return true}
 /* in the hands before paying: one's own paint comes back with the next match */if(d.vtstand){const a=c.ARMS.find(a=>a.n===enMain());X.mine();c.paint(a,peint);X.essaie(c.ARMS.indexOf(a));return true}
 return false}
// ---------- After each drawing: what is chosen in the line comes to the middle, once ----------
const root=document.getElementById('menu');let etait='';
new MutationObserver(()=>{if(!PAGES[S.tab])return void(etait='');const o=root.querySelector('.vt-l'),cle=[S.tab,S.sous,fac].join();if(o&&cle!==etait){const b=o.querySelector('.ici');if(b)o.scrollLeft=b.offsetLeft+b.offsetWidth/2-o.clientWidth/2}etait=cle}).observe(root,{childList:true});
return{a:t=>!!PAGES[t],page:t=>PAGES[t](),scene,clic,fenetre}}
