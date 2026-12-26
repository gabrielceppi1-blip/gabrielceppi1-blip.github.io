import json
B='/tmp/claude-0/s/676820219990/scratchpad/v19/Base/';D='/tmp/claude-0/s/676820219990/scratchpad/v19/profil/';C=[];T={}
def c(f,o,n):
    t=T.setdefault(f,open(B+f,encoding='utf8').read());k=t.count(o)
    if k!=1:print('!!',f,k,o[:100]);raise SystemExit(1)
    T[f]=t.replace(o,n);C.append([f,o,n])
# ---- account
c('compte.js',"import {complete,range} from './classes.js';","import {complete,range} from './classes.js';\nimport {clan} from './noms.js';")
c('compte.js',"nom:'',cree:","nom:'',clan:'',cree:")
c('compte.js',"return complete(o)}","/* the clan is clean, the history keeps thirty matches */o.clan=clan(o.clan);o.histoire=(Array.isArray(o.histoire)?o.histoire:[]).slice(0,30);return complete(o)}")
# ---- names of the bots
i=open(B+'ia.js',encoding='utf8').read();l=next(x for x in i.split('\n') if x.startswith('const NAMES='))
c('ia.js',l,"import {tire} from './noms.js';")
c('ia.js',"const names=NAMES.slice().sort(()=>Math.random()-.5);","const names=tire(total);")
c('ia.js',"names:()=>NAMES.slice().sort(()=>Math.random()-.5)","names:(n=40)=>tire(n)")
# ---- the player's own name
c('jeu.js',"import {salon} from './salon.js';","import {salon} from './salon.js';\nimport {mien} from './noms.js';")
c('jeu.js',"name:()=>C.a.nom||'Joueur'","name:()=>mien(C.a,'Joueur')")
c('jeu.js',"nom:()=>C.a.nom||'Toi'","nom:()=>mien(C.a)")
c('sacre.js',"import {grade,insigne} from './exploits.js';","import {grade,insigne} from './exploits.js';\nimport {mien} from './noms.js';")
c('sacre.js',"(c.compte.a.nom||'Toi')","mien(c.compte.a)")
c('sacre.js',"L.push({moi:true,nom:c.compte?.a?.nom||'Toi'","L.push({moi:true,nom:mien(c.compte?.a)")
c('sacre.js',"L.push({nom:c.compte?.a?.nom||'Toi'","L.push({nom:mien(c.compte?.a)")
# ---- friends
c('reseau.js',"import {finder} from './recherche.js';","import {finder} from './recherche.js';\nimport {recu,double} from './noms.js';")
c('reseau.js',"const clean=(t,n=16)=>String(","/** Without a length: the name of a player, his clan of four letters in front. */\nconst clean=(t,n)=>n===undefined?recu(t):String(")
c('reseau.js',"while(R.J.some(j=>j.nom===nom))nom=nom.slice(0,13)+' '+(pid+1);","for(let i=pid+1;R.J.some(j=>j.nom===nom);i+=3)nom=double(nom,i);")
# ---- menu
c('menu.js',"import {NEUVES,FAMILLES,PAR} from './armes_neuves.js';","import {NEUVES,FAMILLES,PAR} from './armes_neuves.js';\nimport {mien,nu,eviter} from './noms.js';\nimport {persos,euro,EUROS,nomBeau,champClan} from './persos.js';")
P="const PASS=[['a',300],['e','viseur'],['c','foret'],['a',400],['t','foret'],['a',400],['c','terre'],['e','ancre'],['a',500],['c','tigre'],['a',500],['e','flamme'],['c','rouille'],['a',600],['t','neige'],['a',600],['c','nuit'],['e','loup'],['a',700],['c','carbone'],['a',700],['e','crane'],['c','noyer'],['a',800],['t','brique'],['a',900],['c','bleui'],['a',1000],"
N="const PASS=[['a',200],['e','viseur'],['c','foret'],['c','urbain'],['t','foret'],['e','etoile'],['c','terre'],['e','ancre'],['a',250],['c','tigre'],['c','hiver'],['e','flamme'],['c','rouille'],['f','granit'],['t','neige'],['a',300],['c','nuit'],['e','loup'],['c','carreaux'],['c','carbone'],['f','averse'],['e','crane'],['c','noyer'],['a',350],['t','brique'],['f','marais'],['c','bleui'],['a',400],"
c('menu.js',P,N)
c('menu.js',"if(b>a){me.argent+=250*(b-a);c.log(`Niveau ${b} ! +${250*(b-a)} pièces`)}","if(b>a){me.argent+=170*(b-a);c.log(`Niveau ${b} ! +${170*(b-a)} pièces`)}")
c('menu.js',"me.argent+=150;c.log('Défi réussi : '+DAILY[k][0]+' · +300 XP · +150 pièces')","me.argent+=100;c.log('Défi réussi : '+DAILY[k][0]+' · +300 XP · +100 pièces')")
c('menu.js',"300 XP et 150 pièces","300 XP et 100 pièces")
c('menu.js',"r.or=Math.round(r.xp*.55)","r.or=Math.round(r.xp*(r.wave?.55:.37))/* zombies pay as before */")
c('menu.js',"r:k=>TENUES[k].r,p:k=>TENUES[k].p}","r:k=>TENUES[k].r,/* in euros: persos.js */p:()=>0}")
c('menu.js',"t:k=>FONDS[k].t,s:'Carte de joueur',r:()=>0,","t:k=>FONDS[k].t,s:'Carte de joueur',r:k=>LOTS[k]?.r??0,")
c('menu.js',"const art=(k,v)=>k==='c'?","const art=(k,v)=>k==='f'?`<div class=\"mo\" style=\"background-image:url(${BQ.fond(v)})\"></div>`:k==='c'?")
c('menu.js',"me.argent+=Math.round(things[k].p(v)*.4)","me.argent+=Math.round((things[k].p(v)||500)*.4)")
c('menu.js',"const moi=" if False else "moi=(me.nom||'J')[0]","moi=nu(me.nom||'J')[0]")
c('menu.js',"${esc(j.nom[0]??'?')}","${esc(nu(j.nom)[0]??'?')}")
c('menu.js',"<b>${esc(me.nom||'Joueur')}</b><small>NIVEAU","<b>${nomBeau(me)}</b><small>NIVEAU")
c('menu.js',"<h2>${esc(me.nom||'Joueur')}</h2>","<h2>${nomBeau(me)}</h2>")
c('menu.js',"<span class=\"id\">${me.id}</span></div><div class=\"mieux\">","<span class=\"id\">${me.id}</span></div>${champClan(me)}<div class=\"mieux\">")
c('menu.js',"`<button class=\"bt bleu\" data-achat=\"t:${pick}\">${o.lot?'Voir le pack':`${COIN}${fr(o.p)} · Acheter`}</button>`","`<button class=\"bt bleu\" data-achat=\"t:${pick}\">${o.lot?'Voir le pack':euro(pick)}</button>`")
c('menu.js',"<div class=\"bloc\"><table class=\"tab hist\"><tr><th>Date</th><th>Mode</th><th>Éliminés</th><th>Durée</th>","<div class=\"bloc\"><h4>Tes 30 dernières parties</h4><table class=\"tab hist\"><tr><th>Date</th><th>Mode</th><th>Éliminés</th><th>Durée</th>")
c('menu.js',"if(me.vitrineJour===me.jour&&me.vitrine.length)","if(me.vitrineJour===me.jour&&me.vitrine.length&&!me.vitrine.some(a=>a[0]==='t'))")
c('menu.js',"if(sous!=='unite')return BQ.page(sous);","if(sous==='persos')return PE.page(BQ.cachets('persos'));if(sous!=='unite')return BQ.page(sous);")
c('menu.js',"function passe(){const n=","function passe(){saison();const n=")
c('menu.js',"const PCT=v=>","""const PE=persos({me,V,C,root:$('menu'),title,pills,bas,NAV,PASS,left});eviter(()=>[me.nom,...me.amis.map(a=>a.nom),...(c.net?.room?.joueurs??[]).map(j=>j.nom)],()=>me.clan);
/** Steps that gave coins before 1.9 and give a thing now: whoever had already taken them receives the thing too, and keeps the coins. */
function saison(){if(me.passe.v===2)return;for(const i of me.passe.pris){const[k,v]=PASS[i]??['a'];if(k!=='a'&&!me[things[k].own].includes(v))me[things[k].own].push(v)}me.passe.v=2}saison();
const PCT=v=>""")
c('menu.js',"if(win.startsWith('lot:'))h=BQ.fen(win.slice(4));","if(win.startsWith('lot:'))h=BQ.fen(win.slice(4));if(win.startsWith('euro:'))h=PE.fen(win.slice(5));")
c('menu.js',"<button class=\"bt\" data-win=\"\">FERMER</button>","<button class=\"bt\" data-win=\"\">${/^euro:/.test(win)?'RETOUR':'FERMER'}</button>")
c('menu.js',"function buy(k,v){const t=things[k],p=t.p(v);if(","function buy(k,v){const t=things[k],p=t.p(v);if(!p||")
c('menu.js',"function take(i){const[k,v]=PASS[i];","function take(i){saison();const[k,v]=PASS[i];")
c('menu.js',"else if(!BQ.vers(k,v))win='achat:'+d.achat}","else if(!BQ.vers(k,v))win=k==='t'?'euro:'+v:'achat:'+d.achat}if(d.euro)win='euro:'+d.euro;if(d.essayer&&TENUES[d.essayer]){win=sous=place='';tab='operateurs';pick=d.essayer}")
c('menu.js',"if(ecrit&&f.dataset.nomcl&&","if(ecrit&&(f.dataset.nomcl||f.id==='c_clan')&&")
# ---- shop
c('boutique.js',"import {bytes,picture} from './monde.js';","import {bytes,picture} from './monde.js';\nimport {mien} from './noms.js';")
c('boutique.js',"<b class=\"${me.nom?.length>12?'lg':''}\">${esc(me.nom||'Joueur')}</b>","<b class=\"${mien(me).length>12?'lg':''}\">${esc(mien(me,'Joueur'))}</b>")
c('boutique.js',"[['packs','Packs'],['unite','À l’unité']]","[['packs','Packs'],['persos','Personnages'],['unite','À l’unité']]")
c('boutique.js',"aller('boutique',d.rayon==='unite'?'unite':'')","aller('boutique',d.rayon==='packs'?'':d.rayon)")
json.dump(C,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(C),'corrections')
