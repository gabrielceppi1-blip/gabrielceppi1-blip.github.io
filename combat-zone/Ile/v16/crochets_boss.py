# Round 50: one giant and five helicopters. On top of the sources of the v1.5.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'manches.js',[(" const more=Math.max(0,nb-1);"," if(n===50)Object.assign(P,{left:0,chiens:0,boss:1,heli:5,mix:{marcheur:1},t:'LE BÉHÉMOTH'});\n const more=Math.max(0,nb-1);")])
ed(R+'survie.js',[
("import {manche,vie,geant} from './manches.js'","import {behemoth} from './behemoth.js';\nimport {manche,vie,geant} from './manches.js'"),
("function brain(a,dt,near){a.cry-=dt;","/** The giant of round 50: see behemoth.js. */\nconst BH=behemoth({AI,PP,W,V,scene,c:Object.create(c,{ciel:{value:()=>sky.reduce((n,h)=>n+(h.on?1:0),0)}})});\nfunction brain(a,dt,near){a.cry-=dt;"),
("reach=.75+.45*s;if(a.hit<=0){const g=gift(","reach=.75+.45*s;if(a.roi&&a.hit<=0){const q=BH.act(a,t,d,dt,near);if(q){if(q!==2)AI.place(a,dt,near);return}}if(a.hit<=0){const g=gift("),
("if(boss)c.say('MASTODONTE !',3);return true}","if(boss&&n===50)BH.mod(z);else if(boss)c.say('MASTODONTE !',3);return true}"),
("if(sky.length>2)return;h={o:new T.Group","if(sky.length>(V.wave===50?4:2))return;h={o:new T.Group"),
("function tick(dt){BT.tick(dt);BT.pinned(dt);","function tick(dt){BT.tick(dt);BT.pinned(dt);BH.tick(dt);BH.hud();"),
("c.hurt(8+V.wave*.4,{name:'l’hélicoptère'","c.hurt(V.wave===50?14:8+V.wave*.4,{name:'l’hélicoptère'"),
("function stop(){BT.stop();","function stop(){BT.stop();BH.stop();"),
("return{recruit,BT,","return{BH,recruit,BT,"),
])
ed(R+'regles.js',[("['exfil',EX]","['exfil',EX],['roi',{net:o=>SV.BH.net(o)}]")])
