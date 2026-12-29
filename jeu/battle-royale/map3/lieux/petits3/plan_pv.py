"""plan_pv.py : LE PONT CASSE, LE POTAGER, LES TUYAUX (29 dec.). La variable PV dit lequel : pont, potager, tuyaux. Repere (u, v) du lieu, W = vers la carte.
PONT : pierre grise, ardoise, vert sombre ; repere : le clocheton du peage et le trou du pont. POTAGER : brique, blanc, vert ; repere : la serre blanche. TUYAUX : beton, jaune, creme ; repere : la pile de tuyaux et la pelle."""
import json,math,os
import numpy as np
QUI=os.environ.get('PV','pont');NOM=dict(pont='LE PONT CASSÉ',potager='LE POTAGER',tuyaux='LES TUYAUX')[QUI];DZ=dict(pont=-.05,potager=.25,tuyaux=.2)[QUI]
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+DZ;CONT=_p['contour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
_l=(-.75,-.62);SOLEIL=(round(_l[0]*_c+_l[1]*_s,3),round(-_l[0]*_s+_l[1]*_c,3))
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
BATS_=dict(pont=dict(pont=dict(u=0.,v=-2.,a=0,P=rc(-15.,15.,-2.4,2.4)),peage=dict(u=20.6,v=5.6,a=0,P=rc(-3.4,3.4,-2.7,2.7))),
 potager=dict(serre=dict(u=0.,v=7.9,a=0,P=rc(-8.,8.,-2.7,2.7)),cabane=dict(u=13.9,v=8.6,a=0,P=rc(-2.3,2.3,-2.1,2.1))),
 tuyaux=dict(pile=dict(u=-10.8,v=9.3,a=0,P=rc(-2.,2.,-2.84,2.84)),baraque=dict(u=10.5,v=9.6,a=0,P=rc(-3.6,3.6,-1.5,1.5))));BAT=BATS_[QUI]
CHEMIN=dict(pont=[(-15.5,-2.),(-18.6,1.2),(-19.4,9.),(-17.7,17.7)],potager=[(16.,.6),(20.,1.8),(24.,8.5),(26.1,13.8)],tuyaux=[(-2.,-3.),(-3.,-8.),(-5.2,-14.),(-6.2,-18.)])[QUI]
NB=dict(pont=2,peage=3,serre=2,cabane=3,pile=1,baraque=3);DEPART=dict(pont=(-17.,-2.),potager=(0.,-5.),tuyaux=(0.,0.))[QUI]
s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
# ---- le ravin sec sous le pont : fond a -3,2 m, tete en pente douce au sud, ouvert au nord vers la route basse
def ravin(u,v):
    u,v=np.asarray(u,float),np.asarray(v,float);c=1.5*np.sin((v+2)*.15)*s01((np.abs(v+2)-4)/7);f=s01((v+22.)/12.);D=.35-3.55*f-.012*np.maximum(v,0);wf=3.2+3.*f;t=np.clip((np.abs(u-c)-wf)/7.,0,1);return D+(.35-D)*(.5*t+.5*t*t*(3-2*t))
axe=lambda v:1.5*np.sin((v+2)*.15)*s01((np.abs(v+2)-4)/7)
# ---- la tranchee : bout en pente, 8 m a -1,6 m, bout en pente
TR=(1.,19.,-11.6,-7.)
def fond(u,v): u=np.asarray(u,float);return -1.6*np.clip(np.minimum((u-1.)/5.,(19.-u)/5.),0,1)
def hauteur(u,v): return ravin(u,v) if QUI=='pont' else fond(u,v)
tablier=lambda u:1.7*np.maximum(0.,1-(np.asarray(u,float)/15.)**2)
def pente(u,v): return np.zeros(np.shape(u))
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);v=sh.Polygon();mou=lambda g,r:g.buffer(r,quad_segs=5).buffer(-2*r,quad_segs=5).buffer(r,quad_segs=5);bk=v
    if QUI=='pont':
        bat=sh.union_all([sh.box(9.,-4.4,15.,.4),sh.box(-15.,-4.4,-9.,.4),pos('peage',sh.Polygon(BAT['peage']['P']))]);ru=sh.union_all([sh.LineString(CHEMIN[:3]).buffer(2.2),sh.box(-18.,-4.2,-14.,.2),sh.box(14.,-4.2,24.,.2),mou(sh.union_all([sh.box(15.4,-5.2,25.6,3.),sh.box(15.6,1.,25.,10.2)]),1.6)]).buffer(1.2).buffer(-1.2).difference(sh.box(-14.99,-9,14.99,9))
        V=np.linspace(-15.5,25.,24);w=lambda q:2.9+.6*math.sin(q*.55)-.9*max(0,(-11-q)/5)-.7*max(0,(q-20)/5);bk=mou(sh.Polygon([(float(axe(q))-w(q),q) for q in V]+[(float(axe(q))+w(q+3),q) for q in V[::-1]]),.9)
    elif QUI=='potager':
        bat=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()]+[pos('serre',sh.box(-2.6,-3.5,2.6,3.5))]);ru=mou(sh.union_all([sh.box(-19.2,-14.2,19.2,14.2),sh.LineString(CHEMIN[:3]).buffer(1.6),sh.box(-1.8,-16.5,1.8,-12)]),1.3)
    else:
        bat=pos('baraque',sh.Polygon(BAT['baraque']['P']));bk=sh.box(TR[0],TR[2],TR[1],TR[3]);ru=mou(sh.union_all([sh.box(-19.,-13.2,0,14.6),sh.box(-6,-14.8,22.4,14.6).difference(sh.box(12,13.2,30,20)),sh.LineString(CHEMIN[1:]).buffer(2.)]),2.6).difference(bk)
    return dict(bat=bat,ru=ru,da=v,bk=bk,al=v,sp=v,jonc=v)
