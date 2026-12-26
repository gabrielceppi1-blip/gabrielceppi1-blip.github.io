// The vehicles when friends play together: who holds each one, and where it stands, the same on every computer.
// One computer at a time runs a vehicle: the one of its driver; then the one of who has just left it, until it lies still and has been said; the host, all the others. The rest only follow what is told and never move one by themselves.
// Twice sure: the host also says where a few of those that lie still are, a few more every second, so that a word lost, a map that opened late or two people at the same door never leave one at another place.
const TIENT=1,PAR_TOUR=6;
/** g: what the game lends, N: the match, note and lis: the line of what was said of a thing (reseau.js). */
export function voitures({g,N,f2,note,lis}){
const car=i=>g.cars.find(c=>c.id===i),ok=(...L)=>L.every(Number.isFinite);let tour=0,rang=0;const vite=new Set;
/** Do I run this one? */
const tient=c=>!N.on||c===g.ride()||!(c.other>0)&&(N.host||c.mien>0);
const bouge=c=>Math.abs(c.v)>.05||c.vel.lengthSq()>.02||!!c.air||c.rpm>.02||c.kind==='quad'&&Math.abs(c.lat)>.03;
function arrete(c){c.v=c.lat=c.vy=0;c.vel.set(0,0,0);c.air=false;c.spd=0;c.busy=false;c.yAv=undefined;if(c.fil)c.fil.length=0}
/** Exactly there. */
function met(c,x,y,z,yaw,pitch,roll){c.p.set(x,y,z);c.yaw=yaw;c.pitch=pitch;c.roll=roll}
/** Nobody tells about it any more: it stays at the last place that was said; the host lets it go down on its wheels and holds it from now on. */
function reprend(c){const q=c.fil?.[c.fil.length-1];c.suivi=0;if(q)met(c,...q.slice(1));arrete(c);if(!N.on||N.host){c.air=c.kind!=='helico';c.fall=1;c.dirty=6;vite.add(c)}}
function etat(c,hp,dead){if(dead&&!c.dead)g.char(c,dead);else if(!dead&&c.dead)g.mend(c);c.hp=hp}
const ligne=c=>[c.id,f2(c.p.x),f2(c.p.y),f2(c.p.z),f2(c.yaw),f2(c.pitch),f2(c.roll)],feu=c=>c.dead?Math.max(1,Math.ceil(c.dead)):0;
/** What I say of those I run. The last one: 1 somebody drives it, 2 a bot does. */
function dit(){const o=[];for(const c of g.cars){if(!tient(c))continue;const me=c===g.ride(),b=me||bouge(c);if(b)c.dirty=6;else if(c.dirty>0){c.dirty--;if(!c.dirty)vite.add(c)}else{c.mien=0;if(!(N.host&&c.dead&&(c.dead*4|0)%4===0))continue}
 if(b||c.dirty%2===0)o.push([...ligne(c),f2(c.v),f2(c.rpm),Math.ceil(c.hp),feu(c),me?1:c.bot?2:0])}return o}
/** pilot: whose computer runs these now. k, t: his clock and his time. */
function entend(L,pilot,k,t){for(const[i,x,y,z,yaw,pitch,roll,v,rpm,hp,dead,busy]of L){const c=car(i);if(!c||!ok(x,y,z,yaw,pitch,roll,t))continue;
 /* both of us got in at the same moment: the smaller number keeps it */if(c===g.ride()){if(busy===1&&!dead&&pilot<N.pid)g.descends();else continue}
 /* it still rolls after me: my word counts */if(c.mien>0&&!busy)continue;if(busy===1&&c.bot)g.debarque(c.bot);
 c.mien=0;c.other=TIENT;c.suivi=1;c.pilot=pilot;c.busy=!!busy;c.saut_=40;note(c,k,t,[0,x,y,z,yaw,pitch,roll]);c.spd=v;c.rpm=rpm;etat(c,hp,dead)}}
/** Every tick: those that another computer runs. */
function suit(dt){for(const c of g.cars){if(c===g.ride()){c.other=c.suivi=0;c.mien=1;continue}if(c.other>0){c.other=Math.max(0,c.other-dt);const O=lis(c,dt);if(c.other>0){if(!O)continue;const E=c.err,k=Math.min(1,dt*20);c.p.set(O[0]+E[0],O[1]+E[1],O[2]+E[2]);c.yaw+=g.AI.ang(O[3]-c.yaw)*k;c.pitch+=(O[4]-c.pitch)*k;c.roll+=g.AI.ang(O[5]-c.roll)*k;c.v=0;c.vel.set(0,0,0);g.spin(c,c.spd??0,dt);continue}}if(c.suivi)reprend(c)}}
/** The host, about once a second: a few that lie still, first those that have just stopped. dt: since the last time. */
function rappel(dt){if((tour-=dt)>0)return null;tour=1;const L=[],n=g.cars.length,sur=c=>tient(c)&&c!==g.ride()&&!c.bot&&!bouge(c)&&!(c.dirty>0);for(const c of vite){if(L.length>=PAR_TOUR)break;vite.delete(c);if(g.cars.includes(c)&&sur(c))L.push(c)}for(let i=0;i<n&&L.length<PAR_TOUR;i++){const c=g.cars[rang++%n];if(sur(c)&&!L.includes(c))L.push(c)}return L.length?L.map(c=>[...ligne(c),Math.ceil(c.hp),feu(c)]):null}
/** All of them, for the one who has just arrived. */
const tout=()=>g.cars.map(c=>[...ligne(c),Math.ceil(c.hp),feu(c)]);
/** The guest puts right what is not at its place. */
function lit(L){for(const[i,x,y,z,yaw,pitch,roll,hp,dead]of L){const c=car(i);if(!c||c===g.ride()||c.mien>0||c.other>0||!ok(x,y,z,yaw,pitch,roll))continue;if(Math.hypot(c.p.x-x,c.p.y-y,c.p.z-z)>.03||Math.abs(g.AI.ang(c.yaw-yaw))>.01||Math.abs(c.pitch-pitch)+Math.abs(c.roll-roll)>.02)met(c,x,y,z,yaw,pitch,roll);arrete(c);c.rpm=0;etat(c,hp,dead)}}
/** This player (or everybody: no number) tells nothing any more. */
function libre(pid){for(const c of g.cars){if(c.suivi&&(pid===undefined||c.pilot===pid)){c.other=0;reprend(c)}if(pid===undefined)c.mien=0}}
/** A new match: nobody holds anything. */
function neuf(){vite.clear();tour=rang=0;for(const c of g.cars){c.other=c.pilot=c.mien=c.suivi=c.dirty=0;c.busy=false;if(c.fil)c.fil.length=0}}
return{tient,dit,entend,suit,rappel,tout,lit,libre,neuf}}
