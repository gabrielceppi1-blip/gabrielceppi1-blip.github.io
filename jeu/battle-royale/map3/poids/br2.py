import br1,collections
from br1 import *
from force import qui
X=collections.defaultdict(list)
for n in A:
    b=DE[n]
    if b.startswith('m2p') or n in inst: continue
    t=tient(n)
    if t and not qui(n,CARTE|Z): X[b].append(n)
print('=== tenus par une preuve faible seulement (regex, clé) ou par un module zombies/multi')
for b,L in sorted(X.items(),key=lambda x:-E[x[0]+'.bin'][1] if x[0]+'.bin' in E else 0)[:200]:
    if E.get(b+'.bin',[0,0])[1]>5e5: print(b,len(L),[(n,qui(n)[:2]) for n in L[:4]])
Y=collections.defaultdict(list)
for n in A:
    if n in inst or DE[n].startswith('m2p'): continue
    q=qui(n,CARTE|Z)
    if q and 'arme' not in DE[n]: Y[DE[n]].append((n,q[:3]))
print('=== preuve forte');
for b,L in sorted(Y.items(),key=lambda x:-E[x[0]+'.bin'][1] if x[0]+'.bin' in E else 0): print(b,round(E.get(b+'.bin',[0,0])[1]/1e6,1),len(L),str(L[:7])[:420])
