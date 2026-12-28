"""plan_ht.py : plan de HAUTE-TENSION (u, v en metres dans le repere du lieu ; centre, tour, contour lus dans plan3.json). Lu par lieu_ht, bat_ht, verifie_ht, pose.
 python plan_ht.py place -> cherche les ecrans ranges (ecrans.json) ; sans rien : chiffres et essai/plan.png"""
import json,math,os,random,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/centrale/';NOM='HAUTE-TENSION'
_p=next(l for l in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if l['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)];rond=lambda r,n=24:[(r*math.cos(2*math.pi*(i+.5)/n),r*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)]
def tourne(P,u,v,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
def ruban(P,w):
    """a thick line as one outline"""
    g,d=[],[]
    for i,p in enumerate(P):
        a=P[max(0,i-1)];b=P[min(len(P)-1,i+1)];l=math.dist(a,b);n=(-(b[1]-a[1])/l*w,(b[0]-a[0])/l*w);g.append((p[0]+n[0],p[1]+n[1]));d.append((p[0]-n[0],p[1]-n[1]))
    return d+g[::-1]
# les conduites d'eau, en coordonnees du lieu ; portiques (s le long du tuyau, largeur libre, hauteur libre)
CONDUITE=dict(conduite_a=[(68.2,-48.2),(55.,-37.),(27.,-35.),(21.,-17.),(3.5,1.),(3.5,8.4)],conduite_b=[(86.,-13.4),(62.,-15.),(44.,-9.),(33.,3.3)])
CENTRE_C={n:(round(sum(p[0] for p in P)/len(P),1),round(sum(p[1] for p in P)/len(P),1)) for n,P in CONDUITE.items()}
# P : emprise ; Z : niveaux ou l'on marche ; plein : arrete la vue ; sol : le terrain est aplani dessous ; grp : batiments relies par une passerelle, meme altitude
B_=lambda u,v,a,P,Z,plein=1,sol=1,grp=None,z=None:dict(u=u,v=v,a=a,P=P,Z=Z,plein=plein,sol=sol,grp=grp,z=z)
BAT=dict(tour_a=B_(84.,-56.,0,rond(18.4),[0.,4.5,11.,18.]),tour_b=B_(99.,-9.,0,rond(15.8),[0.]),tour_c=B_(39.,-63.,0,rond(12.8),[0.,5.,9.5]),
 turbines=B_(-22.,20.,0,[(-28,-11.5),(-3,-11.5),(-3,-17),(5,-17),(5,-11.5),(28,-11.5),(28,11.5),(17,11.5),(17,18),(9,18),(9,11.5),(-11,11.5),(-11,18),(-19,18),(-19,11.5),(-28,11.5)],[0.,5.,10.,15.5],grp=1),chaudiere=B_(24.,16.,0,[(-14,-13),(12,-13),(12,3),(6,3),(6,13),(-14,13)],[0.,5.,10.,15.5,21.],grp=1),
 controle=B_(-14.,-24.,-9,[(-13,-7),(9,-7),(13,-3),(13,3),(9,7),(-13,7)],[0.,3.6,7.2],grp=1),bureaux=B_(-62.,57.,7,[(-17,-5.5),(17,-5.5),(17,5.5),(3,5.5),(3,12),(-6,12),(-6,5.5),(-17,5.5)],[0.,3.4,6.8,10.2]),
 atelier=B_(8.,-49.,14,rc(-11,11,-6.5,6.5),[0.,4.]),pompes=B_(-122.,67.,38,rc(-8,8,-5,5),[0.,3.6]),chateau=B_(26.,56.,0,rond(4.8,12),[0.,19.]),
 citerne_a=B_(-84.,22.,0,rond(6.4,16),[8.4]),citerne_b=B_(-80.,6.5,0,rond(5.2,16),[6.2]),garde=B_(-40.,-52.,5,rc(-5,5,-3.2,3.2),[0.,3.2]),cantine=B_(2.,62.,-6,[(-10,-5),(10,-5),(10,5),(0,5),(-10,1)],[0.,3.8]),
 poste=B_(-68.,-31.,0,rc(-17,17,-13.5,13.5),[0.],0),halle=B_(68.,4.,0,rc(-9.5,9.5,-6,6),[0.,4.],grp=1),galerie=B_(-63.,-10.5,0,rc(-17,23,-1.9,1.9),[0.,3.1]),
 **{n:B_(*CENTRE_C[n],0,[(x-CENTRE_C[n][0],y-CENTRE_C[n][1]) for x,y in ruban(P,1.3)],[0.]) for n,P in CONDUITE.items()})
# les rues du dedans (axe) : asphalte, 6 m
RUES=[[(-106,-3),(-88,-3.2),(-64,-4.),(-44,-1.5),(-20,-4.5),(4,-4.),(20,-9),(44,-22),(58,-31)],[(-30,-64),(-31.5,-46),(-34,-26),(-37,-3)],[(-26,79),(-26,56),(-32,41),(-50,38),(-58,29),(-58,-3)],[(17,78),(17,48),(30,37),(45,29),(48,18),(47.5,-6),(44,-22)]]
PORTES=dict(turbines=[(-29,0),(29.2,-7),(-14,-12.5),(14,-12.5),(-4,12.5),(22,12.5),(-15,19),(13,19),(1,-18)],chaudiere=[(-6,-14),(13,-5),(-4,14)],controle=[(-14,0),(-4,-8),(-2,8)],bureaux=[(-8,-6.5),(10,-6.5),(-1.5,13),(18,0)],atelier=[(-4,-7.5),(6,-7.5),(12,2),(0,7.5)],pompes=[(-3,-6),(9,0)],garde=[(0,4.2),(6,0)],cantine=[(-4,-6),(6,6),(11,0)],chateau=[(0,-5.8)],tour_a=[(0,20.),(20.,0),(-20.,0),(0,-20.)],tour_b=[(-18,0),(18,0),(0,17),(0,-17)],tour_c=[(-14.5,0),(14.5,0)],halle=[(0,-7.5),(0,7.5),(10.5,0)],galerie=[(-18.5,0),(24.,0),(-6,3),(6,-3)],citerne_a=[(7.6,-3)],citerne_b=[(6.5,-3)])
def portes(): return [tourne([q],BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])[0] for n,P in PORTES.items() for q in P]
contour_b=lambda n:tourne(BAT[n]['P'],BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])
CONTOUR=[L(*p[:2]) for p in _p['contour']];contour_l=lambda G=None:CONTOUR
def dseg(U,V,a,b): dx,dy=b[0]-a[0],b[1]-a[1];t=np.clip(((U-a[0])*dx+(V-a[1])*dy)/(dx*dx+dy*dy+1e-9),0,1);return np.hypot(U-a[0]-dx*t,V-a[1]-dy*t)
def mini(L_):
    """the smallest of many maps, one at a time in memory (the list of all of them took 2 GB)"""
    o=None
    for q in L_: o=np.array(q,float) if o is None else np.minimum(o,q)
    return o
def dligne(U,V,P):
    x0,x1,y0,y1=np.min(U)-200,np.max(U)+200,np.min(V)-200,np.max(V)+200;Q=[(a,b) for a,b in zip(P,P[1:]) if max(a[0],b[0])>x0 and min(a[0],b[0])<x1 and max(a[1],b[1])>y0 and min(a[1],b[1])<y1] or list(zip(P,P[1:]))[:1];return mini(dseg(U,V,a,b) for a,b in Q)
def dedans(P,U,V):
    r=np.zeros(np.shape(U),bool)
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
        k=(y0>V)!=(y1>V);r^=k&(U<(x1-x0)*(V-y0)/((y1-y0) or 1e-9)+x0)
    return r
def dpoly(U,V,P): d=mini(dseg(U,V,a,b) for a,b in zip(P,P[1:]+P[:1]));return np.where(dedans(P,U,V),-d,d)
def routes(G=None,ray=175):
    G=G or json.load(open(S+'equipes/final/pret3/m2_jeu.json'));o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<ray: o.append(P)
    return o
drue=lambda U,V:mini(dligne(U,V,P) for P in RUES)
coeur=lambda G,U,V:dedans(CONTOUR,U,V)|(dpoly(U,V,contour_b('pompes'))<6)
TAL=8.2                                       # axe du talus plante, en metres depuis l'axe de la route
def merlon(dr,ru,db,n=0.):
    """grass banks on both sides of the ring road (height): low and soft, a hedge grows on the crest; open where a street crosses and near a house"""
    s=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));return (1.35+.25*n)*s(1-np.abs(dr-TAL)/3.9)**.8*s((ru-4.6)/3.)*s((db-2.4)/2.5)
