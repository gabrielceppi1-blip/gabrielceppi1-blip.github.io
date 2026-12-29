"""plan_lc29.py : plan_lc.py dans la forme que lisent lieu_lc.py, verifie_lc.py et pose.py"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/lac/'
import plan_lc as P9
from plan_lc import W,L,O,TOUR
NOM="LE LAC";_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=()
sys.path.insert(0,S+'equipes/aerodrome/pylib');import shapely as _sh
LAC=_sh.Polygon(P9.RIVE);ILE=_sh.Polygon(P9.ILE);_r=lambda n,x0,x1,y0,y1:_sh.box(BAT[n]['u']+x0,BAT[n]['v']+y0,BAT[n]['u']+x1,BAT[n]['v']+y1)
CHEMIN=_sh.LinearRing(_sh.Polygon(_sh.union_all([LAC.buffer(5.5),_r('hangar',5,8.4,-5,5)]).buffer(5).buffer(-5).exterior).simplify(.15).exterior.coords);_ci=_sh.LineString([(-7.5,5.5),(-3.5,4.4),(6.8,4.4),(14,4.2),(20.5,3.)]);RAMPE=_sh.union_all([_sh.LineString([p[:2] for p in R]) for R in P9.RAMPES]+[_ci,_sh.LineString([(14.2,4.4),(14.4,9.5),(13.4,10.2)])])
PAV=_sh.union_all([CHEMIN.buffer(.9),RAMPE.buffer(.9)]);_g=math.radians(P9.AP)
BOUTS=[(-68.8,5.5,P9.DP_,1.6),(-7.2,5.5,P9.DP_,1.3),(-6.6-10.6*math.cos(_g),-50-10.6*math.sin(_g),1.,1.5),(-6.6+10.6*math.cos(_g),-50+10.6*math.sin(_g),1.,1.5),(19.6,3.,P9.DK,1.3)]
_CO=[tuple(round(c,2) for c in q) for q in list(_sh.union_all([LAC.buffer(13.),_r('hangar',-8,13,-8,8),*[_sh.LineString([p[:2] for p in R]).buffer(3.) for R in P9.RAMPES]]).buffer(3).buffer(-3).simplify(.6).exterior.coords)[:-1]]
def contour_l(G): return list(_CO)
def bord(u,v,k,g):
    """the place of the bank nearest to (u, v), k metres outside the outline g"""
    e=g.exterior;s=e.project(_sh.Point(u,v));p,q=e.interpolate(s),e.interpolate((s+.4)%e.length);t=np.array([q.x-p.x,q.y-p.y])/max(math.dist((p.x,p.y),(q.x,q.y)),1e-6);n=np.array([t[1],-t[0]]);n=n if e.is_ccw else -n;return round(float(p.x+n[0]*k),2),round(float(p.y+n[1]*k),2)
def roseaux():
    """tufts along the north-west bank, feet in a hand of water"""
    o=[];R_=np.random.default_rng(5);E_=LAC.exterior;s0=E_.project(_sh.Point(-46,35.5));s1=E_.project(_sh.Point(-61.6,7.5+4))
    for s in np.linspace(s0,s1,17): p,q=E_.interpolate(s),E_.interpolate(s+.5);t=np.array([q.x-p.x,q.y-p.y]);n=np.array([-t[1],t[0]])/np.hypot(*t);k=R_.uniform(-.1,1.7);o.append((p.x+n[0]*k,p.y+n[1]*k))
    for s in np.linspace(E_.project(_sh.Point(-20,48.5)),E_.project(_sh.Point(-30,45.)),6): p,q=E_.interpolate(s),E_.interpolate(s+.5);t=np.array([q.x-p.x,q.y-p.y]);n=np.array([-t[1],t[0]])/np.hypot(*t);k=R_.uniform(0.,1.4);o.append((p.x+n[0]*k,p.y+n[1]*k))
    return o
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(lc_kit='lac',cm_kit='place_cm');BOX={}
for k,e in KITS_.items():
    f=S+'equipes/%s/pret/%s.json'%(e,k)
    if os.path.exists(f):
        for n,a in json.load(open(f))['assets'].items(): P=a['parts']['near'];BOX[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0),k)
OBJ=P9.objets();HAUTS={q[0]:(float(max(-BOX[q[0]][0][0],BOX[q[0]][1][0])),float(max(-BOX[q[0]][0][1],BOX[q[0]][1][1]))) for q in OBJ if q[0] in BOX};HZ,CREUX,ENTRE={},{},{}
def cloture(): return []
CL=[]
_R=_sh.union_all([PAV.buffer(1.4),LAC.buffer(1.5).difference(ILE.buffer(-1.)),*[_sh.Polygon(contour_b(n)).buffer(2.5) for n in BAT]]);_sh.prepare(_R)
def clos(u,v): return bool(_R.contains(_sh.Point(float(u),float(v))))
