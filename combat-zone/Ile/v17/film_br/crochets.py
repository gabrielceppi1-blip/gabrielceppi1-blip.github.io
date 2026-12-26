# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# The victory of a Battle Royale is a film first (sacre.js), then the table of results.
ed(R+'regles.js',[
 ("import {finale} from './finale.js';","import {finale} from './finale.js';\nimport {sacre} from './sacre.js';"),
 ("){finish('VICTOIRE',true)}","){FV.joue()}"),
 ("SA.add('tel',TE.get,TE.set);","const FV=sacre({...c,G,EX,say,log,get camera(){return c.camera},get mode(){return c.mode},get net(){return c.net},get arme(){return c.arme},get yaw(){return c.yaw},gagne(){finish('VICTOIRE',true)}});c.net.listen?.('sacre',o=>{if(G.on)FV.net(o)});SA.add('tel',TE.get,TE.set);"),
 ("if(!G.on)return;if(G.survie){inside();","if(!G.on||FV.tick(dt))return;if(G.survie){inside();"),
 ("function over(won,why,t){if(!G.on)return;","function over(won,why,t){if(!G.on||FV.over())return;"),
 ("function quit(){if(G.arene){","function quit(){if(FV.S.on){FV.fini();return}if(G.arene){"),
 ("function stop(){BU.stop();","function stop(){FV.stop();BU.stop();"),
 ("wall.visible=!G.duel&&!G.survie&&!G.arene;","wall.visible=!G.duel&&!G.survie&&!G.arene&&!FV.S.on;"),
 ("Object.assign(G,{on:true,fin:null,","Object.assign(G,{on:true,degats:0,fin:null,"),
 ("function draw(dt){if(G.on)rideLoot();","function draw(dt){FV.draw(dt);if(G.on)rideLoot();"),
 ("LOOT.draw(G.items,G.on,dt)","LOOT.draw(G.items,G.on&&!FV.S.on,dt)"),
 ("return{GF,nuke()","return{GF,FV,nuke()"),
])
ed(R+'jeu.js',[
 ("BR=rules({piste,","BR=rules({gl,bake:()=>bake(),vitrine:V,nuit:()=>NIGHT,feu:()=>FEU,piste,"),
 ("dealt:(a,d,h)=>{SANG.coup(a,d);","dealt:(a,d,h)=>{if(!a.ally)BR.G.degats=(BR.G.degats||0)+d;SANG.coup(a,d);"),
 ("CINE.step(dt)}","dt*=BR.FV.S.lent;CINE.step(dt)}"),
 ("if(BR.GF.S.on){if(g.buttons[9]","if(BR.GF.S.on||BR.FV.S.on){if(g.buttons[9]"),
 ("else BR.GF.manette(g.buttons,padWas)","else(BR.FV.S.on?BR.FV:BR.GF).manette(g.buttons,padWas)"),
])
# Sitting at the door of the helicopter, boots in the air, the weapon across the knees.
ed(R+'heros.js',[
 ("const CLIPS={\n","""const GENOU={p:V(.150,-.215,-.250),q:face([-.90,-.16,-.40],[-.10,.95,-.30])};
const CLIPS={
 assis:{loop:1,T:()=>DUREE.attente,f(P,t,s){read('idle_neutral_01',t,P);const b=Math.sin(s*Math.PI*2/3.89);P.pel.set(0,0,0);P.pied[0].set(-.055,.375+.010*Math.sin(s*1.7),-.475+.030*Math.sin(s*1.26));P.pied[1].set(.045,.400+.010*Math.sin(s*1.5+2),-.455+.030*Math.sin(s*1.08+1.9));
   turn(P,I.Hips,.10,0);turn(P,I.Spine1,-.05,0);turn(P,I.Spine2,-.10+.014*b,0);for(const n of['LeftFoot','RightFoot'])turn(P,I[n],-.30+.05*Math.sin(s*1.2+(n[0]==='L'?0:2)),n[0]==='L'?.10:-.10);
   P.gp.copy(GENOU.p);P.gq.copy(GENOU.q);P.gp.y+=.005*b;P.wr=P.wl=1;look(P,way([[0,-9],[1.5,-13],[3.4,-3],[7.4,-1],[9.5,-6],[11.67,-9]],s)*D,way([[0,14],[1.4,10],[3.2,24],[7.6,27],[9.4,8],[11.67,14]],s)*D)}},
"""),
])
