// The big screens of a match: where one is about to fight, how one fell, how it ended. Pictures and words over the game, never instant.
const CSS=`#ecran{display:none;position:fixed;inset:0;z-index:8;overflow:hidden;color:#eef1f0;font:500 calc(25*var(--u))/1.3 Cz,"Barlow Condensed","Roboto Condensed","Arial Narrow",Arial,sans-serif;text-align:left;text-shadow:0 2px 14px rgba(0,0,0,.55);transition:opacity .45s}
#ecran .fd{position:absolute;inset:-3%;background:#0b0f11 center/cover;animation:ec_zoom 9s ease-out both}#ecran .vo{position:absolute;inset:0;background:linear-gradient(0deg,rgba(6,9,10,.92),rgba(6,9,10,.12) 46%,rgba(6,9,10,.10) 66%,rgba(6,9,10,.62)),linear-gradient(90deg,rgba(6,9,10,.55),transparent 52%)}
#ecran .tx{position:absolute;left:calc(56*var(--u));right:calc(56*var(--u));bottom:calc(112*var(--u))}#ecran small{display:block;font-size:calc(26*var(--u));font-weight:600;letter-spacing:.06em;color:var(--ac,#ffb52e);text-transform:uppercase;animation:ec_mont .45s .1s both}
#ecran h1{margin:calc(4*var(--u)) 0 calc(10*var(--u));font-size:calc(168*var(--u));font-weight:700;letter-spacing:0;line-height:.94;text-transform:uppercase;animation:ec_mont .45s .15s both}#ecran p{margin:calc(5*var(--u)) 0;font:500 calc(25*var(--u))/1.4 Czt,Barlow,"Segoe UI",Arial,sans-serif;color:#d5dcdc;animation:ec_mont .45s .3s both}
#ecran .bar{position:absolute;left:0;bottom:0;height:calc(10*var(--u));background:var(--ac,#ffb52e);animation:ec_bar linear both}#ecran .chi{display:flex;gap:calc(10*var(--u));margin-top:calc(34*var(--u));animation:ec_mont .45s .5s both}#ecran .chi div{min-width:calc(220*var(--u));padding:calc(14*var(--u)) calc(24*var(--u)) calc(13*var(--u));background:rgba(13,17,19,.76);border:1px solid rgba(255,255,255,.13);border-top:calc(5*var(--u)) solid var(--ac,#ffb52e)}#ecran .chi b{display:block;font-size:calc(66*var(--u));font-weight:700;line-height:1;white-space:nowrap}#ecran .chi span{display:block;margin-top:calc(4*var(--u));font-size:calc(20*var(--u));letter-spacing:.05em;color:#a4adb0}
#ecran.debut{pointer-events:none}#ecran.debut .tx{top:calc(92*var(--u));bottom:calc(96*var(--u));display:flex;flex-direction:column}#ecran.debut h1{font-size:calc(120*var(--u))}#ecran.debut p:nth-of-type(2){margin-top:auto;font:700 calc(50*var(--u))/1 Cz,"Barlow Condensed","Arial Narrow",Arial,sans-serif;color:#fff;text-transform:uppercase}#ecran.debut p:nth-of-type(3){margin-top:calc(10*var(--u))}
#ecran.mort{pointer-events:none;text-align:center}#ecran.mort .fd{display:none}#ecran.mort .vo{background:radial-gradient(ellipse at center,rgba(60,6,4,.10) 20%,rgba(70,8,5,.80));animation:ec_app .5s both}#ecran.mort h1{font-size:calc(140*var(--u));color:#ff5a40}#ecran.mort .tx{top:36%;bottom:auto}#ecran.mort small{color:#fff}
#ecran.gagne h1{color:var(--ac,#ffb52e)}#ecran.perdu h1{color:#fff}#ecran .suite{position:absolute;right:calc(56*var(--u));bottom:calc(44*var(--u));font-size:calc(22*var(--u));font-weight:600;color:#c9cfd0}
#compte{position:fixed;left:50%;top:34%;transform:translate(-50%,-50%);z-index:3;pointer-events:none;color:#fff;font:700 calc(230*var(--u))/1 Cz,"Barlow Condensed","Arial Narrow",Arial,sans-serif;text-shadow:0 4px 30px rgba(0,0,0,.8);opacity:0}#compte.la{animation:ec_num .95s both}
@media(max-height:480px){#ecran .tx{bottom:calc(64*var(--u))}#ecran h1{font-size:calc(100*var(--u))}#ecran .chi{margin-top:calc(14*var(--u))}#ecran .chi b{font-size:calc(46*var(--u))}#ecran.debut .tx{top:calc(30*var(--u));bottom:calc(40*var(--u))}#ecran.debut h1{font-size:calc(84*var(--u))}#ecran.debut p:nth-of-type(2){font-size:calc(36*var(--u))}#ecran.mort h1{font-size:calc(100*var(--u))}#ecran .suite{bottom:calc(20*var(--u))}}
@keyframes ec_zoom{from{transform:scale(1.08)}to{transform:scale(1)}}@keyframes ec_mont{from{opacity:0;transform:translateY(14px)}}@keyframes ec_bar{from{width:0}to{width:100%}}@keyframes ec_app{from{opacity:0}}@keyframes ec_num{0%{opacity:0;transform:translate(-50%,-50%) scale(1.7)}20%{opacity:1;transform:translate(-50%,-50%) scale(1)}70%{opacity:1}100%{opacity:0;transform:translate(-50%,-50%) scale(.85)}}`;
import {film} from './film.js';
import {ecran,apres} from './autour.js';
export function screens({phone}){
const st=document.createElement('style');st.textContent=CSS;document.head.append(st);const e=document.createElement('div');e.id='ecran';const n=document.createElement('div');n.id='compte';document.body.append(e,n);
const RAMPE=14.3;let clock=0,go=null,hold=false,since=0;const esc=t=>String(t??'').replace(/[<&]/g,x=>x==='<'?'&lt;':'&amp;');
function put(cls,h){clearTimeout(clock);e.className=cls;e.innerHTML=h;e.style.display='block';e.style.opacity=1}
function fade(){clearTimeout(clock);e.style.opacity=0;clock=setTimeout(()=>{e.style.display='none';e.innerHTML=''},450)}
/** Lets go of the last screen: what had to follow follows. */
function next(){if(!go)return;const f=go;go=null;hold=false;fade();f()}
const body=(o,sec)=>ecran?ecran(o,sec):`<div class="fd" style="background-image:url(${o.im??''})"></div><div class="vo"></div><div class="tx"><small>${esc(o.up)}</small><h1>${esc(o.t)}</h1>${(o.p??[]).map(x=>`<p>${esc(x)}</p>`).join('')}${o.n?`<div class="chi">${o.n.map(([v,k])=>`<div><b>${esc(v)}</b><span>${esc(k)}</span></div>`).join('')}</div>`:''}</div>${sec?`<div class="bar" style="animation-duration:${sec}s"></div>`:''}`;
addEventListener('keydown',k=>{if(go&&performance.now()-since>1200&&/^(Space|Enter|KeyE)$/.test(k.code)){k.preventDefault();k.stopImmediatePropagation();next()}},true);
for(const k of['mousedown','touchstart'])addEventListener(k,x=>{if(go&&x.target?.closest?.('.a-relance')){x.stopPropagation();dispatchEvent(new KeyboardEvent('keydown',{code:'KeyN'}));return}if(go&&performance.now()-since>1200){x.stopPropagation();next()}},true);
return{
/** The match waits behind (unless stop is false: two players). */
start(o,sec=3.8,stop=true){go=null;hold=stop;put('debut',body(o,sec));film({phone}).marche(e,RAMPE);clock=setTimeout(()=>{hold=false;fade()},sec*1000)},
death(o,sec=3){if(go)return;hold=false;since=performance.now();put('mort',body(o));clock=setTimeout(fade,sec*1000)},
final(o,then,sec=8){hold=true;since=performance.now();put(o.won?'gagne':'perdu',body(o,sec)+apres(phone,o.encore));go=then;clock=setTimeout(next,sec*1000)},
clear(){go=null;hold=false;clearTimeout(clock);e.style.display='none';e.innerHTML='';n.className=''},
count(t){n.textContent=t;n.className='';void n.offsetWidth;n.className='la'},
/** Escape: nothing stays above the menu; at the end of a match it goes on at once. */
leave(){if(go)next();else if(e.className==='debut'||hold){hold=false;clearTimeout(clock);e.style.display='none';e.innerHTML=''}n.className=''},
get hold(){return hold},/** The last screen of a match is there. */get finale(){return!!go},/** The match waits behind another screen (entree.js). */garde(v){hold=!!v},
/** The world slows down for a second when one falls. */
get pace(){return e.className==='mort'&&e.style.opacity==='1'&&performance.now()-since<1100?.35:1}}}
