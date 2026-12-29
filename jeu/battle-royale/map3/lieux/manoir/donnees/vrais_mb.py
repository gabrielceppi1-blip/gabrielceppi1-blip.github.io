"""vrais_mb.py : les vrais meubles (pret/ml_kit_meubles) prennent la place des notres. Chaque meuble devient un objet pose a part (liste MEUB, ecrite dans le json du batiment, posee par lieu_ml.poses) ; sa collision reste dans le batiment. Un modele absent : l'ancien meuble revient tout seul."""
import json,os
import lib_ml as _lib
from lib_ml import *
_f=D+'pret/ml_kit_meubles.json';TA_={n[6:]:a['taille'] for n,a in json.load(open(_f))['assets'].items()} if os.path.exists(_f) else {}
import math,random
for _q in os.environ.get('SANS','').split(','): TA_.pop(_q,None)      # SANS=malle,drap : l'ancien meuble revient
MEUB=[];_lib.ANC_=ANC_={n:getattr(_lib,n) for n in('tonneaux','drap','fauteuil','chaise2','table2','biblio','lit2','armoire2','piano','horloge','globe','malle','baignoire')}
def mb(B,n,r,a,y=None,x=0.,v=0.):
    """n at the frame r; y: where its back must stand (None = centred at v)"""
    if B.pres: p=r.p(x,v if y is None else y-TA_[n][4],0);MEUB.append(['ml_mb_'+n,*(round(float(k),3) for k in p),round(a%360,2)])
def pris(*N): return next((n for n in N if n in TA_),None)
def fauteuil(B,x,y,z,a,t,L=.8):
    n=(pris(*(('canape','canape_b','chester') if t==ROUGE else ('canape_b','chester','canape') if t in(BLEU,CIELP) else ('chester','canape_b','canape'))) if L>1 else pris(*(('voltaire','bergere') if t==ROUGE else ('club','bergere') if t in(VERT,OCRE) else ('bergere','voltaire'))))
    if not n: return ANC_['fauteuil'](B,x,y,z,a,t,L)
    r=sols(x,y,z,a);w=L/2;B.bloc(r,-w,w,-.4,.42,0,.5,"xXyYZ");B.bloc(r,-w,w,.2,.42,.5,.98,"xXyYZ");mb(B,n,r,a,.42)
def canape2(B,x,y,z,a,t): fauteuil(B,x,y,z,a,t,1.95)
def chaise2(B,x,y,z,a,t=ROUGE):
    if 'chaise' not in TA_: return ANC_['chaise2'](B,x,y,z,a,t)
    mb(B,'chaise',sols(x,y,z,a),a)
def table2(B,x,y,z,a,t=ROUGE,L=2.2,W=1.0,n=3,garnie=True):
    if L<1.9 or 'table' not in TA_: return ANC_['table2'](B,x,y,z,a,t,L,W,n,garnie)
    r=sols(x,y,z,a);T=TA_['table'];W,h=T[4]-T[1],T[5];q=random.Random(int(x*7+y*3));B.bloc(r,-1.2,1.2,-W/2+.05,W/2-.05,0,h,"xXyYZ");mb(B,'table',r,a)
    if not B.pres: return
    for i in range(3):
        u=(i+.5)*2.3/3-1.15
        for s in(-1,1):
            chaise2(B,*r.p(u+q.uniform(-.05,.05),s*(W/2+q.uniform(.10,.26)),0)[:2],z,a+(0 if s>0 else 180)+q.uniform(-10,10),t)
            if garnie: B.tour(r.p(u*.9,s*(W/2-.27),h),[(.06,0),(.125,.018),(0,.01)],PE,10,BL_)
    garnie and _lib.chandelier(B,*r.p(0,0,h+.004))
def biblio(B,x,y,z,a,L=2.4,H=3.2,g=0):
    r=sols(x,y,z,a)
    if L>=2.3 and H>=2.6 and 'grandbiblio' in TA_: T=TA_['grandbiblio'];B.bloc(r,-1.2,1.2,-.2,.2,0,min(T[5],H+.2),"xXyYZ");return mb(B,'grandbiblio',r,a,.2)
    if 'biblio_h' not in TA_: return ANC_['biblio'](B,x,y,z,a,L,H,g)
    n=max(1,int(L/.98+.12));T=TA_['biblio_h'];B.bloc(r,-n*.5,n*.5,-.2,.2,0,T[5],"xXyYZ");[mb(B,'biblio_h',r,a,.2,(i-(n-1)/2)*(T[3]-T[0]+.01)) for i in range(n)]
def lit2(B,x,y,z,a,t):
    n=pris(*(('lit_fer','lit_b','lit') if t in(JPALE,CREME) else ('lit_b','lit') if t in(BLEU,VERT) else ('lit','lit_b')))
    if not n: return ANC_['lit2'](B,x,y,z,a,t)
    r=sols(x,y,z,a);w=min(.95,(TA_[n][3]-TA_[n][0])/2);B.bloc(r,-w,w,-1.0,1.1,0,.55,"xXyYZ");B.bloc(r,-w,w,1.0,1.1,.5,1.1,"xXyYZ");mb(B,n,r,a,1.12)
