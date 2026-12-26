# Bug hunt of the V1.7: what the robots found.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# Under his parachute one can fall into a hollow trunk: nothing is free around, no way out.
ed(R+'jeu.js',[
("function walk(dt){\n  if(climb){","""/** Shut in (a hollow trunk, a gap between two things): when nothing is free all around, the nearest free spot is taken. */
let pris=0;const la=v3();function libere(dt,w){const p=body.start;if(w<1||Math.hypot(p.x-la.x,p.z-la.z)>.4){la.copy(p);pris=0;return}if((pris+=dt)<1.3)return;pris=.7;const c=ledge,y0=p.y-R,ok=(x,z,y)=>{c.start.set(x,y+R+.04,z);c.end.set(x,y+tall-R,z);return!W.touch(c)};
  for(let i=0;i<8;i++){const g=i*.7854;if([.13,.27,.42].every(d=>ok(p.x+Math.cos(g)*d,p.z+Math.sin(g)*d,y0+.14)))return}
  for(const r of[.7,1,1.4,1.9,2.5,3.2])for(let i=0;i<16;i++){const g=i*.3927,x=p.x+Math.cos(g)*r,z=p.z+Math.sin(g)*r,y=W.floor(x,z,y0+1);if(y-y0<1.3&&ok(x,z,Math.max(y,y0))){setBody(x,Math.max(y,y0)+.03,z);speed.set(0,0,0);pris=0;return}}}
function walk(dt){
  if(climb){"""),
("  if(!was&&ground&&drop<-11)BR.hurt(","  if(!wet&&!climb)libere(dt,want_);\n  if(!was&&ground&&drop<-11)BR.hurt("),
])
# At several: the friend reads the same end as the host (« ÉLIMINÉS »), not « PARTIE TERMINÉE ».
ed(R+'regles.js',[("finish(won?'VICTOIRE':'PARTIE TERMINÉE',!!won)","finish(won?'VICTOIRE':t&&!/VICTOIRE/.test(t)?t:'PARTIE TERMINÉE',!!won)")])
# Zombies: the way to the player asked the walls 900 times a picture, again and again for the same squares. What never moves is remembered.
ed(R+'survie.js',[
("function spread(n){if(!N)return;const M=N.m;while(","""/** What stands around a square never changes, except near something that moves (a bus, a door, a shelter): remembered from one field to the next. */
const KC=new Map,mov=[];let KW=null;
function spread(n){if(!N)return;const M=N.m;if(KW!==W.solids||KC.size>2e5){KW=W.solids;KC.clear()}mov.length=0;for(const e of W.movers)if(Math.hypot(e.x-N.x,e.z-N.z)<FR+e.R+2)mov.push(e);while("""),
("for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=(i+a)*CE,z=(j+b)*CE;if(Math.hypot(x-N.x,z-N.z)>FR)continue;const g=W.under(x,h+.9,z,2.4);if(","for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=(i+a)*CE,z=(j+b)*CE;if(Math.hypot(x-N.x,z-N.z)>FR)continue;const nm=mov.some(e=>(e.x-x)**2+(e.z-z)**2<(e.R+1.2)**2),kc=me.d&&!me.l&&!nm?(((i+2000)*4000+j+2000)*4+(a?a+1>>1:2+(b+1>>1)))*2e4+Math.round(h*100)+5e3:0;let o=kc?KC.get(kc):null;if(!o){o={g:W.under(x,h+.9,z,2.4)};if(kc)KC.set(kc,o)}const g=o.g;if("),
("if(M.has(k))continue;const at=(r,X,y,Z,lo)=>","if(M.has(k))continue;if(o.p!==undefined){if(o.p===1)M.set(k,null);else if(!o.p){M.set(k,{x:o.x,y:g,z:o.z,n:me,d:me.d+CE,w:o.w});N.q.push([i+a,j+b,g])}continue}const at=(r,X,y,Z,lo)=>"),
("at(.25,X,g,Z,.62);if(W.touch(cap)){M.set(k,null);continue}}if(wall||me.w){at(.2,(X+me.x)/2,(g+me.y)/2,(Z+me.z)/2,.75);if(W.touch(cap))continue}M.set(k,{x:X,","at(.25,X,g,Z,.62);if(W.touch(cap)){o.p=1;M.set(k,null);continue}}if(wall||me.w){at(.2,(X+me.x)/2,(g+me.y)/2,(Z+me.z)/2,.75);if(W.touch(cap)){o.p=2;continue}}o.p=0;o.x=X;o.z=Z;o.w=wall;M.set(k,{l:nm,x:X,"),
])
# A film whose vehicles or people have gone (jump to another round with the test menu, somebody who leaves) ends, and the game goes on: it froze the picture.
ed(R+'cinema.js',[
("function step(dt){if(!S.on)return;S.t+=dt;","const casse=e=>{console.warn('film',e);if(!S.on)X.vol=null;try{stop(true)}catch{}},step=dt=>{try{pas(dt)}catch(e){casse(e)}},view=cam=>{try{return vue(cam)}catch(e){casse(e);return false}};\nfunction pas(dt){if(!S.on)return;S.t+=dt;"),
("function view(cam){if(!S.on&&X.vol){","function vue(cam){if(!S.on&&X.vol){"),
])
ed(R+'jeu.js',[("const TEST=triche({BR,AI,W,","const TEST=triche({BR,AI,W,film:()=>CINE.stop(false),")])
ed(R+'triche.js',[("function aller(n){const v=V(),w=n-1;","function aller(n){const v=V(),w=n-1;c.film();")])
# To join a friend: a first try without an answer (his PC is busy, the relay is slow) is not a failure, two more follow by themselves.
ed(R+'reseau.js',[("publish();const w=await visit(PRE+c,{});if(R!==r&&w!=='ok')return false;","publish();let w='';for(let i=0;i<3;i++){w=await visit(PRE+c,{});if(R!==r||!/^(sourd|muet|loin)$/.test(w)||i>1)break;r.message='Connexion difficile, j’essaie encore…';publish();await new Promise(q=>setTimeout(q,900));if(R!==r)return false}if(R!==r&&w!=='ok')return false;")])
# « Plein écran » refused by the browser (no click from a hand): nothing to say, no error.
ed(R+'menu.js',[("document.exitFullscreen();else document.documentElement.requestFullscreen","document.exitFullscreen().catch(()=>{});else(async(...a)=>{try{await document.documentElement.requestFullscreen(...a)}catch{}})")])
