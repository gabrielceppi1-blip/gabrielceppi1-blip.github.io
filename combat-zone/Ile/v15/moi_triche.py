# The test menu (key O). python3 moi_triche.py <Ile/>
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'jeu.js',[
("import {showcase} from './vitrine.js';","import {showcase} from './vitrine.js';\nimport {triche} from './triche.js';"),
("const cz=window.cz={","const TEST=triche({BR,AI,W,say:(t,s)=>BR.shout(t,s),joue:()=>on()&&BR.G.on&&!BR.G.shop&&!big&&!CINE.on,enLigne:()=>NET.on,va:(x,y,z)=>cz.go(x,y,z),lache(){for(const k in keys)keys[k]=0;down.clear()},tic:()=>tone(900,.05,.08),arme:()=>arm});\nconst cz=window.cz={TEST,"),
("function tick(dt){if(!on()&&!NET.on||mode==='menu')return;","function tick(dt){if(!on()&&!NET.on||mode==='menu')return;TEST.tick(dt);"),
])
ed(R+'ia.js',[("a.noise=Math.max(0,a.noise-q);if(a.state==='saut'","if(S.fige&&a.team!==0&&!a.ally&&!a.remote){a.vx=a.vz=a.v=0;PP.step(a,0);continue}a.noise=Math.max(0,a.noise-q);if(a.state==='saut'")])
ed(R+'regles.js',[("return{AR,TE,EX,RC,SA,","return{nuke(){SR.give('nuke');say('TOUCHE 6 : BOMBE NUCLÉAIRE',3)},AR,TE,EX,RC,SA,")])
