"""liste.py : croise_net.json + arbres_fils.json + portes bouchees -> a_oter.json [modele,x,y,raison]. Double au meme endroit : on garde le plus gros, on enterre l'autre s'il est de cette nuit."""
from lire import *;import re
A=[];pris=set();vol=lambda n:float(np.prod(np.array(KIT[n][1]['assets'][n]['taille'][3:])-np.array(KIT[n][1]['assets'][n]['taille'][:3])))
def ote(n,x,y,r):
    k=(n,round(x),round(y))
    L=[q for q in INST.get(n,[]) if math.hypot(q[0]-x,q[1]-y)<.25]
    if not L: print('INTROUVABLE',n,x,y);return
    if k not in pris: pris.add(k);A.append([n,round(L[0][0],2),round(L[0][1],2),r])
VOULU=re.compile(r'ca_affiche|breche|trou_|nu_parabole|depanneuse|bache_toit|voiture_montee|pr_casiers')
for ep,part,a,ax,ay,az,b,bx,by,bz,neuf in json.load(open('croise_net.json')):
    if VOULU.search(a) or VOULU.search(b): continue
    if (a,round(ax),round(ay)) in pris or (b,round(bx),round(by)) in pris: continue
    if a==b and math.dist((ax,ay),(bx,by))<.25: print('meme place exacte',a,ax,ay)
    v=(a,ax,ay) if not neuf or vol(a)<=vol(b) else (b,bx,by);o=b if v[0]==a else a;ote(*v,'dans '+o)
Tr=json.load(open('arbres_fils.json'))
for x,y,z in Tr:
    for n in INST:
        if n.startswith(('arbre','sapin')) and any(math.hypot(q[0]-x,q[1]-y)<.1 for q in INST[n]): ote(n,x,y,'dans un fil electrique')
for n,x,y in PORTES if (PORTES:=[('dt_mur_b_h',313.57,54.36),('dt_mur_p',549.21,703.99),('dt_boitier',72.69,780.0),('dt_mur_p',-88.81,13.74),('dt_mur_b_h',7.73,310.62),('tf_muret',799.02,10.1),('vt_ru_bloc',207.51,-3.73),('bo_ballots',-449.7,298.46),('bo_ballots',-435.69,291.8),('tf_palissade_tole',748.86,27.73),('cf_grille',-487.19,150.44)]) else []: ote(n,x,y,'bouche un passage')
json.dump(A,open('a_oter.json','w'),ensure_ascii=False,indent=0);import collections;print(len(A),collections.Counter(a[3].split()[0]+' '+a[0] for a in A).most_common(40))
