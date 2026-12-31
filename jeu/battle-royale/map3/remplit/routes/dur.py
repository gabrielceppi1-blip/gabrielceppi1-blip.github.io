import sys;sys.path.insert(0,'..');sys.path.insert(0,'.')
from outil import *
import pose_routes as R,collections
A=json.load(open('base/m2_carte.json'))['inst'];X=Map('essai/pret','essai/data');s=R.A(X);c=collections.Counter();ex={}
MOU=('bo_ble','ca_haricots','buisson','ca_buisson','ca_affiche')
for n,l in X.C['inst'].items():
    if n.startswith(MOU): continue
    for q in l[len(A.get(n,[])):]:
        i,j=s.ij(s.monde(n,q[0],q[1],q[3],0,q[4]))
        if (s.G[j,i]&R.LIEN).any(): c[n]+=1;ex[n]=[round(v,1) for v in q[:2]]
        if (s.G[j,i]&(R.ROUTE|R.EAU)).any(): c['ROUTE/EAU '+n]+=1
print(sum(v for k,v in c.items() if k[0]!='R'),c.most_common(30))
