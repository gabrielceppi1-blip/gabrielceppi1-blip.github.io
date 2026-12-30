"""coins.py marche.json : pour chaque point sans sortie ou sous le vide, l'objet qui l'entoure (nom, distance au centre, haut du point dans l'objet)"""
from marche import *;import collections
J=json.load(open(sys.argv[1]));I=[(n,q,rayon(n)) for n in INST if n in KIT and not NATUR.match(n) for q in INST[n]];X=np.array([q[:2] for _,q,_ in I]);R=np.array([r*(q[4] if len(q)>4 and q[4] else 1) for _,q,r in I]);H=np.load(E+'serre/sol_neuf.npz')['H']
for k in('sans_sortie','vide'):
    G=collections.defaultdict(list)
    for p in J[k]:
        d=np.hypot(*(X-p[:2]).T);w=np.where(d<R)[0];z=p[2] if len(p)>2 else 0;o=[]
        for i in w:
            n,q,_=I[i];t=KIT[n][1]['assets'][n].get('taille') or [-99]*3+[99]*3;l,_=local(np.array([[p[0],p[1],z]]),q);l=l[0]
            if t[0]-.3<=l[0]<=t[3]+.3 and t[1]-.3<=l[1]<=t[4]+.3 and t[2]-1<=l[2]<=t[5]+1: o.append((R[i],n,[round(float(v),1) for v in l]))
        o.sort(key=lambda t:t[0]);G[o[0][1] if o else 'rien'].append((o[0][2] if o else [round(v,1) for v in p[:3]],round(z-float(H[int(1280-p[1]),int(p[0]+1280)]),1)))
    print(k,len(J[k]));[print(' ',n,len(v),v[:4]) for n,v in sorted(G.items(),key=lambda t:-len(t[1]))[:45]]
