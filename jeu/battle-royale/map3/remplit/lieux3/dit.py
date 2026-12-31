import sys,time;sys.path[:0]=['..','.']
from outil import *
import pose_lieux3;from collections import Counter
X=Map('essai/pret','essai/data');t=time.time();pose_lieux3.pose(X);X.ecris();c=Counter();l=Counter()
for a,b,n,k,d in X.sort3: c[a]+=n;l[a]+=k
print(round(time.time()-t,1),'s',len(X.neufs),dict(c),'liens coupes',dict(l));print('REFUS',len(X.refus),*[(str(r[0])[:12],*r[1:]) for r in X.refus],sep='\n ')
print('LIGNES',[(a[:9],b,n) for a,b,n,k,d in X.sort3 if d==0 and n>2][:70])
