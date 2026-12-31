import sys;sys.path.insert(0,'..')
from outil import *;import pose_routes as P
X=Map('base','base');a=P.A(X);nb=dict(OBJ=1,ROUTE=2,EAU=4,PT=8,VERT=16,LIEU=32,CIME=64,LIEN=128)
for d in(1.4,2.7,5,9):
    q=np.concatenate([a.bord(w,c,w['h']+d) for w in a.W if not w['rail'] for c in(1,-1)]);k=np.array([math.hypot(*(p-[165,70]))<800 for p in q]);q=q[k];i,j=a.ij(q);g=a.G[j,i];h=(g&32)==0;print(d,'hors lieu %.2f'%h.mean(),{n:round(float(((g[h]&b)>0).mean()),2) for n,b in nb.items()})
for w in a.W:
    if w['n'] in('autoroute','nord','sud','milieu','est'):
        for c in(1,-1):
            q=a.bord(w,c,w['h']+2.7);k=[i for i in range(0,len(q),15) if a.vlieu(*q[i])>4 and math.hypot(*(q[i]-[165,70]))<800];r=Counter() if 0 else {}
            for i in k:
                x,y=q[i];p=a.monde('arbre_chene',x,y,0,.5);ii,jj=a.ij(p);g=int(np.bitwise_or.reduce(a.G[jj,ii]));h=a.sols(p)
                for n,b in nb.items(): r[n]=r.get(n,0)+bool(g&b)
                r['pente']=r.get('pente',0)+(h.max()-h.min()>.3);r['mixte']=r.get('mixte',0)+(a.ok('arbre_chene',x,y,0,m=.5) is not None)
            print(w['n'],c,len(k),r)
import collections
near=collections.Counter()
for n,l in X.C['inst'].items():
    for z in l[:4000]:
        if z[2]>-100 and math.hypot(z[0]-165,z[1]-70)<800:
            d=X.route(z[0],z[1])[0]
            if d<4 and a.vlieu(z[0],z[1])>4: near[n]+=1
print(near.most_common(14))
