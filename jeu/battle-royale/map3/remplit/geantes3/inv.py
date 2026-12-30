import sys;sys.path.insert(0,'..');from outil import *
X=Map('essai/pret','essai/data');cx,cy,r=map(float,sys.argv[1:4])
L=[]
for n,l in X.C['inst'].items():
    for k,q in enumerate(l):
        if q[2]>-100 and math.hypot(q[0]-cx,q[1]-cy)<r:
            a,b=X.DI[n][:2] if n in X.DI else ([0]*3,[0]*3);L.append((round(q[0]-cx,1),round(q[1]-cy,1),n,round(q[2]-X.sol(q[0],q[1]),2),q[3],'%.1fx%.1fx%.1f'%(b[0]-a[0],b[1]-a[1],b[2]-a[2])))
for q in X.C['bat']:
    if math.hypot(q['x']-cx,q['y']-cy)<r: L.append((round(q['x']-cx,1),round(q['y']-cy,1),'BAT '+q['n'],{k:v for k,v in q.items() if k not in('x','y','n')}))
print(len(L),'z',X.sol(cx,cy));[print(*l) for l in sorted(L,key=lambda l:(l[2],l[0]))]
for n in sorted({n for n,v in zip(X.Vn,X.V) if math.hypot(v[0]-cx,v[1]-cy)<r}): w=[w for w in X.W if w['nom']==n];v=X.V[(X.Vn==n)&(np.hypot(X.V[:,0]-cx,X.V[:,1]-cy)<r)];print('VOIE',n,'l',2*v[0][2],[(round(a-cx),round(b-cy)) for a,b in v[::max(1,len(v)//8),:2]])
