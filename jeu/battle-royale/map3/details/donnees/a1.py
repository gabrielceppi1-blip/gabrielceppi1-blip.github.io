import json,collections,math
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vite/tout31/pret/'
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));V=json.load(open(P+'m2_voies.json'))
print(C.keys(),G.keys());b=collections.Counter(q.get('lieu') for q in C['bat']);v=collections.Counter(f.get('lieu') for f in V)
print(len(C['inst']),sum(map(len,C['inst'].values())))
for q in G['noms']:
    k=sum(math.hypot(o[0]-q[1],o[1]-q[2])<90 for n,L in C['inst'].items() if not n.startswith(('arbre','buisson','ml_','fleur','sapin','rocher')) for o in L)
    print(q,'bat',b.get(q[0],0),'nappes',v.get(q[0],0),'obj<90',k)
print(collections.Counter(f['m'] for f in V).most_common(20));print(C['bat'][0]);print([k for k in v][:60])
print({k:(len(x) if hasattr(x,'__len__') else x) for k,x in G['bots'].items()}, {k:type(v).__name__ for k,v in G.items()})
