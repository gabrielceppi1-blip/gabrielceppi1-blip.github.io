import json,sys,re
O=json.load(open(sys.argv[1]));rx=re.compile(sys.argv[3] if len(sys.argv)>3 else '.');N=int(sys.argv[2])
for k in('mur','trav'):
    L=sorted(((sum(r[0] for r in v[k])*v['nb'],n,v['nb'],len(v[k]),max(v[k])) for n,v in O.items() if v[k] and rx.search(n)),reverse=True);print(k,len(L),'total %.0f m2'%sum(l[0] for l in L));[print('  %.1f %s x%d %d %s'%l) for l in L[:N]]
