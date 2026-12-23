# The new screen of the matches: hud.js.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'jeu.js',[
("import {CREDITS} from './credits.js';","import {CREDITS} from './credits.js';\nimport {hud} from './hud.js';"),
("let composer,quality=phone?1:2,","const HUD=hud({$,phone});\nlet composer,quality=phone?1:2,"),
("  frames++;if(now-since>500){","  HUD.tick(camera);frames++;if(now-since>500){"),
])
