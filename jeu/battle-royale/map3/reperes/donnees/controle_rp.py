"""controle_rp.py : apres tout_rp.sh : lignes de flotte a nous, bots en un seul groupe, images, triangles, poids"""
import json,re,glob,os,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/';P=D+'essai/etat/pret/';G=json.load(open(P+'m2_jeu.json'));C=json.load(open(P+'m2_carte.json'))
b=G['bots'];n=len(b['points']);pa=list(range(n))
def tr(i):
    while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
    return i
for x,y in b['liens']: pa[tr(x)]=tr(y)
r=np.array([tr(i) for i in range(n)]);g=np.bincount(r);gm=g.argmax()
for nom,x,y,ra in(('aqueduc',-140,-496,72),('observatoire',456,414,40),('cinema',330,-540,45)):
    k=[i for i,q in enumerate(b['points']) if math.hypot(q[0]-x,q[1]-y)<ra];print(nom,'bots',len(k),'dans le grand groupe',sum(r[i]==gm for i in k),'| coffres',[q[:3] for q in C['coffres'] if math.hypot(q[0]-x,q[1]-y)<ra],'| noms',[q[0] for q in G['noms'] if math.hypot(q[1]-x,q[2]-y)<ra],'| objets autour',{n_:sum(math.hypot(q[0]-x,q[1]-y)<ra for q in L) for n_,L in C['inst'].items() if any(math.hypot(q[0]-x,q[1]-y)<ra for q in L) and not n_.startswith(('arbre','sapin','buisson','rocher','entrepot_rp','souche'))})
for f in('data/fichiers.json',):
    F={q[0] for q in json.load(open(D+'essai/etat/'+f))};need=set()
    for q in glob.glob(D+'pret/*.json'):
        j=json.load(open(q));need|={v for m in {p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L} for v in(j['mats'][m].get(c) for c in('couleur','relief','rugosite_metal')) if v}
    print('images',len(need),'absentes de la liste',sorted(need-F),'introuvables',[q for q in need if not os.path.exists(P+q)])
T={}
for q in glob.glob(D+'pret/*.json'): T.update({n_:{l:sum(p['i'] for p in a['parts'][l])//3 for l in('near','moyen','far')} for n_,a in json.load(open(q))['assets'].items()})
print('triangles batis',{l:sum(v[l] for v in T.values()) for l in('near','moyen','far')},'poids pret Mo',round(sum(os.path.getsize(q) for q in glob.glob(D+'pret/*'))/1e6,2));LJ=json.load(open(P+'m2_loin.json'));print('formes de loin',[q for q in LJ if '_rp_' in q])
