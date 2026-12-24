import sys, types, collections; sys.path.insert(0, '/tmp/claude-0/s/676820219990/scratchpad/v25/objets/outils')
sys.modules['sortie'] = types.ModuleType('sortie')
import magasin as M
M.tout(); F = M.F; c = F.compte(); print('total', sum(c.values()))
for k, v in sorted(c.items(), key=lambda q: -q[1]): print(k, v)
n = collections.Counter(g[0] for g in F.garni); t = sum(v * len(M.produit(k.split('_', 2)[2], k.startswith('d_mags'))) // 3 for k, v in n.items())
print('garni', len(F.garni), 'tri', t, 'faces in', len(F.quads), 'col', len(F.col)); print(n.most_common(12))
