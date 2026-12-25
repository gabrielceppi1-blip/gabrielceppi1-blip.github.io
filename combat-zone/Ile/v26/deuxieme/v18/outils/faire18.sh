#!/bin/bash
# bash faire18.sh : v18/Tout = the 1.7.1 with the bridge + doors and houses + drops and classes + corrections of the verifier + the version number
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v18; python3 portes/faire_portes.py; rm -rf Tout.n; cp -r Base Tout.n; cp portes/neuf/*.js Tout.n/; [ -d largages/neuf ] && cp largages/neuf/*.js Tout.n/
for j in portes/corr_portes.json largages/corr_largages.json ia/corr_ia18.json ile/corr_ile.json ile/corr_train.json verif/corr_verif.json corr_fin.json; do [ -f $j ] && python3 $S/v171/moi/appliquer.py Tout.n $j; done 2>&1 | tee sortie_faire.txt
python3 - <<'P'
import re,glob
R='/tmp/claude-0/s/676820219990/scratchpad/v18/Tout.n/';n=0
for f in glob.glob(R+'*.js')+glob.glob(R+'page.html')+glob.glob(R+'*.json')+glob.glob(R+'*.py'):
    t=open(f,encoding='utf8').read();u=re.sub(r'(?<![0-9.])([vV])1\.7\.1(?![0-9.])',r'\g<1>1.8',t).replace("+'-71'","+'-8'")
    if u!=t: open(f,'w',encoding='utf8').write(u);n+=1;print('version',f.split('/')[-1],end=' ')
print(n)
P
for f in Tout.n/*.js; do node --input-type=module --check < $f 2>&1 | head -4; done; rm -rf Tout; mv Tout.n Tout; ls Tout | wc -l
