"""monte.py : base/ (copie du programme assemble) + neuf/ + corr.json → code/, puis m2.dev.js et m2.min.js. Une correction introuvable ou double arrete tout. NU=1 : sans les corrections."""
import json,os,shutil,subprocess,sys
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/fluide/";D=M+"code/";B=os.environ.get("BASE",M+"base")
shutil.rmtree(D,ignore_errors=True);shutil.copytree(B,D);T={};rate=0
if not os.environ.get("NU"):
    for f in os.listdir(M+"neuf"): shutil.copyfile(M+"neuf/"+f,D+f)
    for f,a,b in json.load(open(M+"corr.json",encoding="utf8")):
        t=T.setdefault(f,open(D+f,encoding="utf8").read());n=t.count(a)
        if n!=1: print("RATE",f,n,a[:120]);rate+=1;continue
        T[f]=t.replace(a,b)
    if rate: sys.exit("%d ratees"%rate)
    for f in T: open(D+f,"w",encoding="utf8").write(T[f])
E=S+"web/npm/node_modules/.bin/esbuild";env={**os.environ,"NODE_PATH":S+"view/node_modules:"+S+"net/node_modules"}
for o,k in(("m2.dev.js",[]),("m2.min.js",["--minify"])):
    if subprocess.run([E,D+"jeu.js","--bundle",*k,"--format=iife","--outfile="+M+o,"--log-level=warning"],env=env).returncode: sys.exit(1)
print("ok",os.path.getsize(M+"m2.min.js")//1000,"Ko")
