import json
S='/tmp/claude-0/s/676820219990/scratchpad/'
for O in (('trio',),('pose','manche','trio','bots'),('pose','manche','bots','trio'),('trio','pose','manche','bots')):
    T={}
    for p in O:
        bad=0
        for f,o,n in json.load(open(S+'v192/'+p+'/corr.json',encoding='utf8')):
            if f not in T:
                try:T[f]=open(S+'v191/Tout/'+f,encoding='utf8').read()
                except:T[f]=open(S+'v192/'+p+'/neuf/'+f,encoding='utf8').read()
            k=T[f].count(o)
            if k!=1:print('  ',p,f,k,o[:120]);bad+=1;continue
            T[f]=T[f].replace(o,n)
        print(O,p,'fautes',bad)
