"""plan_rp29.py : plan_rp.py dans la forme que lisent lieu_rp.py, verifie_rp.py et pose1.py (recopie du lac)"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/reperes/'
import plan_rp as P9
from plan_rp import W,L,O,TOUR,NOM,SC
_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=()
sys.path.insert(0,S+'equipes/aerodrome/pylib');import shapely as _sh
_l=lambda R:_sh.LineString([p[:2] for p in R]);PAV=_sh.union_all([_l(R).buffer({'aq':.9,'ob':1.25,'ci':1.9}[SC]) for R in P9.CHEMINS])
if SC=='aq': PAV=_sh.union_all([PAV,_sh.box(52.5,-1.5,74,1.5)]);CLOS=[_sh.box(44,-6,76,6)]
elif SC=='ob': PAV=_sh.union_all([PAV,_sh.Point(0,0).buffer(9.6).difference(_sh.Point(0,0).buffer(6.2))]);CLOS=[_sh.Point(0,0).buffer(13.4)]
else: PAV=_sh.union_all([PAV,*[_sh.box(u-7.4,s0,u-1.2,s1) for u in P9.RANGS for s0,s1 in((-21.5,0.),(4.,21.5))]]);CLOS=[_sh.box(-37,-26,37.5,26)]
_B=[_sh.Polygon(contour_b(n)) for n in BAT]
_CO=[tuple(round(c,2) for c in q) for q in list(_sh.union_all([*[b.buffer(5) for b in _B],PAV.buffer(2.5),*CLOS]).buffer(4).buffer(-3).simplify(.6).exterior.coords)[:-1]]
def contour_l(G=None): return list(_CO)
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(rp_kit='reperes',cm_kit='place_cm',tv_kit='transport',ml_kit_meubles='manoir',ca_kit='campagne');BOX={}
for k,e in KITS_.items():
    f=S+'equipes/%s/pret/%s.json'%(e,k)
    if os.path.exists(f):
        for n,a in json.load(open(f))['assets'].items(): P=a['parts']['near'];BOX[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0),k)
OBJ=list(P9.OBJ);HAUTS={q[0]:(float(max(-BOX[q[0]][0][0],BOX[q[0]][1][0])),float(max(-BOX[q[0]][0][1],BOX[q[0]][1][1]))) for q in OBJ if q[0] in BOX};HZ,CREUX,ENTRE={},{},{};KITS_={k:e for k,e in KITS_.items() if k=='rp_kit' and SC=='ci' or any(BOX[q[0]][2]==k for q in OBJ if q[0] in BOX)}
def cloture(): return []
CL=[]
_R=_sh.union_all([PAV.buffer(1.2),*[b.buffer(2.5) for b in _B],*CLOS]);_sh.prepare(_R)
def clos(u,v): return bool(_R.contains(_sh.Point(float(u),float(v))))
