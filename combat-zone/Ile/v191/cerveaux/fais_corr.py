import json
D='/tmp/claude-0/s/676820219990/scratchpad/v191/'
L=[]
def c(f,o,n): L.append([f,o,n])
I='ia.js'
c(I,"import {tire} from './noms.js';","import {tire} from './noms.js';\nimport {cerveaux} from './cerveaux.js';")
c(I,"const m=a.hu&&H.detour(a,...a.want),A=","const m=a.hu&&(H.detour(a,...a.want)??C.detour(a,...a.want)),A=")
c(I,"const e=1+bd*.12;a.last=","if(a.c&&!S.arene&&Math.random()>C.ose(a,b)*1.6)return;const e=1+bd*.12;a.last=")
c(I,"function home(a){const z=c.zone()","function home(a){if(a.c)return C.maison(a,c.zone())?.h??null;const z=c.zone()")
c(I,"function solve(n){while(n-->0&&asks.length){","function solve(n){const t0=performance.now();while(n-->0&&asks.length&&performance.now()-t0<4){")
c(I,"function wander(a){const z=c.zone()","function wander(a){a.c_but=null;const q0=S.arene||a.ally?null:C.coin(a);if(q0){travel(a,...q0);return}const z=c.zone()")
c(I,"<=(a.brave<.5?3:2)){const q=ST.any","<=C.pieces(a)){const q=ST.any")
c(I,"(i.lv??0)>(a.lv??0)+.5:","(i.lv??0)>(a.lv??0)+.5||C.aime(a,i):")
c(I,"a.stay=R(1.2,a.brave<.5?6:3)","a.stay=C.reste(a)")
c(I,"a.h0.z-a.z)<45&&!z.closing","a.h0.z-a.z)<(a.c?200:45)&&!z.closing")
c(I,"(z.closing||z.left<off/4.6+(a.arm?a.wary:Math.min(a.wary,9)))","C.part(a,off,z)")
c(I,"if(a.state==='fuite'){if(follow(a,5.4,dt)","if(a.state==='fuite'){if(follow(a,C.presse(a,z),dt)")
c(I,"a.hold=R(2.2,5);a.inside=true;loot(a)","a.hold=C.pause(a);a.inside=true;loot(a)")
c(I,"follow(a,a.i_sauf===zn||!a.arm?5.4:4.9,dt)","follow(a,a.i_sauf===zn||!a.arm?5.4:C.presse(a,z),dt)")
c(I,"a.wx=a.wz=0;const h=z.phase<4?home(a):null;if(h&&","a.wx=a.wz=0;if(C.mene(a,dt,z))return;const h=z.phase<4?home(a):null;if(h&&")
c(I,"a.door=h.doors.reduce(","a.door=C.porte(a,h)??h.doors.reduce(")
c(I,"const r=Math.random();arm(a,r<.28?0:","const r=Math.random();arm(a,a.c?C.arme(a):r<.28?0:")
c(I,"function falling(a,dt){","function falling(a,dt){if(a.c&&!a.ally){C.tombe(a,dt);return}")
c(I,"let turn=0;const alive=","const C=cerveaux({S,W,wall,ix,X,Z,free,linked,nearFree,actors,HOMES,c,player,travel,follow,vise,PP});\nlet turn=0;const alive=")
c(I,"turn++;H.tick(dt);","turn++;H.tick(dt);C.tick(dt);")
c(I,"const clear=()=>{H.vide();","const clear=()=>{H.vide();C.vide();")
c(I,"function plane(p,d){for(const a of actors){","function plane(p,d){C.avion(p,d);for(const a of actors){")
c(I,"const t=pick(h.doors).o;drop(a,p.x+R(-2,2),p.y-3,p.z+R(-2,2),...t)","const t=a.c_ou??pick(h.doors).o;drop(a,p.x+R(-2,2),p.y-3,p.z+R(-2,2),...t);if(a.c)C.largue(a)")
c(I,"return{releve,straight:","return{C,vol:()=>actors.some(a=>a.alive&&!a.ally&&(a.state==='avion'||a.state==='saut')),releve,straight:")
Q='quad.js'
c(Q,"a.state!=='fuite'&&a.state!=='aller'||!a.path?.length","a.state!=='fuite'&&a.state!=='aller'&&!a.c_but||!a.path?.length")
c(Q,"if(Math.random()<.4){a.pasQuad=24;continue}","if(Math.random()<(a.c?.k==='pilote'?0:.4)){a.pasQuad=24;continue}")
c(Q,"let near2=null,tour=0;","let near2=null,tour=0;AI.S.quads=all;")
G='regles.js'
c(G,"const PHASES=[[90,60,255,2],[70,55,140,4],[55,45,70,7],","/** Before the first one: two whole minutes, from the moment one has his feet on the ground. */\nconst PHASES=[[120,60,255,2],[75,55,140,4],[60,45,70,7],")
c(G,"G.left-=dt;if(G.closing){const k=","G.left-=dt;if(!G.phase&&!G.closing){if(!G.pied&&!G.dead&&AI.vol())G.left=PHASES[0][0];else if(G.next&&!G.next.dit){G.next.dit=1;say('DEUX MINUTES pour t’équiper avant la première zone',5)}}if(G.closing){const k=")
c(G,"`Zone ${G.phase+1}/6 · ${mm(G.left)}`","G.phase?`Zone ${G.phase+1}/6 · ${mm(G.left)}`:`Première zone dans ${mm(G.left)}`")
c(G,"Object.assign(AI.S,{chests:","Object.assign(AI.S,{colisR:()=>G.on&&!G.survie&&!G.arene?CH.drops:[],chests:")
c(G,"1-G.t/540","1-Math.max(0,G.t-35)/590")
T={}
for f,o,n in L:
    t=T.get(f) or open(D+'Base/'+f,encoding='utf8').read(); k=t.count(o); assert k==1,(f,k,o); T[f]=t.replace(o,n)
json.dump(L,open(D+'cerveaux/corr.n','w',encoding='utf8'),ensure_ascii=False,indent=0)
import os; os.replace(D+'cerveaux/corr.n',D+'cerveaux/corr.json'); print(len(L),'corrections')
