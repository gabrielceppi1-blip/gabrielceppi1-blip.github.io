"""python3 avec_les_autres.py : does corr.json of this folder still apply on v191/Tout after pose, manche, trio, bots (and moi)? Writes nothing but /tmp-like folder log/ens."""
import json, os, shutil, glob, sys
S='/tmp/claude-0/s/676820219990/scratchpad/'; N=S+'v192/'; T=N+'atouts/log/ens/'
lit=lambda p: json.load(open(p,encoding='utf8')) if os.path.exists(p) else []
ordre=sys.argv[1:] or ['pose','manche','trio','bots','moi','atouts']
shutil.rmtree(T,ignore_errors=True); shutil.copytree(S+'v191/Tout',T,ignore=shutil.ignore_patterns('__pycache__','*.py')); de={}
for d in ordre:
    for f in glob.glob(N+d+'/neuf/*'):
        b=os.path.basename(f)
        if os.path.isfile(f):
            if b in de: print('DEUX FOIS',b,de[b],d)
            de[b]=d; shutil.copy(f,T+b)
    n=0; L=lit(N+'moi/'+d+'.json') or lit(N+d+'/corr.json')
    for q in L:
        f,o,w=q[:3]
        if not os.path.exists(T+f): print('PAS DE FICHIER',d,f); continue
        t=open(T+f,encoding='utf8').read(); k=t.count(o)
        if k!=1: print('A REPRENDRE',d,f,k,'fois :',o[:120].replace('\n','⏎')); continue
        open(T+f,'w',encoding='utf8').write(t.replace(o,w)); n+=1
    print(d,n,'sur',len(L))
