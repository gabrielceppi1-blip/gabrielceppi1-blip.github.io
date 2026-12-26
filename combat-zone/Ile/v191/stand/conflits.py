import json
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'
L=json.load(open(S+'stand/corr.json',encoding='utf8'));n0=0
for p in ['pause','classes','menus','corps','gilet','femme','touche','mouvement','etabli','cerveaux','amis','combats','pose','persos','eau','charge','bases']:
    try: M=json.load(open(S+p+'/corr.json',encoding='utf8'))
    except Exception as e: continue
    for nom,A,B in (('moi puis '+p,L,M),(p+' puis moi',M,L)):
        T={};bad=[]
        for f,o,n in A+B:
            try: t=T.get(f) or open(S+'Base/'+f,encoding='utf8').read()
            except FileNotFoundError: continue
            k=t.count(o)
            if k!=1: bad.append((f,k,o[:90]))
            else: T[f]=t.replace(o,n)
        if bad: print(nom,len(bad),bad[:4]);n0+=len(bad)
print('conflits',n0)
