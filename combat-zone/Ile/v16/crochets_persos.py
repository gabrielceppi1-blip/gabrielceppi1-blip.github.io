# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys,os; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# How each one falls, blood where the dead lean, everything clean for another match.
ed(R+'ia.js',[
 ("else if(z)PP.play(a,Math.random()<.5?'z_mort1':'z_mort2',1,true);else PP.play(a,pick(['mort1','mort2','mort3']),1.15,true)","else PP.play(a,PP.chute(a,by,head,S.boum),z?1:1.15,true)"),
 ("a.z+=n.z*d;a.bumped=1}})}","a.z+=n.z*d;a.bumped=1;c.touche?.(a,n)}})}"),
 ("for(const[k,h,r,H]of[[.46,.80,.15,1],[.20,.56,.23,0],[-.18,.54,.22,0]])","for(const[k,h,r,H]of BOULES[a.kind])"),
 ("if(a.kind==='chien'){const h=hound(","if(BOULES[a.kind]){const h=hound("),
 ("/** A dog is three balls: head, chest, hips. */","/** A dog is three balls: head, chest, hips. The giants too have the head where one sees it, and wide shoulders: [forward, height, radius, head]. */\nconst BOULES={chien:[[.46,.80,.15,1],[.20,.56,.23,0],[-.18,.54,.22,0]],behemoth:[[.32,1.45,.18,1],[.05,1.24,.42,0],[0,.92,.36,0],[0,.45,.30,0]],colosse:[[.17,1.48,.17,1],[0,1.27,.36,0],[0,.90,.28,0],[0,.45,.28,0]],gonfle:[[.26,1.52,.24,1],[.04,1.08,.47,0],[0,.50,.32,0]]};"),
 ("const clear=()=>{actors.length=0;","const clear=()=>{c.propre?.();actors.length=0;"),
])
# The bodies of the dead: civilians and soldiers walk, each special kind has a body of its own.
ed(R+'survie.js',[
 ("coureur:{n:1,w:2.6,k:['zombie1','zombie2']","coureur:{n:1,w:2.6,k:['zombie5']"),
 ("pay:80,t:[1.15,.86,.80]","pay:80,t:[1,.94,.90]"),
 ("cracheur:{n:4,w:1.6,k:['zombie3']","cracheur:{n:4,w:1.6,k:['toxique']"),
 ("t:[.72,1.32,.55],nom:'Cracheur'","nom:'Cracheur'"),
 ("gonfle:{n:6,w:1.1,k:['colosse']","gonfle:{n:6,w:1.1,k:['gonfle']"),
 ("t:[.95,1.18,.62],nom:'Gonflé'","nom:'Gonflé'"),
 ("charge:{n:5,w:1.2,k:['raid']","charge:{n:5,w:1.2,k:['zombie4']"),
 ("t:[.95,.66,.60],nom:'Kamikaze'","t:[1,.74,.68],nom:'Kamikaze'"),
 ("blinde:{n:8,w:1.5,k:['raid']","blinde:{n:8,w:1.5,k:['garde']"),
 ("t:[.50,.56,.52],nom:'Blindé'","t:[.74,.80,.80],nom:'Blindé'"),
 ("hurleur:{n:9,w:.8,k:['zombie4']","hurleur:{n:9,w:.8,k:['zombie6']"),
 ("t:[1.45,1.4,1.35],nom:'Hurleur'","nom:'Hurleur'"),
 ("costaud:{k:Z","costaud:{k:['mutant']"),
 ("t:[.86,.80,.78],nom:'Costaud'","nom:'Costaud'"),
 ("garde:{k:['raid']","garde:{k:['garde']"),
 ("function next(){V.wave++;const n=V.wave;","function next(){V.wave++;const n=V.wave;if(n>47&&n<51)PP.charge('behemoth');"),
 ("o.visible=true;o.position.set(a.x-Math.sin(a.yaw)*lean","o.visible=true;o.scale.setScalar(1.24);o.position.set(a.x-Math.sin(a.yaw)*lean"),
 ("AI.add(boss?'colosse':pick(K.k)","AI.add(boss?n===50?'behemoth':'colosse':pick(K.k)"),
])
ed(R+'jeu.js',[
 ("const AI=brains({","const AI=brains({propre:()=>SANG.clear(),touche:(a,n)=>SANG.touche(a,n),"),
 ("fallen:(a,b,h)=>BR.fallen(a,b,h),dealt:(a,d,h)=>{if(","fallen:(a,b,h)=>{SANG.mort(a);BR.fallen(a,b,h)},dealt:(a,d,h)=>{SANG.coup(a,d);if("),
 ("// ---------- Watching the others after death ----------","const SANG=sang({scene,W,AI,PP,phone});\n// ---------- Watching the others after death ----------"),
 ("const sniper=a.hand2,high=(","const sniper=a.hand2,high=who.a.touche=("),
 ("AI.tick(dt);for(const a of AI.actors)if(!away","AI.tick(dt);SANG.tick(dt);for(const a of AI.actors)if(!away"),
 ("const cz=window.cz={TEST,","const cz=window.cz={SANG,TEST,"),
 ("import {people} from './perso.js'","import {sang} from './sang.js';import {people} from './perso.js'"),
])
# The giant of round 50 (behemoth.js, when it is there): his own colours, he staggers when he gets angry.
if os.path.exists(R+'behemoth.js'): ed(R+'behemoth.js',[
 ("tint:[.86,.62,.55],armor:0","tint:[1,1,1],armor:0"),
 ("a.tint=ph>1?[1.5,.42,.34]:[1.15,.52,.45];","a.tint=ph>1?[1.35,.60,.52]:[1.12,.80,.74];if(!guest()){a.frappe=1.3;a.fait=true;a.coup='';PP.play(a,'b_chancelle',1,true)}"),
])
# Who made the new bodies.
ed(R+'credits.js',[("« Doberman » : InaweofGod<br>","« Doberman » : InaweofGod<br>« Zombie (Male 1) », « Zombie (Female 1) », « Zombie (Type Female 2) » : LokitoBlu<br>« Zombie Soldier » : Peter_D<br>« Zombie » : samsikua<br>« Realistic Zombie Hitman » : Jungle Jim<br>« Zombie Hazmat » : LxNazarov<br>« Mutant Soldier » : Dak Attack<br>« Stitched Patchwork Abomination Creature », « Two-Headed Chained Brute », « Split-Jaw Abomination » : Pigcraft<br>")])
