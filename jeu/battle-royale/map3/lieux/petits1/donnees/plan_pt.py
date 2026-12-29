"""plan_pt.py : les trois petits lieux (29 dec.). La variable PT dit lequel : moulin, bergerie, kiosque. Repere (u, v) du lieu, W = vers la carte.
MOULIN : pierre claire, bois miel, bleu ; repere : les ailes. BERGERIE : pierre, lauzes claires, brun-rouge ; repere : le colombier rond. KIOSQUE : fer vert, bois miel, creme ; repere : le toit a lanternon."""
import json,math,os
QUI=os.environ.get('PT','moulin');NOM=dict(moulin='LE VIEUX MOULIN',bergerie='LA BERGERIE',kiosque='LE KIOSQUE')[QUI];DZ=dict(moulin=.5,bergerie=.0,kiosque=.2)[QUI]
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+DZ;CONT=_p['contour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
SOLEIL=dict(moulin=(-.451,-.726),bergerie=(-.825,-.223),kiosque=(-.592,-.616))[QUI]
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];rond=lambda r,n,a=0.:[(r*math.cos(math.radians(a+360*k/n)),r*math.sin(math.radians(a+360*k/n))) for k in range(n)]
BATS_=dict(moulin=dict(tour=dict(u=-10.,v=-5.,a=-18,P=rond(4.85,18)),meunier=dict(u=8.5,v=-6.5,a=14,P=rc(-4.2,4.2,-3.,3.))),
 bergerie=dict(bergerie=dict(u=6.,v=3.,a=-50,P=rc(-13.,13.,-4.,4.))),
 kiosque=dict(kiosque=dict(u=7.,v=4.,a=0,P=rond(4.7,8,22.5)),buvette=dict(u=24.2,v=4.,a=-90,P=rc(-2.2,2.2,-1.5,1.5))));BAT=BATS_[QUI]
CHEMIN=dict(moulin=[(-1.,-14.),(.5,-4.),(3.,5.),(7.,13.),(12.,22.)],bergerie=[(5.,-14.5),(13.,-15.5),(20.,-13.5),(27.,-11.)],kiosque=[(-6.,3.6),(-12.,1.),(-18.,-7.),(-22.,-14.),(-24.,-20.)])[QUI]   # chemin de terre jusqu'a la route, peint sur le terrain
NB=dict(tour=4,meunier=2,bergerie=5,kiosque=2,buvette=1);DEPART=dict(moulin=(0.,-18.),bergerie=(-6.,-7.),kiosque=(7.,-5.))[QUI]
import numpy as np
def pente(u,v): return np.zeros(np.shape(u))
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);bat=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()]);v=sh.Polygon();mou=lambda g,r:g.buffer(r,quad_segs=5).buffer(-2*r,quad_segs=5).buffer(r,quad_segs=5)
    if QUI=='moulin':
        ru=mou(sh.union_all([sh.Point(-10,-5).buffer(9.2),AF.scale(sh.Point(-1,-13.5).buffer(1.,quad_segs=12),15.,9.6),pos('meunier',sh.box(-5.4,-9,5.4,4.2)),sh.LineString(CHEMIN[:3]).buffer(1.6)]),3.2)
        da=sh.union_all([sh.Point(-10,-5).buffer(6.4,quad_segs=9),pos('meunier',sh.box(-5.,-5.2,6.4,4.))])
    elif QUI=='bergerie':
        ru=mou(sh.union_all([pos('bergerie',sh.box(-17.6,-20.,14.4,6.)),pos('bergerie',sh.box(12,-6,17.2,5.8)),sh.LineString(CHEMIN[:3]).buffer(1.5)]),1.2);da=pos('bergerie',sh.union_all([sh.box(-13.9,-6.,13.9,5.),sh.box(12,-4.6,15.4,5.2),sh.Point(-14.6,-2.6).buffer(3.2,quad_segs=8)]))
    else:
        da=sh.union_all([sh.Point(7,4).buffer(13.8,quad_segs=18),pos('buvette',sh.box(-3.6,-6.,3.6,2.4))]);ru=mou(sh.union_all([sh.LineString(CHEMIN[:2]).buffer(1.5),sh.Point(-6.2,3.7).buffer(2.)]),.4)
    return dict(bat=bat,ru=ru,da=da,bk=v,al=v,sp=v,jonc=v)
