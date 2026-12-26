"""python3 fais_corr.py : writes corr.json, [file, old text found ONCE in v26/Final26, new text]."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/';B=S+'v26/Final26/';L=S+'v26/lancement/';C=[]
def c(f,a,b):
    n=open(B+f,encoding='utf8').read().count(a)
    if n!=1:print('ATTENTION',f,n,a[:90])
    C.append([f,a,b])
# ---- jeu.js : the menu first, then only its 3D
c('jeu.js',"const scene=new T.Scene,camera=new T.PerspectiveCamera(75,1,.05,ILE===2?2600:1600);","""/* The menu at once, over a light picture: its 3D, then what the matches share, come behind it (facade.js). */
let V,MENU,froid=false;const FA=fantome(),AV=avant({opt,phone,gl,FA,nom:NOM_AV,lance:LANCE_AV});window.CZ_MARQUE?.('facade');MENU=faisMenu();await FA.pose(()=>MENU.onglet==='jouer');await AV.ouvre(MENU);window.CZ_MARQUE?.('menu');await window.CZ_SUITE;window.CZ_MARQUE?.('suite');
const scene=new T.Scene,camera=new T.PerspectiveCamera(75,1,.05,ILE===2?2600:1600);""")
old=[l for l in open(B+'jeu.js',encoding='utf8').read().split('\n') if l.startswith('let V,MENU,froid=false;const AV=avant(')][0]
i=old.index('nom:k=>');j=old.index(',lance(f){');nom=old[i+4:j];lance=old[j+1:old.rindex('});')]
C[-1][2]=C[-1][2].replace('NOM_AV',nom).replace('lance:LANCE_AV',lance)
c('jeu.js',old,"")
c('jeu.js',"{V=await showcase({gl,W:w,scene,phone,opt});MENU=faisMenu();await AV.montre(V,MENU)}","{window.CZ_MARQUE?.('vitrine');V=await AV.vraie(()=>showcase({gl,W:w,scene,phone,opt}));await AV.montre(V)}")
c('jeu.js',",C,V,credits:CREDITS",",C,V:FA.V,credits:CREDITS")
c('jeu.js',"import {avant,etape,","import {fantome} from './facade.js';import {avant,etape,")
# ---- avant.js
c('avant.js',"export function avant({opt,phone,gl,lance,nom}){","export function avant({opt,phone,gl,lance,nom,FA}){")
a=open(B+'avant.js',encoding='utf8').read()
i=a.index(" /** The menu is there: it is shown, and drawn until the game takes over. */");j=a.index("court=true;LIGNE.mesure(2);MENU.draw();",i);k=a.index("let last=performance.now(),apres=0,c1=0;",j);m=a.index("  ligne=document.createElement('div')",k);n=a.index(" /** A map of its own is waited for",m)
debut=a[i:j];mid=a[j:k];boucle=a[k:m];fin=a[m:n]
neuf=""" /** The menu is there: it is shown at once, over the light picture. */
 async ouvre(m){MENU=m;"""+mid.replace('court=true;','',1)+"\n"+fin.replace("o.addEventListener=function(k,f,q){return EventTarget","o.addEventListener=function(k,f,q){return natif?EventTarget.prototype.addEventListener.call(o,k,f,q):EventTarget").replace("Math.max(200,1800-performance.now())","Math.max(420,900-performance.now())")
neuf=neuf.replace("$('barre').style.width='100%';","window.CZ_LISSE?window.CZ_LISSE.fini():$('barre').style.width='100%';")
assert neuf.rstrip().endswith('},');
neuf+=""" /** What the shop window listens to is heard at once. */
 async vraie(f){natif=1;try{return await f()}finally{natif=0}},
 /** Its 3D is there: it takes the place of the light picture, and is drawn until the game takes over. */
 async montre(v){V=v;"""+debut[debut.index('const r=gl.getRenderTarget()'):].replace('court=false;await tiede','await tiede')+"court=true;FA.donne(V);MENU.draw();let dessine=0;"+boucle.replace("if(!MENU.plein){V.draw(dt,now);c1=c0}","if(!MENU.plein){V.draw(dt,now);c1=c0;if(++dessine===2)FA.fond();FA.apres(gl.domElement,now)}").replace("let dessine=0;","").rstrip()+"},\n"
c('avant.js',a[i:n],neuf)
c('avant.js',"let pret=false,plein=false,veut=null,","let natif=0,pret=false,plein=false,veut=null,")
# ---- page.html, arrivee.js : the bar
c('page.html','<div id="fond"><div id="barre"></div></div>','<div id="fond"><div id="barre"></div><div id="lisse"><i></i></div></div>')
c('page.html','h1{margin:0;font-size:clamp(34px,6vw,60px)','#barre,#barre::before{visibility:hidden}#lisse{position:absolute;inset:0;overflow:hidden}#lisse i{position:absolute;inset:0;transform:translateX(-100%);will-change:transform;background:var(--p-long,linear-gradient(#d2491f,#d2491f) 0 50%/100% 40% no-repeat) 0 0/100% 100%}\nh1{margin:0;font-size:clamp(34px,6vw,60px)')
c('page.html',"new MutationObserver(()=>{q('c_pc').textContent=Math.round(parseFloat(q('barre').style.width)||0)+' %'}).observe(q('barre'),{attributes:true,attributeFilter:['style']});",open(L+'lisse.js',encoding='utf8').read().rstrip())
c('arrivee.js',"note(L,k){","note(L,k,k2=k){");c('arrivee.js',"window.CZ_PLI.catch(()=>{})},","window.CZ_PLI.catch(()=>{});/* what the 3D of the menu needs, waited for behind it (jeu.js) */window.CZ_SUITE=Promise.all(L.slice(k,k2).map(q=>P[q[0]].attend));window.CZ_SUITE.catch(()=>{})},")
# ---- the maps: only when a match is launched
c('jeu.js',"NET.onRoom?.(r=>{if(/^(duo|trio)$/.test(r?.mode))W.amorce()});","")
c('jeu.js',"/* a room of the Battle Royale: the files of its map come while one waits for the friends */","")
c('jeu.js',"if(!id||started)return;V.rest();await travelTo(id,true);","/* the room of the zombies is a menu: its map is only built when the match is launched. The flight is for the map one is on already */if(!id||started||W.here?.id!==id)return;V.rest();")
c('jeu.js',"y+1,Z+Math.cos(a+2.5)*h*.16],f:50}}}});","y+1,Z+Math.cos(a+2.5)*h*.16],f:50}};return true}});")
c('salon.js',"await c.vue(id);if(n===S.vol&&S.on)e.classList.add('vif')","if(await c.vue(id)&&n===S.vol&&S.on)e.classList.add('vif')")
# ---- the bar of the matches: true numbers, from 2 to 100
c('jeu.js',"$('barre').style.width='35%';const im=id&&shotOf(id);","if(!doux)window.CZ_CHARGE=!id?W.bati?'br2':'br':CARTES.find(k=>k.id===id)?.zom?'survie':'carte';$('barre').style.width='2%';const im=id&&shotOf(id);")
c('jeu.js',"flat.near=lieu?200-(lieu.y0??5)-2.9:FLAT0;$('barre').style.width='70%';","flat.near=lieu?200-(lieu.y0??5)-2.9:FLAT0;$('barre').style.width='80%';")
c('jeu.js',"catch(q){/* the match begins all the same */console.error('prêt',q)}finally{gel=Math.max(0,gel-1);e.style.display='none'}}","catch(q){/* the match begins all the same */console.error('prêt',q)}finally{if(window.CZ_LISSE){CZ_LISSE.fini();await new Promise(r=>setTimeout(r,340))}gel=Math.max(0,gel-1);e.style.display='none'}}")
# ---- the big map: its ground is made while its files come
c('monde.js',"await arrive(grands());ratee=true;avance('bati',0,1);","/* the ground needs none of the files: it is made while they come (once, whatever the line does) */const tel=arrive(grands());tel.catch(()=>{});const sol0=vallee.sol??=relief(0,14);try{await tel}catch(e){await sol0;throw e}ratee=true;avance('bati',0,1);await sol0;window.CZ_MARQUE?.('br fichiers');")
c('monde.js',"accroche({inst:PL.inst},A,terrain,1e9);await coupe()}await relief(0,14);part=p(.06,.62);await build(PL.inst);part=null;","accroche({inst:PL.inst},A,terrain,1e9);await coupe()}part=p(.06,.62);window.CZ_MARQUE?.('br façades');await build(PL.inst);window.CZ_MARQUE?.('br maisons');part=null;")
c('monde.js',"for(const[i,d]of(PL.dalles??[]).entries()){","window.CZ_MARQUE?.('br routes');for(const[i,d]of(PL.dalles??[]).entries()){")
c('monde.js',"filter(n=>F[n]?.tard===2),'horizon_2.bin']","filter(n=>F[n]?.tard===2||F[n]?.tard===4&&!/^(esc_|plus_maison_kit)/.test(n)),'horizon_2.bin']")
c('jeu.js',"travel(id,doux){await PRET;","travel(id,doux){await PRET;/* what the other maps are built of: quietly, once the match is there */if(!travel.apres){travel.apres=1;setTimeout(async()=>{while(window.CZ_LISSE?.on)await new Promise(r=>setTimeout(r,1500));venu(Object.keys(F).filter(n=>F[n]?.tard===4)).catch(()=>{})},9000)}")
c('jeu.js',"if(!started){if(CINE.vol&&W.here){draw(real,now);return}calme();if(!MENU.plein)V.draw(real,now)","if(!started){if(CINE.vol&&W.here){draw(real,now);return}calme();/* a loading screen is in front: the window of the menu is not drawn behind it */if(ECH?.film||gel>0&&$('charge').style.display!=='none')return;if(!MENU.plein){V.draw(real,now);FA.apres(gl.domElement,now)}")
c('jeu.js',"W.suivi=(k,a,t)=>{if(k==='tel'&&t<4e5)return;","/* the houses stand: their programs are already being made by the card while the page lays the streets */let tot_=0;W.suivi=(k,a,t)=>{if(k==='bati'&&a/t>=.62&&!tot_){tot_=1;chauffe()?.catch?.(()=>{})}if(k==='tel'&&t<4e5)return;")
c('entree.js',"setTimeout(()=>avance(.42),30);","setTimeout(()=>{if(I!==i||i.pret)return;const e=en.querySelector('.eba i');if(window.CZ_LISSE&&e)CZ_LISSE.sur(e,m==='survie'?'survie':'carte');else avance(.42)},30);")
c('entree.js',"if(I&&!I.pret&&E.voyage){const w","if(I&&!I.pret&&E.voyage&&!window.CZ_LISSE){const w")
c('entree.js',"avance(1,1.6);return true};","if(window.CZ_LISSE)CZ_LISSE.fini();else avance(1,1.6);return true};")
c('entree.js',"function oublie(){if(!I)return;const i=I;I=null;","function oublie(){if(!I)return;const i=I;I=null;if(!i.pret)window.CZ_LISSE?.lache();")
# ---- the warm-up: 1 min 20, then 15 s once the 60 fighters are there
c('echauffe.js',"charge(true);dit('la map se charge…',85);","window.CZ_MARQUE?.('br construite');charge(true);dit('la map se charge…',85);")
c('echauffe.js',"$('barre').style.width=p+'%'};","$('barre').style.width=p+'%';if(p>=100)window.CZ_LISSE?.fini()};")
c('echauffe.js',"charge=v=>{const e=$('charge');if(v){","charge=v=>{const e=$('charge');if(v){window.CZ_CHARGE=W.bati?'br2':'br';")
c('echauffe.js',"const n=++jeton,D=plan(m,60).D*1000;","const n=++jeton,PL=plan(m,60),D=PL.D*1000;")
c('echauffe.js',"charge(true);dit('la map se charge…',40);","charge(true);dit('la map se charge…',2);")
c('echauffe.js',"E.fin=A?now()+1e7:Math.max(clic+D,E.debut+21000);if(A){E.clic=clic;E.D=D;E.att=A.nom;","/* the clock is the same for all: 1 min 20 from the first one on the ground (the host). The 60 are there somewhere between: then only 15 s are left (horloge) */E.H=E.fin=E.debut+80000;E.plein=0;E.nb=1;{const t=Math.min(E.debut+64000,Math.max(clic+D,E.debut+9000)),k=(t-E.debut+2500)/D;E.L=PL.E.filter(e=>e.k==='entre'||e.k==='part').map(e=>[Math.max(E.debut-1e4,t-(D-e.t*1000)*k),e.k==='part'?-1:1])}if(A){E.clic=clic;E.D=D;E.att=A.nom;")
for q in("E.fin=Math.min(E.fin,now()+600)}},true);","E.fin=Math.min(E.fin,now()+600)};"):c('echauffe.js',q,"E.H="+q)
c('echauffe.js',"q(t2,E.att?`On attend ${E.att}…`:`La partie commence dans","q(t2,`La partie commence dans")
c('echauffe.js',"q(t3,`${v} combattant${v>1?'s':''} sur place`);","q(t3,`${Math.max(E.nb|0,v)} combattants sur 60`+(E.att?` · on attend ${E.att}…`:''));")
c('echauffe.js',"E.compte=()=>{if(!E.on)return;E.att='';E.fin=Math.max(E.clic+E.D,now()+20000)};E.dis=()=>E.att?[-1,E.att]:[E.fin===Infinity?0:Math.max(0,Math.round(E.fin-now())),''];","E.compte=()=>{if(E.on)E.att=''};E.dis=()=>[E.fin===Infinity?0:Math.max(0,Math.round((E.H||E.fin)-now())),E.att,E.nb];")
c('echauffe.js',"E.lit=([s,a])=>{if(!E.on||!E.A||E.A.hote||!Number.isFinite(s))return;","""/** Who leads: how many of the 60 are in, and the clock that nobody stops: a friend who is slow is waited for until its end, no longer. The menu and another window hold it only for somebody alone (just below). */
const horloge=t=>{let n=1;for(const[q,k]of E.L??[])if(q<=t)n+=k;E.nb=Math.max(1,Math.min(E.att?59:60,n));if(E.H){if(E.fin<E.H-1)E.H=E.fin;else if(E.fin>E.H+1){if(E.fin-E.H<5000)E.H=E.fin;else E.fin=E.H}if(!E.plein&&E.nb>=60){E.plein=1;E.H=E.fin=Math.min(E.H,t+15000)}}};
E.lit=([s,a,nb])=>{if(!E.on||!E.A||E.A.hote||!Number.isFinite(s))return;if(Number.isFinite(nb))E.nb=Math.max(1,Math.min(60,nb|0));""")
c('echauffe.js',"const t=now();if(E.fin===Infinity)return;T=t;","const t=now();if(E.fin===Infinity)return;T=t;if(mene())horloge(t);")
c('avant.js'," window.CZ_CASSE=()=>{if(ligne&&!pret)"," window.CZ_COUPE=()=>{if(ligne&&!pret){vu=-1;ligne.lastChild.textContent='Connexion coupée : le jeu réessaie tout seul…'}};window.CZ_CASSE=()=>{if(ligne&&!pret)")
c('avant.js',"canal.port1.onmessage=()=>{t0=performance.now();","canal.port1.onmessage=()=>{t0=performance.now();if(t0-lisse>70){lisse=t0;window.CZ_LISSE?.pas()}")
c('avant.js',"let t0=0,court=true;","let t0=0,lisse=0,court=true;")
json.dump(C,open(L+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(C),'retouches')
