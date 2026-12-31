"""plan_pp.py : PLEIN-PHARE, la station-service de campagne (29 dec.). Repere (u, v) : la route passe devant, a v = -30 ; u vers la droite quand on regarde la station. z = 0 : le sol du lieu, d'un seul morceau.
Trois couleurs : blanc casse, rouge, brique ; une pointe de turquoise. Reperes de loin : la tourelle-enseigne (12 m), le toit cintre turquoise, le toit de tuiles en L. 3 batiments."""
import json,math,os
import numpy as np
_q=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'];_p=next(q for q in _q if q['nom']=="PLEIN-PHARE");_t0=math.radians(_p['tour'])
O=(_p['x']-30*math.cos(_t0)-22*math.sin(_t0),_p['y']-30*math.sin(_t0)+22*math.cos(_t0));TOUR=_p['tour']+180;ZL=25.25;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
RA=3.;ARC=[(4.5+RA*math.sin(math.radians(15*i)),3.-RA*math.cos(math.radians(15*i))) for i in range(7)]      # l'angle arrondi de la boutique
BAT=dict(station=dict(u=-4.5,v=0.,a=0,z=0.,P=[(-7.5,0.),*ARC,(7.5,9.),(-7.5,9.)]),garage=dict(u=20.5,v=.5,a=0,z=0.,P=rc(-7.,7.,0.,13.)),
 motel=dict(u=-42.5,v=16.5,a=0,z=0.,P=[(0.,-15.2),(5.6,-15.2),(5.6,-5.6),(12.,-5.6),(12.,0.),(0.,0.)]))
FOSSE=(2.6,3.8,2.7,8.8)                       # dans le garage : x0, x1, y0, y1
_f=os.path.dirname(os.path.abspath(__file__))+'/route.json';ZR=json.load(open(_f)) if os.path.exists(_f) else [[-33.,24.],[0.,0.]]
def pente(u,v):
    """the two drives go to the height of the real road, then dive just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return np.interp(u,*ZR)*c((-v-18.)/8.)-.30*c((-v-27.5)/1.5)
def surfaces(sh,AF):
    bx=lambda a,b,c,d:sh.box(a,c,b,d);rond=lambda g,r:g.buffer(-r).buffer(2*r).buffer(-r)
    P=rond(sh.union_all([bx(-29.,34.6,-17.,.2),bx(-35.,-13.,-6.,9.),bx(-30.,-12.,8.,12.4),bx(4.,13.,-1.,9.),bx(27.,34.6,-8.,10.),
        sh.Polygon([(-26.5,-15.),(-16.5,-15.),(-16.5,-22.),(-11.,-31.5),(-33.,-31.5),(-26.5,-23.)]),sh.Polygon([(9.5,-15.),(19.5,-15.),(19.5,-23.),(25.,-31.5),(4.,-31.5),(9.5,-22.)])]),1.6)
    G=lambda n:AF.translate(sh.Polygon(BAT[n]['P']),BAT[n]['u'],BAT[n]['v']);bat=sh.union_all([G(n) for n in BAT])
    da=sh.union_all([rond(sh.union_all([bx(-14.4,-.1,-13.6,1.),bx(-14.4,5.2,-2.,11.6),bx(4.,13.6,8.8,11.6)]),.6),bx(11.2,13.6,-2.,11.6),bx(13.4,28.8,-2.,.6),bx(27.4,28.8,-2.,9.),
        bx(-43.7,-34.2,-.0,16.4),bx(-37.3,-34.2,-4.8,1.),bx(-37.,-29.,8.2,16.4),bx(-31.,-24.6,9.2,11.8)])
    da=da.difference(bx(-44.,-42.4,-1.,17.).union(bx(-43.7,-37.3,-1.,1.2)));tot=sh.union_all([P,da,bat]).buffer(.02).buffer(-.02);da=da.difference(bat);ru=tot.difference(da).difference(bat).buffer(-.004).buffer(.004)
    v=sh.Polygon();return dict(bat=bat,ru=ru,da=da,tot=tot,sp=v,al=v,bk=v)
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre');ARBRES=[(-33.,24.,'hetre'),(-20.,20.,'bouleau'),(-5.,19.,'hetre'),(9.,20.,'bouleau'),(33.,17.,'hetre'),(-47.5,-3.,'hetre'),(38.,-9.,'bouleau')]
def _loc(n,x,y): b=BAT[n];return b['u']+x,b['v']+y
DEDANS=[]      # la voiture sur le pont fait partie du garage
CITERNE=(29.5,33.3,-5.3,8.7)
BAIES=[(-34.,-29.,k) for k in(-.4,2.4,5.2,8.)]                                  # motel : u0, u1, v des traits
DEHORS=[('break_bleu',-31.5,1.,.0,180),('tv_citadine',-31.5,6.6,.0,0),('tv_citadine',6.7,4.,.0,90),('break_bleu',9.5,4.,.0,-90),('pp_camion',31.4,1.9,.0,-90),
 *[('pp_pompe',u,-6.8,.15,0) for u in(-11.85,-9.15,-5.35,-2.65)],('pp_totem',-13.2,-20.6,None,-28),('cm_banc',-10.2,-.62,.0,0),('cm_banc',-36.4,4.4,.0,90),
 ('cm_bac',-6.9,-20.4,None,0),('cm_bac',-3.4,-20.4,None,0),('cm_bac',.1,-20.4,None,0),('cm_bac',12.35,3.,.0,90),('cm_bac',4.1,7.4,.0,90)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z+BAT[b]['z'],a%360) for b,n,x,y,z,a in DEDANS]+[(q[0],q[1],q[2],q[3],q[4]%360) for q in DEHORS]
# endroits a atteindre (u, v, z) : portes, etages, dessous
ENDROITS=dict(boutique=(-6.,3.,.04),reserve=(-10.4,7.,.04),derriere=(-10.6,10.2,0.),toit=(-6.,3.,3.85),escalier_toit=(-2.5,8.15,2.4),abri_du_toit=(.6,8.15,3.85),garage=(17.,8.,.04),fosse=(23.7,8.,-1.16),mezzanine=(18.,11.5,3.),porte_garage=(12.4,10.7,0.),
 ch1=(-40.,3.6,.04),ch2=(-40.,8.4,.04),ch3=(-33.5,14.,.04),bain3=(-40.,14.,.04),galerie=(-36.1,5.,3.),ch4=(-40.,3.6,3.),ch5=(-40.,8.4,3.),ch6=(-33.5,14.,3.),bain6=(-40.,14.,3.),escalier_nord=(-28.,10.1,1.6),auvent=(-7.,-10.,0.),citerne=(29.,3.,0.))
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
