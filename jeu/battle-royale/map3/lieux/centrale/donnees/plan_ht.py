"""plan_ht.py : plan cote de HAUTE-TENSION, la centrale (u, v en metres dans le repere du lieu, z local 0 = sol lisse pres du batiment) et lignes de tir sur le plan.
 python plan_ht.py place -> cherche les ecrans (ecrans.json), chiffres, essai/plan.png ; python plan_ht.py -> chiffres seuls. Python de Blender (numba, scipy, PIL)."""
import json,math,os,random,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/centrale/';NOM='HAUTE-TENSION'
_p=next(l for l in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if l['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)];rond=lambda r,n=24:[(r*math.cos(2*math.pi*(i+.5)/n),r*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)]
def tourne(P,u,v,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
# P : emprise ; Z : hauteurs des niveaux ou l'on marche ; plein : arrete la vue au sol ; h : hauteur hors tout ; quoi : ce que l'equipe suivante modele
BAT={
 'tour_a':dict(u=84.,v=-56.,a=0,P=rond(18.),Z=[0.,4.5,11.,18.],plein=1,h=50.,quoi="tour de refroidissement OUVERTE : on entre par 4 arches de 5 m ; dedans, bassin vide de 1,2 m, piliers, passerelle en anneau a 4,5 m, echelle-escalier jusqu'a une breche a 18 m d'ou l'on voit tout le lieu"),
 'tour_b':dict(u=99.,v=-9.,a=0,P=rond(15.5),Z=[0.],plein=1,h=44.,quoi="tour de refroidissement sur pieds inclines (vide de 3 m), bassin plein d'eau, un chemin de 2 m la traverse ; bande rouge et blanche en haut"),
 'tour_c':dict(u=39.,v=-63.,a=0,P=rond(12.5),Z=[0.,5.,9.5],plein=1,h=22.,quoi="tour en demolition, coupee en biais de 22 a 8 m : echafaudage dehors, dalle a 5 m, on tire par la cassure"),
 'turbines':dict(u=-22.,v=20.,a=0,P=rc(-28,28,-11.5,11.5),Z=[0.,5.,10.,15.5],plein=1,h=18.,quoi="salle des turbines : 3 groupes bleus de 9 m en file, mezzanine en U a 5 m, pont roulant jaune praticable a 10 m, toit a lanterneaux ; 6 entrees, grande porte de 5 m a l'ouest"),
 'chaudiere':dict(u=24.,v=16.,a=0,P=[(-14,-13),(12,-13),(12,3),(6,3),(6,13),(-14,13)],Z=[0.,6.,12.,18.,24.],plein=1,h=30.,quoi="bloc chaudiere en gradins, le plus haut a l'est : charpente ouverte orange, passerelles a chaque niveau, escalier exterieur en zigzag"),
 'controle':dict(u=-14.,v=-24.,a=-9,P=[(-13,-7),(9,-7),(13,-3),(13,3),(9,7),(-13,7)],Z=[0.,3.6,7.2,10.8],plein=1,h=12.,quoi="salle de controle : au 1er, un arc de pupitres devant une grande vitre arrondie ; passerelle fermee a 5 m vers les turbines ; toit en terrasse"),
 'bureaux':dict(u=-62.,v=57.,a=7,P=[(-17,-5.5),(17,-5.5),(17,5.5),(3,5.5),(3,12),(-6,12),(-6,5.5),(-17,5.5)],Z=[0.,3.4,6.8,10.2],plein=1,h=11.4,quoi="bureaux en T, 3 niveaux et toit, facade creme et menthe, auvent, cage d'escalier vitree dans l'aile"),
 'atelier':dict(u=8.,v=-49.,a=14,P=rc(-11,11,-6.5,6.5),Z=[0.,4.,7.6],plein=1,h=9.,quoi="atelier et magasin : toit en dents de scie, mezzanine, 3 portes de garage dont une ouverte"),
 'pompes':dict(u=-122.,v=67.,a=38,P=rc(-8,8,-5,5),Z=[-3.2,0.,3.6],plein=1,h=5.,quoi="prise d'eau au bord de la riviere : fosse a vannes a -3,2 m, grilles, toit-terrasse, gros tuyau qui part vers la salle des turbines, escalier jusqu'a l'eau"),
 'chateau':dict(u=26.,v=56.,a=0,P=rond(4.6,12),Z=[0.,19.],plein=1,h=27.,quoi="chateau d'eau : fut a facettes, escalier en colimacon dedans, galerie a 19 m sous la cuve bleue et blanche"),
 'citerne_a':dict(u=-84.,v=22.,a=0,P=rond(6.2,16),Z=[8.4],plein=1,h=9.,quoi="citerne rouge brique, escalier en spirale, toit praticable"),
 'citerne_b':dict(u=-80.,v=6.5,a=0,P=rond(5.,16),Z=[6.2],plein=1,h=7.,quoi="citerne blanche plus basse, passerelle vers la premiere"),
 'garde':dict(u=-40.,v=-52.,a=5,P=rc(-5,5,-3.2,3.2),Z=[0.,3.2],plein=1,h=4.2,quoi="poste de garde a l'entree sud, barriere, toit atteint par une echelle"),
 'cantine':dict(u=2.,v=62.,a=-6,P=[(-10,-5),(10,-5),(10,5),(0,5),(-10,1)],Z=[0.,3.8],plein=1,h=5.,quoi="cantine : baie vitree, tables, cuisine, terrasse sur le toit avec parasols")}
# poste electrique a ciel ouvert : 5 transformateurs entre des murs pare-feu, portiques au-dessus (rien ne bloque sous 5 m sauf ce qui suit)
POSTE=dict(u=-68.,v=-30.,l=30.,w=26.,portiques=[(-82,-30),(-68,-30),(-54,-30)],h=13.)
FIXES=[('transfo',-82,-22,0),('transfo',-70,-24,0),('transfo',-58,-22,0),('transfo',-76,-40,90),('transfo',-60,-41,0),('mur_feu',-76.2,-23,90),('mur_feu',-64,-23,90),('mur_feu',-52,-21,90),('mur_feu',-68,-39.5,90),('mur_feu',-52.5,-38,88),('mur_feu',-88,-37,90),('local_relais',-86,-10,0),
 # gros tuyaux poses au sol (diametre 2,2 m) : on passe dessous par les fosses ou dessus par les ponts, tous les 12 m
 ('tuyau',44,-18,-42),('tuyau',54,-27,-42),('tuyau',66,-22,8),('tuyau',78,-19,8),('tuyau',30,-28,80),('tuyau',28,-40,80),('tuyau',-99,45,-18),('tuyau',-92,40,-18),
 ('camion',-60,37,92),('camion',52,6,70),('bobines',-34,-6,8),('bobines',62,-2,30),('cuve',14,-24,0),('cuve',18.5,-30,0),('cuve',58,-78,0),('cuve',112,-40,0),('camion',108,-64,75),('conteneurs',64,-86,4),('conteneurs',20,-75,8),('haie',-30,44,3),('haie',-10,46,-2),('haie',-86,50,84),('bus',-36,60,96),('haie',-92,66,60),('haie',26,38,2),
 # annexes de 4 x 5 m collees aux longues facades : elles cassent le mur nu et les vues qui le longent
 ('annexe',-30,33.6,0),('annexe',-17,33.6,0),('annexe',-24,6.4,0),('annexe',0,6.4,0),('annexe',31,1.2,0),('annexe',-74,49.5,7),('annexe',-60,49.6,7),
 # bosquets et rochers dehors de la route, contre le bord du lieu
 ('bosquet',-116,3,4),('bosquet',-116,-33,-8),('bosquet',-88,-68,60),('bosquet',-47,-73,84),('bosquet',8,-73,80),('bosquet',-88,87,70),('bosquet',-67,90,88),('bosquet',-34,90,92),('bosquet',2,88.6,84),('bosquet',46,56,4),('bosquet',49,34,8),('bosquet',84,17,86),('bosquet',117,-25,4),('bosquet',119,-72,10),('bosquet',42,-86,60)]
# la route qui fait le tour : camions, murs et portails en chicane, 4 m restent ouverts
ROUTE=[('mur12',-107.5+4.6+3,-20,0),('camion',-112.5,-13,8),('mur12',-99.5,14,2),('camion',-113.,21,-6),('mur12',-20,71.0,90),('camion',-13,84.,92),('mur12',-48,71.6,92),('camion',-55,85.2,88),('mur12',-78,70.6,88),('mur12',-71,-54.5,90),('camion',-64,-69,94),('camion',14.6,71.8,90),('mur12',17,84.6,86)]
HAUTS=dict(transfo=(3.4,2.2),mur_feu=(4.6,.25),local_relais=(4.2,2.6),tuyau=(6.,1.15),camion=(5.6,1.3),bobines=(3.4,1.3),cuve=(2.6,2.6),conteneurs=(6.1,1.25),haie=(6.,.6),bus=(6.,1.3),mur12=(6.1,.25),palissade=(6.1,.2),portique_bas=(5.,.8),annexe=(2.,2.6),bosquet=(4.6,2.))
MODS=['tuyau','bosquet','haie','camion','mur_feu','conteneurs','bosquet','palissade','mur12','transfo','haie','cuve']
PORTES=dict(turbines=[(-29,0),(29.2,-7),(-14,-12.5),(12,-12.5),(-18,12.5),(16,12.5)],chaudiere=[(-6,-14),(13,-5),(-4,14)],controle=[(-14,0),(4,-8),(-2,8)],bureaux=[(-8,-6.5),(10,-6.5),(-1.5,13),(18,0)],atelier=[(-4,-7.5),(6,-7.5),(12,2),(0,7.5)],pompes=[(-3,-6),(9,0)],garde=[(0,4.2),(6,0)],cantine=[(-4,-6),(6,6),(11,0)],chateau=[(0,-5.8)],tour_a=[(0,19.5),(19.5,0),(-19.5,0),(0,-19.5)],tour_b=[(-17,0),(0,17),(0,-17)],tour_c=[(-14,0),(0,14)])
cont=lambda n:tourne(BAT[n]['P'],BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])
CONTOUR=[L(*p[:2]) for p in _p['contour']]
def dseg(U,V,a,b): dx,dy=b[0]-a[0],b[1]-a[1];t=np.clip(((U-a[0])*dx+(V-a[1])*dy)/(dx*dx+dy*dy+1e-9),0,1);return np.hypot(U-a[0]-dx*t,V-a[1]-dy*t)
def dedans(P,U,V):
    r=np.zeros(np.shape(U),bool)
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
        k=(y0>V)!=(y1>V);r^=k&(U<(x1-x0)*(V-y0)/((y1-y0) or 1e-9)+x0)
    return r
def dpoly(U,V,P): d=np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(P,P[1:]+P[:1])]);return np.where(dedans(P,U,V),-d,d)
def routes():
    G=json.load(open(S+'equipes/final/pret3/m2_jeu.json'));o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<175: o.append(P)
    return o
