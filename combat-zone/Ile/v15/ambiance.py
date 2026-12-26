# What one hears around: the wind in the mist, the fires, a siren far away.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'jeu.js',[
("beds={avion:6,chute:5,toile:6};","beds={avion:6,chute:5,toile:6,...BOUCLES};\n/** The two maps of the dead have their own air: wind in the mist, fires that crackle, a siren in the distance. */\nlet feuV=0,feuT=0,sirene=40;function alentour(dt){const k=BR.G.on&&BR.G.survie&&mode!=='menu'?W.here?.id:'',F=k&&W.here.K.feux;if((feuT-=dt)<0){feuT=.3;let d=99;for(const[x,y]of F??[])d=Math.min(d,Math.hypot(x-camera.position.x,-y-camera.position.z));feuV=d<34?.55/(1+d*.16):0}bed('vent_brume',k==='ligne'?.30:k?.15:0,k==='ligne'?1:.86);bed('feu_boucle',F?feuV:0);if(F&&(sirene-=dt)<0){sirene=80+Math.random()*90;const g=Math.random()*6.28;at('sirene_loin',v3(camera.position.x+Math.sin(g)*70,20,camera.position.z+Math.cos(g)*70),.9,1)}}\n"),
("function hum(dt){if(!audio)return;","function hum(dt){if(!audio)return;alentour(dt);"),
("const CINE=cinema({W,","/** The music of a film: one at a time, it dies away when it is cut. */\nlet musica=null;function musique(n,v=.55){if(musica){const q=musica;musica=null;try{q.g.gain.setTargetAtTime(0,audio.currentTime,.55);q.s.stop(audio.currentTime+3)}catch{}}if(!n||!audio||!S[n])return;const s=audio.createBufferSource(),g=audio.createGain();s.buffer=S[n];g.gain.value=v;s.connect(g).connect(loops.sfx);s.start();musica={s,g}}\nconst CINE=cinema({W,"),
("BR=rules({mood:a=>NIGHT.mood(a)","BR=rules({musique:(n,v)=>musique(n,v),mood:a=>NIGHT.mood(a)"),
("import {showcase} from './vitrine.js';","import {showcase} from './vitrine.js';\nimport {BOUCLES} from './dialogues.js';"),
])
