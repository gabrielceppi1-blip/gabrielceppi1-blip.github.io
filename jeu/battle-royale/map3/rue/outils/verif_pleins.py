"""verif_pleins.py : coffres, butin, bots et objets pris dans un immeuble plein de la rue"""
import json,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/';sys.path.insert(0,S+'donnees');A=sys.argv[1:];sys.argv=['x'];import plan_vt as P
def dedans(x,y,n,m=0.): u,v=P.L(x,y);return float(P.dpoly(np.array(u),np.array(v),P.contour_b(n)))<-m
E=S+'essai/pret/';C=json.load(open(E+'m2_carte.json'));pl=('r2','r4','r5','r7')
print('coffres dedans',[(n,q) for q in C['coffres'] for n in pl if abs(q[0]-P.O[0])<200 and dedans(q[0],q[1],n)])
print('coffres du lieu',sum(q[4]=='VERTIGE' for q in C['coffres']))
for k,L in C['inst'].items():
    if k.startswith('entrepot_vt'): continue
    for q in L:
        for n in P.RUE_B:
            if abs(q[0]-P.O[0])<200 and abs(q[1]-P.O[1])<200 and dedans(q[0],q[1],n,.1): print('objet',k,[round(v,1) for v in q[:3]],n)
print({k:type(v).__name__+str(len(v) if hasattr(v,'__len__') else '') for k,v in C.items()})
print('lampes',[[round(v,1) for v in q[:2]] for q in C['inst'].get('vt_ru_lampe',[])],len(C['inst'].get('vt_lampadaire',[])))
J=json.load(open(E+'m2_jeu.json'));print({k:type(v).__name__+str(len(v) if hasattr(v,'__len__') else '') for k,v in J.items()})
