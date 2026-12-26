"""python3 -I garde.py : copie les textes des équipes v27 dans le dépôt (sans images, essais ni gros fichiers)."""
import os,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/v27/';D='/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/v27/';n=0
for t in ('carte','tout','v27','robots','multi','dedans','fluide','tir'):
    for r,ds,fs in os.walk(S+t):
        ds[:]=[d for d in ds if d not in('vues','tmp','log','code','essai','node_modules','__pycache__','brut','libre','carte_neuf','pret_avant','images') and not(d=='pret' and t!='carte')]
        for f in fs:
            p=os.path.join(r,f)
            if f.endswith(('.md','.py','.js','.cjs','.mjs','.json','.sh')) and '.min.' not in f and '.dev.' not in f and os.path.getsize(p)<1.5e6:
                q=D+os.path.relpath(p,S);os.makedirs(os.path.dirname(q),exist_ok=True);shutil.copyfile(p,q);n+=1
print(n)
