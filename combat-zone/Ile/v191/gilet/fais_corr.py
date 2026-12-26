"""The changes of this folder in the files of the game: checked against Base, then written in corr.json."""
import json, sys
D='/tmp/claude-0/s/676820219990/scratchpad/v191/'
T={}; L=[]
def c(f,o,n):
    if f not in T: T[f]=open(D+'Base/'+f,encoding='utf8').read()
    k=T[f].count(o); assert k==1,(f,k,o[:120]); T[f]=T[f].replace(o,n); L.append([f,o,n])
r='regles.js'
# ---------- the shop ----------
c(r,"'À glisser dans le gilet. Chacune arrête 50 points de dégâts.'","'Des plaques de rechange. Chacune arrête 50 points de dégâts, et tu en portes 3 à la fois.'")
c(r,"gilet:['Gilet complet','Protection remplie d’un coup, et cinq plaques de rechange dans le sac.',0,900,{n:'gilet_porte'}]","gilet:['Protection complète','Tes 3 plaques mises d’un coup, et ton sac rempli de plaques de rechange.',750,900,{n:'plaques3'}]")
c(r,"'Ton gilet se répare tout seul au début de chaque manche.'","'Tes plaques se réparent toutes seules au début de chaque manche.'")
c(r,"if(G.armor<150)L.push(['Gilet complet'","if(G.armor<150)L.push(['Protection complète'")
c(r,"if(k==='gilet'&&G.armor>=150&&G.plates>=5)return'Ton gilet est déjà plein.'","if(k==='gilet'&&G.armor>=150&&G.plates>=capP())return'Ta protection est déjà complète.'")
c(r,"k==='gilet'){G.armor=150;G.plates=5}","k==='gilet'){G.armor=150;G.plates=Math.max(G.plates,capP())}")
# ---------- everybody wears three plates ----------
c(r,"dead:0,vest:1,sac:1,mines:0,tourelles:0,tag:null,duel:null","dead:0,sac:1,mines:0,tourelles:0,tag:null,duel:null")
c(r,"// What the vest and the bag of the Battle Royale can hold, by level.","// Three plates for everybody, from the first second. What the bag of the Battle Royale holds in reserve, by level.")
c(r,"capA=()=>DUR.on?0:free()?150:50*G.vest,","capA=()=>DUR.on?0:150,")
c(r,"on:true,pied:0,degats:0,fin:null,vest:1,sac:1,","on:true,pied:0,degats:0,fin:null,sac:1,")
c(r,"duo,hp:100,armor:0,plates:0,kits:0,cash:0,bag:","duo,hp:100,armor:0,plates:survie||arene?0:1,kits:0,cash:0,bag:")
c(r,"G.vest=G.sac=1;G.armor=50;","G.sac=1;G.armor=50;G.plates=clamp(G.plates,1,3);")
c('largages.js',"G.vest=3;G.armor=","G.armor=")
# ---------- what lies on the ground, in the chests, in the parcels ----------
c(r,"const wear=(k,b=.28)=>({k,lv:Math.random()<b?3:2,n:1});","const wear=(k,b=.28)=>({k,lv:Math.random()<b?3:2,n:1}),plus=()=>{const r=Math.random();return r<.62?{k:'plaque',n:1}:r<.82?{k:'soin',n:1}:{k:'argent',n:150}};")
c(r,"if(r<.74)return wear('gilet');","if(r<.74)return plus();")
c(r,"if(r<.24)L.push(wear('gilet'));","if(r<.24)L.push(plus());")
c(r,"free()?{k:'plaque',n:1}:{k:'gilet',lv:3,n:1},","...free()?[{k:'plaque',n:1}]:[{k:'sac',lv:3,n:1},{k:'plaque',n:1},{k:'plaque',n:1}],")
c(r,"else if(i.k==='gilet'||i.k==='sac'){const w=i.k==='sac'?'sac':'vest',o=G[w];if(i.lv<=o)continue;G[w]=i.lv;say((w==='sac'?'SAC':'GILET')+' NIVEAU '+i.lv,1.8);if(o>1)","else if(i.k==='sac'){const o=G.sac;if(i.lv<=o)continue;G.sac=i.lv;say('SAC NIVEAU '+i.lv+' : place pour '+contient(),3.2);if(o>1)")
c(r,"const feet=()=>body.start.y-R,","const contient=()=>{const k=ARMS[held()?.a??0].cal;return`${capP()} plaques, ${capK()} soins, ${capB(k)} ${k==='12'?'cartouches':'balles'}`};\nconst feet=()=>body.start.y-R,")
c(r,"if(Math.random()<.6)drop({k:'plaque',n:1},a.x,y,a.z-.6)","if(a.i_poche>0||Math.random()<.5)drop({k:'plaque',n:1},a.x,y,a.z-.6)")
# ---------- putting them on ----------
c(r,"log(DUR.on?'Pas de gilet en Hardcore':capA()<150?'Gilet plein : trouve un gilet de meilleur niveau':'Protection déjà pleine')","log(DUR.on?'Pas de plaque en Hardcore':'Tes 3 plaques sont déjà mises')")
c(r,"if(G.busy){const b=G.busy;if(c.mode!=='sol')G.busy=null;","if(G.busy){const b=G.busy,f=!G.survie&&!b.at&&/plaque|soin/.test(b.k)&&c.clic?.();if(!f)b.lib=1;/* a new pull of the trigger: the weapon comes back at once */if(c.mode!=='sol'||f&&b.lib)G.busy=null;")
# ---------- the screen ----------
c(r,"[0,1,2].forEach(i=>$('p'+i).style.width=clamp((G.armor-50*i)*2,0,100)+'%');","{const q=G.busy?.k==='plaque'?G.busy:null,k=q?1-q.t/q.T:0,w=(v,i)=>clamp((v-50*i)*2,0,100);[0,1,2].forEach(i=>{const e=$('p'+i),n=w(G.armor,i),m=q?w(Math.min(capA(),G.armor+50),i):n;e.style.width=n+(m-n)*k+'%';const s=m>n?'pose':'';if(e.className!==s)e.className=s})}")
c(r,"G.busy.k==='plaque'?'Plaque…':'Soin…'","G.busy.k==='plaque'?`Plaque ${Math.min(3,Math.floor(G.armor/50)+1)} sur 3`:'Soin…'")
c(r,"set('n_plaque',String(G.plates));set('n_soin',String(G.kits));","{const m=!free();set('n_plaque',G.plates+(m?'/'+capP():''));set('n_soin',G.kits+(m?'/'+capK():''))}")
c(r,"const Q=speciality({...c,G,K,body,","const Q=speciality({...c,sac:()=>contient(),G,K,body,")
s='specialites.js'
c(s,"elle soigne plus vite et répare le gilet.","elle soigne plus vite et répare tes plaques.")
c(s,"const v=[G.vest,G.sac,on].join();","const v=[c.sac(),G.sac,on].join();")
c(s,"`<span style=\"--r:${C[G.vest]}\">GILET ${G.vest}</span><span style=\"--r:${C[G.sac]}\">SAC ${G.sac}</span>`","`<span style=\"--r:${C[G.sac]}\">SAC ${G.sac}${phone?'':' : place pour '+c.sac()}</span>`")
c('hud.js',"#barre_vie{height:20u;","#plaques i.pose{background:linear-gradient(180deg,#fff,#a9dbff);animation:pose_ .42s ease-in-out infinite alternate}@keyframes pose_{from{opacity:.62}}#plaques div:has(.pose){box-shadow:0 0 0 1px rgba(255,255,255,.75)}#barre_vie{height:20u;")
# ---------- walking slower with a plate in the hands (the island only) ----------
c('modes_plus.js',"get:()=>c.NONE.mort?1.04:1","get:()=>c.NONE.mort?1.04:!G.survie&&!G.arene&&G.busy?.k==='plaque'?.78:1")
# ---------- the vest is no longer built nor drawn ----------
c('equipement.js',"// The vest and the rucksack one finds on the island:","// The rucksack one finds on the island:")
c('equipement.js',"return{gilet:vest,sac:bag}","return{sac:bag}")
c('equipement.js'," const vest=[{g:join("," const vest=()=>[{g:join(")
l='loot.js'
c(l,"argent:.42,gilet:.62,sac:.62}","argent:.42,sac:.62}")
c(l,"argent:1.9,gilet:1.05,sac:1.05}","argent:1.9,sac:1.05}")
c(l,"i.k==='gilet'||i.k==='sac'?","i.k==='sac'?")
c(l,"i.k!=='plaque'&&i.k!=='gilet'&&i.k!=='sac'","i.k!=='plaque'&&i.k!=='sac'")
c('jeu.js',"V.more.gilet_porte=()=>{const o=new T.Group;for(const{g,m}of gear().gilet)o.add(new T.Mesh(g,m));return o};","V.more.plaques3=()=>{const g=new T.Group;for(const k of[-1,1,0]){const o=new T.Mesh(BR.PLATE.g,BR.PLATE.m);o.position.set(k*.125,-Math.abs(k)*.022,-.03*Math.abs(k));o.rotation.z=-k*.17;g.add(o)}return g};")
c('page.html',"['b','Le gilet avant tout','Une plaque arrête 50 points de dégâts. Pose-les à l’abri, jamais en plein combat.']","['b','Tes plaques d’abord','Tu peux en porter 3 dès le début, et chacune arrête 50 points de dégâts. Garde la touche appuyée pour les mettre à la suite, à l’abri.']")
# ---------- the bots ----------
i='ia.js'
c(i,"import * as T from 'three';","import * as T from 'three';\nimport {POCHE} from './plaques.js';")
c(i,"i.k==='plaque'?a.armor<100:","i.k==='plaque'?POCHE.veut(a):")
c(i,"if(i.k==='plaque')a.armor=Math.min(100,a.armor+50);","if(i.k==='plaque')POCHE.trouve(a);")
c(i,"a.armor=S.dur?0:Math.min(100,a.armor+50)","a.armor=S.dur?0:POCHE.abri(a,S)")
c(i,"a.armor=Math.min(100,a.armor+50);a.hp=Math.min(100,a.hp+30)","POCHE.fouille(a);a.hp=Math.min(100,a.hp+30)")
c(i,"a.nerve??=R(1.4,3.6);a.fled=","a.nerve??=R(1.4,3.6);POCHE.tick(a,dt,S);a.fled=")
c('humains.js',"if(a.armor<50)a.armor=Math.min(100,a.armor+50)","a.i_poche=Math.max(1,a.i_poche??1)")
c(r,"import {PAR,TIRAGE} from './armes_neuves.js';","import {PAR,TIRAGE} from './armes_neuves.js';\nimport {POCHE} from './plaques.js';")
c(r,"a.armor=Math.min(100,a.armor+50);return true}","POCHE.fouille(a);return true}")
c('largages.js',"a.armor=100;a.hp=Math.max(100,a.hp)","POCHE.comble(a);a.hp=Math.max(100,a.hp)")
c('largages.js',"import {SOL} from './iles.js';","import {SOL} from './iles.js';\nimport {POCHE} from './plaques.js';")
# ---------- the infected: a match that can be won, a tense last minute ----------
SUR=len(L)
m='modes_plus.js'
c(m,"between bots only, the balance leans to the other side. */\nconst D=X.D=[5.4,.5,90,220,1.5,.62,1.2];","between bots only, the balance leans to the other side. Then: [survivors aimed at when the time is over, how far below zero S.k may go, seconds more on the ground for an infected when the survivors are late, magazines given to those who stand when one minute is left, how many may go for the same survivor once they are late: the others prowl around him]. */\nconst D=X.D=[5.4,.5,90,220,1.5,.62,1.2,2.2,1.5,2,2,3];\n/** Bullets for one who still stands, and his breath back for the last one. */\nfunction ravite(p,souffle){if(p.me){if(G.dead)return;const a=ARMS[p.g1];G.bag[a.cal]+=a.size*D[10];if(souffle)G.hp=100;return}const a=p.a;if(!a?.alive)return;if(a.arm?.i!==p.g1){AI.arm(a,p.g1);a.charg=0}a.charg+=D[10];if(souffle)a.hp=100}")
c(m,"S.k=clamp((vivants().length-(3+8*Math.max(0,V.t)/180))/2.5,-1,1);","S.k=clamp((vivants().length-(D[7]+(11-D[7])*Math.max(0,V.t)/180))/2.5,-D[8],1);")
c(m,"r&&V.phase==='jeu'){r.back=3;","r&&V.phase==='jeu'){r.back=3+D[9]*Math.max(0,-S.k);")
c(m,"c.tone(147,.2,1.4)}}else V.t-=dt;","c.tone(147,.2,1.4)}}else{const t=V.t;V.t-=dt;if(D[10]&&t>60&&V.t<=60&&vivants().length){for(const p of vivants())ravite(p);c.say(m.inf?'DERNIÈRE MINUTE : les survivants ont reçu des munitions':'DERNIÈRE MINUTE : tu reçois des munitions, tiens bon',3.4);c.drum?.()}if(V.t<11&&V.t>0&&Math.ceil(t)!==Math.ceil(V.t))c.tone(V.t<3?880:620,.11,.12)}")
c(m," a.wx=wx*v;a.wz=wz*v;AI.slipping(a);const k=Math.min(1,dt*10);"," if((a.rang=(a.rang??R(0,.3))-dt)<0){a.rang=.3;let n=0;if(S.k<0&&d<17)for(const b of AI.actors)if(b!==a&&b.alive&&b.target===t&&b.type==='infecté'&&Math.hypot(b.x-t.x,b.z-t.z)<d)n++;a.rode=S.k<0&&d<17&&n>=Math.max(0,Math.round(D[11]*(1+.7*S.k)))}\n if(a.rode&&!(a.hit>0)&&d<12){const s=a.id&1?.5:-.5,u=d<8?-.55:0;wx=dx/d*u-dz/d*s;wz=dz/d*u+dx/d*s}\n a.wx=wx*v;a.wz=wz*v;AI.slipping(a);const k=Math.min(1,dt*10);")
c(m,"S.dernier=L[0];c.say(","S.dernier=L[0];if(D[10])ravite(L[0],true);c.say(")
INFECTE=0 # 1 once it has been tried: then it goes in corr.json too
import os
for n,X in(('corr.json',L if INFECTE else L[:SUR]),('corr_essai.json',L)):
    json.dump(X,open(D+'gilet/'+n+'.n','w',encoding='utf8'),ensure_ascii=False,indent=0); os.replace(D+'gilet/'+n+'.n',D+'gilet/'+n); print(n,len(X),'changements')
