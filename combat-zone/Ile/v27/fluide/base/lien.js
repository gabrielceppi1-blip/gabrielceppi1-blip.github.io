// The threads between the computers. No server of ours: a free public relay only helps them find each other, then they talk directly.
// One of them is the middle of the star: every link ends there. Without internet: a long code is copied from one to the other and back.
import {Peer} from 'peerjs';
const ICE={iceServers:[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun1.l.google.com:19302'},{urls:['turn:eu-0.turn.peerjs.com:3478','turn:us-0.turn.peerjs.com:3478'],username:'peerjs',credential:'peerjsp'}]},BIG=48000,FULL=30000,SILENT=45;/* FULL: more than that waits to leave, about half a second: a picture of the world is skipped rather than shown late */
/** What went wrong, in words. '' : nothing to say. */
export const WHY={absent:'Aucune partie avec ce code. Vérifie les lettres, et que ton ami a bien laissé sa fenêtre ouverte.',net:'Pas d’internet sur ce PC.',muet:'Le relais ne répond pas. Réessaie dans une minute.',sourd:'La salle est trouvée, mais les deux PC n’arrivent pas à se parler. Mettez-vous sur la même box (même Wi‑Fi), puis réessayez.',vieux:'Ce navigateur ne sait pas faire. Ouvre le jeu avec Chrome ou Edge.'};
const KIND={'peer-unavailable':'absent','unavailable-id':'pris',network:'net','server-error':'muet','socket-error':'muet','socket-closed':'muet','browser-incompatible':'vieux'};
/** on: open(link, coming), hand(link) (a code made by hand has worked), message(o, link), closed(link, why). Nothing runs as long as there is no link. */
export function hub(on){
const L=new Map,doors=new Set,kind=e=>e.type==='network'&&navigator.onLine?'muet':KIND[e.type]??'muet';let n=0,timer=0,calm=0,door=null,client=null,turn=0;const waits=new Map;
const mk=id=>new Peer(id,{config:ICE,debug:0,...(window.CZ_RELAIS??{})}),nap=t=>new Promise(r=>setTimeout(r,t)),attends=(f,ms)=>{let k=ms/250;const i=setInterval(()=>{if(--k<=0){clearInterval(i);f()}},250)};
// ---------- One link ----------
function beat(){for(const[id,l]of L){try{l.put('.')}catch{}if(++l.seen>(performance.now()<calm?165:SILENT))lost(id,'Plus de nouvelles de l’autre PC')}if(!L.size){clearInterval(timer);timer=0}}
function add(put,shut,left,coming){const id=++n;L.set(id,{put,shut,left,seen:0,parts:[]});timer||=setInterval(beat,1000);on.open(id,coming);return id}
function lost(id,why){const l=L.get(id);if(!l)return;L.delete(id);try{l.shut()}catch{}on.closed(id,why);tidy()}
/** Nothing that comes from outside may carry a tag of a page: names and reasons are shown on the screen. */
const clean=t=>/[<>]|\\u00/i.test(t)?t.replace(/[<>]|\\u00[0-9a-f]{2}/gi,''):t;
function got(id,t){const l=L.get(id);if(!l||typeof t!=='string')return;l.seen=0;if(t==='.')return;if(t[0]==='+'){if(l.parts.length<200)l.parts.push(t.slice(1));return}if(t[0]==='='){t=l.parts.join('')+t.slice(1);l.parts=[]}let o;try{o=JSON.parse(clean(t))}catch{return}if(o&&typeof o==='object')on.message(o,id)}
/** loose: this message may be lost when the line is full, the next one replaces it. */
function put(id,t,loose){const l=L.get(id);if(!l)return;if(loose&&l.left()>FULL)return;try{if(t.length<BIG)l.put(t);else{let i=0;for(;i+BIG<t.length;i+=BIG)l.put('+'+t.slice(i,i+BIG));l.put('='+t.slice(i))}}catch{lost(id,'Connexion coupée')}}
const send=(o,to,loose)=>{const t=typeof o==='string'?o:JSON.stringify(o);if(Array.isArray(to))for(const id of to)put(id,t,loose);else put(to,t,loose)};
function wire(c,coming,then){let id=0;c.on('open',()=>{if(id)return;id=add(t=>c.send(t),()=>c.close(),()=>c.dataChannel?.bufferedAmount??0,coming);then?.(id)});c.on('data',t=>id&&got(id,t));c.on('close',()=>id?lost(id,'L’autre PC est parti'):then?.(0));c.on('error',()=>id?lost(id,'Connexion coupée'):then?.(0));if(coming)setTimeout(()=>{if(!id)try{c.close()}catch{}},15000)}
// ---------- A door: a name on the relay by which others come in ----------
/** 'ok', 'pris' (somebody already has this name), 'net', 'muet' or 'vieux'. */
function open(id){shutDoor();const p=mk(id),me=++turn;return new Promise(r=>{let done=false;const end=w=>{if(done)return;done=true;if(w==='ok'&&me!==turn)w='muet';if(w!=='ok'){d.off=true;p.destroy()}else{door=d;doors.add(d)}r(w)},d={p,id,off:false,again:0};
 p.on('open',()=>{d.again=0;end('ok')});p.on('connection',c=>{if(d.off){c.on('open',()=>c.close());return}wire(c,true)});p.on('error',e=>end(kind(e)));attends(()=>end('muet'),11000);
 // The relay forgets us now and then: comes back under the same name.
 p.on('disconnected',()=>{if(!d.off&&done)setTimeout(()=>{if(!d.off&&!p.destroyed&&p.disconnected)try{p.reconnect()}catch{}},Math.min(20000,1500*2**d.again++))})})}
/** Nobody new comes in; those who are in stay. */
function shutDoor(){turn++;if(!door)return;door.off=true;try{door.p.disconnect()}catch{}door=null;tidy()}
function tidy(){for(const d of doors)if(d.off&&!L.size){try{d.p.destroy()}catch{}doors.delete(d)}}
// ---------- Going to somebody ----------
function guest(){if(client&&!client.destroyed&&!client.disconnected)return client;const p=client=mk(undefined);p.ok=new Promise(r=>{p.on('open',()=>r(''));p.on('error',e=>{const w=kind(e);if(w==='absent'){const id=/peer (\S+)/.exec(e.message)?.[1];waits.get(id)?.('absent')}else{r(w);for(const f of[...waits.values()])f(w)}});attends(()=>r('muet'),11000)});return p}
/** The number of the link, or a word of WHY. */
async function visit(id,ms=9000){const p=guest(),w=await p.ok;if(w){if(client===p){try{p.destroy()}catch{}client=null}return w}if(p.destroyed||p.disconnected)return'muet';waits.get(id)?.('absent');return new Promise(r=>{let done=false,c;const end=v=>{if(done)return false;done=true;if(waits.get(id)===end)waits.delete(id);if(typeof v!=='number')try{c?.close()}catch{}r(v);return true};waits.set(id,end);c=p.connect(id,{reliable:true,serialization:'raw'});if(!c)return end('muet');wire(c,false,l=>{if(!l)end('sourd');else if(!end(l))close(l)});attends(()=>end('sourd'),ms)})}
// ---------- By hand ----------
let pc=null;const pack=async o=>{const s=new Blob([JSON.stringify(o)]).stream().pipeThrough(new CompressionStream('deflate-raw')),b=new Uint8Array(await new Response(s).arrayBuffer());return'CZ'+btoa(String.fromCharCode(...b))},unpack=async t=>{const b=Uint8Array.from(atob(t.replace(/\s/g,'').slice(2)),c=>c.charCodeAt(0));return JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text())};
const ready=q=>new Promise(r=>{if(q.iceGatheringState==='complete')return r();const t=setTimeout(r,3500);q.addEventListener('icegatheringstatechange',()=>{if(q.iceGatheringState==='complete'){clearTimeout(t);r()}})}),chan=(d,q,coming)=>{let id=0;d.onmessage=e=>id&&got(id,e.data);d.onopen=()=>{id=add(t=>d.send(t),()=>{d.close();q.close()},()=>d.bufferedAmount,coming);if(!coming)on.hand(id)};d.onclose=()=>lost(id,'L’autre PC est parti')};
async function offer(){const q=pc=new RTCPeerConnection(ICE);chan(q.createDataChannel('cz'),q,true);await q.setLocalDescription(await q.createOffer());await ready(q);return pack(q.localDescription)}
async function answer(t){const o=await unpack(t),q=pc=new RTCPeerConnection(ICE);q.ondatachannel=e=>chan(e.channel,q,false);await q.setRemoteDescription(o);await q.setLocalDescription(await q.createAnswer());await ready(q);return pack(q.localDescription)}
const accept=async t=>pc.setRemoteDescription(await unpack(t));
// ---------- The end ----------
function close(id){const l=L.get(id);if(!l)return;L.delete(id);try{l.shut()}catch{}tidy()}
/** Everything is cut, without a word. */
function reset(){shutDoor();for(const id of[...L.keys()])close(id);for(const f of[...waits.values()])f('muet');waits.clear();try{client?.destroy()}catch{}client=null;for(const d of doors)try{d.p.destroy()}catch{}doors.clear();clearInterval(timer);timer=0}
addEventListener('pagehide',()=>{try{reset()}catch{}});
return{/** The line of this one is choked. */full:id=>(L.get(id)?.left()??0)>FULL,/** A map is being opened: a slow computer says nothing for a while, and has not left. */patience(s=150){calm=performance.now()+s*1000},open,shutDoor,visit,send,close,reset,offer,answer,accept,nap,get size(){return L.size},get door(){return door?.id??''}}}
