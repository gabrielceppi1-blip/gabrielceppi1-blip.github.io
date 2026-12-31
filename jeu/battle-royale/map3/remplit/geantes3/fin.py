import sys;sys.path[:0]=['..','.','../metro'];from outil import *;A=Map('../../final/etat/pret','../../final/etat/data');B=Map('essai/pret','essai/data');c=lambda M:len([1 for n,l in M.C['inst'].items() for q in l if q[2]>-100 and math.hypot(q[0]-402,q[1]+57)<70 and not n.startswith(('arbre','sapin','buisson','rocher','souche','entrepot'))])
print('objets a moins de 70 m',c(A),'->',c(B));print('fleches',[[round(v) for v in q[:2]] for q in B.C['inst']['g3_fleche']])
import plan_mt as P
for n in P.BOU: b=P.bouche(n);o=b['P'](P.tour(b)[1],0);print(n,[round(float(v)) for v in o],'totem a',round(min(math.dist(o,q[:2]) for q in B.C['inst']['g3_totem']),1),'m',end=' ; ')
