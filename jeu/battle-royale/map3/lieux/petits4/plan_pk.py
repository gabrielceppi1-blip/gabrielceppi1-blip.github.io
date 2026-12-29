"""plan_pk.py : LA CASSE (cs) et LE TERRAIN VAGUE (tg), 29 dec. La variable PU dit lequel. Repere (u, v) du lieu, W = vers la carte.
LA CASSE : brique, tole bleu gris, jaune ; repere : la grue a aimant. TERRAIN VAGUE : brique, pierre claire, couleurs de la fresque ; repere : la cheminee."""
import json,math,os,numpy as np
QUI=os.environ.get('PU','cs');NOM=dict(cs='LA CASSE',tg='LE TERRAIN VAGUE')[QUI];DZ=dict(cs=-.2,tg=.35)[QUI]
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']+DZ;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
BATI=dict(cs=dict(atelier=dict(u=9.5,v=6.5,a=0,P=rc(-9,9,-6,6)),grue=dict(u=7.5,v=-12.,a=0,P=rc(-1.9,1.9,7.7,8.5))),
 tg=dict(usine=dict(u=-8.,v=8.2,a=0,P=rc(-10,10,-5.5,5.5))))
OU={n:q for q,b in BATI.items() for n in b};BAT=BATI[QUI]
# le chemin : du bord de la cour (A) au bout de la vraie route (B) ; h = hauteur de la route la-bas
CHEM=dict(cs=((-13.5,8.),(-27.,20.8),-3.56),tg=((13.,-12.5),(25.1,-24.3),-.69))[QUI]
def pente(u,v):
    u=np.asarray(u,float);v=np.asarray(v,float);(a,b),(c,d),h=CHEM;l=math.hypot(c-a,d-b);x,y=(c-a)/l,(d-b)/l;s=(u-a)*x+(v-b)*y;w=abs(-(u-a)*y+(v-b)*x);t=np.clip(s/(l-1.2),0,1);t=t*t*(3-2*t);return np.where((w<5.5)&(s>0),(h-.03)*t-.06*np.clip((s-l+1.6)/1.6,0,1),0.)
def pente_s(u,v): (a,b),(c,d),h=CHEM;l=math.hypot(c-a,d-b);x,y=(c-a)/l,(d-b)/l;s=(u-a)*x+(v-b)*y;t=np.clip(s/(l-1.2),0,1);return h*t*t*(3-2*t),abs(-(u-a)*y+(v-b)*x)      # la meme pente, partout, et l'ecart au chemin
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
# la cloture de tole de la casse : le coin nord-ouest est coupe, le portail y regarde le chemin
X0,X1,Y0,Y1=-17.5,20.5,-23.2,14.2;_d=(27.-13.5)/(20.8-8.);COIN=((X0,8.+(X0+13.5)*_d),(-13.5+(Y1-8.)/_d,Y1));CLOP=[(X0,Y0),(X1,Y0),(X1,Y1),COIN[1],COIN[0]];OUVRE=(-7.6,-2.8)     # la 2e ouverture, a l'est
TER=dict(u=-6.,v=-8.2,lx=9.5,ly=5.25)      # le terrain de basket
def _flou(sh,P,g,a=.5):
    """the outline moved a little, like a real edge of earth"""
    r=np.random.default_rng(g);c=np.array(P.segmentize(1.3).exterior.coords)[:-1];n=len(c);k=np.arange(n);d=sum(r.normal()*np.sin(2*math.pi*f*k/n+r.uniform(0,6))/f**.5 for f in range(3,22));d=d/np.abs(d).max()*a;t=np.roll(c,-1,0)-np.roll(c,1,0);t/=np.linalg.norm(t,axis=1)[:,None];return sh.Polygon(c+np.stack([t[:,1],-t[:,0]],1)*d[:,None]).buffer(0)
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);v=sh.Polygon();rond=lambda x0,y0,x1,y1,r:sh.box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=6);ch=sh.LineString(CHEM[:2]).buffer(2.1,cap_style='flat')
    if QUI=='cs': bat=pos('atelier',sh.Polygon(BAT['atelier']['P']));ru=_flou(sh,sh.Polygon(CLOP).buffer(.55,quad_segs=3),3,.18)
    else: bat=pos('usine',sh.Polygon(BAT['usine']['P']));ru=_flou(sh,sh.union_all([rond(-20.6,-16.6,21.6,8.,5.),rond(-20.6,-10.,8.4,15.8,4.)]),5,.85)
    ru=sh.union_all([ru,ch]).buffer(.8,quad_segs=3).buffer(-.8,quad_segs=3);return dict(bat=bat,ru=ru,da=v,bk=v,al=v,sp=v,jonc=v)
ARBRES=dict(cs=[(-22.,-12.,'bouleau'),(-22.,-20.,'hetre'),(25.,6.,'hetre'),(24.5,-17.,'bouleau'),(3.,19.,'bouleau')],tg=[(-14.,-19.,'jeune'),(-7.5,-19.,'jeune'),(-1.,-19.,'jeune'),(-24.,-4.,'jeune'),(-24.,5.,'jeune'),(12.,14.5,'jeune'),(18.5,12.,'jeune')])[QUI]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',jeune='arbre_bouleau',hetre='arbre_hetre')
F0,F1=.02,3.
DEDAN=dict(cs=[('atelier','ml_mb_bureau',5.6,4.7,F1,180),('atelier','ml_mb_chaisebureau',5.6,3.7,F1,0),('atelier','ml_mb_casier',8.35,3.4,F1,-90),('atelier','pk_etabli',-8.3,.6,F0,-90),('atelier','pk_etabli',-8.3,-3.2,F0,-90),('atelier','pk_pont',-.2,-2.2,F0,90),('atelier','pk_auto',5.9,-2.5,F0,90),('atelier','pk_etabli',6.4,5.3,F0,180)],tg=[])
_V=(-5.9,-11.9,-17.9);_U=(-11.6,-6.6,-1.6)      # 3 lignes, 3 piles de 2 voitures par ligne, 4 m entre les lignes
DEHO=dict(cs=[*[('pk_pile_%d'%((i*2+j*3)%5+1),u,v,0.,180*((i+j)%2)) for j,v in enumerate(_V) for i,u in enumerate(_U)],('pk_pneus',14.2,-14.6,0.,0),('pk_pneus',14.2,-18.4,0.,0)],
 tg=[('pk_panier',TER['u']-TER['lx']-.9,TER['v'],0.,0),('pk_panier',TER['u']+TER['lx']+.9,TER['v'],0.,180),('pk_fresque',11.6,3.6,0.,0),('pk_bus',18.6,-4.2,0.,-90)])
DEDANS=DEDAN[QUI];DEHORS=DEHO[QUI];SHOP=dict(cs=[12.,-4.,None,0],tg=[9.5,-6.,None,0])[QUI];DEPART=dict(cs=(-10.,0.),tg=(-10.,-.6))[QUI]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
