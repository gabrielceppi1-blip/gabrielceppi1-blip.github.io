"""plan_er29.py : plan_er.py dans la forme que lisent lieu_er.py, verifie_er.py et pose.py"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/ecole/'
import plan_er as P9
from plan_er import W,L,O,TOUR,pente
NOM='DERNIER-RANG';_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=('internat','gardien')
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(er_kit='ecole',ml_kit_meubles='manoir',sf_meubles='hopital',tv_kit='transport');BOX={}
for k,e in KITS_.items():
    f=S+'equipes/%s/pret/%s.json'%(e,k)
    if os.path.exists(f):
        for n,a in json.load(open(f))['assets'].items(): P=a['parts']['near'];BOX[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0),k)
OBJ=P9.objets();HAUTS={q[0]:(float(max(-BOX[q[0]][0][0],BOX[q[0]][1][0])),float(max(-BOX[q[0]][0][1],BOX[q[0]][1][1]))) for q in OBJ if q[0] in BOX};HZ,CREUX,ENTRE={},{},{}
def cloture(): return []
GR=P9.GRILLE;CL=[((GR[0],GR[2]),(GR[1],GR[2])),((GR[1],GR[2]),P9.COIN_NE[0]),P9.COIN_NE,(P9.COIN_NE[1],P9.COIN_NO[0]),P9.COIN_NO,(P9.COIN_NO[1],(GR[0],GR[2]))]
def clos(u,v): return (GR[0]-1<u<GR[1]+1 and GR[2]-1.5<v<GR[3]+1) or (37<u<87 and -63<v<2) or (5<u<34 and -63<v<-40)
