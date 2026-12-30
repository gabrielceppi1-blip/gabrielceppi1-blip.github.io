import json,math,collections as c
A=json.load(open('../chasse4/marche_finale.json'));B=json.load(open('../chasse4/marche_v37b.json'))
def nv(k,ix,d=1.5): return [p for p in B[k] if not any(p[ix-1 if k=='invisibles' else ix-2]==q[ix-1 if k=='invisibles' else ix-2] and math.dist(p[ix:ix+3],q[ix:ix+3])<d for q in A[k])]
I=nv('invisibles',2);T=[p for p in B['traverses'] if not any(p[1]==q[1] and math.dist(p[3:6],q[3:6])<1.5 for q in A['traverses'])]
print('INV',len(I),sum(p[0] for p in I));[print(p[0],p[1],p[2:6]) for p in I]
print('TRAV',len(T));[print(p[0],p[1],p[3:6],p[6:]) for p in T]
