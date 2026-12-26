"applies the corrections of every delivered team in turn, then mine; and mine first"
import json,glob,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';me=json.load(open(S+'v25/vehicules/corr.json'))
def norm(o):
    o=o if isinstance(o,list) else o.get('corr') or o.get('textes') or [x for v in o.values() if isinstance(v,list) for x in v]
    return [(x if isinstance(x,list) else [x.get('f') or x.get('fichier'),x.get('a') or x.get('avant') or x.get('ancien'),x.get('b') or x.get('apres') or x.get('nouveau')]) for x in o]
def ap(T,C,n):
    b=0
    for f,a,x,*_ in C:
        p=S+'v21/Final/'+f
        if f not in T:T[f]=open(p,encoding='utf8').read() if os.path.exists(p) else ''
        t=T[f];k=t.count(a)
        if k!=1:print('   CONFLIT',n,f,k,a[:110].replace('\n','⏎'));b+=1
        else:T[f]=t.replace(a,x)
    return b
for p in sys.argv[1:] or sorted(glob.glob(S+'v25/pret/**/*corr*.json',recursive=True)+glob.glob(S+'v22/**/corr*.json',recursive=True)):
    if 'vehicules' in p or 'node_modules' in p:continue
    try:o=norm(json.load(open(p)))
    except Exception as e:print(p,e);continue
    n=p.replace(S,'');T={};a=ap(T,o,n);b=ap(T,me,'moi après '+n);T={};c=ap(T,me,'moi');d=ap(T,o,n+' après moi');print(n,len(o),'|',a,b,'|',c,d)
