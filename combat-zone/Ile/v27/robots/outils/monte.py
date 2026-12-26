"""monte.py : le programme de la dernière version de l'équipe (tout/code) + nos corrections (corr.json) -> robots/m2.dev.js, et les données corrigées (poses.json) -> robots/data/placements.json. SANS=1 : sans nos corrections."""
import json,os,sys,subprocess,shutil
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/robots/";D=M+"code/"
if os.path.isdir(D): shutil.rmtree(D)
shutil.copytree(S+"v27/tout/code",D);C=[] if os.environ.get("SANS") else json.load(open(M+"corr.json",encoding="utf8"))
for f,a,b in C:
    t=open(D+f,encoding="utf8").read();n=t.count(a)
    if n!=1:
        print("RATE" if b not in t else "deja la",f,n,a[:80]);continue
    open(D+f,"w",encoding="utf8").write(t.replace(a,b))
env={**os.environ,"NODE_PATH":S+"view/node_modules:"+S+"net/node_modules"}
r=subprocess.run([S+"web/npm/node_modules/.bin/esbuild",D+"jeu.js","--bundle","--format=iife","--outfile="+M+"m2.dev.js","--log-level=warning"],env=env)
P=json.load(open(S+"v27/tout/data/m2_placements.json",encoding="utf8"))
if not os.environ.get("SANS") and os.path.exists(M+"poses.json"):
    Q=json.load(open(M+"poses.json",encoding="utf8"))
    for k,v in Q.get("remplace",{}).items():
        o=P
        *p,z=k.split("/")
        for x in p:o=o[x]
        o[z]=v
    for n,L in Q.get("ote",{}).items(): P["inst"][n]=[p for p in P["inst"][n] if not any(abs(p[0]-q[0])<.05 and abs(p[1]-q[1])<.05 for q in L)]
    for n,L in Q.get("bouge",{}).items():
        for a,b in L:
            for p in P["inst"][n]:
                if abs(p[0]-a[0])<.05 and abs(p[1]-a[1])<.05: p[:len(b)]=b
json.dump(P,open(M+"data/placements.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"));print("monte",r.returncode,len(C),"corrections")
sys.exit(r.returncode)
