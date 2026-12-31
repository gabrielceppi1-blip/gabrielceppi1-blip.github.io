"""Qui se sert de quoi, sur le site exact (commit.txt) : modèles, matières, images. Écrit g.pkl."""
from base import *
import collections,re,os,subprocess,pickle
K=D+'code/';TAB={'collision_formes.js','coffres_places.js','charge_liste.js','_plans.js'};J_={}
def monde(E=E,lire=lire):
    fs=['batiments','objets','lieux','village','rues0','rues1','rues2','rues3','train','armes','armes2','soins','machines']+sorted(n[:-5] for n in E if re.match(r'^plus_(?!esc_)\w+\.json$',n))
    A={};DE={};MATS={};dbl=[]
    for n in fs:
        X=json.loads(lire(n+'.json'))
        if n=='plus_armes_b_cz': X={**X,'assets':{re.sub('^cz','evo',k):v for k,v in X['assets'].items()}}
        for k,a in X['assets'].items():
            if k in A: dbl.append((k,DE[k],n))
            A[k]=a;DE[k]=n
        MATS.update(X['mats'])
    m=json.loads(lire('m2_modeles.json'))
    for n,X in m['paquets'].items():
        for k,a in X['assets'].items():
            if k in A: dbl.append((k,DE[k],n))
            A[k]=a;DE[k]=n
    MATS.update(m['mats']);return A,DE,MATS,dbl
def plans(A,E,out,lire=lire):
    js={n:json.loads(lire(n)) for n in E if re.match(r'^plus_esc_\w+\.json$',n)}
    if 'portes_2.json' in E: js['portes_2.json']=json.loads(lire('portes_2.json'))
    json.dump({'J':js,'A':A,'F':list(E)},open(out+'.in','w'));subprocess.run(['node',D+'plans.cjs',out+'.in',out],check=True);os.unlink(out+'.in');return json.load(open(out))
def mots(o,S):
    if isinstance(o,str): S.add(o)
    elif isinstance(o,dict):
        for k,v in o.items(): S.add(k);mots(v,S)
    elif isinstance(o,list):
        for v in o: mots(v,S)
SRC={q:open(K+q).read() for q in sorted(os.listdir(K)) if q not in TAB}
if __name__=='__main__':
    A,DE,M,dbl=monde();print('modèles',len(A),'matières',len(M),'noms refaits ailleurs',len(dbl))
    r=plans(A,E,D+'plans_avant.json') if any(n.startswith('plus_esc_') for n in E) else {'R':{},'w':[]};U=collections.defaultdict(set);print('petites maps',len(r['R']),'erreurs',[(k,v['err'][:120]) for k,v in r['R'].items() if 'err' in v],'avert',r['w'][:3])
    for k,v in r['R'].items():
        for n in v.get('inst',{}): U[n].add('carte:'+k)
    lits=collections.defaultdict(set)
    for q,t in SRC.items():
        for m in re.finditer(r"""(['"`])((?:(?!\1)[^\\\n]){1,4000})\1""",t):
            for w in re.split(r'[ ,|;:]+',m[2])+[m[2]]: lits[w].add(q)
        for m in re.finditer(r'(?<![\w$])([A-Za-z_]\w{1,})(?![\w$])',t): lits['id:'+m[1]].add(q)
    JS={}
    for n in E:
        if n.endswith('.json') and not re.match(r'(m2_modeles|batiments|objets|lieux|village|rues\d|train|armes2?|soins|machines|plus_(?!esc_)\w+)\.json',n):
            X=set();mots(json.loads(lire(n)),X);JS[n]=X
    for n in A:
        if n in lits: U[n]|={'code:'+q for q in lits[n]}
        if 'id:'+n in lits: U[n]|={'cle:'+q for q in lits['id:'+n]}
        for q,X in JS.items():
            if n in X: U[n].add('json:'+q)
    pickle.dump((A,DE,M,dbl,{k:v for k,v in U.items() if v},JS),open(D+'g.pkl','wb'))
    morts=[n for n in A if not U.get(n)];print('sans aucun appel',len(morts))
    print(sorted(JS))
