import json,math,sys
p=json.load(open('f/placements_2.json')); d=json.load(open('f/portes_2.json'))
H=[(m[0],-m[1]) for k in d for m in p['inst'].get(k,[])]
def film(f):
    F={}
    for l in open(f,encoding='utf8'):
        if l.startswith('F '):
            w=l.split(); v=F.setdefault(w[1],{'TT':[],'vus':[]}); v['TT'].append(int(w[2])); v['vus'].append([tuple(map(int,x.split(','))) for x in w[3:] if x.count(',')==1 and x[-1]!=','])
    return F
def st(V):
    T=[0,0,0]; gros=0; seuls=0
    for a in V:
        k=sum(1 for h in H if math.hypot(h[0]-a[0],h[1]-a[1])<60); T[0 if k>4 else 1 if k>2 else 2]+=1
        n=sum(1 for b in V if math.hypot(b[0]-a[0],b[1]-a[1])<40); gros=max(gros,n)
        if min([math.hypot(b[0]-a[0],b[1]-a[1]) for b in V if b is not a] or [999])>60: seuls+=1
    return T,gros,seuls
if __name__=='__main__':
    for f in sys.argv[1:]:
        F=film(f)
        for k,v in F.items():
            print(k)
            for t,V in zip(v['TT'],v['vus']): print('  +%ds n=%d villes/hameaux/perdus %s foule40 %d seuls %d'%(t,len(V),*st(V)))
