import os,shutil,re,sys
S="/tmp/claude-0/s/676820219990/scratchpad/v26";R="/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/v26"
parts=["deux_maps","collisions","valbrune","armes","beaute","ligne13","outils","fluide","reseau","fermes","caisses","poignees","fondu","voirie","routes","collisions3","saut","butin","lancement"]
ko=re.compile(r"^(vues.*|photos|log|node_modules|ref.*|atelier.*|essai.*|video.*|Ile|base|src|Essai|Plan|petit.*|src_.*)$")
ext=(".md",".py",".cjs",".mjs",".sh",".js",".json");n=t=0
def met(a,b):
    global n,t
    os.makedirs(os.path.dirname(b),exist_ok=True);shutil.copyfile(a,b);n+=1;t+=os.path.getsize(a)
for p in parts:
    for d,ds,fs in os.walk(os.path.join(S,p)):
        ds[:]=[x for x in ds if not ko.match(x)]
        for f in fs:
            a=os.path.join(d,f)
            if os.path.islink(a) or not f.endswith(ext) or os.path.getsize(a)>600_000: continue
            met(a,os.path.join(R,os.path.relpath(a,S)))
for f in os.listdir(S):
    a=os.path.join(S,f)
    if os.path.isfile(a) and (f.endswith((".sh",".py",".md")) or f in("liaisons26.json","lots26.json")) and os.path.getsize(a)<600_000: met(a,os.path.join(R,f))
print(n,"fichiers",round(t/1e6,1),"Mo")
