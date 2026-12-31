"""plan_bd.py : BOIS-DEBOUT, la scierie (29 dec.). Repere (u, v) du lieu, W = vers la carte. Le soleil vient de v negatif : la grande halle regarde donc le sud, vers la cour ; la route passe au nord (v = 34,5).
Trois couleurs : bois miel, pierre claire, vert bouteille. Repere de loin : le lanterneau et le pignon de la halle."""
import json,math
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='BOIS-DEBOUT')
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+.9;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
BAT=dict(halle=dict(u=-34.,v=16.,z=-.05,a=0,P=rc(-18,18,-8,8)),       # sciage : 36 x 16 m, ouverte au sud
 maison=dict(u=3.,v=-6.,z=-.35,a=-40,P=rc(-6,6,-4.5,4.5)),            # le patron : facade vers la cour et le soleil
 sechoir=dict(u=-66.,v=-2.,z=-.20,a=90,P=rc(-12,12,-5,5)),            # hangar a claire-voie, porte vers la cour
 bureau=dict(u=1.5,v=20.,z=-.20,a=-90,P=rc(-3.5,3.5,-2.75,2.75)))      # a l'entree, facade vers le chemin
CHEMIN=(-11.5,-4.5);Y_CH=33.2
import numpy as np
def pente(u,v):
    """the drive goes down to the real road, then dives just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return np.where((u>-14)&(u<-2),-.42*c((v-23.)/7.6)-.25*c((v-31.)/2.),0.)
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
def _da(sh,pos): return[pos('halle',sh.box(-19.2,-9.4,19.8,9.2)),pos('sechoir',sh.box(-13.2,-6.2,13.2,6.2)),pos('maison',sh.box(-7.6,-8.4,7.2,5.6)),pos('bureau',sh.box(-4.4,-5.4,4.4,3.6))]
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);bat=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()]+[pos('maison',sh.box(-6.3,-7.1,6.3,-4.4)),pos('bureau',sh.box(-3.5,-4.4,3.5,-2.7)),pos('halle',sh.box(18,-3.2,19.6,5))])
    ru=sh.union_all([sh.box(-60.4,-26.5,-10,8.2),sh.box(-14,-18,-1,15.5),pos('maison',sh.box(-5,-11,5,-7)),pos('halle',sh.box(-27,-7,-17.9,1))]).buffer(3.,quad_segs=5).buffer(-6.,quad_segs=5).buffer(3.,quad_segs=5);ru=sh.union_all([ru,*_da(sh,pos)]).buffer(1.2,quad_segs=5).buffer(-2.4,quad_segs=5).buffer(1.2,quad_segs=5);ru=sh.union_all([ru,sh.box(CHEMIN[0],12,CHEMIN[1],Y_CH)]).buffer(2.5,quad_segs=5).buffer(-2.5,quad_segs=5).intersection(sh.box(-100,-60,40,Y_CH))
    v=da=sh.Polygon();mur=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()]+[pos('maison',sh.box(-6.3,-7.1,6.3,-4.4)),pos('bureau',sh.box(-3.5,-4.4,3.5,-2.7))])      # un seul sol : la cour vient au pied des murs, plus de dalle autour
    return dict(mur=mur,bat=bat,ru=ru,da=da,bk=v,al=v,sp=v,jonc=sh.box(CHEMIN[0]-3,31.5,CHEMIN[1]+3,35))
ARBRES=[(-79.,-15.,'sapin'),(-80.,-4.,'sapin'),(-78.,8.,'sapin'),(-76.,18.,'sapin'),(-62.,27.,'bouleau'),(13.,23.,'sapin'),(14.,8.,'bouleau'),(16.,-9.,'hetre'),(9.,-20.,'hetre'),(-66.,-27.,'bouleau'),(-10.,-31.,'bouleau')]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# ---- ce qui habite le lieu. DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_);F0,F1=.45,3.55;H0,H1=.15,3.75
_a('halle',[('bd_planches',7.4,-.2,H0,0),('bd_planches_b',7.4,2.2,H0,0),('bd_planches',14.6,5.6,H0,0),('bd_planches_b',-1.5,1.6,H0,0),('bd_planches_b',14.,-1.2,H1,90),('bd_planches_b',7.6,-1.6,H1,0),('ml_mb_table',11.,4.6,H1,0),('ml_mb_chaise',11.,3.5,H1,180),('ml_mb_casier',15.6,7.45,H1,0),('ml_mb_casier',14.,7.45,H1,0)])
_a('sechoir',[(n,x,y,.30,0) for x,n in((-9.,'bd_planches'),(-4.2,'bd_planches_b'),(4.2,'bd_planches'),(9.,'bd_planches_b')) for y in(-3.2,3.2)])
_a('maison',[('ml_mb_canape',-3.,.0,F0,-90),('ml_mb_club',-4.1,-2.7,F0,212),('ml_mb_biblio_h',-3.4,4.,F0,0),('ml_mb_table',3.2,-2.2,F0,0),('ml_mb_chaise',2.5,-3.15,F0,180),('ml_mb_chaise',3.9,-3.15,F0,180),('ml_mb_chaise',2.5,-1.25,F0,0),('ml_mb_chaise',3.9,-1.25,F0,0),('ml_mb_horloge',.72,2.,F0,-90),
 ('ml_mb_lit_b',-4.2,-1.,F1,90),('ml_mb_armoire',-4.8,3.7,F1,0),('ml_mb_bureau',4.2,-.2,F1,0),('ml_mb_chaisebureau',4.2,-1.2,F1,180),('ml_mb_biblio_h',5.5,-3.2,F1,-90)])
_a('bureau',[('ml_mb_bureau',.8,-1.0,.30,0),('ml_mb_chaisebureau',.8,.0,.30,180),('ml_mb_casier',-1.6,2.3,.30,0),('ml_mb_biblio_h',2.2,2.3,.30,0)])
DEHORS=[('bd_troncs',-54.,-23.,0.,0),('bd_troncs',-44.6,-23.,0.,0),('bd_troncs',-35.2,-23.,0.,0),('bd_planches',-57.,-12.6,0.,90),('bd_planches',-57.,-7.2,0.,90),('bd_planches',-57.,3.6,0.,90),('bd_planches',-46.,-7.,0.,0),('bd_planches_b',-40.6,-7.,0.,0),('bd_planches_b',-24.6,-7.,0.,0),('bd_planches',-19.2,-7.,0.,0),
 ('br_camion_b',-23.,-22.5,0.,0),('break_bleu',-4.2,11.4,0.,0),('pr_fenwick',-52.,-2.6,0.,0),('bd_billots',-13.4,-20.5,0.,0)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],round(z+BAT[b].get('z',0.),3),(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
