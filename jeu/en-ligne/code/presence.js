// How many games are open right now. The number is counted, never invented: when it is not known, only « en ligne » is said; without the network, « hors ligne ».
// No server of ours. The free relay that already helps friends find each other (lien.js) gives each name to one computer only. So there are numbered SEATS there, known to all: every open game sits on the first free one, and the number of the last seat that is taken is the number of games. To know whether a seat is taken one tries to sit on it, exactly as the search for a room does (recherche.js).
// The one who sits last fills the holes left by those who go, so the seats always follow each other. No thread between computers, no word: not a name, not a number leaves this computer, the seat only.
// Limits, said as they are: the count is up to a minute late; it depends on that free relay (nobody promises it is always there); beyond a few hundred games the rounds get longer and the count later.
const alea=()=>Array.from(crypto.getRandomValues(new Uint8Array(10)),x=>(x%36).toString(36)).join(''),ici=()=>performance.now()/1000,R=(a,b)=>a+Math.random()*(b-a),nap=s=>new Promise(r=>setTimeout(r,s*1000));
/** o: {relais: another relay than the public one (tests), change(state): something new to show, vite: shorter rounds (tests)}. */
function presence(o={}){const q=o.relais??{},base=`${q.secure===false?'ws':'wss'}://${q.host??'0.peerjs.com'}:${q.port??443}${q.path??'/'}peerjs?key=${q.key??'peerjs'}`,vite=o.vite??1;
let ws=null,place=0,n=null,vu=-1e9,fini=true,rate=0,coeur=0,tour=0,vie=0,was='',essais=0;
const lache=s=>{if(!s)return;s.onmessage=s.onclose=s.onerror=null;s.onopen=()=>s.close();try{s.close()}catch{}};
/** Tries to sit on the seat i: its thread, 'pris' (somebody is there), '' (the relay does not answer). */
const prends=i=>new Promise(r=>{let s=null,dit=false;const fin=v=>{if(dit)return;dit=true;clearTimeout(m);if(typeof v==='string')lache(s);r(v)},m=setTimeout(()=>fin(''),9000);essais++;try{s=new WebSocket(`${base}&id=combat-zone-place-${i}&token=${alea()}&version=1.5.5`)}catch{fin('');return}s.onmessage=e=>{let t='';try{t=JSON.parse(e.data)?.type}catch{}if(t==='OPEN')fin(s);else if(t)fin(t==='ID-TAKEN'?'pris':'')};s.onclose=s.onerror=()=>fin('')});
/** Is somebody on it? The seat is given back at once; it is not asked twice in the same look: the relay takes a moment to see that I have left it. */
let su=new Map;const pris=async i=>{if(i===place)return true;if(su.has(i))return su.get(i);const s=await prends(i);if(s==='')throw 0;const v=s==='pris';if(!v)lache(s);su.set(i,v);return v};
const montre=()=>{const v=etat(),c=v.n+'|'+v.la;if(c!==was){was=c;o.change?.(v)}},periode=()=>Math.max(30,(n??0)*1.2)*vite;
/** What is truly known: n, or null; la: this game is connected. */
function etat(){return{la:!!ws,n:ws&&n!==null&&ici()-vu<periode()*3+30?n:null}}
function garde(s,i){const v=ws;ws=s;place=i;s.onmessage=null;s.onclose=s.onerror=()=>{if(ws!==s)return;ws=null;place=0;montre()};lache(v)}
/** The first free seat: one by one, then by leaps, and back to the first free one. */
async function assieds(me){let i=1,lo=0;for(let k=0;k<40;k++){const s=await prends(i);if(me!==vie){if(typeof s!=='string')lache(s);return false}if(s==='')return false;if(s!=='pris'){garde(s,i);while(i-lo>1){const m=(lo+i)>>1,z=await prends(m);if(me!==vie){if(typeof z!=='string')lache(z);return false}if(z==='')break;if(z==='pris')lo=m;else{garde(z,m);i=m}}return true}lo=i;i+=k<8?1:2**(k-7)}return false}
/** The last taken seat, between one that is and one that is not. */
const entre_=async(lo,hi)=>{while(hi-lo>1){const m=(lo+hi)>>1;if(await pris(m))lo=m;else hi=m}return lo};
/** The last seat that is taken, looked for around the one of last time. */
async function dernier(){let h=Math.max(place,n??0);if(h>place&&!await pris(h)){/* those above have gone */let lo=place;for(let s=1;h-s>lo;s*=2)if(await pris(h-s)){lo=h-s;break}else h-=s;return entre_(lo,h)}
 for(let s=1;;){if(await pris(h+1)||s===1&&await pris(h+2)&&(h++,true)){h++;let hi=0;for(s=2;!hi&&s<9e3;s+=1+Math.random()*s|0)if(await pris(h+s))h+=s;else hi=h+s;h=await entre_(h,hi);s=1;continue}return h}}
async function ronde(me){su.clear();let h=await dernier();if(me!==vie||!ws)return 1;/* a seat may be held for an instant by somebody who only looks: a higher count is looked at again, with the seats below it */const lo=Math.max(place,n??0),plein=async()=>await pris(h)&&(h-1<=lo||await pris(h-1))&&(h-lo<4||await pris((h+lo)>>1));if(h>lo){await nap(R(.8,2.2));su.clear();if(!await plein()){h=await entre_(lo,h);if(h>lo){await nap(R(.6,1.4));su.clear();if(!await plein())return 2}}}if(me!==vie||!ws)return 1;
 /* the last one fills the holes, a dozen looks each time, and only then says his number */if(h===place)for(let k=0;k<Math.min(12,place-1);k++){const j=place-1-tour++%(place-1),s=await prends(j);if(me!==vie){if(typeof s!=='string')lache(s);return 1}if(s==='')throw 0;if(s!=='pris'){garde(s,j);tour=0;return .3}}const moins=h<(n??0);n=h;vu=ici();montre();/* some have gone: looked at again sooner */return moins?periode()/3:0}
/** The life of the count: sits down, looks, waits, and comes back when the relay has forgotten us. */
async function vis(){const me=++vie;while(me===vie&&!fini){if(globalThis.navigator?.onLine===false){montre();await nap(3);continue}if(!ws){if(!await assieds(me).catch(()=>false)){if(me!==vie)return;montre();await nap(Math.min(180,R(4,8)*2**rate++));continue}rate=0;coeur=ici();montre()}const a=await ronde(me).catch(()=>4);montre();const t=ici()+(a||periode()*R(.8,1.25));while(me===vie&&ws&&ici()<t)await nap(Math.min(1,a||1))}}
/** The relay forgets the silent ones. */
const bat=setInterval(()=>{if(ws?.readyState===1&&ici()-coeur>15){coeur=ici();try{ws.send('{"type":"HEARTBEAT"}')}catch{}}montre()},5000);bat.unref?.();
function pars(){fini=true;vie++;const s=ws;ws=null;place=0;n=null;lache(s);montre()}
function commence(){if(!fini)return;fini=false;rate=0;vis()}
globalThis.addEventListener?.('pagehide',pars);globalThis.addEventListener?.('pageshow',e=>{if(e.persisted)commence()});globalThis.addEventListener?.('offline',()=>{const s=ws;ws=null;place=0;lache(s);montre()});globalThis.addEventListener?.('online',()=>{rate=0});commence();
return{etat,pars,get place(){return place},get essais(){return essais}}}
let P=null;
/** THE ONE DOOR: the players online, {n, la}. n is null when it is not known: then it is not shown. The day the game is on Steam, its own counter is read here (number of current players), nothing else changes. */
const enLigne=()=>P?.etat()??{n:null,la:false};
const CSS=`#enligne{display:none;position:fixed;right:96u;top:15u;z-index:8;align-items:center;gap:9u;color:#ffd35c;font:600 20u/1.2 Affiche,"Segoe UI",sans-serif;text-shadow:0 0 10u rgba(16,8,20,.95),0 0 3u rgba(16,8,20,.8);pointer-events:none;white-space:nowrap}#enligne.la{display:flex}#enligne i{width:9u;height:9u;border-radius:50%;background:#ffce45;animation:eli_bat 3.2s ease-in-out infinite}#enligne.hors{color:#b3a2ae}#enligne.hors i{background:#8d7c88;animation:none}@keyframes eli_bat{0%,100%{opacity:1;transform:none}50%{opacity:.42;transform:scale(.78)}}@media(max-height:480px){#enligne{right:44u;top:5u;font-size:17u}}`.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');
/** The small yellow dot, top right of the main menu, of the search and of the lobby. c: {started()}. */
export function compteur(c){const s=document.createElement('style');s.textContent=CSS;document.head.append(s);const e=document.createElement('div');e.id='enligne';e.innerHTML='<i></i><span></span>';document.body.append(e);const t=e.lastChild,ne=performance.now(),vu=id=>document.getElementById(id);
 const dessine=()=>{const v=enLigne(),m=vu('menu'),ou=!c.started()&&(m&&m.style.display!=='none'&&m.style.visibility!=='hidden'||vu('zs')?.classList.contains('la')||vu('cherche')?.classList.contains('la')),h=v.n?v.n.toLocaleString('fr-FR')+' en ligne':v.la?'en ligne':'hors ligne';if(t.textContent!==h)t.textContent=h;e.classList.toggle('hors',!v.la);/* the time to connect, nothing is claimed */e.classList.toggle('la',!!ou&&!!P&&(v.la||performance.now()-ne>12000))};
 /* the pages of the workshop never speak to the public relay */const r=window.CZ_RELAIS;if(r||!window.CZ_RAPIDE&&!/#(test|verif)/.test(location.hash))P=presence({relais:r,change:dessine});setInterval(dessine,300);dessine();return enLigne}
