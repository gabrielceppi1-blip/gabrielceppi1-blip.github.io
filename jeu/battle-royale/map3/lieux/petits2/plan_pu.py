"""plan_pu.py : LA CITERNE (ci), L'ANTENNE (an), LE TRANSFO (tr), 29 dec. La variable PU dit lequel. Repere (u, v) du lieu, W = vers la carte ; partout le soleil vient de u negatif.
CITERNE : brique, bois miel, zinc ; repere : la cuve. ANTENNE : blanc, bleu, rouge ; repere : le pylone de 30 m. TRANSFO : brique, pierre claire, cuivre vert ; repere : le pignon a redents."""
import json,math,os,numpy as np
QUI=os.environ.get('PU','ci');NOM=dict(ci='LA CITERNE',an="L'ANTENNE",tr='LE TRANSFO')[QUI];DZ=dict(ci=0.,an=-.3,tr=-.25)[QUI]
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+DZ;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];rd=lambda r,n=24:[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)]
_R3=[(-3+3*math.cos(math.radians(g)),-.5+3*math.sin(math.radians(g))) for g in np.linspace(180,270,9)];RAD=[(-6.,3.5),*[(round(a,4),round(b,4)) for a,b in _R3],(6.,-3.5),(6.,3.5)]
BATI=dict(ci=dict(tour=dict(u=-4.,v=4.,a=0,P=rd(4.72)),pompe=dict(u=9.,v=-8.,a=-90,P=rc(-4,4,-3,3))),
 an=dict(radio=dict(u=-2.,v=-4.5,a=-90,P=RAD),pylone=dict(u=15.,v=4.,a=0,P=rc(-1.1,1.1,-1.1,1.1)),parabole=dict(u=18.8,v=-8.4,a=0,P=rc(-1.6,1.6,-1.6,1.6))),
 tr=dict(poste=dict(u=-6.,v=5.5,a=0,P=rc(-6.5,6.5,-4,4))))
OU={n:q for q,b in BATI.items() for n in b};BAT=BATI[QUI]
# le chemin : du bord de la cour (A) au bout de la vraie route (B) ; h = hauteur de la route la-bas
CHEM=dict(ci=((11.,9.6),(25.4,14.5),1.40),an=((-13.,9.),(-22.4,11.5),-.56),tr=((13.,-9.5),(23.4,-12.6),.0))[QUI]
def pente(u,v):
    u=np.asarray(u,float);v=np.asarray(v,float);(a,b),(c,d),h=CHEM;l=math.hypot(c-a,d-b);x,y=(c-a)/l,(d-b)/l;s=(u-a)*x+(v-b)*y;w=abs(-(u-a)*y+(v-b)*x);t=np.clip(s/(l-1.2),0,1);t=t*t*(3-2*t);return np.where((w<5.5)&(s>0),(h-.03)*t-.06*np.clip((s-l+1.6)/1.6,0,1),0.)
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
CLOT=dict(x0=-13.,x1=25.,y0=-13.5,y1=13.)      # la cloture de l'antenne ; ouverte a l'ouest (le chemin) et au sud
PARC=dict(x0=-17.6,x1=3.4,y0=-11.6,y1=-2.8)     # la cour des transformateurs, cloture basse
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);v=sh.Polygon();rond=lambda x0,y0,x1,y1,r:sh.box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=6)
    ch=sh.LineString(CHEM[:2]).buffer(2.1,cap_style='flat')
    if QUI=='ci':
        bat=sh.union_all([pos('tour',sh.Polygon(BAT['tour']['P'])),pos('pompe',sh.Polygon(BAT['pompe']['P']))]);ru=sh.union_all([rond(-19,-15,7.5,13.,6.),rond(-6,-3.,13.5,13.,4.)]);da=v
    elif QUI=='an':
        bat=sh.union_all([pos('radio',sh.Polygon(BAT['radio']['P'])),pos('radio',sh.box(6,-3.5,7.5,2.3))]);ru=rond(-12.6,-13.1,24.6,12.6,2.5);da=v
    else:
        P=PARC;bat=pos('poste',sh.Polygon(BAT['poste']['P']));ru=sh.union_all([rond(-20,-14,17,12.5,4.)]);da=v
    ru=sh.union_all([ru,ch]).buffer(2.,quad_segs=5).buffer(-2.,quad_segs=5);return dict(bat=bat,ru=ru,da=da,bk=v,al=v,sp=v,jonc=v)
ARBRES=dict(ci=[(-24.,9.,'hetre'),(-23.,-13.,'bouleau'),(-9.,19.,'sapin'),(3.,-20.5,'bouleau'),(18.,-14.,'hetre'),(19.,3.,'sapin')],an=[(-17.,-9.,'sapin'),(-15.,-17.,'sapin'),(6.,-19.,'sapin'),(29.5,-4.,'sapin'),(12.,18.5,'bouleau')],tr=[(-25.,7.,'hetre'),(-24.,-10.,'bouleau'),(-9.,17.5,'hetre'),(8.,17.5,'bouleau'),(-6.,-19.5,'bouleau'),(24.,10.,'hetre')])[QUI]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
F0,F1=.02,3.5      # UN SEUL SOL : dedans, le sol est au ras de la cour
DEDAN=dict(ci=[('tour','ml_mb_table',-2.1,-1.5,.02,40),('pompe','ml_mb_casier',2.4,2.62,.02,0),('pompe','ml_mb_bureau',3.1,-1.5,.02,-90)],
 an=[('radio','ml_mb_bureau',-3.2,-1.4,F0,215),('radio','ml_mb_chaisebureau',-2.5,-.7,F0,35),('radio','ml_mb_canape',5.2,.2,F0,-90),('radio','ml_mb_bureau',-3.4,-1.9,F1,225),('radio','ml_mb_chaisebureau',-2.7,-1.2,F1,45),('radio','ml_mb_table',-.4,-2.6,F1,0)],
 tr=[('poste','ml_mb_bureau',4.6,-3.1,3.6,180),('poste','ml_mb_chaisebureau',4.6,-2.2,3.6,0)])
DEHO=dict(ci=[('pu_tuyaux',-12.4,-11.,0.,0),('pu_tuyaux',-6.4,-11.,0.,0),('pu_muret',-14.6,-3.,0.,90),('pu_muret',-14.6,3.,0.,90),('fourgon',3.8,10.2,0.,15)],
 an=[('pu_muret_b',-8.4,1.6,0.,90),('pu_muret_b',8.6,-4.2,0.,90),('pu_muret_b',11.6,10.4,0.,0),('pu_bobine',9.6,-11.3,0.,0),('pu_bobine',12.,-11.3,0.,0),('break_bleu',-1.6,9.6,0.,0)],
 tr=[*[('pu_transfo',x,-7.4,0.,90) for x in(-13.7,-7.1,-.5)],('pu_poteau',8.2,5.5,0.,0),('pu_poteau',19.6,5.5,None,0),('pu_bobine',7.4,-12.,0.,0),('pu_bobine',10.,-12.,0.,0),('pu_muret',-17.4,1.6,0.,90),('pu_muret',10.6,-5.4,0.,0),('br_camion_b',11.6,1.,0.,0)])
DEDANS=DEDAN[QUI];DEHORS=DEHO[QUI];SHOP=dict(ci=[-11.,-5.,None,0],an=[9.,9.5,None,0],tr=[5.8,-8.4,None,0])[QUI];DEPART=dict(ci=(-9.,-7.),an=(9.,3.),tr=(6.,-4.))[QUI]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
