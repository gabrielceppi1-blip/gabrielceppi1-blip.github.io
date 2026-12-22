// The big screens of a match: where one is about to fight, how one fell, how it ended. Pictures and words over the game, never instant.
const CSS=`#ecran{display:none;position:fixed;inset:0;z-index:8;overflow:hidden;color:#fff;font-family:Roboto,"Segoe UI",Arial,sans-serif;text-align:center;text-shadow:0 2px 12px rgba(0,0,0,.7);transition:opacity .45s}
#ecran .fd{position:absolute;inset:-4%;background:#0b0f11 center/cover;animation:ec_zoom 9s ease-out both}#ecran .vo{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(6,9,11,.25),rgba(6,9,11,.86)),linear-gradient(0deg,rgba(6,9,11,.8),transparent 45%)}
#ecran .tx{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);padding:0 5vw}#ecran small{display:block;font-weight:700;letter-spacing:.32em;color:#e2b04a;font-size:clamp(12px,2vh,20px);animation:ec_mont .5s .1s both}
#ecran h1{font-size:clamp(44px,13vh,140px);font-weight:900;letter-spacing:.02em;line-height:1;margin:1.4vh 0;text-transform:uppercase;animation:ec_pose .5s .15s cubic-bezier(.2,1.3,.4,1) both}#ecran p{margin:.6vh 0;font-size:clamp(14px,2.5vh,25px);animation:ec_mont .5s .35s both}
#ecran .bar{position:absolute;left:0;bottom:0;height:5px;background:#e2b04a;animation:ec_bar linear both}#ecran .chi{display:flex;justify-content:center;gap:clamp(18px,4vw,70px);margin-top:4vh;animation:ec_mont .5s .6s both}#ecran .chi b{display:block;font-size:clamp(24px,5.4vh,54px);font-weight:800;line-height:1.1}#ecran .chi span{font-size:clamp(11px,1.7vh,16px);opacity:.85;letter-spacing:.06em}
#ecran.mort{pointer-events:none}#ecran.mort .fd{display:none}#ecran.mort .vo{background:radial-gradient(ellipse at center,rgba(60,6,4,.10) 20%,rgba(70,8,5,.82));animation:ec_app .5s both}#ecran.mort h1{color:#ff4a36}#ecran.mort .tx{top:38%}#ecran.mort small{color:#fff}
#ecran.gagne h1{color:#ffd34d}#ecran.perdu h1{color:#ff5a45}#ecran.debut{pointer-events:none}#ecran .suite{position:absolute;left:0;right:0;bottom:5vh;font-size:clamp(12px,1.9vh,17px);opacity:.8}
#compte{position:fixed;left:50%;top:34%;transform:translate(-50%,-50%);z-index:3;pointer-events:none;color:#fff;font:900 clamp(70px,20vh,200px)/1 Roboto,Arial,sans-serif;text-shadow:0 4px 30px rgba(0,0,0,.8);opacity:0}#compte.la{animation:ec_num .95s both}
@keyframes ec_zoom{from{transform:scale(1.14)}to{transform:scale(1)}}@keyframes ec_mont{from{opacity:0;transform:translateY(18px)}}@keyframes ec_pose{from{opacity:0;transform:scale(1.5)}}@keyframes ec_bar{from{width:0}to{width:100%}}@keyframes ec_app{from{opacity:0}}@keyframes ec_num{0%{opacity:0;transform:translate(-50%,-50%) scale(1.9)}20%{opacity:1;transform:translate(-50%,-50%) scale(1)}70%{opacity:1}100%{opacity:0;transform:translate(-50%,-50%) scale(.8)}}`;
export function screens({phone}){
const st=document.createElement('style');st.textContent=CSS;document.head.append(st);const e=document.createElement('div');e.id='ecran';const n=document.createElement('div');n.id='compte';document.body.append(e,n);
let clock=0,go=null,hold=false,since=0;const esc=t=>String(t??'').replace(/[<&]/g,x=>x==='<'?'&lt;':'&amp;');
function put(cls,h){clearTimeout(clock);e.className=cls;e.innerHTML=h;e.style.display='block';e.style.opacity=1}
function fade(){clearTimeout(clock);e.style.opacity=0;clock=setTimeout(()=>{e.style.display='none';e.innerHTML=''},450)}
/** Lets go of the last screen: what had to follow follows. */
function next(){if(!go)return;const f=go;go=null;hold=false;fade();f()}
const body=(o,sec)=>`<div class="fd" style="background-image:url(${o.im??''})"></div><div class="vo"></div><div class="tx"><small>${esc(o.up)}</small><h1>${esc(o.t)}</h1>${(o.p??[]).map(x=>`<p>${esc(x)}</p>`).join('')}${o.n?`<div class="chi">${o.n.map(([v,k])=>`<div><b>${esc(v)}</b><span>${esc(k)}</span></div>`).join('')}</div>`:''}</div>${sec?`<div class="bar" style="animation-duration:${sec}s"></div>`:''}`;
addEventListener('keydown',k=>{if(go&&performance.now()-since>1200&&/^(Space|Enter|KeyE)$/.test(k.code)){k.preventDefault();k.stopImmediatePropagation();next()}},true);
for(const k of['mousedown','touchstart'])addEventListener(k,x=>{if(go&&performance.now()-since>1200){x.stopPropagation();next()}},true);
return{
/** The match waits behind (unless stop is false: two players). */
start(o,sec=3.8,stop=true){go=null;hold=stop;put('debut',body(o,sec));clock=setTimeout(()=>{hold=false;fade()},sec*1000)},
death(o,sec=3){if(go)return;hold=false;since=performance.now();put('mort',body(o));clock=setTimeout(fade,sec*1000)},
final(o,then,sec=8){hold=true;since=performance.now();put(o.won?'gagne':'perdu',body(o,sec)+`<div class="suite">${phone?'Touche l’écran':'Clique'} pour continuer</div>`);go=then;clock=setTimeout(next,sec*1000)},
clear(){go=null;hold=false;clearTimeout(clock);e.style.display='none';e.innerHTML='';n.className=''},
count(t){n.textContent=t;n.className='';void n.offsetWidth;n.className='la'},
/** Escape: nothing stays above the menu; at the end of a match it goes on at once. */
leave(){if(go)next();else if(e.className==='debut'||hold){hold=false;clearTimeout(clock);e.style.display='none';e.innerHTML=''}n.className=''},
get hold(){return hold},
/** The world slows down for a second when one falls. */
get pace(){return e.className==='mort'&&e.style.opacity==='1'&&performance.now()-since<1100?.35:1}}}
