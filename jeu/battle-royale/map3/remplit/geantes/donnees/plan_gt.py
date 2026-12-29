"""plan_gt.py : LES GEANTES, deux tres grandes tours au bout d une petite route (29 dec.). Repere (u, v) : la route 122 arrive par u negatif (cote du soleil), le parking est en u 0, les deux tours en u 25, L AINEE en v +23, LA CADETTE en v -23, 28 m entre elles.
z = 0 : l asphalte du parking ; pave a +5 cm. Trois couleurs : pierre creme, brique, vert bouteille ; un peu d or sur la couronne."""
import json,math,os
import numpy as np
O=(374.6,-93.1);TOUR=38.;ZL=20.3;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
DK=.05;H=3.24;Z=lambda k:.06+k*H;NA,NC=21,13                       # hauteur d etage (18 marches de 18 cm) ; numero du toit de chaque tour
BAT=dict(ainee=dict(u=25.,v=23.,a=0,z=0.,P=rc(-7.5,7.5,-9.,9.)),cadette=dict(u=25.,v=-23.,a=0,z=0.,P=rc(-7.5,7.5,-9.,9.)))
_r=os.path.dirname(os.path.abspath(__file__))+'/route.json';ZR=json.load(open(_r)) if os.path.exists(_r) else [[-26.,14.],[0.,0.]]
def pente(u,v):
    """the car park goes up to the real road, then dives just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return (np.interp(u,*ZR)*c((-10.5-u)/5.5)-.3*c((-16.4-u)/1.6))*c((7.5-abs(v))/2.5)
MURETS=[(-13.,8.6,12.6,13.),(-13.,8.6,-13.,-12.6)]
def surfaces(sh,AF):
    ru=sh.Polygon([(-18.,-3.1),(-11.,-3.4),(-10.,-3.4),(-10.,-8.4),(8.,-8.4),(8.,8.4),(-10.,8.4),(-10.,3.4),(-11.,3.4),(-18.,3.1)])
    da=sh.union_all([sh.box(-13.8,-13.,17.8,13.),sh.box(8.6,-32.,17.8,32.),sh.box(17.,-14.3,20.5,14.3),sh.box(20.,8.6,31.5,14.3)]).difference(sh.union_all([ru,sh.box(-20.,-3.45,-9.9,3.45)]));v=sh.Polygon()
    pos=lambda n:AF.translate(sh.Polygon(BAT[n]['P']),BAT[n]['u'],BAT[n]['v']);return dict(bat=sh.union_all([pos(n) for n in BAT]),ru=ru,da=da,bk=v,al=v,sp=v,bord=v)
# tyroliennes, repere (u, v, z) ; de = le bas (moteur), a = le haut. Toit a 4,5 m sous le bout : au dessus de 4,6 le jeu remet 3,3
ZA,ZC=Z(NA),Z(NC)
TYRO=[("Montée de L’AÎNÉE",(-11.,10.6,DK+3.3),(19.4,20.,ZA+4.5)),("Montée de LA CADETTE",(-11.,-10.6,DK+3.3),(17.9,-17.,ZC+4.5)),
      ("Montée de L’AÎNÉE par les toits",(22.5,-15.6,ZC+3.5),(22.5,17.7,ZA+3.5)),("Montée de LA CADETTE par la cour",(28.5,11.7,DK+3.3),(28.5,-14.4,ZC+4.5))]
ARBRE=dict(chene='arbre_chene',bouleau='arbre_bouleau',erable='arbre_erable');ARBRES=[(-16.,16.5,'chene'),(-16.,-16.5,'bouleau'),(-3.,29.,'erable'),(-4.,-30.,'chene'),(40.,3.,'chene'),(39.,-9.,'bouleau'),(41.,15.,'bouleau')]
def _loc(n,x,y): b=BAT[n];return b['u']+x,b['v']+y
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_)
# le dernier etage : appartement de l ainee, bureau de la cadette ; en bas, le gardien
ha,hc=Z(NA-1),Z(NC-1)
_a('ainee',[('ml_mb_canape',-2.2,1.55,ha,180),('ml_mb_club',-4.75,-.6,ha,90)])
_a('cadette',[('ml_mb_bureau',-4.6,3.2,hc,90)])
_y=lambda i:-6.25+2.5*i
DEHORS=[('tv_citadine',_y(3),-5.75,0.,-90),('break_bleu',_y(1),5.75,0.,-90),('vt_camionnette2',_y(0),-5.7,0.,-90),('auto2_citadine_epave',_y(5),-5.7,0.,90),('fourgon',_y(4),5.7,0.,90),('cm_lampe',-9.2,9.6,DK,0),('cm_lampe',9.6,-9.6,DK,180),('cm_banc',13.,0.,DK,-90)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z+BAT[b]['z'],(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
