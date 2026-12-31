# lieux.py : avant (final/etat) / apres (essai) : points du reseau a 60 m de chaque lieu relies au grand morceau ; et le point le plus proche des 5 bouches du metro
import json,math,collections,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';R={}
for nom,f in(('avant',E+'final/etat/pret/m2_jeu.json'),('apres',E+'nuit/chemins/essai/pret/m2_jeu.json')):
    J=json.load(open(f));B=J['bots'];Q=np.array([p[:3] for p in B['points']]);L=np.array(B['liens']);l=cc(coo_matrix((np.ones(len(L)),(L[:,0],L[:,1])),shape=(len(Q),)*2))[1];g=np.bincount(l).argmax()
    for q in J['quartiers']+J['petits']:
        w=np.hypot(Q[:,0]-q['centre'][0],Q[:,1]-q['centre'][1])<60;R.setdefault(q['nom'],[]).append((int(w.sum()),round(float((l[w]==g).mean()),2) if w.any() else 0))
    print(nom,'bouches',[(round(float(np.hypot(Q[:,0]-x,Q[:,1]-y)[l==g].min()),1)) for x,y in((27.9,195.6),(96.6,179.1),(-55.9,247.4),(-45.7,285.3),(-17,257.5))])
print(len(R),'lieux ; moins de points relies apres :',{k:v for k,v in R.items() if v[1][0]*v[1][1]<v[0][0]*v[0][1]*.97})
