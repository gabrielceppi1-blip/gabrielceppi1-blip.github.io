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
