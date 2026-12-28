"""lieu_ht.py : terrain, sol dur et objets de HAUTE-TENSION, repere (u, v, z) de plan_ht.py ; tout est lu sur le terrain du moment (z local 0 = altitude mediane du coeur)."""
import json,math,os,random,gzip,numpy as np
from scipy import ndimage as nd
import plan_ht as PB
from plan_ht import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='HAUTE-TENSION'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=190;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
contour=PB.contour_l;dedans=PB.dedans
def zone(G,u,v): u,v=np.asarray(u,float),np.asarray(v,float);return PB.coeur(G,u,v)|(PB.dpoly(u,v,PB.CONTOUR)<2.6)
def droutes(G,x,y): u,v=L(np.asarray(x,float),np.asarray(y,float));return PB.mini(PB.dligne(u,v,P) for P in PB.routes(G,175))
SOLS=[n for n,b in PB.BAT.items() if b['sol']];DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce([DB[n] for n in PB.BAT if n!='poste']);DBT=np.minimum(DBM,DB['poste']);RU=PB.drue(U,V)
def empreinte(): return DBM
BATS=[];ZB={};I=[];ARB=[];COF=[];SHOP=[]
def aplanit(H,L_,ZL):
    """the ground made flat under each long thing: the game cannot tilt a model"""
    h=H[I0:I1,J0:J1];fixe=s01((DBT-.6)/1.6);w=np.zeros(U.shape);acc=np.zeros(U.shape);po=np.zeros(U.shape);n0=0
    for q in L_:
        t=PB.HAUTS.get(q[0].rstrip('23'),PB.HAUTS.get(q[0]))
        if q[0].startswith('ht_bosquet'): t=(3.,1.2)
        if q[3] is not None or not t: continue
        g=math.radians(q[4]);c,s=math.cos(g),math.sin(g);x=(U-q[1])*c+(V-q[2])*s;y=-(U-q[1])*s+(V-q[2])*c;d=np.hypot(np.maximum(np.abs(x)-t[0]-.5,0),np.maximum(np.abs(y)-t[1]-.5,0));i=d<.3
        if not i.any() or np.ptp(h[i])<.06: continue
        e=1-s01(d/(1.6 if 'haie' in q[0] else 3.));z=float(np.mean(h[i]));f=e**3/(d+.25)**2;w+=f;acc+=f*z;po=np.maximum(po,e);n0+=1
    m=po*fixe;H[I0:I1,J0:J1]=h*(1-m)+acc/np.maximum(w,1e-9)*m;print('terrain aplani sous',n0,'objets')
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0"""
    SHOP[:]=[L(s[0],s[1]) for s in G['shops'] if max(map(abs,L(s[0],s[1])))<130];h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);co=PB.coeur(G,U,V);ZL=round(float(np.median(h0[co&(np.hypot(U,V)<60)])),2);h=h0-ZL;hs=nd.gaussian_filter(h,9.);ZB.clear();gr={}
    for n,b in PB.BAT.items(): ZB[n]=round(float(np.median(hs[DB[n]<1.5]))+.15,2);b['grp'] and gr.setdefault(b['grp'],[]).append(n)
    for l in gr.values():
        z=round(float(np.median([ZB[n] for n in l])),2);print('meme altitude',l,[ZB[n] for n in l],'->',z)
        for n in l: ZB[n]=z
    cible=h*.15+hs*.85+.05*bruit(5.,1);som=np.zeros(U.shape);poi=np.zeros(U.shape);acc=np.zeros(U.shape)
    for n in SOLS: d=DB[n];r=9. if PB.BAT[n]['grp'] else 6.;e=1-s01((d-2.4)/r);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);som+=w;acc+=w*(ZB[n]-.17)
    cible=cible*(1-poi)+acc/np.maximum(som,1e-9)*poi
    for n in SOLS:
        if n!='poste' and 'conduite' not in n: cible=np.where(DB[n]<-.4,cible-.05,cible)
    b=PB.BAT['tour_a'];cible=np.where(np.hypot(U-b['u'],V-b['v'])<13.6,np.minimum(cible,ZB['tour_a']-1.38),cible)          # le bassin a sec
    objets(G);BA=[q for q in I if q[0].startswith('ht_barrage')];me=PB.merlon(dr,RU,DBT,bruit(6.,7));me=me*s01((PB.mini(np.hypot(U-q[1],V-q[2]) for q in BA)-3.4)/2.4) if BA else me;cible=cible+me
    for u,v,a in BUT: cible=np.maximum(cible,cible+PB.butte(U,V,u,v,a)*s01((DBT-1.5)/2.)*s01((RU-3.2)/2.))
    pr=PB.dpoly(U,V,PB.CONTOUR);m=s01((dr-4.3)/2.6)*np.where((pr<2.)|(DB['pompes']<5),1.,0.);m=nd.gaussian_filter(m,1.)*(dr>4.3);new=h*(1-m)+cible*m;H[I0:I1,J0:J1]=np.where(np.abs(new-h)>1e-3,new+ZL,h0)
    aj=json.load(open(D+'donnees/ajouts_ht.json')) if os.path.exists(D+'donnees/ajouts_ht.json') else [];aplanit(H,I+aj,ZL)
    BATS[:]=[['entrepot_ht_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]
    # la matiere du sol : la prairie d'ici reste ; sous le sol dur, la couleur vue de loin et plus d'herbe ; gravier clair dans le poste
    global FO,_HL;import rues_ht,shapely as sh;FO=sol_dur(G);K=S[:,I0:I1,J0:J1];c=lambda P,d=-.3:sh.contains_xy(P.buffer(d),_x.ravel(),_y.ravel()).reshape(U.shape);du=c(FO['tout']);tn=np.where(c(FO['rue']),236,np.where(c(FO['place']),13,158));gz=(DB['poste']<1.)&~du
    for k in(0,1,2,5,8,9,10,11): K[k][du]=0
    K[7][du]=255;K[3][du]=tn[du].astype('u1');K[7][gz]=235;K[3][gz]=84;[K[k][gz].fill(0) or K[k].__setitem__(gz,0) for k in(0,1,2,5,8,9,10,11)];bd=(~du)&(DBT<1.6)&(DBT>-.5);K[8][bd]=np.minimum(K[8][bd],70);K[10][co]=0
    loin=co&~du&~gz&(dr>4.);K[7][loin]=0;K[0][loin]=0;K[8][loin]=np.maximum(K[8][loin],(96+50*bruit(4.,9)).clip(0,190)[loin]).astype('u1');K[9][loin]=np.minimum(K[9][loin],40)
    _HL=lambda u,v:_alt(H,u,v)-ZL;return ZL
def sol_dur(G):
    """streets of asphalt, slabs of concrete round the houses and the towers, paving before the offices and the canteen; shapely shapes in world metres"""
    import rues_ht,shapely as sh
    from shapely.geometry import Polygon,LineString,Point
    po=lambda P:Polygon([W(*p) for p in P]);co=po(contour(G)).buffer(-.5);RO=sh.union_all([LineString([W(*p) for p in P]) for P in PB.routes(G,175)]);ro=RO.buffer(4.1);bat=sh.union_all([po(PB.contour_b(n)).buffer(-.25) for n in PB.BAT if n not in('poste',) and 'conduite' not in n]);F={}
    rue=sh.union_all([LineString([W(*p) for p in P]).buffer(3.) for P in PB.RUES]).buffer(2.5).buffer(-2.5);pl=sh.union_all([po(PB.contour_b(n)).buffer(5.) for n in('bureaux','cantine')]);da=sh.union_all([po(PB.contour_b(n)).buffer(r) for n,r in(('turbines',2.6),('chaudiere',3.),('controle',2.4),('atelier',4.),('tour_a',3.6),('tour_b',3.),('tour_c',3.),('halle',3.),('garde',2.2),('chateau',2.4),('galerie',1.6),('pompes',1.8),('citerne_a',2.6),('citerne_b',2.6))]).buffer(1.5).buffer(-1.5)
    for k,p in(('rue',rue),('place',pl.difference(rue)),('dalle',da.difference(rue).difference(pl))): p=p.difference(ro).difference(bat).intersection(co if k!='dalle' else co.union(po(PB.contour_b('pompes')).buffer(3)));F[k]=sh.union_all([g for g in(p.geoms if hasattr(p,'geoms') else [p]) if g.area>10.])
    F['tout']=sh.union_all([F['rue'],F['place'],F['dalle']]);F['doux']=F['tout'].buffer(.05).boundary.difference(sh.union_all([RO.buffer(4.6),bat.buffer(.6)]));return F
def _alt(H,u,v): x,y=W(u,v);return float(nd.map_coordinates(H,[[R_-y],[x+R_]],order=1)[0])
BUT=[]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
def _pied(u,v,a,l,w): return min(_HL(u+x*math.cos(math.radians(a))-y*math.sin(math.radians(a)),v+x*math.sin(math.radians(a))+y*math.cos(math.radians(a))) for x in(-l,0,l) for y in(-w,w))
CAM=('ht_camion','ht_camion3','ht_camion2','ht_camion','ht_remorque','ht_camion3','ht_camion2')
def objets(G):
    I.clear();PB.ROUTE.clear();ARB.clear();COF.clear();BUT.clear();q=random.Random(21);kc=0
    def loin_shop(u,v,m): return all(math.hypot(u-a,v-b)>m for a,b in SHOP)
    for e in list(PB.MIS)+list(PB.ecrans()):
        n,u,v,a=e[:4]
        if not loin_shop(u,v,7.5) or min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(b))) for b in PB.BAT if b!='poste')<PB.HAUTS[n][1]+.7: continue
        if n in('ht_camion','ht_camion2'): n=CAM[kc%7];kc+=1
        if len(e)>4:
            if e[4]==12 and kc%2: continue
            Y_=[(PB.dseg(np.array(u),np.array(v),p,r),p,r) for P in (PB.routes(G) if e[4]==12 else PB.RUES) for p,r in zip(P,P[1:])];_,p,r=min(Y_,key=lambda q:float(q[0]));l=math.dist(p,r) or 1.;ex,ey=(r[0]-p[0])/l,(r[1]-p[1])/l;d_=-(u-p[0])*ey+(v-p[1])*ex;sg=1 if d_>0 else -1;s_=(u-p[0])*ex+(v-p[1])*ey;of=3.3 if e[4]==12 else 2.7;u,v=round(p[0]+ex*s_-ey*of*sg,2),round(p[1]+ey*s_+ex*of*sg,2);a=round(math.degrees(math.atan2(ey,ex))+(180 if sg>0 else 0),1)
        if n=='butte': k=len(BUT);BUT.append((u,v,a));I.append([('ht_bosquet','ht_bosquet2')[k%2],u,v,None,a+180*(k%3==0)]);c,s=math.cos(math.radians(a)),math.sin(math.radians(a));sg=1 if k%2 else -1;ARB.append([('sapin_pin','arbre_bouleau','sapin_n1','arbre_chene')[k%4],round(u+c*4.1*sg,2),round(v+s*4.1*sg,2),round(q.uniform(0,360))]);continue
        I.append([n,u,v,None,a])
        if len(e)>4 and e[4]==12: PB.ROUTE.append(I[-1])
    # barrages en chicane : deux murs decales de 13 m, chacun sur une moitie de la route ; 4 m restent ouverts
    RO=PB.routes(G);k=0
    for ip,P in enumerate(RO):
        s_=9.;gp=[]
        for a,b in zip(P,P[1:]):
            l=math.dist(a,b)
            while s_<l: gp.append((a[0]+(b[0]-a[0])*s_/l,a[1]+(b[1]-a[1])*s_/l,(b[0]-a[0])/l,(b[1]-a[1])/l));s_+=1.
            s_-=l
        i=0
        while i<len(gp)-14:
            pr=[(x-ey*2.95*sg,y+ex*2.95*sg,math.degrees(math.atan2(ey,ex))+90) for (x,y,ex,ey),sg in((gp[i],1),(gp[i+13],-1))];ok=all(float(PB.dpoly(np.array(x),np.array(y),PB.CONTOUR))<0 and float(PB.drue(np.array(x),np.array(y)))>8. and loin_shop(x,y,9.) and all(math.hypot(x-o[1],y-o[2])>9.5 for o in PB.ROUTE) and all(float(PB.dligne(np.array(x),np.array(y),Q))>9. for j,Q in enumerate(RO) if j!=ip) for x,y,_ in pr)
            if ok:
                for m,(x,y,t) in enumerate(pr): I.append([('ht_barrage','ht_barrage2')[(k+m)%2],round(x,2),round(y,2),None,round(t,1)]);PB.ROUTE.append(I[-1])
                k+=1;i+=36
            else: i+=2
    print('barrages',k,'camions sur la route',sum('barrage' not in q[0] for q in PB.ROUTE))
    for k,(u,v,a) in enumerate(PB.haies(G)):
        if loin_shop(u,v,6.) and all(math.hypot(u-q[1],v-q[2])>(3.6 if 'barrage' in q[0] else 5.4) for q in PB.ROUTE): I.append([('ht_haie','ht_haie2','ht_haie3')[k%3],u,v,None,a+180*(k%2)])
    def lib(u,v,m): return loin_shop(u,v,4.) and all(math.hypot(u-o[1],v-o[2])>m+(4.4 if o[0].startswith(('ht_cam','ht_rem','ht_mur','ht_bois','ht_bob','ht_tuy','ht_cuve')) else 2.3) for o in I) and min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(n))) for n in PB.BAT)>m
    # devant les batiments : bancs, bacs a fleurs, barrieres, isolateurs, armoires
    for n,B_,x,y,a in(('ht_banc','bureaux',-12.5,-6.6,180),('ht_bac','bureaux',-4.6,-6.7,0),('ht_bac','bureaux',5.4,-6.7,0),('ht_banc','bureaux',13.4,-6.6,180),('ht_bac','cantine',-7.6,-6.4,0),('ht_banc','cantine',-1.6,-6.2,180),('ht_banc','cantine',8.4,-6.2,180),('ht_bac','controle',-8.,-8.4,0),('ht_bac','controle',3.4,-8.4,0),('ht_banc','controle',7.,-8.2,180),('ht_bac','garde',-2.6,4.,0),('ht_chantier','garde',8.6,1.,90),('ht_isolateurs','poste',-14.6,0.,0),('ht_isolateurs','poste',3.6,-11.,90),('ht_isolateurs','poste',14.,-1.2,20),('tf_palette','atelier',-9.4,-8.4,8),('tf_caisse_g','atelier',-2.2,-8.3,0),('tf_bidons_bleus','atelier',12.6,-3.6,0),('ht_isolateurs','atelier',-5.4,8.,14),('tf_caisse_p','halle',2.6,-7.6,0),('tf_palette','halle',-7.4,-7.4,0),('ht_banc','chateau',5.6,-2.4,90),('ht_bac','chateau',-3.6,-5.2,0),('ht_chantier','tour_c',0.,-15.4,0),('ht_chantier','tour_c',15.4,4.4,80),('tf_bloc','tour_c',-9.6,-13.4,30),('tf_palette','tour_c',-14.6,-7.4,60),('ht_armoires','tour_a',-20.6,9.6,-64),('ht_armoires','tour_b',-10.4,14.8,35),('ht_banc','tour_a',10.4,17.6,-30),('ht_bac','tour_a',-9.2,18.6,26),('ht_bac','tour_b',9.6,-15.2,32),('ht_chantier','turbines',-31.4,-4.8,90),('tf_caisse_g','turbines',-30.6,7.2,4),('ht_isolateurs','turbines',-30.4,-9.4,0),('tf_bidons_bleus','turbines',-8.2,-13.2,0),('ht_bac','turbines',-22.6,-12.9,0),('ht_bac','turbines',9.4,-12.9,0),('ht_banc','turbines',18.4,-12.9,180),('ht_banc','turbines',3.6,12.9,0),('ht_bac','turbines',-8.4,13.,0),('tf_caisse_g','chaudiere',9.4,5.6,10),('tf_palette','chaudiere',8.4,8.8,0),('ht_armoires','chaudiere',14.,-1.8,90)):
        x,y=_w(B_,x,y);loin_shop(x,y,4.) and I.append([n,round(x,2),round(y,2),None,a+PB.BAT[B_]['a']])
    for P in PB.RUES:             # lampadaires le long des rues du dedans, tous les 22 m, d'un cote puis de l'autre
        s_=6.;k=0
        for a,b in zip(P,P[1:]):
            l=math.dist(a,b)
            while s_<l: e=((b[0]-a[0])/l,(b[1]-a[1])/l);g=1 if k%2 else -1;o=next(((x,y) for d in(0,2.5,-2.5,5) for x,y in[(a[0]+e[0]*(s_+d)-e[1]*3.7*g,a[1]+e[1]*(s_+d)+e[0]*3.7*g)] if lib(x,y,.8) and float(PB.drue(np.array(x),np.array(y)))>3.4),None);o and math.dist(o,_w('turbines',-28.,0.))>13. and I.append(['ht_lampe',round(o[0],2),round(o[1],2),None,round(math.degrees(math.atan2(-e[0]*g,e[1]*g)),1)]);s_+=22.;k+=1
            s_-=l
    T=[]                          # quelques arbres de plus sur les pelouses
    for _ in range(5000):
        u,v=q.uniform(-112,122),q.uniform(-90,88)
        if len(T)>=26: break
        if any(math.hypot(u-a,v-b)<11 for a,b in T) or any(math.hypot(u-a[1],v-a[2])<8 for a in ARB) or not bool(PB.coeur(G,np.array(u),np.array(v))) or not lib(u,v,2.6) or float(PB.drue(np.array(u),np.array(v)))<5. or float(droutes(G,*W(np.array(u),np.array(v))))<6.5: continue
        T.append((u,v));ARB.append([('arbre_chene','sapin_pin','arbre_bouleau','sapin_n2','arbre_peuplier')[len(T)%5],round(u,2),round(v,2),round(q.uniform(0,360))])
