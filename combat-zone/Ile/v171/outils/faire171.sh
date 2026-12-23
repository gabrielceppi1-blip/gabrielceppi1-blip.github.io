#!/bin/bash
# bash faire171.sh : v171/Tout = the 1.7 + every correction (mine, then those of the hunters as the verifier left them) + the version number
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v171; bash moi/src.sh | tail -1; rm -rf Tout.n; cp -r moi/Src Tout.n
V=verif; [ -f $V/corr_vehicules.json ] || V=; for k in vehicules arenes zombies verif; do for j in ${V:-$k}/corr_$k.json; do [ -f $j ] && python3 moi/appliquer.py Tout.n $j; done; done 2>&1 | tee sortie_faire.txt
[ -f moi/corr_fin.json ] && python3 moi/appliquer.py Tout.n moi/corr_fin.json | tee -a sortie_faire.txt
python3 - <<'P'
import re,glob
R='/tmp/claude-0/s/676820219990/scratchpad/v171/Tout.n/';n=0
for f in glob.glob(R+'*.js')+glob.glob(R+'page.html')+glob.glob(R+'*.json')+glob.glob(R+'*.py'):
    t=open(f,encoding='utf8').read();u=re.sub(r'(?<![0-9.])([vV])1\.7(?![0-9.])',r'\g<1>1.7.1',t).replace("+'-7'","+'-71'")
    if u!=t: open(f,'w',encoding='utf8').write(u);n+=1;print('version',f.split('/')[-1],end=' ')
print(n)
P
for f in Tout.n/*.js; do node --input-type=module --check < $f 2>&1 | head -4; done; rm -rf Tout; mv Tout.n Tout; ls Tout | wc -l
