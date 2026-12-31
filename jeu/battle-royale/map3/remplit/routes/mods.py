import json,re
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
D=json.load(open(S+'plein/dims.json'));C=json.load(open(S+'remplit/routes/base/m2_carte.json'))
I=C['inst']
def f(p): 
    for n in sorted(D):
        if n.startswith(p):
            a,b=D[n][:2];print(n,'%.1fx%.1fx%.1f'%(b[0]-a[0],b[1]-a[1],b[2]-a[2]),'z%.1f'%a[2] if abs(a[2])>.15 else '','n%d'%sum(q[2]>-100 for q in I.get(n,[])),end=' | ')
import sys
for p in sys.argv[1:]: print('##',p);f(p);print()
from collections import Counter
if len(sys.argv)==1: print(Counter(re.split('_',n)[0] for n in D).most_common(80))
