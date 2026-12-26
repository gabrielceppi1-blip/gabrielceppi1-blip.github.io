# v1.6: the end of the zone in more than a hundred places.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'regles.js',[
("import {BOOST} from './fusils.js';","import {BOOST} from './fusils.js';\nimport {lieux,tire,cercle} from './fins.js';"),
("function nextZone(){const z=G.zone,r=PHASES[G.phase][2];let b={x:z.x,z:z.z,r};for(let i=0;i<80;i++){const a=Math.random()*6.28,d=Math.sqrt(Math.random())*Math.min(z.r-r,G.phase?1e9:120),x=z.x+Math.cos(a)*d,q=z.z+Math.sin(a)*d;if(W.terrain(x,q)>1.6&&(G.phase<3||W.terrain(x+r*.5,q)>1&&W.terrain(x-r*.5,q)>1)){b={x,z:q,r};break}}G.next=b;","let ends=null;\n/** The end of the zone is drawn once, at the start, and every circle leads there. */\nfunction nextZone(){const z=G.zone,r=PHASES[G.phase][2];if(!G.fin){ends??=lieux(W,AI);G.fin=ends.length?tire(ends,c.compte.a.zones??={}):[z.x,z.z];c.compte.save()}G.next=cercle(z,r,G.fin,G.phase>3,(x,q)=>W.terrain(x,q)>1.2);"),
("function begin(duo,survie=false,arene=''){Object.assign(G,{on:true,","function begin(duo,survie=false,arene=''){Object.assign(G,{on:true,fin:null,"),
])
