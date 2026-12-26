#!/bin/bash
# essai.sh [butin] : the assembled V2.6 of the day with « butin » alone, or with « butin » and « caisses », in caisses/essai/{code,data}.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/caisses; exec 8>$S/v26/assemble26.lock; flock -s 8; rm -rf essai/code essai/data; mkdir -p essai; cp -r $S/v26/Final26 essai/code; cp -rl $S/plus26 essai/data; flock -u 8
python3 - "$1" <<'P'
import json,os,shutil,glob,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v26/'
for lot in ['butin']+([] if sys.argv[1]=='butin' else ['caisses']):
    T={}
    for f,a,b in json.load(open(S+lot+'/corr.json')):
        t=T.setdefault(f,open(S+'caisses/essai/code/'+f,encoding='utf8').read());assert t.count(a)==1,(lot,f,a[:80],t.count(a));T[f]=t.replace(a,b)
    for f,t in T.items():os.remove(S+'caisses/essai/code/'+f);open(S+'caisses/essai/code/'+f,'w',encoding='utf8').write(t)
    for f in glob.glob(S+lot+'/neuf/*.js'):shutil.copy(f,S+'caisses/essai/code/')
    for f in glob.glob(S+lot+'/data/*'):
        n=S+'caisses/essai/data/'+os.path.basename(f)
        if os.path.exists(n):os.remove(n)
        shutil.copy(f,n)
    print('essai :',lot,len(T),'fichiers')
P