ARBRES=dict(pont=[(-24.,-8.,'hetre'),(-14.,-17.,'bouleau'),(13.,-15.,'hetre'),(26.,-9.,'bouleau'),(-13.5,13.,'hetre'),(14.,18.,'bouleau'),(25.5,14.5,'hetre')],
 potager=[(-23.,9.,'hetre'),(-9.,18.5,'hetre'),(7.,19.,'bouleau'),(-23.5,-9.,'bouleau'),(23.5,-7.,'hetre'),(11.,-19.,'bouleau')],
 tuyaux=[(-23.,-6.,'hetre'),(-22.5,11.,'bouleau'),(1.5,19.,'hetre'),(19.,17.,'bouleau'),(24.5,1.,'hetre')])[QUI]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# ---- ce qui habite le lieu. DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_);DEHORS=[]
if QUI=='pont': _a('peage',[('ml_mb_bureau',-1.5,-1.55,.04,0),('ml_mb_chaise',-1.5,-.6,.04,0),('ml_mb_lit_fer',.3,-1.45,3.,90),('ml_mb_malle',-2.6,-.9,3.,90)])
elif QUI=='potager': _a('cabane',[('ml_mb_table',.9,1.2,.04,0),('ml_mb_malle',1.4,1.4,2.7,180),('pv_tonneau',2.75,-.6,0.,0)]);DEHORS=[('cm_charrette',-14.5,4.6,0.,8),('pv_banc',-5.2,2.3,0.,180) if 0 else ('pv_banc',-13.4,12.2,0.,0)]
else: _a('baraque',[('ml_mb_table',-1.7,.5,.04,0),('ml_mb_chaise',-1.7,-.35,.04,180),('ml_mb_bureau',1.7,.75,2.9,0),('ml_mb_chaisebureau',1.7,-.1,2.9,180)]);DEHORS=[('bf_pelle',13.6,-2.1,0.,-90)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[(n,round(u,3),round(v,3),z,a%360) for n,u,v,z,a in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
# ---- les portes et passages a prouver : batiment -> (x, y, z) au milieu de l'ouverture
_q=lambda d,u0,v0:{k:(x-u0,y-v0,z) for k,(x,y,z) in d.items()};_t=lambda x:float(tablier(x))
PORTES=dict(pont=dict(bout_ouest=(-14.,0,_t(14.)),tablier_ouest=(-6.,0,_t(6.)),passerelle=(0,0,1.72),tablier_est=(6.,0,_t(6.)),bout_est=(14.,0,_t(14.)),arche_milieu=(0,0,-3.2),arche_milieu_nord=(0,2.4,-3.2),arche_milieu_sud=(0,-2.4,-3.2),arche_ouest=(-6.3,0,-3.1),arche_est=(6.3,0,-3.1)),
 peage=dict(devant=(1.5,-2.6,.04),vers_le_pont=(-3.3,-1.1,.04),montee=(0.,1.72,1.5),etage=(-1.,-.6,3.),fenetre=(-2.6,.3,3.)),
 serre=dict(_q(dict(entree_sud=(0,-13.,0.),entree_est=(18.,.6,0.),entree_ouest=(-18.,.6,0.)),0,7.9),pavillon=(0,-3.4,.04),bout_ouest=(-7.9,0,.04),bout_est=(7.9,0,.04),nef_ouest=(-5.,0,.04),nef_est=(5.,0,.04)),
 cabane=dict(bas=(-.5,-2.,.04),dedans=(0,0,.04),escalier=(-3.05,-.1,1.4),balcon=(0,-2.85,2.7),porte_haut=(.6,-2.0,2.7),etage=(0,.3,2.7)),
 pile=dict(_q({'ligne%d%s'%(i+1,c):(u,v,.02) for i,v in enumerate((-8.6,-3.6,1.4)) for c,u in(('a',-14.2),('b',-8.4))},-10.8,9.3),bas_sud=(0,-1.42,.02),bas_nord=(0,1.42,.02),haut=(0,0,2.5),palier=(2.8,0,2.45),tranchee=(10+10.8,-8.55-9.3,-1.58),couloir=(10+10.8,-10.75-9.3,-1.6)),
 baraque=dict(bas=(1.4,-1.4,.04),dedans=(0,-.6,.04),escalier=(-5.6,-2.2,1.45),galerie=(0,-2.2,2.9),haut=(-1.2,-1.4,2.9),bureau=(0,0,2.9)))
