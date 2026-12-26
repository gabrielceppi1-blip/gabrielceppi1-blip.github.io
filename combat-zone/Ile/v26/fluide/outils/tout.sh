#!/bin/bash
# tout.sh : fondu and fluide together on Final26 → src_tout, tout.dev.js
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/fluide; python3 - <<'P'
import json,shutil,glob,os,subprocess,sys
B='/tmp/claude-0/s/676820219990/scratchpad/v26/';S=B+'fluide/src_tout/';shutil.rmtree(S,ignore_errors=True);shutil.copytree(B+'fluide/base26',S)
for f in glob.glob(B+'fondu/neuf/*.js'):shutil.copy(f,S)
n=0
for c in(B+'fondu/corr.json',B+'fluide/corr_gels.json',B+'fluide/corr_nets.json'):
    for f,a,b in json.load(open(c)):
        t=open(S+f,encoding='utf8').read();k=t.count(a);assert k==1,(c,f,k,a[:90]);open(S+f,'w',encoding='utf8').write(t.replace(a,b));n+=1
for f in glob.glob(S+'*.js'):
    r=subprocess.run(['node','--input-type=module','--check'],stdin=open(f),capture_output=True,text=True)
    if r.returncode:print(f,r.stderr[:300]);sys.exit(1)
print(n,'corrections')
P
bash outils/dev.sh $PWD/src_tout $PWD/tout.dev.js; ls -la tout.dev.js
