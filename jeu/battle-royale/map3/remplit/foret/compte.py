import json,sys,collections
C=json.load(open(sys.argv[1]));PL=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere','tronc','pin','bois','haie','roche','mousse','champi')
t=0
for n,l in sorted(C['inst'].items()):
    if n.startswith(nat):
        z=[q for q in l if q[2]>-100];print(n,len(z),'/',len(l),'ex',l[0] if l else '');t+=len(z)
print('total',t,'cles C',list(C.keys()),'PL',{k:(len(v) if hasattr(v,'__len__') else v) for k,v in PL.items()})
