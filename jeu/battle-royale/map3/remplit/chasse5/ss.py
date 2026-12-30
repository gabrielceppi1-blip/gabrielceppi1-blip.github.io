import json,math
A=json.load(open('../chasse4/marche_finale.json'));B=json.load(open('../chasse4/marche_v37b.json'))
S=B['sans_sortie']
S=[p for p in S];S.sort(key=lambda p:(p[3],p[0]))
n=lambda p:not any(math.dist(p[:3],q[:3])<2 for q in A['sans_sortie'])
print('neufs',sum(map(n,S)))
print('|'.join(('N' if n(p) else '')+' '.join('%g'%round(v,1) for v in p) for p in S))
print('VIDE',B['vide'])
print('barres',[(l[0],l[1:4]) for l in B['liens_barres'] if l[5] and not any(l[0]==m[0] and math.dist(l[1:4],m[1:4])<1 for m in A['liens_barres'])])
