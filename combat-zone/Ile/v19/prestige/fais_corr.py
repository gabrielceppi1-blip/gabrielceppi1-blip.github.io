import json
B='/tmp/claude-0/s/676820219990/scratchpad/v19/BaseP/';D='/tmp/claude-0/s/676820219990/scratchpad/v19/prestige/';C=[];T={}
def c(f,o,n):
    t=T.setdefault(f,open(B+f,encoding='utf8').read());k=t.count(o)
    if k!=1:print('!!',f,k,o[:100]);raise SystemExit(1)
    T[f]=t.replace(o,n);C.append([f,o,n])
# ---- account
c('compte.js',"const blank=()=>","/** The level where one waits for the prestige, and the points it takes. */\nexport const HAUT=55,TOUT=205200;\nconst blank=()=>")
c('compte.js',"stats:{parties:0,","prestige:0,gardees:[],attente:0,stats:{parties:0,")
c('compte.js',"return complete(o)}\nexport","/* prestige: 0 to 10, absent before 1.9 */o.prestige=Math.min(10,Math.max(0,o.prestige|0));o.attente=Math.max(0,+o.attente||0);o.gardees=[...new Set((Array.isArray(o.gardees)?o.gardees:[]).filter(n=>typeof n==='string'))];return complete(o)}\nexport")
c('compte.js',"return{a,save,","""const K3='cz_compte_prestige';/** Just before a prestige: the account as it is, put aside. avant(): takes it back. */
const copie=()=>{range(a);const d=JSON.stringify(a);for(let i=0;i<2;i++)try{localStorage.setItem(K3,sum(d)+'|'+d);return!!read(K3)}catch{try{localStorage.removeItem(K3)}catch{}}return false},avant=()=>{const b=read(K3);if(!b)return false;replace(b);save();return true};
return{copie,avant,/** All the levels ever won, those of the prestiges too. */carriere:()=>HAUT*a.prestige+level(a.xp).n,a,save,""")
c('compte.js',"level:()=>level(a.xp),","level:()=>{const l=level(a.xp);return l.n>=HAUT&&a.prestige<10?{n:HAUT,x:need(HAUT),m:need(HAUT)}:l},")
# ---- challenges: what was reached before a prestige still counts
c('exploits.js',"/** Each: what is counted","/** The best level a weapon has ever had. */\nconst sommet=(a,C,n)=>Math.max(C.wlevel(n).n,a.sommets?.[n]??0);\n/** Each: what is counted")
c('exploits.js',"'Niveau de joueur',(a,C)=>C.level().n","'Niveaux gagnés, prestiges compris',(a,C)=>C.carriere()")
c('exploits.js',"map(n=>C.wlevel(n).n)","map(n=>sommet(a,C,n))")
c('exploits.js',"filter(n=>C.wlevel(n).n>=10)","filter(n=>sommet(a,C,n)>=10)")
# ---- menu
c('menu.js',"import {accueil as jouer}","import {prestige} from './prestige.js';\nimport {accueil as jouer}")
c('menu.js',"c.log(`Niveau ${b} ! +${170*(b-a)} pièces`)","c.log(`Niveau ${b} ! +${170*(b-a)} pièces`);if(PZ.pret0())c.log('Tu peux passer prestige '+(me.prestige+1)+' dans ta collection')")
c('menu.js',"defis:prets()>0}","defis:prets()>0,caserne:PZ.pret()}")
c('menu.js',"<small>NIVEAU ${l.n}</small>","<small>${PZ.petit(true)}NIVEAU ${l.n}</small>")
c('menu.js',"<h4>Dernière partie${last.dur?'<em class=\"dur\">HARDCORE</em>':''}</h4>","<h4>Dernière partie${last.dur?'<em class=\"dur\">HARDCORE</em>':''}${PZ.niveau()}</h4>")
c('menu.js',"<b>+${fr(last.or)}</b></span></div>","<b>+${fr(last.or)}</b></span></div>${PZ.ligne()}")
c('menu.js',"[['carte','Ma carte'],","[['carte','Ma carte'],['prestige','Progrès de prestige'],")
c('menu.js',"pills(COLS,colp,'col')","pills(COLS.map(q=>q[0]==='prestige'&&PZ.pret()?[q[0],q[1]+'<i class=\"nvp\"></i>']:q),colp,'col')")
c('menu.js',"${insigne(g.i)}${g.t}</div></div></div>","${insigne(g.i)}${g.t}</div></div>${PZ.grand()}</div>")
c('menu.js',"else if(colp==='armes')h+=","else if(colp==='prestige')h+=PZ.page();else if(colp==='armes')h+=")
c('menu.js',"eviter(()=>[me.nom,","const PZ=prestige({me,C,c,gpic,fr,esc,GUNS,LOCK,set,draw,mine,say,fenetre(w){win=w;err=''}});eviter(()=>[me.nom,")
c('menu.js',"if(win.startsWith('lot:'))","if(win.startsWith('prestige'))h=PZ.fen(win);if(win.startsWith('lot:'))")
c('menu.js',"${win==='quitter'?'':`<button class=\"bt\" data-win=\"\">","${/^(quitter|prestigedeux)$/.test(win)?'':`<button class=\"bt\" data-win=\"\">")
c('menu.js',"if(AC.clic(d)||","if(PZ.clic(d)||AC.clic(d)||")
c('menu.js',"'.opt,.bande,.pal,","'.liste4,.opt,.bande,.pal,")
c('menu.js',"{me,C,c,V,F,bg,url,","{rang:()=>PZ.niveau(),niveau:()=>PZ.ligne(),me,C,c,V,F,bg,url,")
c('menu.js',"return{change,BQ,","return{change,BQ,PZ,")
c('accueil.js',"<h4>Dernière partie${q.dur?'<em class=\"dur\">HARDCORE</em>':''}</h4>","<h4>Dernière partie${q.dur?'<em class=\"dur\">HARDCORE</em>':''}${X.rang?.()??''}</h4>")
c('accueil.js',"<b>+${fr(q.or)}</b></span></div></div>","<b>+${fr(q.or)}</b></span></div>${X.niveau?.()??''}</div>")
# ---- player card of the shop
c('boutique.js',"import {mien} from './noms.js';","import {mien} from './noms.js';\nimport {insigneP} from './insignes.js';")
c('boutique.js',"<i>Niveau ${C.level().n}</i>","<i>Niveau ${C.level().n}${insigneP(me.prestige)}</i>")
# ---- the film of the victory
c('sacre.js',"import {grade,insigne} from './exploits.js';","import {grade,insigne} from './exploits.js';\nimport {insigneP} from './insignes.js';")
c('sacre.js',"insigne(g.i)+esc(g.t)","insigneP(c.compte.a?.prestige,true)+insigne(g.i)+esc(g.t)")
# ---- friends: one more small number, after the others, that an older page neither sends nor reads
c('jeu.js',"level:()=>C.level().n,audio","level:()=>C.level().n,prestige:()=>C.a.prestige,audio")
c('reseau.js',"import {finder} from './recherche.js';","import {finder} from './recherche.js';\nimport {insigneP} from './insignes.js';\n/** 0 to 10, whatever the other page says. */\nconst rangP=v=>Math.min(10,Math.max(0,Math.round(+v)||0));")
c('reseau.js',"niveau:g.level?.()??1,pret:false","niveau:g.level?.()??1,pz:rangP(g.prestige?.()),pret:false")
c('reseau.js',"nom:j.nom,niveau:j.niveau,","nom:j.nom,niveau:j.niveau,pz:j.pz??0,")
c('reseau.js',"j.pret?1:0,j.la?1:0]","j.pret?1:0,j.la?1:0,j.pz??0]")
c('reseau.js',"map(([pid,nom,niveau,pret,la])=>","map(([pid,nom,niveau,pret,la,pz])=>")
c('reseau.js',"niveau:+niveau||1,","niveau:+niveau||1,pz:rangP(pz),")
c('reseau.js',"niveau:clamp(Math.round(+o.l||1),1,1000),","niveau:clamp(Math.round(+o.l||1),1,1000),pz:rangP(o.pz),")
c('reseau.js',"l:g.level?.()??1,","l:g.level?.()??1,pz:rangP(g.prestige?.()),")
c('reseau.js',"<small>niveau ${j.niveau}</small>","<small>niveau ${j.niveau} ${insigneP(j.pz)}</small>")
c('salon.js',"const HUE=","import {insigneP} from './insignes.js';\nconst HUE=")
c('salon.js',"niv. ${j.niveau}</small>","niv. ${j.niveau} ${insigneP(j.pz)}</small>")
# ---- test menu
c('triche.js',"const S={on:false" if 0 else "S={on:false,","S={pz:0,on:false,")
c('triche.js',"if(!G.arene)L.push(['Argent',","{const l=c.C.level().n,p=c.C.a.prestige;if(p<10)L.push(['Prestige',p+' · niv. '+l,l>=HAUT?[]:[[S.pz?'Oui, changer mon vrai compte':'Aller au niveau '+HAUT,()=>{if(!S.pz){S.pz=1;c.say('Attention : ça change ton vrai compte. Clique encore pour le faire.',4);return}S.pz=0;c.C.a.xp=Math.max(c.C.a.xp,TOUT);c.C.save();c.say('Niveau '+HAUT+' : passe prestige dans ta collection',4)},S.pz]]])}if(!G.arene)L.push(['Argent',")
c('triche.js',"import {JUS} from './courant.js';","import {JUS} from './courant.js';\nimport {HAUT,TOUT} from './compte.js';")
c('triche.js',"function ferme(){S.on=false;","function ferme(){S.on=false;S.pz=0;")
json.dump(C,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(C),'corrections')
