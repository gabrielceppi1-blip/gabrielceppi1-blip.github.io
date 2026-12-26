import json,glob,os
S='/tmp/claude-0/s/676820219990/scratchpad/';T={};A=['pose','manche','trio']+sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(S+'v192/*/corr.json') if os.path.basename(os.path.dirname(p)) not in('pose','manche','trio'))
for p in A:
    bad=0;L=json.load(open(S+'v192/'+p+'/corr.json',encoding='utf8'))
    for f,o,n in L:
        if f not in T:
            q=S+'v191/Tout/'+f
            if not os.path.exists(q):q=next((x for x in glob.glob(S+'v192/*/neuf/'+f)),None)
            if not q:print(p,'absent',f);bad+=1;continue
            T[f]=open(q,encoding='utf8').read()
        k=T[f].count(o)
        if k!=1:print('  ',p,f,k,o[:120]);bad+=1;continue
        T[f]=T[f].replace(o,n)
    print(p,len(L),'fautes',bad)
