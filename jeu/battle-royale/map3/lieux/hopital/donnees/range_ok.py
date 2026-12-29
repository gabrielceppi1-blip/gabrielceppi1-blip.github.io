"""range_ok.py : objets qui se touchent, qui mordent une rue, un mur ou une porte ; compte des objets et part du sol libre"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pylib')
import json,math,collections,numpy as np,shapely as sh
from shapely.geometry import Polygon,LineString,Point
from shapely import affinity
import lieu_sf as LB,plan_sf as PB
P='../../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S_=LB.lis_sol(P+'m2_sol.bin.gz',C);LB.refait(H,S_,G)
if not LB.I: LB.objets(G)
T={}
for f in('../pret/sf_kit.json','../../vertige/pret/vt_kit.json'): T.update({n:a['taille'] for n,a in json.load(open(f))['assets'].items()})
def forme(q):
    t=T.get(q[0]) or [-2.2,-.95,0,2.2,.95,1.5];return affinity.translate(affinity.rotate(Polygon([(t[0],t[1]),(t[3],t[1]),(t[3],t[4]),(t[0],t[4])]),q[4],origin=(0,0)),q[1],q[2])
PLAT=('vt_passage','vt_plaque','vt_grille');O=[q for q in LB.I if q[0] not in PLAT];F=[forme(q) for q in O];CL=[i for i,q in enumerate(O) if q[0].startswith(('sf_clos','sf_portail'))];CLS=set(CL);R=[(LineString(a).buffer(w,cap_style='flat'),i) for i,(a,w) in enumerate(PB.RUES)];B={n:Polygon(PB.contour_b(n)) for n in PB.BAT};PO=[Point(p) for p in PB._po()]
z=lambda q:q[3]
for i,q in enumerate(O):
    for j in range(i):
        if i in CLS and j in CLS: continue
        if (z(q) is None)==(z(O[j]) is None) and (z(q) is None or abs(z(q)-z(O[j]))<1.) and F[i].distance(F[j])<.3 and 'sf_places' not in(q[0],O[j][0]): print('TOUCHE',q[0],[round(v,1) for v in q[1:3]],O[j][0],[round(v,1) for v in O[j][1:3]],round(F[i].distance(F[j]),2))
    if z(q) is None:
        for r,k in R:
            a=F[i].intersection(r).area
            if a>.15 and q[0]!='vt_lampadaire' and 'portail' not in q[0]: print('RUE',k,q[0],[round(v,1) for v in q[1:3]],round(a,1),'m2')
        for n,b in B.items():
            if F[i].distance(b)<.12: print('MUR',n,q[0],[round(v,1) for v in q[1:3]])
        d=min(F[i].distance(p) for p in PO)
        if d<1.15 and q[0]!='vt_passage': print('PORTE',q[0],[round(v,1) for v in q[1:3]],round(d,2))
N=collections.Counter(q[0] for q in O);print('objets',sum(v for k,v in N.items() if k!='vt_lampadaire' and not k.startswith('sf_clos')),'travees de mur bas',sum(v for k,v in N.items() if k.startswith('sf_clos')),'lampadaires',N['vt_lampadaire'],'arbres',len(LB.ARB),'buissons',len(LB.BUI));print(dict(N));[print('ROUTE',O[i][0],[round(float(v),1) for v in O[i][1:3]],round(float(LB.droutes(G,*PB.W(np.array(O[i][1]),np.array(O[i][2])))),1)) for i in CL if float(LB.droutes(G,*PB.W(np.array(O[i][1]),np.array(O[i][2]))))<5.]
u,v=np.meshgrid(np.arange(-80,96,1.),np.arange(-62,76,1.));m=PB.coeur(G,u,v);pb=sh.points(u,v);bt=sh.contains(sh.union_all(list(B.values())),pb);ob=sh.contains(sh.union_all([f for f,q in zip(F,O) if z(q) is None]),pb);print('sol libre hors batiments : %.0f %%'%(100*(m&~bt&~ob).sum()/(m&~bt).sum()))
