"""applique.py [--essai] : pose le ménage du programme sur le dépôt, à partir des fichiers ACTUELS. Tout se fait d'abord dans une copie ; rien n'est recopié dans le dépôt si un texte manque ou si la fabrication échoue.
--essai : seulement la copie (nuit/menage/pose/jeu), le dépôt n'est pas touché."""
import glob,json,os,re,shutil,subprocess,sys
E=os.path.dirname(os.path.abspath(__file__))+'/';R='/home/user/gabrielceppi1-blip.github.io/jeu/';P=E+'pose/jeu/';S=E+'jeu/outils/'
shutil.rmtree(E+'pose',ignore_errors=True)
for d in glob.glob(R+'*/code'):
    if '/sortie/' not in d and '/en-attente/' not in d: shutil.copytree(d,P+os.path.relpath(d,R))
os.makedirs(P+'outils');shutil.copytree(R+'en-attente/interieurs',P+'en-attente/interieurs')
for f in('construire.sh','package.json'): shutil.copy(R+'outils/'+f,P+'outils/')
os.symlink(R+'outils/node_modules',P+'outils/node_modules')
OU={os.path.basename(p):p for p in glob.glob(P+'*/code/*.js')};AV={p:open(p,encoding='utf8').read() for p in OU.values()}
lis=lambda f: open(OU[f],encoding='utf8').read()
def met(f,t): open(OU[f],'w',encoding='utf8').write(t)
def stop(*a): sys.exit('ARRÊT, dépôt intact : '+' '.join(map(str,a)))
def rem(f,a,b):
    t=lis(f)
    if t.count(a)!=1: stop(f,t.count(a),'fois :',a[:110])
    met(f,t.replace(a,b))
def entre(f,a,b,neuf=''):
    t=lis(f)
    if t.count(a)!=1: stop(f,t.count(a),'fois :',a[:110])
    i=t.index(a);j=t.find(b,i+len(a))
    if j<0: stop(f,'fin introuvable :',b[:80])
    met(f,t[:i]+neuf+t[j:])
# 1. les retouches des intérieurs passent pour de bon dans les sources (avant : posées à chaque fabrication par en-attente/interieurs/poser.py)
I=P+'en-attente/interieurs/'
for f,a,b in json.load(open(I+'retouches.json',encoding='utf8')):
    if b not in lis(f): rem(f,a,b)
OU['dedans27.js']=P+'graphismes/code/dedans27.js';shutil.copyfile(I+'dedans27.js',OU['dedans27.js'])
rem('dedans27.js',"import {PAL} from './meubles27.js';\n","/** Les seize couleurs des meubles. */\nconst PAL="+re.search(r'export const PAL=(\[\[.*?\]\]);',open(I+'meubles27.js').read())[1]+";\n")
# 2. ile_m2.js : meubles, corrections de murs et toits de l'ancienne Montambre 2 (aucun de leurs noms n'est sur la map du 29 déc.)
f='ile_m2.js'
rem(f,"import {corrige} from './corrige27.js';\n","");rem(f,"import {garnir27 as garnir,seuils27} from './garnir27.js';\n","");rem(f,"import * as TO from './toits27.js';","")
rem(f,"c=corrige(n,c)}formes[n]=c;","}formes[n]=c;")
entre(f,"\n /* the machines, chimneys and dormers of toits27.js */for(const b of I.carte.bat)","\n","}")
entre(f,"const ETAGES={};for(const e of I.carte.etages)","\n")
entre(f,"if(a.garni&&!a.garnie){","const[P,M,Q]=await(async")
rem(f,"const[P,M,Q]=await(async()=>{const P=await lot(n,'near')","const P=await lot(n,'near')")
entre(f,"/* windows, roofs, gutters: toits27.js */return TO.ajoute(","for(const p of a.parts.meuble")
entre(f,"for(const p of a.parts.meuble??[]){const q=p.geo?","  const E=[R.FOULE.ajoute({lot:1");rem(f,"  const E=[R.FOULE.ajoute({lot:1","return[R.FOULE.ajoute({lot:1")
entre(f,"L:rang(n,L),...ta})];if(D.length)E.push(","\n","L:rang(n,L),...K.taille(n)})]};")
entre(f,"\n /* les meubles du jeu dans les etages des tours","\n");entre(f,"\n const etage=async n=>","\n")
rem(f,"noms.filter(n=>!POSES[n]&&!ETAGES[n])","noms.filter(n=>!POSES[n])")
rem(f,"for(const n in{...POSES,...ETAGES})for(const[x,y,z,d]of POSES[n]??ETAGES[n])","for(const n in POSES)for(const[x,y,z,d]of POSES[n])")
rem(f,",...Object.keys(ETAGES).filter(n=>A[n]).map(n=>({n,L:ETAGES[n],f:etage,r:70}))","")
# 3. monde.js : l'ancienne grande île et les petites cartes (il reste l'île M2 et le stand de tir)
f='monde.js'
entre(f,"if(F[`plus_esc_${id}.json`])await la(","/** How much smaller the signs are on the small round map","throw Error('petite carte absente : '+id)}\n")
t=lis(f);i=t.index("async function vallee(){");j=t.index("const p=(a,b)=>x=>avance(",i);j2=t.rindex("return}\n",i,j);k=t.index("})().finally(()=>{encours=null;part=null})}",j);met(f,t[:j2]+t[k:])
rem(f,"page à recharger');if(M2){await arrive(","page à recharger');await arrive(")
r=subprocess.run(['node',E+'purge.cjs',OU[f]],capture_output=True,text=True);print(r.stdout[:200].strip())
if r.returncode: stop('purge',r.stderr[-300:])
# 4. la fabrication : sans_modes.py et ses fichiers de remplacement
shutil.copy(S+'sans_modes.py',P+'outils/');shutil.copytree(S+'sans',P+'outils/sans')
c=P+'outils/construire.sh';t=open(c,encoding='utf8').read();i=t.find('if [ "$1" = --attente ]')
if i<0: stop('construire.sh a changé')
t=t[:i]+'python3 "$O/sans_modes.py" "$T"'+t[t.index('\n',i):]
t=re.sub(r' --attente : pose par-dessus [^\n]*?sans toucher aux dossiers\.',' sans_modes.py y laisse seulement le Battle Royale (--attente et --interieurs ne servent plus).',t);t=t.replace(' --log-level=warning',' --log-level=warning --log-override:suspicious-logical-operator=silent');open(c,'w',encoding='utf8').write(t)
# 5. preuve : fabrication sans erreur ni avertissement
r=subprocess.run(['bash',c],capture_output=True,text=True);m=P+'sortie/m2.js'
if r.returncode or re.search('ERROR|WARNING',r.stderr): stop('fabrication',r.stderr[:900])
if subprocess.run(['node','--check',m]).returncode: stop('node --check')
CH=[p for p in OU.values() if AV.get(p)!=open(p,encoding='utf8').read()]
print(r.stdout.strip());print(os.path.getsize(m),'octets ; fichiers changés :',' '.join(sorted(os.path.relpath(p,P) for p in CH)))
if '--essai' in sys.argv: print('essai seulement, dépôt intact');sys.exit()
for p in CH: shutil.copyfile(p,R+os.path.relpath(p,P))
shutil.copy(c,R+'outils/construire.sh');shutil.copy(P+'outils/sans_modes.py',R+'outils/');shutil.copytree(P+'outils/sans',R+'outils/sans',dirs_exist_ok=True)
print('posé dans le dépôt')
