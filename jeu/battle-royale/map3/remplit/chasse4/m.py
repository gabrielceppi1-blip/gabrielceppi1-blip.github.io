import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions')
from lire import *
R=json.load(open(ICI+'cols.json'));RT=json.load(open(ICI+'retailles.json'));AJ=json.load(open(ICI+'ajouts.json'))
J=json.load(open('../chasse3/marche_p1.json'));from scipy.spatial import cKDTree;import collections as c
i,e=c.Counter(),c.Counter();[(i.update({r[1]:r[0]}),e.update({r[1]:1})) for r in J['invisibles']]
for n,k in i.most_common(42):
    if n not in KIT: print(n,k);continue
    a=KIT[n][1]['assets'][n];v=vis(n)[0];cl=col(n)
    d=[]
    for q in (a["parts"] if len(v)<20000 and not n.startswith("entrepot") else []):
        T=vis(n,(q,))[0]
        if len(v) and len(T): d.append((q,round(float((cKDTree(seme(v,.1)[0]).query(seme(T,.1)[0])[0]>.15).mean()),2),round(float((cKDTree(seme(T,.1)[0]).query(seme(v,.1)[0])[0]>.15).mean()),2)))
    print(n,k,e[n],'x%d'%len(INST.get(n,[])),'dessin',len(v),'solide',len(cl),'lod',{q:sum(p['i']//3 for p in P) for q,P in a['parts'].items()},d,[round(x,1) for x in a.get('taille') or []],('R'+str({q:(len(w) if isinstance(w,list) else w) for q,w in R[n].items() if q!='taille'}) if n in R else ''),'RT' if n in RT else '','AJ' if n in AJ else '','MURS' if n in MURS else '')
