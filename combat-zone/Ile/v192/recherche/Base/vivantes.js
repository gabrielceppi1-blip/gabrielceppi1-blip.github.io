// The page of the shop for the living paints: eight matters on the left, the weapon that turns in the middle, the card on the right.
import {VIFS,NOMS} from './eclats.js';
import {RARE,RARES} from './camos.js';
const RAW=`
#menu .bvl{position:absolute;left:var(--m);top:calc(var(--hh) + 184u);bottom:84u;width:610u;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:10u}
#menu .bvl button{position:relative;overflow:hidden;background:#12171a;border:1px solid var(--li);border-bottom:5u solid var(--r)!important}#menu .bvl button:hover{border-color:#fff}#menu .bvl .ici{box-shadow:0 0 0 4u var(--ac)}
#menu .bvl i{position:absolute;inset:-6%;background:center/125% auto;animation:bvive 26s ease-in-out infinite alternate}#menu .bvl button:nth-child(2n) i{animation-duration:33s;animation-direction:alternate-reverse}
@keyframes bvive{from{background-position:0 20%}to{background-position:100% 80%}}
#menu .bvl span{position:absolute;left:0;right:0;bottom:0;padding:30u 13u 9u;background:linear-gradient(0deg,rgba(7,9,10,.92) 40%,transparent);text-align:left}#menu .bvl b{display:block;font-weight:700;font-size:25u;line-height:1.05;text-transform:uppercase}#menu .bvl em{display:block;margin-top:3u;font-style:normal;font-weight:600;font-size:20u;color:#d9dfdf}#menu .bvl em.a{color:var(--ok)}
#menu .bvb{position:relative;height:34u;margin:2u 0 6u;overflow:hidden;border:1px solid var(--li);background:rgba(6,8,9,.8)}#menu .bvb u{position:absolute;top:50%;height:4u;margin-top:-2u;width:46%;left:-50%;border-radius:4u;background:linear-gradient(90deg,transparent,var(--b) 70%,#fff);box-shadow:0 0 12u var(--b);animation:bvtir 1.5s linear infinite}#menu .bvb u:nth-child(2){animation-delay:-.55s;top:32%}#menu .bvb u:nth-child(3){animation-delay:-1s;top:68%}
@keyframes bvtir{0%{left:-50%}55%,100%{left:112%}}
#menu .bva{position:absolute;left:calc(var(--m) + 632u);bottom:84u;display:flex;gap:7u}#menu .bva button{height:48u;padding:0 18u;font-weight:600;font-size:21u;background:var(--fd);border:1px solid var(--li);color:#c3cacb}#menu .bva .ici{background:var(--ac);color:var(--acn)}
@media(max-height:480px){#menu .bvl{top:calc(var(--hh) + 124u);bottom:10u}#menu .bva{bottom:10u}}
`;
export function vivantes(X){const{me,V,C,ARMS,c,title,bas,NAV,fr,COIN,tile,draw,say}=X;let pick=NOMS[0],gun='';
{const s=document.createElement('style');s.textContent=RAW.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');document.head.append(s)}
const css=b=>`rgb(${b.map(x=>Math.round(255*Math.sqrt(x))).join()})`,armes=()=>[...new Set([...me.classe,'M4A1','AK-47','Vector','M2010'])].filter(n=>ARMS.some(a=>a.n===n)).slice(0,5),arme=()=>armes().includes(gun)?gun:gun=armes()[0];
function page(cachets){const k=pick,P=VIFS[k],own=me.camos.includes(k),n=arme(),on=own&&C.gun(n).camo===k,tout=own&&me.classe.every(q=>C.gun(q).camo===k);
 return title('Boutique','','Elles bougent sur l’arme, et tes balles prennent leur couleur')+cachets+`<section class="bvl">${NOMS.map(q=>`<button data-vive="${q}" class="${q===k?'ici':''}" style="--r:${RARE[VIFS[q].r]}"><i style='background-image:${tile(q)}'></i><span><b>${VIFS[q].t}</b>${me.camos.includes(q)?'<em class="a">Acquise</em>':`<em>${COIN}${fr(VIFS[q].c)}</em>`}</span></button>`).join('')}</section>
 <div class="bva">${armes().map(q=>`<button data-vivearme="${q}" class="${q===n?'ici':''}">${q}</button>`).join('')}</div>
 <section class="bqd" style="--r:${RARE[P.r]}"><small>${RARES[P.r]} · Peinture vivante</small><h2>${P.t}</h2><p>${P.d}</p><small>Ses balles</small><div class="bvb">${[0,1,2].map(i=>`<u style="--b:${css(P.b[i%P.b.length])}"></u>`).join('')}</div>${own?`<button class="bt ${on?'v':'bleu'}" data-vivemet="${n}" ${on?'disabled':''}>${on?'Posée sur ton '+n:'Poser sur ton '+n}</button>${tout?'':'<button class="bt" data-vivemet="classe">Poser sur toute ma classe</button>'}`:`<button class="bt bleu" data-achat="c:${k}">${COIN}${fr(P.c)} · Acheter</button>`}<button class="bt" data-viveessai="1">Essayer au stand</button></section>`+bas(NAV,'<span class="tourne">Glisse avec la souris pour faire tourner</span>')}
function scene(){const n=arme();V.view='musee';V.side=[-.03,1.42];V.weapon(n,C.gun(n).set,pick)}
function clic(d){if(d.vive&&VIFS[d.vive]){pick=d.vive;draw();return true}if(d.vivearme){gun=d.vivearme;draw();return true}
 if(d.vivemet){if(me.camos.includes(pick)){for(const n of d.vivemet==='classe'?me.classe:[d.vivemet])C.gun(n).camo=pick;X.mine();C.save();X.ding();say(VIFS[pick].t+' : c’est posé')}draw();return true}
 /* in the hands before paying: one's own paint comes back with the next match */if(d.viveessai){const a=ARMS.find(a=>a.n===arme());X.mine();c.paint(a,pick);X.essaie(ARMS.indexOf(a));return true}return false}
return{page,scene,clic,get pick(){return pick},set pick(k){if(VIFS[k])pick=k}}}
