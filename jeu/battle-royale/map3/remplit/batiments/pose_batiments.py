"""pose_batiments.py : pose(X) applique poses.json (cuit par tout.sh). Deja controle au bake ; ici on revoit seulement ce qui a change depuis : batiment bouge ou otee, objet neuf d'une autre equipe a cote."""
import json,os,math,numpy as np
from scipy.spatial import cKDTree
ICI=os.path.dirname(os.path.abspath(__file__))+'/';MAX=4200;ORDRE='tbsp'       # toits, balcons, seuils, pieces
def pose(X):
    I=X.C['inst'];con={(n,*p) for n,l in json.load(open(ICI+'connus.json')).items() for p in l}
    N=[(q[0],q[1],q[2],min(X.rayon(n),12.)) for n,l in I.items() for q in l if q[2]>-100 and (n,round(q[0],1),round(q[1],1)) not in con];T=cKDTree(np.array([a[:2] for a in N])) if N else None
    tas={k:[] for k in ORDRE};perdus=0;f=ICI+'a_sauter.json';non={tuple(p) for p in json.load(open(f))} if os.path.exists(f) else set()      # releves par controle.py (flottants)
    for (n,bx,by,bz),L in json.load(open(ICI+'poses.json')):
        if not any(abs(q[0]-bx)<.02 and abs(q[1]-by)<.02 and abs(q[2]-bz)<.02 for q in I.get(n,[])): perdus+=1;continue
        for g,o in L:
            if not any((m[0].split('@')[0],round(m[1],1),round(m[2],1)) in non for m in o): tas[g[0]].append((int(g[1:] or 0),o))
    p=tas['p'];tas['p']=sorted((p[int(k)] for k in np.random.default_rng(7).permutation(len(p))),key=lambda a:a[0]);nb=0;gene=0      # si le budget manque : chaque piece garde d'abord son ensemble principal
    for g in ORDRE:
        for _,o in tas[g]:
            if nb+len(o)>MAX: continue
            o=[(*(m[0].split('@')+['1'])[:2],*m[1:]) for m in o]
            if any(m[0] not in X.DI and m[0] not in I for m in o): X.refus.append(('batiments',o[0][0],'modele absent'));continue
            if T and any(math.hypot(N[k][0]-m[2],N[k][1]-m[3])<N[k][3]+X.rayon(m[0])*float(m[1])+.15 and abs(N[k][2]-m[4])<2.5 for m in o for k in T.query_ball_point(m[2:4],14)): gene+=1;continue
            for n,e,x,y,z,t in o: X.met(n,x,y,t,0,float(e),True,z)
            nb+=len(o)
    print('batiments :',nb,'objets,',perdus,'batiments partis,',gene,'lots genes par du neuf')
