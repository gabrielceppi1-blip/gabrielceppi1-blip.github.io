// The public search, without a server of ours. Everybody knows the same few names of rooms on the free relay, numbered, one list for each mode and map.
// One takes the first free number and waits; if the name is taken, one knocks. Two who wait alone at the same time find each other: the one behind gives way.
const SLOTS=6,R=(a,b)=>a+Math.random()*(b-a);
/** h: hub, ver (the version of the game), maps(mode) (names of the maps one can ask for), visit(id, q) 'ok' or a word, ask(id, o) the answer of a room without entering, host(q, l, i) the room is mine, fail(word), say(text), waiting() is my room open to all, alone(), carte(). */
export function finder(h){
let turn=0,timer=0,q=null,at=null,moving=false;
const id=(l,i)=>`combat-ile-pub-${h.ver}-${q.mode||'x'}-${l}-${i}`,own=()=>q.carte||'tout',order=l=>l==='tout'?'~':l;
/** Which of two rooms stays: the one with more people, else the first of the list. Both sides count the same way. */
const better=(a,b)=>a.n!==b.n?a.n>b.n:a.l!==b.l?order(a.l)<order(b.l):a.i<b.i;
const mine=()=>at&&{n:h.count(),l:at.l,i:at.i,c:h.carte()};
function stop(){turn++;clearTimeout(timer);at=null;moving=false}
/** Looks for a room, opens one if there is none. */
async function seek(want){stop();const me=turn;q={mode:want.mode,carte:want.carte||''};const l=own();
 for(let i=1;i<=SLOTS;i++){h.say(i<2?'On regarde si une salle est déjà ouverte':'Cette salle ne va pas, on essaie la suivante');const w=await h.hub.open(id(l,i));if(me!==turn)return;if(w==='ok'){at={l,i};h.host(q);watch(me);return}
  if(w!=='pris'){h.fail(w);return}h.say('Une salle est ouverte, on frappe à la porte');const v=await h.visit(id(l,i),q);if(me!==turn||v==='ok')return}
 h.fail('plein')}
/** After a match, the same party opens to others again. */
async function reopen(){if(!q)return;stop();const me=turn,l=own();for(let i=1;i<=SLOTS;i++){const w=await h.hub.open(id(l,i));if(me!==turn)return;if(w==='ok'){at={l,i};watch(me);return}if(w!=='pris')return}}
function watch(me){let k=0;const t0=performance.now();const step=async()=>{if(me!==turn||!h.waiting())return;if(h.alone()){h.say('Ta salle est ouverte, on frappe aux autres');const s=await look(me);if(me!==turn||!h.waiting())return;if(h.alone())h.say(performance.now()-t0>40000?'Personne d’autre ne cherche en ce moment. Attends encore, ou lance la partie seul.':s?`On a frappé aux ${s} autres salles : personne pour l’instant`:'Personne pour l’instant, ta salle reste ouverte')}timer=setTimeout(step,k++<5?R(4000,8000):R(14000,24000))};timer=setTimeout(step,R(200,900))}
/** Knocks at the other rooms that could suit: is somebody waiting there too? */
async function look(me){const a=mine();if(!a)return;const L=[];for(const l of q.carte?[q.carte,'tout']:[...h.maps(q.mode),'tout'])for(let i=1;i<=(l===a.l?Math.min(SLOTS,a.i+2):3);i++)if(l!==a.l||i!==a.i)L.push({l,i});
 // The names nobody holds take five seconds to say so: the first room that answers is enough, a little after.
 const F=await new Promise(r=>{const F=[];let n=L.length;for(const s of L)h.ask(id(s.l,s.i),{k:'toc',moi:a}).then(o=>{if(o?.k==='etat'&&o.libre){F.push({...s,n:+o.n||1});setTimeout(()=>r(F),900)}if(!--n)r(F)})});if(me!==turn||!F.length||!h.waiting()||!h.alone())return L.length;const b=F.reduce((x,y)=>better(y,x)?y:x);if(better(b,mine()))await move(b)}
/** Leaves my empty room for a better one. */
async function move(b){if(moving)return;moving=true;const me=turn;h.hub.shutDoor();const v=await h.visit(id(b.l,b.i),q);if(me!==turn)return;moving=false;if(v!=='ok')seek(q)}
/** Somebody who waits elsewhere has knocked here. */
function called(b){const a=mine();if(a&&b&&h.waiting()&&h.alone()&&(!b.c||!q.carte||b.c===q.carte)&&/^\w+$/.test(b.l)&&better(b,a)){const me=turn;setTimeout(()=>{if(me===turn&&h.alone()&&h.waiting())move({l:b.l,i:b.i|0})},R(50,400))}}
return{seek,reopen,called,stop,get q(){return q}}}