def ecrans(): f=D+'donnees/ecrans.json';return [tuple(e) for e in json.load(open(f))] if os.path.exists(f) else []
rect=lambda n,u,v,a:tourne(rc(-HAUTS[n][0],HAUTS[n][0],-HAUTS[n][1],HAUTS[n][1]),u,v,a)
if __name__=='__main__':
    from numba import njit
    from PIL import Image,ImageDraw
    from scipy import ndimage as nd
    pas=.5;U0,V0=-150.,-115.;u=np.arange(U0,150,pas);v=np.arange(V0,115,pas);U,V=np.meshgrid(u,v,indexing='ij');Z=dedans(CONTOUR,U,V)|(dpoly(U,V,cont('pompes'))<6);RO=np.full(U.shape,1e9)
    for P in routes():
        for a,b in zip(P,P[1:]):
            if abs(a[0])<190 and abs(a[1])<160: RO=np.minimum(RO,dseg(U,V,a,b))
    Z&=RO>4.;M=np.zeros(U.shape,bool);BM=np.zeros(U.shape,bool)
    for n in BAT: BM|=dpoly(U,V,cont(n))<.1
    # les tours a et b se traversent a pied : le mur arrete la vue, l'interieur ne compte pas
    M|=BM
    for q in FIXES+ROUTE: M|=dpoly(U,V,rect(*q))<.1
    @njit
    def tire(M,Z,P,nd_,lim):
        r=np.zeros((len(P),nd_),np.float32)
        for i in range(len(P)):
            for d in range(nd_):
                a=2*np.pi*d/nd_;c,s=np.cos(a),np.sin(a);t=1
                while True:
                    x=int(P[i,0]+c*t);y=int(P[i,1]+s*t)
                    if x<0 or y<0 or x>=M.shape[0] or y>=M.shape[1] or M[x,y]: break
                    if Z[x,y]: r[i,d]=t
                    t+=1
        return r
    @njit
    def note(Q,DI,LG,viv,X,Y,ca,sa,hw,tue):
        n=0
        for i in range(len(Q)):
            if not viv[i]: continue
            k=DI[i,0]*sa-DI[i,1]*ca
            if abs(k)<.25: continue
            dx=X-Q[i,0];dy=Y-Q[i,1];t=(dx*sa-dy*ca)/k;w=(dx*DI[i,1]-dy*DI[i,0])/k
            if t>4 and t<44 and t<LG[i]-3 and abs(w)<hw:
                n+=1
                if tue: viv[i]=False
        return n
    @njit
    def cherche(Q,DI,LG,viv,CX,OK,hw):
        b=(0,0,0)
        for g in range(len(CX)):
            for o in range(12):
                if OK[g,o]:
                    a=np.pi*o/12;n=note(Q,DI,LG,viv,CX[g,0],CX[g,1],np.cos(a),np.sin(a),hw,False)
                    if n>b[0]: b=(n,g,o)
        return b
    def stats(k=1):
        LIB=Z&~M;P=np.argwhere(LIB[::6,::6])*6;r=tire(M,Z,P,96,45)*pas;return LIB,P,r,100*(r>45).mean(),100*(r.max(1)>45).mean()
    PO=np.array([tourne([q],BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])[0] for n,Q in PORTES.items() for q in Q]);E_=[]
    if 'place' in sys.argv:
        rng=random.Random(7);print('avant ecrans : %.2f %% des directions, %.0f %% des places'%stats()[3:])
        for k in range(150):
            if k%5==0:
                LIB=Z&~M;P=np.argwhere(LIB[::8,::8])*8;r=tire(M,Z,P,72,45)*pas;i,d=np.nonzero(r>45);Q=P[i]*pas+np.array([U0,V0]);an=2*np.pi*d/72;DI=np.stack([np.cos(an),np.sin(an)],1);LG=r[i,d].astype(float);viv=np.ones(len(Q),bool);pl=len(np.unique(i))/len(P)
                if pl<.07: break
            LA=nd.distance_transform_edt(~M)*pas;Zi=nd.distance_transform_edt(Z)*pas;CX=np.argwhere(Z[::5,::5])*5*pas+np.array([U0,V0]);best=(0,)
            for n in(MODS[k%len(MODS)],MODS[(k+5)%len(MODS)]):
                hl,hw=HAUTS[n];OK=np.zeros((len(CX),12),bool)
                for o in range(12):
                    a=math.pi*o/12;g=np.ones(len(CX),bool)
                    for s_ in np.linspace(-hl,hl,9):
                        x=CX[:,0]+s_*math.cos(a);y=CX[:,1]+s_*math.sin(a);ii=np.clip(((x-U0)/pas).astype(int),0,M.shape[0]-1);jj=np.clip(((y-V0)/pas).astype(int),0,M.shape[1]-1);g&=(LA[ii,jj]>hw+1.5)&(Zi[ii,jj]>hw+.4)&(np.min(np.hypot(x[:,None]-PO[None,:,0],y[:,None]-PO[None,:,1]),1)>2.6+hw)
                    OK[:,o]=g
                c,g,o=cherche(Q,DI,LG,viv,CX,OK,hl*.95)
                if c>best[0]: best=(c,n,CX[g],o)
            if best[0]<3: continue
            _,n,(X,Y),o=best;t=o*15+rng.uniform(-3,3);E_.append((n,round(float(X),1),round(float(Y),1),round(t,1)));M|=dpoly(U,V,rect(*E_[-1]))<.1;a=math.radians(t);note(Q,DI,LG,viv,float(X),float(Y),math.cos(a),math.sin(a),HAUTS[n][0],True)
        json.dump(E_,open(D+'donnees/ecrans.json','w'))
    else:
        E_=ecrans()
        for q in E_: M|=dpoly(U,V,rect(*q))<.1
    LIB,P,r,di,pl=stats();print('ecrans',len(E_),{n:sum(e[0]==n for e in E_) for n in HAUTS if any(e[0]==n for e in E_)});print('LIGNES : surface libre %.0f m2 ; directions a plus de 45 m %.2f %% ; PLACES qui en ont une %.1f %% ; pire %.0f m'%(LIB.sum()*pas*pas,di,pl,r.max()))
    a=nd.distance_transform_edt(~M)*pas;print('ABRI haut : moyenne %.1f m, pire %.1f m, plus de 8 m : %.1f %% du sol'%(a[LIB].mean(),a[LIB].max(),100*(a[LIB]>8).mean()));lab,nb=nd.label(nd.distance_transform_edt(~M)*pas>.5);main=np.bincount(lab[LIB]).argsort()[::-1];print('SOL d un seul tenant : %.1f %%'%(100*np.bincount(lab[LIB])[main[main>0][0]]/LIB.sum()))
    for i,n in enumerate(BAT):
        for m in list(BAT)[i+1:]:
            d=min(dpoly(np.array(p[0]),np.array(p[1]),cont(m)) for p in cont(n));d<3 and print('PRES',n,m,round(float(d),1))
        d=min(float(np.min(np.hypot(*(np.array(q)-p)))) if 0 else float(min(dseg(np.array(p[0]),np.array(p[1]),a_,b_) for R_ in routes() for a_,b_ in zip(R_,R_[1:]) if abs(a_[0])<190)) for p in cont(n));d<5 and print('ROUTE sur',n,round(d,1));n!='pompes' and not all(dedans(CONTOUR,np.array(p[0]),np.array(p[1])) for p in cont(n)) and print('SORT DU CONTOUR',n)
    for q in FIXES+ROUTE:
        for n in BAT: d=min(float(dpoly(np.array(p[0]),np.array(p[1]),cont(n))) for p in rect(*q));d<.6 and q[0]!='annexe' and print('TOUCHE',q[:3],n,round(d,1))
    I=np.full(U.shape+(3,),(120,160,110),'u1');I[Z]=(216,208,190);I[RO<=4]=(120,120,124);I[M]=(96,84,76);I[BM]=(176,96,72);w=np.zeros(U.shape,bool)
    for p,m in zip(P,r.max(1)):
        if m>45: I[p[0]-2:p[0]+3,p[1]-2:p[1]+3]=(236,196,60)
    im=Image.fromarray(I.transpose(1,0,2)[::-1]).resize((1200,920),0);d=ImageDraw.Draw(im);[d.text(((b['u']+145)*4,(115-b['v'])*4),n,fill=(255,255,255)) for n,b in BAT.items()];im.save(D+'essai/plan.png')