BUTTE=(7.2,4.8,1.5)
def butte(U,V,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);x=((U-u)*c+(V-v)*s)/BUTTE[0];y=(-(U-u)*s+(V-v)*c)/BUTTE[1];r=np.clip(np.hypot(x,y),0,1);return BUTTE[2]*(1-r*r)**1.5
def haies(G=None):
    """the hedge of the road: five lengths of 4.2 m near the road, a hedge across, five lengths farther away… and a gap of 3 m at each change"""
    R_=routes(G);dr=lambda q:min(float(dligne(np.array(q[0]),np.array(q[1]),P)) for P in R_);o=[]
    def met(m,a,ec=3.3):
        if dr(m)>5.2 and float(drue(*map(np.array,m)))>6. and min(float(dpoly(np.array(m[0]),np.array(m[1]),contour_b(b))) for b in BAT)>3.4 and float(dpoly(np.array(m[0]),np.array(m[1]),CONTOUR))<2.5 and all(math.dist(m,z[:2])>ec for z in o): o.append((round(m[0],2),round(m[1],2),round(a,1)))
    for ip,P in enumerate(R_):
        Q=[];[Q.extend([(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m)]) for a,b in zip(P,P[1:]) for m in [max(1,int(math.dist(a,b)/.5))]]
        N=[]
        for i in range(3,len(Q)-3): e=(Q[i+3][0]-Q[i-3][0],Q[i+3][1]-Q[i-3][1]);l=math.hypot(*e) or 1.;N.append((Q[i],(e[0]/l,e[1]/l)))
        for sg in(1,-1):
            i=12 if sg>0 else 34;k=0
            while i<len(N)-10:
                p,e=N[i];g=k//5;loin_=g%2;d=(9.9 if loin_ else 6.3);an=math.degrees(math.atan2(e[1],e[0]))
                if abs(p[0])<150 and abs(p[1])<115:
                    w=lambda q:(p[0]-e[1]*q*sg,p[1]+e[0]*q*sg)
                    if k%5==0: met(w(6.5),an+90,2.);met(w(10.7),an+90,2.);met(w(14.6),an+90,2.);i+=5;p,e=N[min(i,len(N)-1)]
                    met((p[0]-e[1]*d*sg,p[1]+e[0]*d*sg),an)
                k+=1;i+=8 if k%5 else 11
    return o
