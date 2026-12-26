"""Builds corr.json: each old text is found exactly once in Tout192 with the earlier changes applied."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad'; B=S+'/v2/Tout192/'; M=S+'/v2/menage/'; T={}; L=[]
def lit(f):
    if f not in T: T[f]=open(B+f,encoding='utf8').read()
    return T[f]
def c(f,o,n):
    t=lit(f); k=t.count(o); assert k==1,(f,k,o[:100]); T[f]=t.replace(o,n); L.append([f,o,n])
def coupe(f,debut,fin,garde_debut='',garde_fin=''):
    """Takes away what lies from debut to fin (both included, except what is kept)."""
    t=lit(f); assert t.count(debut)==1,(f,'début',t.count(debut),debut[:80]); i=t.index(debut); j=t.index(fin,i)+len(fin); c(f,t[i:j],garde_debut+garde_fin); return j-i
# ---------- true bugs ----------
# the wall of the zone: its height came from the table of the weapons that lie on the ground (same name) -> not a number, nothing drawn since the 1.9
c('regles.js',"SOL=[0,0,0,1,1,1,3,3,","ARMES_SOL=[0,0,0,1,1,1,3,3,")
c('regles.js',"pick(SNIPE):pick(SOL)","pick(SNIPE):pick(ARMES_SOL)")
# La Rotonde: the picture of its far trees had been left out of the page with the old island -> grey boards
c('lieux_esc.js',"const tex=(n,c,q={})=>{const k=n+(c?1:0);","const tex=(n,c,q={})=>{if(n==='tree_small_02_loin.webp')n='esct_arbre_loin.webp';const k=n+(c?1:0);")
# things on the ground: two matrices were made again for each piece of each object at each picture
c('loot.js',"if(p)O.multiply(new T.Matrix4().makeTranslation(p));else if(!w&&i.k!=='plaque'&&i.k!=='sac')O.multiply(new T.Matrix4().makeTranslation(0,-.09,0))","if(p)O.multiply(p.ici??=new T.Matrix4().makeTranslation(p));else if(!w&&i.k!=='plaque'&&i.k!=='sac')O.multiply(BAS_)")
c('loot.js',"const HOVER={arme:.78,","const BAS_=new T.Matrix4().makeTranslation(0,-.09,0),HOVER={arme:.78,")
c('loot.js',"for(const o of[beam,ring,aura])o.material.vertexShader=o.material.vertexShader;\n","")
c('jeu.js',"if(!arm.ammo)wait=Math.max(wait,.25);if(!arm.ammo)wait=Math.max(wait,.25);","if(!arm.ammo)wait=Math.max(wait,.25);")
c('jeu.js',"BR.chart(mp,u,big);if(small&&!big){}","BR.chart(mp,u,big)")
c('jeu.js',"import {gear} from './equipement.js';\n","")
c('jeu.js',"(mode==='sol'||mode==='spec'&&false)&&!ride","mode==='sol'&&!ride")
c('jeu.js',"import {EN,choisir} from './atouts.js'","import {EN} from './atouts.js'")
# the voices and the music that only the zombies use were opened at the first click, for everybody
c('jeu.js',"for(const n in F)if(n.endsWith('.mp3'))venu(n).then(()=>audio.decodeAudioData(bytes(n).buffer)).then(b=>S[n.slice(0,-4)]=b,()=>{});","for(const n in F)if(n.endsWith('.mp3')&&!SONS_Z.test(n))ouvreSon(n);")
c('jeu.js',"function sound(){if(audio){","/** Heard among the dead only: opened with the first match of zombies. */\nconst SONS_Z=/^(voix_(?!sb_)|fin_|musique_(boss|depart|finale))/,ouvreSon=n=>venu(n).then(()=>audio.decodeAudioData(bytes(n).buffer)).then(b=>S[n.slice(0,-4)]=b,()=>{});let sonsZ_=0;const sonsZ=()=>{if(sonsZ_||!audio)return;sonsZ_=1;for(const n in F)if(n.endsWith('.mp3')&&SONS_Z.test(n))ouvreSon(n)};\nfunction sound(){if(audio){")
c('jeu.js',"if(m&&m!=='sol'){GAL.sort?.();MENU.mine()}sound();","if(m&&m!=='sol'){GAL.sort?.();MENU.mine()}sound();if(m==='survie')sonsZ();")
# ---------- code that could never run ----------
n0=sum(len(o)-len(n) for _,o,n in L)
coupe('menu.js',"const l=C.level(),fresh={passe:ready()>0","</div>`}\n","","}\n")
coupe('menu.js',"const L=exp().sort((a,b)=>b.pret-a.pret||a.fini-b.fini)","</div></section>`+bas(NAV)}\n","","}\n")
coupe('menu.js',"const s=me.stats,l=C.level(),g=grade(l.n,l.x/l.m),P=me.parMode??{};let h='<div class=\"sombre\"></div>'","return h+'</section>'+bas(NAV)}\n","","}\n")
coupe('menu.js',"const n=passN(),x=me.passe.xp-n*STEP;return title('Passe de combat')","</div>`+bas(NAV)}\n","","}\n")
coupe('menu.js',"if(tab==='mort')return`<div style=\"position:absolute;inset:0;","</div>`:''}</section>`}\n","","}\n")
# the two old lobbies (« br » and « ligne ») : no button has led there since the page JOUER
coupe('menu.js',"/** The lobby of the Battle Royale: the soldier, what he carries, and one big button. */\n","['Échap','Retour']])}\n")
coupe('menu.js',"const REGLES={mme:'Deux équipes de 6.","['Échap','Retour']])}\n")
c('menu.js',"tab==='br'?royale():tab==='ligne'?ligne():","")
c('menu.js',"if(tab==='ligne')h=`<div class=\"fondim\" ${bg(c.mapPic(mmode==='h24'?carte||'cale':mmode==='prive'?pcarte||'depot9':{rapide:'usine',mme:'base',melee:'quai7',rd:'bourg'}[mmode]))}></div><div class=\"ombre\"></div>`;","")
c('menu.js',"else if(libre&&k==='j'&&(tab==='br'||tab==='ligne')){c.tic();lance()}else if(libre&&k==='h'&&tab==='ligne'){c.tic();me.dur=me.dur?0:1;DUR.veut=me.dur;C.save();draw()}else if(libre&&k==='f'&&tab==='ligne'){c.tic();mmode='rapide';draw();root.classList.add('clavier');root.querySelector('.coches button')?.focus()}","")
for d,f in(("const mesAtouts=()=>`","</b></span></button>`;\n"),("const bilan=()=>last?","</div>`:'';\n"),("const rang=()=>{const l=C.level(),g=grade","</small></button>`};\n")): coupe('menu.js',d,f)
# ---------- the room of the zombies: the same, three pages written twice ----------
coupe('salon.js',"return tete('Zombies','Survie','Choisis où tu veux tenir.','MENU')","}).join('')}</div>`}\n","","}\n")
coupe('salon.js',"return tete(esc(nom(S.carte)),'Survie'","+(S.rec?classement():'')}\n","","}\n")
coupe('salon.js',"return tete(esc(nom(r.carte||S.carte)),","r.etat==='compte'?r.compte:0)}\n","","}\n")
# five windows drawn since by jouer.js, asked first
coupe('menu.js',"let h=win==='filtre'?AC.filtre():'';if(win==='quitter')h=`","if(win.startsWith('prestige'))","let h='';","if(win.startsWith('prestige'))")
coupe('menu.js',"if(win.startsWith('achat:')){const[,k,v]=win.split(':'),t=things[k],p=t.p(v),no=","· ACHETER</button>`}\n","","\n")
# words that promise what does not exist
c('menu.js',"<h4>Se connecter avec</h4><div class=\"rg\"><span>Google, Steam, Apple, Microsoft ou Discord</span><em style=\"width:auto\">Bientôt</em></div>","")
c('jouer.js',"Tes meilleures parties. Le classement mondial arrivera avec le jeu en ligne.","Tes meilleures parties.")
c('menu.js',"const plur=n=>' éliminé'+(n>1?'s':''),emb=k=>","const emb=k=>")
# what only these pages used
c('menu.js',"import {ILE,ILES,choix,hasard} from './iles.js';\n","")
c('menu.js',"import {STREAKS,icon} from './series.js';\n","")
c('menu.js',"import {EXPLOITS,etat,grade,insigne} from","import {EXPLOITS,etat} from")
coupe('menu.js',",LOGO='<svg viewBox=\"0 0 48 40\"","l4 4-4 4\"/></svg>';\n","",";\n")
coupe('menu.js',"/** The four places of the group: me, the friends of the room","join('')}</div>`}\n")
coupe('menu.js',"const RAPIDE={id:'rapide',t:'Partie rapide'},PRIVE={id:'prive',t:'Partie privée'},coches","coches","","const coches")
coupe('menu.js',",mini=()=>(c.maps??[]).filter(k=>k.mini),",":big();\n","",";\n")
coupe('menu.js',"const cadeau=r=>",";\n")
coupe('salon.js',"const tete=(t,s,p,b='RETOUR')=>","</div>`;\n")
coupe('salon.js',"const bas=(t,p,n)=>`","</div>`;\n")
c('salon.js',"const go=(k,t,d,x='')=>`<button data-z=\"${k}\" class=\"${x}\"><b>${t}</b>${d?`<small>${d}</small>`:''}</button>`,date=","const date=")
c('menu.js',"const HUE=['#ffb52e','#6fc0ff','#8fd377','#d08ae0'],pickOf=a=>a[Math.random()*a.length|0];\n","")
c('menu.js',"import {mien,nu,eviter} from","import {eviter} from")
# ---------- rules of style for things that are no longer drawn (etude/css_mort.json, made by outils/npm/styles.mjs) ----------
nr=0
for f,R in json.load(open(M+'etude/css_mort.json')).items():
    if f=='page.html': continue
    for r in R:
        if lit(f).count(r)==1: c(f,r,''); nr+=1
print(nr,'règles de style ôtées')
# ---------- the makers of the page: files left out (otes.txt beside the sources), the film of the phones only in the light copy ----------
c('fabriquer.py',"# One element for each file:","H_=os.path.dirname(os.path.abspath(__file__))\nif os.path.exists(H_+'/otes.txt'):      # the great clean-up of the V2: what nobody asks for any more\n    for n in open(H_+'/otes.txt',encoding='utf8').read().split('\\n'): files.pop(n.strip(),None)\nif os.path.exists(P+'/film_tel.webm'): files.pop('film_tel.webm',None)      # leger.py takes it from there\n# One element for each file:")
c('leger.py',"# The relief stays on the weapons only.","FT=os.environ.get('PLUS','')+'/film_tel.webm'      # the film of the phones is not in the big page\nif 'film_tel.webm' not in F and os.path.exists(FT): F['film_tel.webm']=open(FT,'rb').read()\n# The relief stays on the weapons only.",)
json.dump(L,open(M+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
O=M+'etude/apres/'; os.makedirs(O,exist_ok=True)
for f,t in T.items(): open(O+f,'w',encoding='utf8').write(t)
print(len(L),'corrections,',sum(len(o)-len(n) for _,o,n in L),'caractères de moins')
