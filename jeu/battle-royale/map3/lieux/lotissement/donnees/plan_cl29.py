"""plan_cl29.py : plan_cl.py dans la forme que lisent lieu_cl.py, verifie_cl.py et pose.py"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/lotissement/'
import plan_cl as P9
from plan_cl import W,L,O,TOUR,pente
NOM="CLAIR-ALLÉE";_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=()
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(cl_kit='lotissement',sf_meubles='hopital',ml_kit_meubles='manoir',tv_kit='transport');BOX={}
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
    _Z=P9.surfaces(_sh,_af);_R=_sh.union_all([_Z['ru'],_Z['da'],_Z['al'],_Z['bat']]).buffer(1.6).union(_Z['lot'].buffer(.8));_sh.prepare(_R)
except ImportError: sys.path.pop(0)       # la visionneuse se lance avec un autre python, elle n'a pas besoin de ces formes
def clos(u,v): return bool(_R.contains(_sh.Point(float(u),float(v))))
