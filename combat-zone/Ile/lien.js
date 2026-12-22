// The thread between two computers. No server of ours: a free public relay only helps them find each other, then they talk directly.
// Without internet: a long code is copied from one to the other and back.
import {Peer} from 'peerjs';
const ICE={iceServers:[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun1.l.google.com:19302'},{urls:['turn:eu-0.turn.peerjs.com:3478','turn:us-0.turn.peerjs.com:3478'],username:'peerjs',credential:'peerjsp'}]},ABC='ABCDEFGHJKMNPQRSTUVWXYZ23456789',PRE='combat-ile-',BIG=48000;
/** on: open(), message(o), closed(why), state(text). */
export function thread(on){
let peer=null,send0=null,shut=null,alive=false,seen=0,timer=0,parts=[],try_=0;
const got=t=>{seen=0;if(t==='.')return;if(t[0]==='+'){parts.push(t.slice(1));return}if(t[0]==='='){t=parts.join('')+t.slice(1);parts=[]}let o;try{o=JSON.parse(t)}catch{return}on.message(o)};
function opened(s,c){if(alive)return;send0=s;shut=c;alive=true;seen=0;parts=[];clearInterval(timer);timer=setInterval(()=>{if(!alive)return;try{send0('.')}catch{}if(++seen>18)lost('Plus de nouvelles de l’autre PC')},1000);on.open()}
function lost(why){if(!alive)return;alive=false;clearInterval(timer);try{shut?.()}catch{}send0=null;on.closed(why)}
function send(o){if(!alive)return;const t=JSON.stringify(o);try{if(t.length<BIG)send0(t);else{let i=0;for(;i+BIG<t.length;i+=BIG)send0('+'+t.slice(i,i+BIG));send0('='+t.slice(i))}}catch{lost('Connexion coupée')}}
function reset(){try_++;alive=false;clearInterval(timer);try{shut?.()}catch{}try{peer?.destroy()}catch{}peer=null;send0=shut=null}
const wire=c=>{c.on('open',()=>opened(t=>c.send(t),()=>c.close()));c.on('data',got);c.on('close',()=>lost('L’autre PC est parti'));c.on('error',()=>lost('Connexion coupée'))};
const WHY={'peer-unavailable':'Aucune partie avec ce code. Vérifie les lettres, et que ton ami a bien laissé sa fenêtre ouverte.','unavailable-id':'','network':'Pas d’internet sur ce PC. Utilise « Sans internet » en dessous.','server-error':'Le relais ne répond pas. Réessaie, ou utilise « Sans internet ».','socket-error':'Le relais ne répond pas. Réessaie, ou utilise « Sans internet ».','socket-closed':'Le relais ne répond pas. Réessaie, ou utilise « Sans internet ».','browser-incompatible':'Ce navigateur ne sait pas faire. Ouvre le jeu avec Chrome ou Edge.'};
const mk=id=>new Peer(id,{config:ICE,debug:0,...(window.CZ_RELAIS??{})}),oops=(e,n)=>{if(n!==try_||alive)return;on.state(WHY[e.type]||'Connexion impossible ('+e.type+')',true)};
/** Opens a room; code(c) is told the five letters. */
function create(code){reset();const n=try_,c=Array.from(crypto.getRandomValues(new Uint8Array(5)),x=>ABC[x%ABC.length]).join('');peer=mk(PRE+c);peer.on('open',()=>n===try_&&code(c));peer.on('connection',k=>{if(alive){k.on('open',()=>k.close());return}wire(k)});peer.on('error',e=>{if(e.type==='unavailable-id'&&n===try_)create(code);else oops(e,n)});peer.on('disconnected',()=>{if(n===try_&&!alive)try{peer?.reconnect()}catch{}})}
function join(c){reset();const n=try_;peer=mk(undefined);peer.on('open',()=>{if(n!==try_)return;const k=peer.connect(PRE+c.trim().toUpperCase(),{reliable:true,serialization:'raw'});wire(k);setTimeout(()=>{if(n===try_&&!alive)on.state('Ton ami est trouvé, mais les deux PC n’arrivent pas à se parler. Mettez-les sur la même box (même Wi‑Fi), puis réessayez.',true)},16000)});peer.on('error',e=>oops(e,n))}
// ---------- By hand ----------
let pc=null;const pack=async o=>{const s=new Blob([JSON.stringify(o)]).stream().pipeThrough(new CompressionStream('deflate-raw')),b=new Uint8Array(await new Response(s).arrayBuffer());return'CZ'+btoa(String.fromCharCode(...b))},unpack=async t=>{const b=Uint8Array.from(atob(t.replace(/\s/g,'').slice(2)),c=>c.charCodeAt(0));return JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text())};
const ready=q=>new Promise(r=>{if(q.iceGatheringState==='complete')return r();const t=setTimeout(r,3500);q.addEventListener('icegatheringstatechange',()=>{if(q.iceGatheringState==='complete'){clearTimeout(t);r()}})}),chan=d=>{d.onmessage=e=>got(e.data);d.onopen=()=>opened(t=>d.send(t),()=>{d.close();pc?.close()});d.onclose=()=>lost('L’autre PC est parti')};
async function offer(){reset();pc=new RTCPeerConnection(ICE);chan(pc.createDataChannel('cz'));await pc.setLocalDescription(await pc.createOffer());await ready(pc);return pack(pc.localDescription)}
async function answer(t){reset();const o=await unpack(t);pc=new RTCPeerConnection(ICE);pc.ondatachannel=e=>chan(e.channel);await pc.setRemoteDescription(o);await pc.setLocalDescription(await pc.createAnswer());await ready(pc);return pack(pc.localDescription)}
const accept=async t=>pc.setRemoteDescription(await unpack(t));
addEventListener('pagehide',()=>{try{shut?.();peer?.destroy()}catch{}});
return{create,join,offer,answer,accept,send,close(){const a=alive;reset();if(a)on.closed('')},get alive(){return alive}}}
