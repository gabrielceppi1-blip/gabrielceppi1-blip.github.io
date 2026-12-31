import json,sys,math,collections as c
A=json.load(open('../chasse4/marche_v37b.json'));B=json.load(open('marche_%s.json'%sys.argv[1]));R1=json.load(open('col/retailles.json'));R0=json.load(open('../../nuit/collisions/retailles.json')) if len(sys.argv)<3 else json.load(open(sys.argv[2]))
N=sorted(n for n in R1 if R1[n]!=R0.get(n))
def tab(J):
    i,t=c.Counter(),c.Counter()
    for r in J['invisibles']+J['mouvants']: i[r[1]]+=r[0]
    for r in J['traverses']: t[r[1]]+=r[0]
    return i,t
(i0,t0),(i1,t1)=tab(A),tab(B);print({k:(len(A[k]) if hasattr(A[k],'__len__') else A[k],len(B[k]) if hasattr(B[k],'__len__') else B[k]) for k in A})
print('contacts invisibles',sum(i0.values()),'->',sum(i1.values()),'; m2 traverses',round(sum(t0.values()),1),'->',round(sum(t1.values()),1))
for n in N: print(n,'inv',i0[n],'->',i1[n],'; m2',round(t0[n],1),'->',round(t1[n],1))
print('autres qui montent',[(n,i0[n],i1[n]) for n in i1 if i1[n]>i0[n] and n not in N][:12],[(n,round(t0[n],1),round(t1[n],1)) for n in t1 if t1[n]>t0[n]+.2 and n not in N][:12])
for k,d in(('sans_sortie',1.5),('vide',3)): print(k,'neufs',[[round(v,1) for v in p[:5]] for p in B[k] if not any(math.dist(p[:3],q[:3])<d for q in A[k])][:14])
l0={l[5] for l in A['liens_barres']};print('chemins neufs barres',[(l[0],l[1:4],l[5]) for l in B['liens_barres'] if l[5] not in l0],'liberes',len(l0-{l[5] for l in B['liens_barres']}))