# demi-cotes des objets hauts
HAUTS=dict(ht_bois=(4.,1.),ht_bois2=(4.,1.),ht_camion=(5.4,1.3),ht_camion2=(5.6,1.3),ht_bobines=(4.3,1.),ht_cuve=(2.5,2.5),ht_cuve2=(3.9,1.5),ht_mur=(4.6,.3),ht_mur2=(4.6,.3),ht_groupe=(3.1,1.2),ht_tuyaux=(3.6,1.7),ht_rotor=(3.6,1.2),ht_remorque=(5.8,1.4),butte=(3.2,1.5),ht_armoires=(2.2,.5),ht_haie=(2.1,.65),ht_barrage=(3.1,.35))
# ensembles ranges, poses a la main : (nom, u, v, tour)
MIS=[('ht_bois',38.4,55.6,0),('ht_bois2',38.8,40.4,0),('ht_bois2',33.2,24.4,90),('ht_bois',37.,24.4,90),('ht_bois',58,-4.5,0),('ht_bois2',66.6,-4.5,0),('ht_bois',62,13.8,0),
 ('ht_bobines',-43.5,-20,90),('ht_bobines',-44,-31,90),('ht_remorque',-60,-52,0),('ht_mur2',-76,-50.5,0),('ht_groupe',-92,-20,90),('ht_groupe',-92,-34,90),
 ('ht_rotor',-4,-41,14),('ht_tuyaux',25.4,-43.,14),('ht_tuyaux',25.6,-51.2,14),('ht_armoires',-3,-54.5,104),
 ('ht_cuve',57,-50,0),('ht_cuve',61.5,-56,0),('ht_cuve',57,-63,0),('ht_cuve2',112,-37,75),('ht_cuve2',60,-79,8),('ht_camion',48,-45.6,-12),('ht_camion2',51.5,13,92),('ht_camion2',-66,42.,4),('ht_camion',-20,50,88),
 ('ht_mur',-20,43,0),('ht_mur2',12,38,90),('ht_mur',-44,48,90),('ht_mur2',-88,38,90),('ht_mur',-70,30,90),('ht_mur2',-98,8,90),('ht_mur',-64,8,90),('ht_mur',72,-24,90),('ht_mur2',90,-31,0),('ht_cuve',-70,18,0)]
