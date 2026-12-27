"""monte.py [DEV=1] : S/v27/v27/code = Final26 + v26/beaute + v26/voirie + v26/saut + tout/neuf + v27/carte/neuf (l'ile), puis les corrections : beaute, corr_base.json (moteur 23 + jeu 77), carte corr27.json, corr_tout.py (celles d'ici). Une correction introuvable arrete tout. Fait m2.min.js (et m2.dev.js)."""
import json,os,re,shutil,subprocess,sys
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/v27/";D=M+"code/";sys.path.insert(0,M+"outils")
SRC=os.environ.get("SRC",S+"v26/Final26");CARTE=os.environ.get("CARTE",M+"carte_neuf")
from corr_tout import TOUT,AVANT,UN
shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
for f in os.listdir(SRC):
    if f.endswith((".js",".json")): shutil.copyfile(SRC+"/"+f,D+f)
for d in(S+"v26/beaute/neuf",S+"v26/voirie/neuf",S+"v26/saut/neuf",CARTE,M+"neuf",M+"multi_neuf",*([M+"dedans_neuf"] if os.path.isdir(M+"dedans_neuf") else [])):
    for f in os.listdir(d):
        if os.path.isfile(d+"/"+f): shutil.copyfile(d+"/"+f,D+f)
T={};rate=0
def lit(f): return T.setdefault(f,open(D+f,encoding="utf8").read())
def passe(nom,L):
    global rate
    for f,a,b in L:
        n=lit(f).count(a)
        if n!=1:
            if b in T[f]: continue
            print("RATE",nom,f,n,a[:110]);rate+=1;continue
        T[f]=T[f].replace(a,b)
passe("beaute",json.load(open(S+"v26/beaute/corr.json",encoding="utf8")))
passe("avant",AVANT)
passe("base",json.load(open(M+"corr_base.json",encoding="utf8")))
passe("tir",json.load(open(M+"corr_tir.json",encoding="utf8")))
passe("carte",[[f,a,b] for f,L in json.load(open(CARTE+"/corr27.json",encoding="utf8")).items() for a,b in L])
passe("tout",TOUT)
MU=json.load(open(M+"corr_multi_src.json",encoding="utf8"));k=[i for i,c in enumerate(MU) if "G2,brancheMulti" in c[2]][0]
passe("rendu",[["rendu.js",a,b] for a,b in json.load(open(M+"rendu_retouches.json",encoding="utf8")) if not a.startswith("on:/^#")])
passe("multi",[c for c in MU[k:] if c[0]!="m2.js"])
passe("un",UN)
for e in("robots","fluide","dedans"):
    if os.path.exists(M+"corr_%s.json"%e): passe(e,json.load(open(M+"corr_%s.json"%e,encoding="utf8")))
if rate: sys.exit("%d retouches ratees"%rate)
# nature.js : les nombres de la premiere carte hors des programmes graphiques (dedans : ile_m2.js, cadre)
n=lit("nature.js");n,k=re.subn(r"\+448\.5\|0","+MI+.5|0",n);n,k2=re.subn(r"\)-448\b",")-MI",n);n,k3=re.subn(r"\bj-448\b","j-MI",n);n,k4=re.subn(r"\b448-i\b","MI-i",n);T["nature.js"]="import {DEMI as MI} from './m2j_base.js';\n"+n;print("nature",k,k2,k3,k4)
for f in T: open(D+f,"w",encoding="utf8").write(T[f])
E=S+"web/npm/node_modules/.bin/esbuild";env={**os.environ,"NODE_PATH":S+"view/node_modules:"+S+"net/node_modules"}
for dev in([0,1] if os.environ.get("DEV") else [0]):
    r=subprocess.run([E,D+"jeu.js","--bundle",*([] if dev else ["--minify"]),"--format=iife","--outfile="+M+("m2.dev.js" if dev else "m2.min.js"),"--log-level=warning"],env=env)
    if r.returncode: sys.exit(1)
print("ok",os.path.getsize(M+"m2.min.js")//1000,"Ko")
