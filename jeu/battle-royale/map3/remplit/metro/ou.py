import json,math,numpy as np,sys,itertools
sys.path.insert(0,'remplit');import outil
X=outil.Map('remplit/metro/essai/pret','remplit/metro/essai/data')
P=X.C['panneaux'];D={}
for n,x,y,*_ in P: D.setdefault(n,[]).append((x,y))
G=sorted((n,*np.mean(v,0).round().astype(int).tolist()) for n,v in D.items())
print([k for k in X.C if 'lieu' in k or 'nom' in k or 'zone' in k])
for g in G: print(*g,round(X.sol(*g[1:]),1),end=' | ')
print()
for a,b in itertools.combinations(G,2):
    d=math.hypot(a[1]-b[1],a[2]-b[2])
    if d<430:
        t=np.linspace(0,1,60);h=[X.sol(a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k) for k in t];e=sum(X.eau(a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k) for k in t)
        print(a[0],b[0],int(d),'sol min/max',round(min(h),1),round(max(h),1),'eau',e)
