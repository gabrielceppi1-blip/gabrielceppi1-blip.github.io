"""sans_modes.py DOSSIER_DU_CODE : le programme ne contient que le Battle Royale. Les modes retirés du menu (zombies, multi, Escarmouche, tournoi) restent dans jeu/zombies et jeu/multi ;
ici, sur la COPIE qui sert à fabriquer (jeu/sortie/code) : 1. G.survie et G.arene deviennent « !1 », S.arene « null » : esbuild jette lui-même les branches mortes ;
2. les fichiers de jeu/outils/sans/ prennent la place des leurs (même nom, quelques lignes : ce que le Battle Royale lit encore). Remettre un mode : enlever son fichier de sans/ et cette étape."""
import glob,os,re,shutil,sys
O=os.path.dirname(os.path.abspath(__file__))+'/sans/';D=sys.argv[1].rstrip('/')+'/'
DIT=re.compile(r"(?<![\w$.])(?:[\w$]+\??\.)*G\??\.(?:survie|arene)\b(?!\s*=[^=])")
PENSE=re.compile(r"(?<![\w$.])(?:AI\.)?S\.arene\b(?!\s*=[^=])")
for f in os.listdir(O): shutil.copyfile(O+f,D+f)
n=0
for p in glob.glob(D+'*.js'):
    f=os.path.basename(p)
    if os.path.exists(O+f): continue
    t=open(p,encoding='utf8').read();u,k=DIT.subn('!1',t)
    if f in('ia.js','cerveaux.js','humains.js','ruses.js','nav_esc.js','regles.js'): u,q=PENSE.subn('null',u);k+=q
    if k: open(p,'w',encoding='utf8').write(u);n+=k
assert n>150,'sans_modes : %d remplacements seulement, G a changé de nom ?'%n
print('sans les vieux modes :',n,'conditions,',len(os.listdir(O)),'fichiers de remplacement')
