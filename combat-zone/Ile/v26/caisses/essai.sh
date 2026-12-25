#!/bin/bash
# essai.sh : the assembled V2.6 of the day with our corrections in caisses/essai/code (and our data over plus26 in essai/data, hard links).
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/caisses; exec 8>$S/v26/assemble26.lock; flock -s 8; rm -rf essai/code essai/data; mkdir -p essai; cp -r $S/v26/Final26 essai/code; cp -rl $S/plus26 essai/data; flock -u 8
python3 - <<'P'
import json,os,shutil,glob
S='/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/';T={}
for f,a,b in json.load(open(S+'corr.json')):
    t=T.setdefault(f,open(S+'essai/code/'+f,encoding='utf8').read());assert t.count(a)==1,(f,a[:80]);T[f]=t.replace(a,b)
for f,t in T.items():open(S+'essai/code/'+f,'w',encoding='utf8').write(t)
for f in glob.glob(S+'neuf/*.js'):shutil.copy(f,S+'essai/code/')
for f in glob.glob(S+'data/*'):
    n=S+'essai/data/'+os.path.basename(f)
    if os.path.exists(n):os.remove(n)
    shutil.copy(f,n)
print('essai prêt :',len(T),'fichiers')
P
