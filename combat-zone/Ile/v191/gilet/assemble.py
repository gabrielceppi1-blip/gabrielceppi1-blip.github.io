"""Applies the changes of all the workshops, one after the other, on a copy of Base in memory: does mine still go in?"""
import json,sys,os
D='/tmp/claude-0/s/676820219990/scratchpad/v191/'; L=[d for d in sorted(os.listdir(D)) if os.path.exists(D+d+'/corr.json')]
for ordre in ([d for d in L if d!='gilet']+['gilet'],['gilet']+[d for d in L if d!='gilet']):
    T={}; ko=0
    for d in ordre:
        try: C=json.load(open(D+d+'/corr.json',encoding='utf8'))
        except Exception as e: print(d,'illisible',e); continue
        for f,o,n in C:
            p=D+'Base/'+f
            if f not in T: T[f]=open(p,encoding='utf8').read()
            k=T[f].count(o)
            if k!=1: ko+=1; print('  ',d,f,k,o[:110].replace('\n','|')); continue
            T[f]=T[f].replace(o,n)
    print(' > '.join(ordre),':',ko,'refus')