def armoire2(B,x,y,z,a,t=0,L=1.4,H=2.15):
    n=pris(*(('armoire','armoire_b') if int(abs(x*3)+abs(y))%2 else ('armoire_b','armoire')))
    if not n or TA_[n][5]>H+.35: return ANC_['armoire2'](B,x,y,z,a,t,L,H)
    r=sols(x,y,z,a);B.bloc(r,-.65,.65,-.29,.29,0,min(H,TA_[n][5]),"xXyYZ");mb(B,n,r,a,.29)
def piano(B,x,y,z,a):
    if 'piano' not in TA_: return ANC_['piano'](B,x,y,z,a)
    r=sols(x,y,z,a);T=TA_['piano'];B.bloc(r,T[0]+.05,T[3]-.05,T[1]+.05,T[4]*.5,0,min(1.,T[5]),"xXyYZ");mb(B,'piano',r,a);chaise2(B,*r.p(0,T[1]-.42,0)[:2],z,a+180)
def _seul(n,x0,x1,y0,y1,h,dos=None):
    def f(B,x,y,z,a=0,*_):
        if n not in TA_: return ANC_[n](B,x,y,z,*(() if n=='globe' else (a,)))
        r=sols(x,y,z,a);B.bloc(r,x0,x1,y0,y1,0,h,"xXyYZ");mb(B,n,r,a,dos)
    return f
horloge=_seul('horloge',-.27,.27,-.18,.18,2.1,.18);globe=_seul('globe',-.28,.28,-.28,.28,.95);baignoire=_seul('baignoire',-.86,.86,-.4,.4,.6)
def malle(B,x,y,z,a,t=0):
    if 'malle' not in TA_: return ANC_['malle'](B,x,y,z,a,t)
    if any(k[0]=='ml_mb_malle' and math.hypot(k[1]-x,k[2]-y)<.3 for k in MEUB): return      # pas de malle sur une malle bombee
    r=sols(x,y,z,a);B.bloc(r,-.45,.45,-.26,.26,0,min(.6,TA_['malle'][5]),"xXyYZ");mb(B,'malle',r,a)
def billard(B,x,y,z,a):
    r=sols(x,y,z,a);T=TA_['billard'];B.bloc(r,T[0]+.05,T[3]-.05,T[1]+.05,T[4]-.05,0,min(.9,T[5]),"xXyYZ");mb(B,'billard',r,a)
def bureau2(B,x,y,z,a):
    """the writing desk: true desk and chair, our lamp and papers on it"""
    r=sols(x,y,z,a);T=TA_['bureau'];h=T[5];B.bloc(r,-.78,.78,-.33,.33,0,h,"xXyYZ");mb(B,'bureau',r,a)
    if B.pres: [B.boite(sols(*r.p(u,v,h+.002),a+g),-.11,.11,-.15,.15,0,.004,PE,"Z",BL_) for u,v,g in((-.1,-.05,8),(.14,-.03,-20),(-.45,.08,40))];B.tour(r.p(.55,.12,h),[(.08,0),(.02,.03),(.02,.3)],PE,8,OCRE);B.tour(r.p(.55,.12,h+.27),[(.16,0),(.08,.2)],TO,10,VTENDRE);B.lampes.append((*r.p(.55,0,1.2),(1.1,.9,.55),4.5,False));q=r.p(0,-.75,0);k=pris('chaisebureau','chaise');k and mb(B,k,sols(*q[:2],z,a+176),a+176)
if 'bureau' not in TA_: del bureau2
def _or(n,*a): import sys;return sys.modules['meubles_ml'].ORIG[n](*a)
def tonneaux(B,x,y,z,a,n=3):
    if 'tonneaux%d'%n not in TA_: return ANC_['tonneaux'](B,x,y,z,a,n)
    r=sols(x,y,z,a);B.bloc(r,-.5*n,.5*n,-.5,.5,0,1.,"xXyYZ");mb(B,'tonneaux%d'%n,r,a)
def drap(B,x,y,z,a,L=1.6,H=1.05):
    if 'drap' not in TA_: return ANC_['drap'](B,x,y,z,a,L,H)
    r=sols(x,y,z,a);B.bloc(r,-.8,.8,-.4,.42,0,.7,"xXyYZ");mb(B,'drap',r,a)
def casier_vin(B,x,y,z,a):
    if 'casier' not in TA_: return _or('casier_vin',B,x,y,z,a)
    r=sols(x,y,z,a);B.bloc(r,-.7,.7,-.2,.2,0,1.8,"xXyYZ");mb(B,'casier',r,a)
def cheval(B,x,y,z,a):
    if 'cheval' not in TA_: return _or('cheval',B,x,y,z,a)
    mb(B,'cheval',sols(x,y,z,a),a)
for _n,_g in list(globals().items()):
    if _n in ANC_ or _n=='canape2': setattr(_lib,_n,_g)
# seuls nos noms sortent d'ici : sans cette liste, les « tas », etc. de base26 ecrasaient ceux de meubles_ml.py
__all__=[n for n in('fauteuil canape2 chaise2 table2 biblio lit2 armoire2 piano horloge globe baignoire malle billard bureau2 tonneaux drap casier_vin cheval mb MEUB TA_ ANC_').split() if n in globals()]
