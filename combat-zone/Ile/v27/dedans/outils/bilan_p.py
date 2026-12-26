"""bilan_p.py <journal> : resume des lignes PLUS (salles, nues, passages) et du poids"""
import re,ast,sys,collections
A=[];T=open(sys.argv[1]).read()
for m in re.finditer(r'^PLUS (\S+) (\[.*\])$',T,re.M):
    A+=[(m[1],*q) for q in ast.literal_eval(re.sub(r'np\.float64\(([^)]*)\)',r'\1',m[2]))]
v=[q for q in A if len(q)>11];n=[q for q in v if q[4]>.5];e=[q for q in v if q[11]<.9]
print('salles',len(v),'nues avant',sum(q[3]>.5 for q in v),'apres',len(n),'| 5 m2 et plus :',sum(q[2]>5 for q in v),'nues avant',sum(q[3]>.5 and q[2]>5 for q in v),'apres',sum(q[2]>5 for q in n),'| passage < .9 m',len(e),'| choses posees',sum(q[5] for q in v),'au mur',sum(q[6] for q in v),'| meubles otes',sum(q[12] for q in v))
print('encore nues',[(q[0],q[1],q[2],q[4],q[5]) for q in sorted(n,key=lambda q:-q[4])][:8]);print('etroites',[(q[0],q[1],q[2],q[11],q[8:11]) for q in e][:16])
print('RATE',re.findall(r'^RATE.*(?:\n.*){0,3}',T,re.M)[:3])
