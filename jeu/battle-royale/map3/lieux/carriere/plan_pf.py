"""plan_pf.py : PIERRE-FENDUE, la carriere (29 dec.). Repere (u, v) du lieu, soleil venant de u negatif et v positif. z = 0 : la cour ; le fond de la carriere est a -2 m.
Trois couleurs : pierre grise, bois brun, tole vert passe. Reperes de loin : le front de taille en demi-cercle, la tour du concasseur et ses quatre horloges.
Carriere en coordonnees polaires autour de CQ : theta = 0 vers le fond (sud-est), negatif a l'ouest, positif a l'est ; ouverte vers le nord-ouest. Rampes : gradin 1 a l'ouest, gradin 2 a l'est, haut a l'ouest (zigzag)."""
import json,math,os
import numpy as np
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=="PIERRE-FENDUE")
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=41.75;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
DK=.04;CQ=(6.,-40.);PHI=-55.;R1,R2,R3=17.,22.5,28.;_bk=(math.cos(math.radians(PHI)),math.sin(math.radians(PHI)));_pt=(-_bk[1],_bk[0]);s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def pol(r,th): g=math.radians(PHI+th);return CQ[0]+r*math.cos(g),CQ[1]+r*math.sin(g)
def rt(u,v): u=np.asarray(u,float)-CQ[0];v=np.asarray(v,float)-CQ[1];return np.hypot(u,v),(np.degrees(np.arctan2(v,u))-PHI+180)%360-180
z1=lambda th:np.interp(th,[-112,-62,90,125],[0,2,2,0]);z2=lambda th:np.interp(th,[-150,-95,44,90,125],[0,6,6,2,0]);z3=lambda th:np.interp(th,[-150,-95,-52,98,140],[0,6,10,10,0])
BASSIN=(CQ[0]+6*_bk[0],CQ[1]+6*_bk[1],6.2,4.4);ZE=-2.27                      # centre, demi-axes ; niveau de l'eau
def pente(u,v):
    """height of the gravel: flat yard, gentle way down into the quarry, shore of the pool"""
    x=np.asarray(u,float)-CQ[0];y=np.asarray(v,float)-CQ[1];t=x*_bk[0]+y*_bk[1];p=x*_pt[0]+y*_pt[1];e=np.hypot(p/BASSIN[2],(t-6)/BASSIN[3]);r=np.hypot(x,y);return -2*s01((t+8)/14.)*(r<34)-.72*s01((1.12-e)/.62)
_arc=lambda r,a,b_,n=24:[pol(r,t) for t in np.linspace(a,b_,n)]
BAT=dict(tour=dict(u=-30.,v=-20.,a=25,z=0.,P=rc(-4.,4.,-4.,4.)),
 bureau=dict(u=-2.,v=16.,a=-55,z=0.,P=[(-4.75,-3.75),(4.75,-3.75),(4.75,-3.4),(11.25,-3.4),(11.25,2.6),(4.75,2.6),(4.75,3.75),(-4.75,3.75)]),
 carriere=dict(u=0.,v=0.,a=0,z=0.,P=_arc(R1+.3,125,-112,40)[::1]+_arc(R3+4.2,-112,125,40)))
COUR=[(-24,-32.5),(-13,-36),(4,-14),(9,-6),(16,2.5),(24,6.6),(32,9.2),(38.5,9.4),(38.5,17),(31,16.4),(23,14.2),(15,12.5),(10,15),(4,24),(-6,25),(-13,17),(-30,16),(-44,13),(-51,6),(-49,-4),(-42,-12),(-42.5,-24),(-39,-31.5),(-30,-33.5)]
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
def _doux(P,n=3):
    P=np.array(P,float)
    for _ in range(n): Q=np.roll(P,-1,0);P=np.stack([P*.75+Q*.25,P*.25+Q*.75],1).reshape(-1,2)
    return P
