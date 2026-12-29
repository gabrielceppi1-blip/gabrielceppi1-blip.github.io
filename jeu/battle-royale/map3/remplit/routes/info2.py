import json
A=json.load(open('base/m2_carte.json'));B=json.load(open('../../final/etat/pret/m2_carte.json'))
for k in set(A['inst'])|set(B['inst']):
    a,b=A['inst'].get(k,[]),B['inst'].get(k,[])
    if a!=b: print(k,len(a),len(b),[ (x,y) for x,y in zip(a,b) if x!=y][:2],b[len(a):][:2])
for k in A:
    if k!='inst' and A[k]!=B[k]: print('diff',k)
W=[json.load(open(d+'m2_reseau.json'))for d in('base/','../../final/etat/pret/')]
print([k for k in W[0] if W[0][k]!=W[1][k]])
print(len(B['inst']['mo_stop']),[q for q in B['inst']['mo_stop'] if q[2]<-100].__len__())
