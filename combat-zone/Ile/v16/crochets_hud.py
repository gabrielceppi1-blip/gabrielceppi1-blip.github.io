# The new screen of the matches: hud.js.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'jeu.js',[
("import {CREDITS} from './credits.js';","import {CREDITS} from './credits.js';\nimport {hud as ecranDeMatch} from './hud.js';"),
("let composer,quality=phone?1:2,","const HUD=ecranDeMatch({$,phone});\nlet composer,quality=phone?1:2,"),
("  frames++;if(now-since>500){","  HUD.tick(camera);frames++;if(now-since>500){"),
("S=mc.width=mc.height=big?760:220,","S=mc.width=mc.height=big?900:phone?220:300,"),
("k=big?S/1024:.62,","k=big?S/1024:.62*S/220,"),
("else{mp.beginPath();mp.arc(S/2,S/2,S/2,0,7);mp.clip();mp.fillStyle","else{if(phone){mp.beginPath();mp.arc(S/2,S/2,S/2,0,7);mp.clip()}mp.fillStyle"),
])
