import json,os
V='/tmp/claude-0/s/676820219990/scratchpad/';B=V+'v191/Tout/'
for d in ['pose','trio','bots','atouts','vise','vite','recherche','score','ensemble']:
    p=V+'v192/'+d+'/corr.json'
    if not os.path.exists(p): continue
    for ordre in ([d,'manche'],['manche',d]):
        T={};bad=[]
        for n in ordre:
            for f,o,r in json.load(open(V+'v192/'+n+'/corr.json',encoding='utf8')):
                if f not in T: T[f]=open(B+f,encoding='utf8').read() if os.path.exists(B+f) else ''
                k=T[f].count(o)
                if k!=1: bad.append((n,f,k,o[:90]));continue
                T[f]=T[f].replace(o,r)
        print(' puis '.join(ordre),len(bad),'conflits',bad[:4])
