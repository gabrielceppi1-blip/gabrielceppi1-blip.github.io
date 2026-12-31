import json,sys
def r(o,d=0,n='',mx=3):
    p='  '*d
    if isinstance(o,dict):
        print(p+n,'{%d}'%len(o),','.join(list(map(str,o))[:40])[:300])
        if d<mx:
            for k in list(o)[:30 if d==0 else 3]: r(o[k],d+1,str(k),mx)
    elif isinstance(o,list):
        print(p+n,'[%d]'%len(o),json.dumps(o[:2],ensure_ascii=False)[:220])
    else: print(p+n,repr(o)[:80])
for f in sys.argv[1:]: print('=====',f); r(json.load(open(f)),mx=2)
