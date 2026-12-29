"""plan_gt29.py : plan_gt.py dans la forme que lisent lieu_gt.py, verifie_gt.py et pose.py"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/remplit/geantes/'
import plan_gt as P9
from plan_gt import W,L,O,TOUR,pente
NOM="LES GÉANTES";_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=()
def contour_l(G=None): return [(12.+33.*math.cos(k*math.pi/18),36.*math.sin(k*math.pi/18)) for k in range(36)]      # lieu neuf : son contour est a nous
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(ml_kit_meubles='manoir',cm_kit='place_cm',tv_kit='transport',mo_kit='mobilier',ca_kit='campagne');BOX={}
for k,e in KITS_.items():
    f=S+'equipes/%s/pret/%s.json'%(e,k)
    if os.path.exists(f):
        for n,a in json.load(open(f))['assets'].items(): P=a['parts']['near'];BOX[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0),k)
OBJ=P9.objets();HAUTS={q[0]:(float(max(-BOX[q[0]][0][0],BOX[q[0]][1][0])),float(max(-BOX[q[0]][0][1],BOX[q[0]][1][1]))) for q in OBJ if q[0] in BOX};HZ,CREUX,ENTRE={},{},{}
def cloture(): return []
CL=[]
try:
    sys.path.insert(0,S+'equipes/aerodrome/pylib');import shapely as _sh
    from shapely import affinity as _af
    _Z=P9.surfaces(_sh,_af);_R=_sh.union_all([_Z['ru'],_Z['da'],_Z['bat'],_Z['bord']]).buffer(2.6);_sh.prepare(_R)
except ImportError: sys.path.pop(0)       # la visionneuse se lance avec un autre python, elle n'a pas besoin de ces formes
def clos(u,v): return bool(_R.contains(_sh.Point(float(u),float(v))))
