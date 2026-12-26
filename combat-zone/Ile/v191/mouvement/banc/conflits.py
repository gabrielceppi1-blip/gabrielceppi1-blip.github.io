import json,os
D='/tmp/claude-0/s/676820219990/scratchpad/v191/';B=D+'Base/'
def lit(p):
    try: return json.load(open(D+p+'/corr.json',encoding='utf8'))
    except Exception as e: return None
moi=lit('mouvement')
for p in sorted(os.listdir(D)):
    if p in('mouvement','Base','Tout','outils','bases') or not os.path.isdir(D+p): continue
    L=lit(p)
    if not L: print(p,'-',L if L is None else 'vide'); continue
    for ordre,(A,Z,n) in {'eux puis moi':(L,moi,'moi'),'moi puis eux':(moi,L,'eux')}.items():
        T={};bad=[]
        for S,q in((A,0),(Z,1)):
            for f,o,nw in S:
                if f not in T:
                    try: T[f]=open(B+f,encoding='utf8').read()
                    except: T[f]=open(D+p+'/neuf/'+f,encoding='utf8').read() if os.path.exists(D+p+'/neuf/'+f) else ''
                k=T[f].count(o)
                if k!=1: bad.append((f,k,o[:110],'premier' if not q else n)); continue
                T[f]=T[f].replace(o,nw)
        print(p,len(L),ordre,'conflits:',len(bad),bad[:4])
