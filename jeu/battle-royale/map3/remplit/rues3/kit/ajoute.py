"""ajoute.py <pret> <data> : ajoute le kit r3_kit (grands panneaux r3_*) a une map posee : fichiers, m2_paquets.json, data/fichiers.json. Ne pose rien. Relancable."""
import sys,os,json,shutil
D=os.path.dirname(os.path.abspath(__file__))+'/pret/';P=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else ''
L=lambda f:json.load(open(f,encoding='utf8'))
def E(o,f): json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
K=L(D+'r3_kit.json')['assets'];Q={k:v for k,v in L(P+'m2_paquets.json').items() if v!=['r3_kit']};pris=[k for k in K if k in Q];assert not pris,('nom deja pris par un autre kit',pris)
Q.update({n:['r3_kit'] for n in K});E(Q,P+'m2_paquets.json');F=sorted(f for f in os.listdir(D) if f.startswith('r3_'))
for f in os.listdir(P):
    if f.startswith('r3_') and f not in F: os.remove(P+f)
[shutil.copyfile(D+f,P+f) for f in F];j=DA+'fichiers.json'
if DA and os.path.exists(j): E([q for q in L(j) if not q[0].startswith('r3_')]+[[f,os.path.abspath(P+f),os.path.getsize(P+f)] for f in F if f.endswith('.webp')],j)
print('r3_kit :',len(K),'objets,',len(F),'fichiers, fichiers.json',bool(DA and os.path.exists(j)))
