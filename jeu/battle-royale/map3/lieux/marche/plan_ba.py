"""plan_ba.py : BONNE-AFFAIRE, le marche couvert (29 dec.). Repere (u, v) du lieu : la halle montre son pignon a l'ouest (u negatif, cote du soleil) ; la route passe au sud (v = -41). z = 0 : la rue, le pave est a +5 cm.
Trois couleurs : vert bouteille, brique, creme (toiles rouge et creme). Reperes de loin : le lanterneau et l'horloge de la halle, la tourelle du cafe. 3 batiments, une place, un seul sol."""
import json,math,os
import numpy as np
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=="BONNE-AFFAIRE")
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=6.05;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
DK=.05;VA=-6.                                                    # dessus du pave ; axe de la place, de la fontaine et de la halle
BAT=dict(halle=dict(u=25.,v=VA,a=0,z=0.,P=rc(-17.,17.,-10.,10.)),
 cafe=dict(u=3.,v=-26.,a=0,z=0.,P=rc(-6.,6.,-5.5,5.5)),
 boucherie=dict(u=1.5,v=13.5,a=0,z=0.,P=rc(-4.5,4.5,-4.5,4.5)))
_r=os.path.dirname(os.path.abspath(__file__))+'/route.json';ZR=json.load(open(_r)) if os.path.exists(_r) else [[-26.,14.],[0.,0.]]
def pente(u,v):
    """the street goes from the kerb down to the real road, then dives just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return np.interp(u,*ZR)*c((-33.2-v)/4.6)-.25*c((-37.6-v)/1.6)
MURETS=[(-20.,-19.5,-33.,-10.),(-20.,-19.5,-2.,22.),(-19.5,-9.,21.5,22.)]
def surfaces(sh,AF):
    da=sh.union_all([sh.box(-20.,-33.,12.5,22.),sh.box(12.,-20.5,46.,8.5)]);ru=sh.Polygon([(-20.,-33.),(-25.,-38.9),(13.,-38.9),(10.,-33.)]);v=sh.Polygon()
    pos=lambda n:AF.translate(sh.Polygon(BAT[n]['P']),BAT[n]['u'],BAT[n]['v']);return dict(bat=sh.union_all([pos(n) for n in BAT]),ru=ru,da=da,bk=v,al=v,sp=v,bord=v)
FON=(-6.,VA);ARBRE=dict(bouleau='arbre_bouleau');ARBRES=[(-15.5,VA+k,'bouleau') for k in(-17.,-7.5,7.5,17.)]
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_)
_a('halle',[('ba_etal_'+k,6.2*(i-2),2.75,DK,0) for i,k in enumerate(('fruit','pain','fleur','poisson','broc'))]+[('ba_etal_'+k,6.2*(i-2),-2.75,DK,180) for i,k in enumerate(('fleur','broc','poisson','fruit','pain'))]+[('ba_caisses',x,-9.25,3.53,0) for x in(-4.9,4.9)])
for x,y in((-4.2,3.2),(-4.2,-3.2),(-1.3,-3.9),(1.3,-3.9)): _a('cafe',[('ba_gueridon',x,y,.06,0),('ml_mb_chaise',x,y+.66,.06,0),('ml_mb_chaise',x,y-.66,.06,180)])
_a('cafe',[('cm_terrasse',-8.4,y,DK,0) for y in(-3.6,3.6)])
DEHORS=[('ba_fontaine',*FON,DK,0)]+[('ba_grille',u,v,DK,0) for u,v,_ in ARBRES]+[('cm_banc',FON[0],VA+7.2,DK,0),('cm_banc',FON[0],VA-7.2,DK,180),('cm_banc',-15.5,VA+12.2,DK,90),('cm_banc',-15.5,VA-12.2,DK,90)]
DEHORS+=[('cm_lampe',u,v,DK,a) for u,v,a in((-15.5,VA-3.2,-90),(-15.5,VA+3.2,-90),(6.6,VA-12.4,-90),(6.6,VA+12.4,-90))]
DEHORS+=[(n,u,-35.1,round(float(pente(u,-35.1)),3),0) for n,u in(('fourgon',-6.),('vt_camionnette2',2.))]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z+BAT[b]['z'],(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