ARBRES=dict(moulin=[(-25.,-8.,'hetre'),(-24.,6.,'bouleau'),(20.,-14.,'hetre'),(19.,1.,'bouleau'),(-19.,-20.,'bouleau')],
 bergerie=[(16.,10.,'hetre'),(6.,17.,'hetre'),(-14.,14.,'bouleau'),(-25.,1.,'bouleau'),(-4.,-20.,'hetre')],
 kiosque=[(7+18.2*math.cos(math.radians(a)),4+18.2*math.sin(math.radians(a)),'hetre') for a in(-75,-45,-15,62,90,118,146,205)])[QUI]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# ---- ce qui habite le lieu. DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_);DEHORS=[]
if QUI=='moulin':
    _a('tour',[('pt_sacs',-2.9,2.2,.30,40) if 0 else ('pt_sacs',2.75,1.9,.30,-55),('pt_sacs_b',.35,3.35,3.5,8),('ml_mb_malle',-1.9,2.4,6.8,-140)]);F1=3.1
    _a('meunier',[('ml_mb_table',-1.9,-.9,.3,0),('ml_mb_chaise',-2.5,.15,.3,0),('ml_mb_chaise',-1.3,.15,.3,0),('ml_mb_lit_fer',3.,-1.5,F1,180) if 0 else ('ml_mb_lit_fer',-3.3,.2,F1,0),('ml_mb_malle',2.5,-2.4,F1,180)])
    _a('tour',[('cm_charrette',9.4,-8.6,0.,20),('ml_mb_tonneaux3',-6.4,-3.6,0.,60)]);_a('meunier',[('pt_sacs',4.7,-3.7,.05,30)])
elif QUI=='bergerie':
    _a('bergerie',[('bo_ballots',-9.6,-.1,3.05,0),('bo_ballots',-4.8,.2,3.05,0),('bo_ballots',10.7,.9,3.05,90)]);_a('bergerie',[('bo_botte',x,y,0.,0) for y in(-11.,-15.) for x in(-8.4,-5.6,-2.8)]);_a('bergerie',[('pt_auge',6.6,-13.,0.,90),('cm_charrette',9.6,-8.4,0.,64)])
else:
    B_=lambda r,a:(7+r*math.cos(math.radians(a)),4+r*math.sin(math.radians(a)))
    DEHORS=[('pt_banc',*B_(10.55,a),.05,a-90) for a in(123,147,303,327,45,225)]+[('pt_lanterne',*B_(12.1,a),.05,a) for a in(17,107,197,287)]
    _a('buvette',[('ml_mb_tonneaux3',-3.05,.2,.05,90) if 0 else ('pt_tonneau',-2.85,-1.2,.05,0),('pt_tonneau',-2.95,-.35,.05,40)])
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[(n,round(u,3),round(v,3),z,a%360) for n,u,v,z,a in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
# ---- les portes et passages a prouver : batiment -> (x, y, z) au milieu de l'ouverture
PORTES=dict(tour=dict(devant=(0,-4.6,.3),derriere=(0,4.6,.3),balcon=(0,-4.25,3.5),sur_le_balcon=(1.5,-5.1,3.5),premier=(1.5,1.2,3.5),deuxieme=(-1.5,1.2,6.8)),meunier=dict(devant=(1.2,-2.9,.3),derriere=(-3.,2.9,.3),etage=(-1.,-1.,3.1)),
 bergerie=dict(nord_est=(7.95,3.8,.12),nord_ouest=(-7.95,3.8,.12),ouest=(-12.8,2.,.12),arche=(0,-3.8,.12),fenil_dehors=(12.8,-1.3,3.05),fenil=(0.,-1.4,3.05),colombier=(-14.55,-4.8,.12)),kiosque=dict(sud=(0,-4.2,.95),nord=(0,4.2,.95),est=(4.2,0,.95),ouest=(-4.2,0,.95)),buvette=dict(porte=(2.15,.12,.14),dedans=(.6,.2,.14)))
