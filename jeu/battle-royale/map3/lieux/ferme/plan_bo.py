"""plan_bo.py : BOTTE-D'OR, la ferme (29 dec.). Repere (u, v) du lieu, W = vers la carte. Le soleil vient de l'ouest (u negatif) : pignon de la grange et facade de la ferme le regardent, par-dessus le champ dore. La route passe a l'est (u = 114).
Trois couleurs : rouge oxyde, pierre creme, paille doree. Reperes de loin : les deux silos et le grand toit brise."""
import json,math
import numpy as np
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=="BOTTE-D'OR")
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+2.05;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
BAT=dict(grange=dict(u=86.,v=-22.,a=0,P=rc(-11,11,-6.5,6.5)),     # grand pignon vers le champ
 ferme=dict(u=92.,v=-48.,z=-.35,a=-100,P=rc(-6.5,6.5,-4.5,4.5)),           # galerie vers la cour et le soleil
 silos=dict(u=64.,v=-12.6,a=0,P=rc(-7.,7.,-2.8,2.8)),              # deux silos et leur passerelle
 serre=dict(u=65.,v=-50.,a=0,P=rc(-10,10,-4.8,4.8)),
 hangar=dict(u=42.,v=-13.4,a=0,P=rc(-6.5,6.5,-3.5,3.5)))
CH_V=(-36.,-30.);U_CH=112.6
def pente(u,v):
    """the drive goes down to the real road, then dives just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return np.where((v>-40)&(v<-26),-.24*c((u-103.)/7.)-.25*c((u-110.4)/2.),0.)
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
CHAMP=(2.,48.,-55.,-21.);BANDES=(-52.7,-42.9,-33.1,-23.3);ALLEES=(-47.8,-38.,-28.2)
MURETS=[(49.,49.5,-55.2,-41.6),(49.,49.5,-34.4,-20.8),(1.2,1.7,-55.7,-20.8),(1.2,49.5,-55.95,-55.45)]
def _da(sh,pos): return[pos('grange',sh.box(-12.4,-7.7,12.9,7.7)),pos('silos',sh.box(-7.9,-4.9,7.9,3.6)),pos('serre',sh.box(-11.2,-6.,11.2,5.9)),pos('hangar',sh.box(-7.3,-4.5,7.3,4.3)),pos('ferme',sh.box(-7.9,-8.6,7.3,5.6))]
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);bat=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()]+[pos('ferme',sh.box(-6.5,-7.4,6.5,-4.4))])
    ru=sh.union_all([sh.box(50.4,-45.4,101,-28.2),sh.box(34.5,-20.7,75.,-9.4),sh.box(50.4,-46,75.,-9.4),sh.box(76.5,-55.,85,-40)]).buffer(2.5,quad_segs=5).buffer(-5.,quad_segs=5).buffer(2.5,quad_segs=5);ru=sh.union_all([ru,*_da(sh,pos)]).buffer(1.2,quad_segs=5).buffer(-2.4,quad_segs=5).buffer(1.2,quad_segs=5);ru=sh.union_all([ru,sh.box(95,CH_V[0],U_CH,CH_V[1])]).buffer(2.,quad_segs=5).buffer(-2.,quad_segs=5).intersection(sh.box(-60,-90,U_CH,40));ch=sh.box(CHAMP[0]-.6,CHAMP[2]-.6,CHAMP[1]+1.4,CHAMP[3]);ru=sh.union_all([ru,sh.box(49.,-41.2,54,-34.8)]).difference(ch)
    v=da=sh.Polygon();mur=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items() if n!='silos']+[pos('ferme',sh.box(-6.5,-7.4,6.5,-4.4)),*[pos('silos',sh.Point(x,0).buffer(2.94,quad_segs=6)) for x in(-4.2,4.2)]])      # un seul sol : la cour vient au pied des murs, plus de dalle autour
    return dict(mur=mur,bat=bat,ru=ru,da=da,bk=v,al=v,sp=ch,jonc=sh.box(U_CH-1.6,CH_V[0]-3,U_CH+2,CH_V[1]+3))
ARBRES=[(56.,-59.6,'hetre'),(77.,-61.,'bouleau'),(103.,-58.,'hetre'),(103.,-15.,'bouleau'),(52.,-4.,'hetre'),(28.,-10.,'bouleau'),(-6.,-20.,'hetre'),(-7.,-46.,'bouleau'),(-5.,-36.,'hetre')]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# ---- ce qui habite le lieu. DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_);F0,F1=.45,3.35;GR,G1=.12,4.4
_a('grange',[('bo_ballots',9.2,-4.4,GR,90),('bo_ballots',-9.4,4.6,GR,0),('bo_botte',2.4,-4.6,GR,90),('bo_ballots',8.8,3.4,G1,90),('bo_ballots',4.6,3.2,G1,0),('bo_ballots',3.2,-3.0,G1,0),('bo_botte',9.4,-1.0,G1,0)])
_a('ferme',[('ml_mb_canape',-3.,.0,F0,-90),('ml_mb_club',-4.3,-2.7,F0,212),('ml_mb_biblio_h',-3.4,4.,F0,0),('ml_mb_table',3.6,-2.2,F0,0),('ml_mb_chaise',2.9,-3.15,F0,180),('ml_mb_chaise',4.3,-3.15,F0,180),('ml_mb_chaise',2.9,-1.25,F0,0),('ml_mb_chaise',4.3,-1.25,F0,0),('ml_mb_horloge',.72,1.4,F0,-90),
 ('ml_mb_lit_b',-4.6,-1.3,F1,90),('ml_mb_lit_b',-4.6,1.3,F1,90),('ml_mb_malle',-2.6,0.,F1,90),('ml_mb_bureau',4.6,-1.2,F1,0),('ml_mb_chaisebureau',4.6,-2.2,F1,180)])
_a('hangar',[('bo_tracteur',-3.3,-.6,.12,-90),('bo_ballots',4.4,1.9,.12,0),('bo_botte',2.0,2.2,.12,90)])
DEHORS=[('bo_ble',u,v,0.,0) for v in BANDES for u in(8.,16.,24.,32.,40.)]+[('bo_botte',u,ALLEES[k],0.,a) for k,u,a in((0,9.,4),(0,18.,-5),(0,27.,3),(0,36.,-4),(2,9.,-3),(2,18.,5),(2,27.,-4),(2,36.,4),(1,8.,3),(1,17.,-4))]+[('bo_tracteur',35.5,-38.,0.,0),('bo_remorque',30.2,-38.,0.,0),
 ('ht_camion',79.8,-51.,0.,90),('bo_botte',54.4,-24.,0.,90),('bo_botte',54.4,-26.,0.,90)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],round(z+BAT[b].get('z',0.),3),(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