ROUTE=[]
def ecrans(): f=D+'donnees/ecrans.json';return [tuple(e) for e in json.load(open(f))] if os.path.exists(f) else []
rect=lambda n,u,v,a:tourne(rc(-HAUTS[n][0],HAUTS[n][0],-HAUTS[n][1],HAUTS[n][1]),u,v,a)
def zone_ok(n,X,Y):
    """each thing in its own quarter"""
    if n.startswith('ht_bois'): return X>28
    if n in('ht_bobines','ht_groupe','ht_armoires'): return (X<-28)&(Y<34)
    if n.startswith('ht_cuve'): return (X>40)|(X<-60)
    return np.ones(np.shape(X),bool)
if __name__=='__main__':
    from numba import njit
    from PIL import Image,ImageDraw
    from scipy import ndimage as nd
    if 'place' in sys.argv: os.path.exists(D+'donnees/ecrans.json') and os.remove(D+'donnees/ecrans.json')
    pas=.5;U0,V0=-150.,-115.;u=np.arange(U0,150,pas);v=np.arange(V0,115,pas);U,V=np.meshgrid(u,v,indexing='ij');Z=coeur(None,U,V);RO=np.full(U.shape,1e9)
    for P in routes():
        for a,b in zip(P,P[1:]):
            if abs(a[0])<190 and abs(a[1])<160: RO=np.minimum(RO,dseg(U,V,a,b))
    Z&=RO>4.;BM=np.zeros(U.shape,bool);DBA=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT]);ru=drue(U,V)
    for n in BAT:
        if BAT[n]['plein']: BM|=dpoly(U,V,contour_b(n))<.1
    for a,b,c,d in((-85,-85+.4,-44,-18),(-74.2,-73.8,-40,-22),(-62.2,-61.8,-40,-22),(-51.4,-51,-44,-18)): BM|=dpoly(U,V,rc(a,b,c,d))<.1   # murs pare-feu du poste
    ME=np.zeros(U.shape,bool)
    for q in haies(): ME|=dpoly(U,V,rect('ht_haie',*q))<.1
    M=BM|ME;SOLO=lambda q:dpoly(U,V,rect(*q))<.1
    for q in MIS:
        d=min(float(dpoly(np.array(p[0]),np.array(p[1]),contour_b(n))) for n in BAT for p in rect(*q));d<.5 and print('TOUCHE',q,round(d,1),min(BAT,key=lambda n:min(float(dpoly(np.array(p[0]),np.array(p[1]),contour_b(n))) for p in rect(*q))))
        min(float(drue(np.array(p[0]),np.array(p[1]))) for p in rect(*q))<2. and print('SUR LA RUE',q);M|=SOLO(q)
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
    def stats():
        LIB=Z&~M;P=np.argwhere(LIB[::6,::6])*6;r=tire(M,Z,P,96,45)*pas;return LIB,P,r,100*(r>45).mean(),100*(r.max(1)>45).mean()
    PO=np.array(portes());E_=[];cap=dict(butte=36,ht_mur=7,ht_mur2=7,ht_camion=2,ht_camion2=2,ht_bois=5,ht_bois2=5,ht_cuve=4,ht_cuve2=3,ht_groupe=3,ht_bobines=2,ht_tuyaux=2)
    if 'place' in sys.argv:
        def ech(P,pas_):
            o=[]
            for a,b in zip(P,P[1:]):
                m=max(1,int(math.dist(a,b)/pas_));o+=[(a[0]+(b[0]-a[0])*(i+.5)/m,a[1]+(b[1]-a[1])*(i+.5)/m,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))) for i in range(m)]
            return [q for q in o if abs(q[0])<140 and abs(q[1])<105 and (en_ or float(dpoly(np.array(q[0]),np.array(q[1]),CONTOUR))<0)]
        en_=0;CR_=[q for P in routes() for q in ech(P,3.) if float(drue(np.array(q[0]),np.array(q[1])))>9.];CI_=[q for P in RUES for q in ech(P,3.)]
        rng=random.Random(7);print('avant ecrans : %.2f %% des directions, %.0f %% des places'%stats()[3:])
        for k in range(150):
            if k%4==0:
                LIB=Z&~M;P=np.argwhere(LIB[::8,::8])*8;r=tire(M,Z,P,72,45)*pas;i,d=np.nonzero(r>45);Q=P[i]*pas+np.array([U0,V0]);an=2*np.pi*d/72;DI=np.stack([np.cos(an),np.sin(an)],1);LG=r[i,d].astype(float);viv=np.ones(len(Q),bool);pl=len(np.unique(i))/len(P)
                if pl<.075: break
            LA=nd.distance_transform_edt(~(M|BM))*pas;Zi=nd.distance_transform_edt(Z)*pas;CX=np.argwhere(Z[::5,::5])*5*pas+np.array([U0,V0]);best=(0,)
            for n in HAUTS:
                if n not in cap or sum(e[0]==n and len(e)==4 for e in E_)>=cap[n]: continue
                hl,hw=HAUTS[n];zo=zone_ok(n,CX[:,0],CX[:,1]);A=[i*15 for i in range(12)] if n=='butte' else [0,90]
                for t in A:
                    a=math.radians(t);g=zo.copy()
                    for s_ in np.linspace(-hl,hl,9):
                        x=CX[:,0]+s_*math.cos(a);y=CX[:,1]+s_*math.sin(a);ii=np.clip(((x-U0)/pas).astype(int),0,M.shape[0]-1);jj=np.clip(((y-V0)/pas).astype(int),0,M.shape[1]-1);g&=(LA[ii,jj]>hw+(2.6 if n=='butte' else 1.7))&(Zi[ii,jj]>hw+.4)&(ru[ii,jj]>hw+(3.4 if n=='butte' else 3.))&(np.min(np.hypot(x[:,None]-PO[None,:,0],y[:,None]-PO[None,:,1]),1)>2.8+hw)
                    for q in np.nonzero(g)[0]:
                        c=note(Q,DI,LG,viv,CX[q,0],CX[q,1],math.cos(a),math.sin(a),hl*.95,False)*(1.25 if n=='butte' else 1.)
                        if c>best[0]: best=(c,n,CX[q],t)
            # camions a demi sur la chaussee, tantot d'un cote tantot de l'autre : 5 m restent libres
            for CS,lim,off,en in((CR_,21.,2.3,12),(CI_,24.,1.9,8)):
                if sum(len(e)>4 and e[4]==en for e in E_)>=en: continue
                for x,y,t0 in CS:
                    for s_ in(1,-1):
                        X,Y=x-math.sin(math.radians(t0))*off*s_,y+math.cos(math.radians(t0))*off*s_
                        if any(len(e)>4 and math.dist(e[1:3],(X,Y))<lim for e in E_) or np.min(np.hypot(X-PO[:,0],Y-PO[:,1]))<6. or LA[int((X-U0)/pas),int((Y-V0)/pas)]<2.6: continue
                        for dt in(0,28,-28):
                            a=math.radians(t0+dt);c=note(Q,DI,LG,viv,X,Y,math.cos(a),math.sin(a),5.2,False)*1.15
                            if c>best[0]: best=(c,('ht_camion','ht_camion2')[k%2],(X,Y),t0+dt,en)
            if best[0]<4: 
                if k%4==0: break
                continue
            _,n,(X,Y),t=best[:4];t+=rng.uniform(-2,2);E_.append((n,round(float(X),1),round(float(Y),1),round(t,1),*best[4:]));M|=SOLO(E_[-1][:4]);a=math.radians(t);note(Q,DI,LG,viv,float(X),float(Y),math.cos(a),math.sin(a),HAUTS[n][0],True)
        json.dump(E_,open(D+'donnees/ecrans.json','w'))
    else:
        E_=ecrans()
        for q in E_: M|=SOLO(q[:4])
    LIB,P,r,di,pl=stats();print('ecrans',len(E_),{n:sum(e[0]==n for e in E_) for n in HAUTS if any(e[0]==n for e in E_)});print('LIGNES : libre %.0f m2 ; directions %.2f %% ; PLACES a plus de 45 m %.1f %% ; pire %.0f m'%(LIB.sum()*pas*pas,di,pl,r.max()));a=nd.distance_transform_edt(~M)*pas;print('ABRI haut : moyenne %.1f, pire %.1f'%(a[LIB].mean(),a[LIB].max()))
    I=np.full(U.shape+(3,),(120,160,110),'u1');I[Z]=(196,214,160);I[ru<3]=(150,150,152);I[RO<=4]=(110,110,114);I[M]=(96,84,76);I[ME]=(70,130,70);I[BM]=(176,96,72)
    for q in E_+[]:
        if q[0]=='butte': I[SOLO(q[:4])]=(50,110,60)
    for p,m in zip(P,r.max(1)):
        if m>45: I[p[0]-2:p[0]+3,p[1]-2:p[1]+3]=(236,196,60)
    im=Image.fromarray(I.transpose(1,0,2)[::-1]).resize((1200,920),0);d=ImageDraw.Draw(im);[d.text(((b['u']+145)*4,(115-b['v'])*4),n,fill=(255,255,255)) for n,b in BAT.items()];im.save(D+'essai/plan.png')