def surfaces(sh,AF):
    pos=lambda P,n:sh.Polygon([_loc(n,*q) for q in P]);sec=lambda r,a,b_:sh.Polygon([CQ]+_arc(r,a,b_,40));P=sh.Polygon(_doux(COUR))
    da=sh.union_all([P,sh.Point(*CQ).buffer(R1+.3,quad_segs=24),sec(R2+.1,125,248),sec(R3+.1,125,210)]);v=sh.Polygon()
    return dict(bat=sh.union_all([pos(BAT[n]['P'],n).buffer(0) for n in BAT]),trous=sh.union_all([pos(rc(-4,4,-4,4),'tour'),pos(rc(-4.75,4.75,-3.75,3.75),'bureau')]),ru=v,da=da,bk=v,al=v,sp=v,bord=v)
VOIE=[(12.6,-53.2),(9.5,-53.7),(6,-53),(3,-51.2),(0,-48.2),(-3,-44.2),(-6,-40.4),(-9.5,-36.4),(-13.5,-32.4),(-18,-28.2),(-21.5,-24.),(-24.6,-20.2),(-25.4,-17.85)]
def voie(pas=.7):
    """the little railway: smooth points and headings"""
    P=np.array(VOIE,float)
    for _ in range(3): Q=np.repeat(P,2,0)[1:-1];Q=np.stack([Q[0::2]*.75+Q[1::2]*.25,Q[0::2]*.25+Q[1::2]*.75],1).reshape(-1,2);P=np.concatenate([P[:1],Q,P[-1:]])
    l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);n=int(l[-1]/pas);s=np.linspace(0,l[-1],n+1);X=np.stack([np.interp(s,l,P[:,k]) for k in(0,1)],1);T=np.gradient(X,axis=0);return X,np.degrees(np.arctan2(T[:,1],T[:,0]))
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_)
_a('bureau',[('ml_mb_bureau',-2.9,-1.3,.06,0),('ml_mb_chaisebureau',-2.9,-.2,.06,180),('ml_mb_casier',-4.2,1.6,.06,90),('ml_mb_table',2.6,-1.5,3.16,0),('ml_mb_chaise',2.6,-.6,3.16,0),('ml_mb_chaise',2.6,-2.4,3.16,180),('ml_mb_lit_fer',-3.3,-1.9,3.16,0)])
_a('tour',[('pf_tas',-1.3,27.3,DK,0)])
DEHORS=[('pf_bloc_a' if (i+j)%2 else 'pf_bloc_b',-25.+5*i,-6.5+7.5*j,DK,0) for j in(0,1) for i in range(4)]
_X,_A=voie();_w=lambda k,n:(n,float(_X[k][0]),float(_X[k][1]),round(float(pente(*_X[k]))+DK,3),round(float(_A[k]),1))
DEHORS+=[_w(9,'pf_wagonnet'),_w(len(_X)-9,'pf_wagonnet'),_w(len(_X)-14,'pf_wagonnet_vide')]
DEHORS+=[('bf_benne_verte',-29.5,10.2,DK,195),('bf_bull',-16.5,-19.5,DK,-55)]
ARBRES=[(-20.,23.5,'chene'),(16.5,21.,'chene'),(-50.,-16.,'chene'),(-41.,20.5,'erable'),(40.,3.,'chene')]+[(*pol(r_,t_),k_) for r_,t_,k_ in((39.,-42.,'chene'),(43.,-8.,'erable'),(38.5,28.,'chene'),(41.,62.,'chene'),(43.,-118.,'chene'))];ARBRE=dict(chene='arbre_chene',erable='arbre_erable')
BUIS=[('buisson_0',-36.,-31.,40,.9),('buisson_3',-20.,-37.5,120,1.),('buisson_1',13.,-3.8,10,.9),('buisson_0',22.5,3.,200,1.),('buisson_3',9.,24.5,70,.9),('buisson_0',-35.,18.5,300,1.)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z+BAT[b]['z'],(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES);MURETS=[]
