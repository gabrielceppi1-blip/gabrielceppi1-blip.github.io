"""python3 verifie.py : pose, manche, trio then ours on a copy of S/v191/Tout, in every order; each old text must be found exactly once."""
import json,os,shutil,subprocess,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';W=['pose','manche','trio','bots']
def essai(o,sortie=None):
    T={};bad=[]
    for w in o:
        N=S+'v192/'+w+'/neuf/'
        for f in(os.listdir(N) if os.path.isdir(N) else []):
            if f.endswith('.js') : T[f]=open(N+f,encoding='utf8').read()
        for f,a,b in json.load(open(S+'v192/'+w+'/corr.json',encoding='utf8')):
            t=T.get(f) or open(S+'v191/Tout/'+f,encoding='utf8').read();k=t.count(a)
            if k!=1: bad.append((w,f,k,a[:90]));continue
            T[f]=t.replace(a,b)
    if sortie:
        shutil.rmtree(sortie,ignore_errors=True);shutil.copytree(S+'v191/Tout',sortie)
        for f,t in T.items():open(sortie+'/'+f,'w',encoding='utf8').write(t)
    return bad
for o in(W,['bots']+W[:3]):print('+'.join(o),essai(o,S+'v192/bots/ens' if o is W else None) or 'tout se pose')
