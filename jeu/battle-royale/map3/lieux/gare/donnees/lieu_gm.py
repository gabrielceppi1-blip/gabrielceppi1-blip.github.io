"""lieu_gm.py : terrain, sols et objets de GARE-MINUIT, repere (u, v, z) de plan_gm.py ; z = 0 : le sol au pied du vrai rail, que rien ne touche."""
import json,math,os,random,gzip,sys,numpy as np
from scipy import ndimage as nd
import plan_gm as PB
from plan_gm import W,L,O,TOUR,S as SC,D
sys.path.insert(0,D+'pylib');import shapely as sh
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='GARE-MINUIT'
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
RY=165;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
RAIL_L=[(-160,-47.1),(-150,-40.2),(-139.3,-34.8),(-131,-32),(-122,-30),(-107,-28.3),(-100,-28),(100,-28),(114,-28.5),(126,-29.6),(137.7,-31.7),(149,-35.2),(163,-41.8)]
drail=lambda u,v:np.minimum.reduce([PB.dseg(u,v,a,b) for a,b in zip(RAIL_L,RAIL_L[1:])])
def formes(G):
    """street, pavement, square and buildings in world metres"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(w(P)).buffer(.01) for P in PB.routes(G,175)]);ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).buffer(2.4).buffer(-2.4);ba={n:sh.Polygon(w(PB.contour_b(n))).buffer(0) for n in PB.BAT}
    gare=sh.union_all([ba[n] for n in('hall','aile_o','aile_e','tour')]);quai=sh.Polygon(w([(-56,-5.4),(56,-5.4),(56,1.1),(-56,1.1)]));im=sh.union_all([gare.buffer(.05)]+[b.buffer(1.,join_style='mitre') for n,b in ba.items() if n not in('hall','aile_o','aile_e','tour','depot','rotonde')]+[ba['depot'].buffer(.1),ba['rotonde'].buffer(.1),quai]);C=sh.Point(W(*PB.ROT))
    ru=ru.difference(ro.buffer(1.2)).difference(im);pl=sh.Polygon(w(PB.PLACE)).buffer(-1.).buffer(2.5).buffer(-1.5).union(C.buffer(13.4,quad_segs=16).difference(C.buffer(8.5,quad_segs=16))).difference(sh.LineString(w([(-84,-7.05),(-60,-7.05)])).buffer(1.75,cap_style='flat')).difference(ru).difference(im).difference(ro.buffer(5.))
    tr=sh.union_all([ru.buffer(1.9),sh.union_all([b.buffer(3.4 if n not in('depot','rotonde') else 2.2) for n,b in ba.items()])]).buffer(1.4).buffer(-1.4).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(im).difference(C.buffer(8.6)).difference(sh.Polygon(w([(-78,-46.),(78,-46.),(78,1.1),(-78,1.1)])));tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>2.])
    return dict(rue=ru,trot=tr,place=pl,axes=AX,routes=ro,bati=im)
WAG=('gm_couvert','gm_couvert2','gm_citerne','gm_voiture','gm_voiture2','gm_tomb','gm_loco');FO={};NIV={};contour=PB.contour_l;dedans=PB.dedans
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()));RU=PB.drue(U,V);DRL=drail(U,V)
def empreinte(): return DBM
BATS=[];ZB={}
PIED={'depot':-1.25};rectd=lambda u0,u1,v0,v1:np.hypot(np.maximum(np.maximum(u0-U,U-u1),0),np.maximum(np.maximum(v0-V,V-v1),0))
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);co=PB.coeur(G,U,V);dr=droutes(G,_x,_y);ZL=round(float(np.median(h0[(abs(U)<90)&(abs(V+28)<1.)])),2);h=h0-ZL;hs=nd.gaussian_filter(h,6.)
    for n,b in PB.BAT.items(): ZB[n]=b['zf']
    n1,n2=bruit(5.,1),bruit(2.2,2);cible=hs+.12*n1*s01((RU-1.)/3.)*s01((DBM-4)/4.)
    poi=np.zeros(U.shape);so=np.zeros(U.shape);cu=np.zeros(U.shape)
    for n,d in DB.items(): e=1-s01((d-2.4)/7.);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);so+=w;cu+=w*(ZB[n]+PIED.get(n,-.17))
    cible=cible*(1-poi)+cu/np.maximum(so,1e-9)*poi
    # the yard : flat, at the level of the true rail ; the turntable
    pl=1-s01(rectd(-79,79,-46.6,.0)/5.);cible=np.where((V>.4)&(abs(U)<38),cible,cible*(1-pl)-.05*pl);k=1-s01((np.hypot(U-PB.ROT[0],V-PB.ROT[1])-13.4)/5.);k=np.where(DB['rotonde']<2.5,1.,k);cible=cible*(1-k)-.06*k;cible=np.where((V<=.4)&(V>-46.6)&(abs(U)<66),np.minimum(cible,-.05),cible)
    KM,NU_,DE_=np.zeros(U.shape),np.zeros(U.shape),np.zeros(U.shape)       # flat under every wagon and every long object: the game cannot tilt them
    for n_,a_,b__,g_ in json.load(open(D+'donnees/hauts.json'))+[[q[0],q[1],q[2],q[4]] for q in PB.SOL_OBJ if q[0] in PB.HAUTS]:
        hx,hy=(9.4,3.) if n_ in WAG else (PB.HAUTS[n_][0]+.5,PB.HAUTS[n_][1]+.6)
        if hx<2.2: continue
        t_=math.radians(g_);X_,Y_=(U-a_)*math.cos(t_)+(V-b__)*math.sin(t_),-(U-a_)*math.sin(t_)+(V-b__)*math.cos(t_);d_=np.hypot(np.maximum(abs(X_)-hx,0),np.maximum(abs(Y_)-hy,0));w_=(d_<=.7)&(DBM>.3);z_=float(np.mean(cible[w_])) if w_.any() else 0.;k_=1-s01(d_/(4.5 if n_ in WAG else 3.));KM=np.maximum(KM,k_);NU_+=k_**6*z_;DE_+=k_**6
    cible=cible*(1-KM)+NU_/np.maximum(DE_,1e-9)*KM
    cible=np.where(DBM<-.4,cible-.35,cible)
    for a_,b__ in PB.QUAIS.values(): d_=np.minimum(np.minimum(V-a_,b__-V),56.-abs(U));cible=np.maximum(cible,-.05+1.*s01((d_-1.05)/.9))       # the earth fills the platforms: a far bot only knows the earth, it must not walk 1.2 m down inside them
    m=np.where(De,1.,0.)*s01((dr-4.4)/4.);m=nd.gaussian_filter(np.maximum(s01(nd.distance_transform_edt(co)/7.),(DBM<5.)*1.)*m,1.)*(dr>4.4);m=np.where((abs(U)<80)&(V<2)&(V>-47)&(DRL>3.6),1.,m);m=m*s01((DRL-3.4)/1.);hb=h*(1-m)+cible*m
    # the underpass and the wells of its stairs
    t=rectd(PB.UT-3.4,PB.UT+3.4,PB.VT_+PB.BAT_T['y0']-1.5,PB.VT_+PB.BAT_T['y1']+1.5)<=0
    for e in PB.BAT_T['esc']: t|=rectd(PB.UT-9.4,PB.UT,PB.VT_+e-2.75,PB.VT_+e+2.75)<=0
    CREUX=t;ZR=float(np.mean(h[(abs(U-PB.UT)<5)&(DRL<3.4)]));hb=np.where(t,-3.25,hb);HB=np.where((m>1e-3)|t,hb+ZL,h0)
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12;NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    b_=lambda n,u,v,z,a=0:['entrepot_gm_'+n,u,v,z,a]
    BATS[:]=[b_(n,b['u'],b['v'],ZB[n],b['a']) for n,b in PB.BAT.items()]+[b_('travee',u,PB.HALLE_V,PB.ZQ) for u in PB.TRAVEES]+[b_('pignon',s*40.,PB.HALLE_V,PB.ZQ) for s in(-1,1)]+[b_('tunnel',PB.UT,PB.VT_,0.),b_('pontrail',PB.UT,PB.VRAI,round(ZR-.01,3)),b_('passerelle',PB.PASS['u'],PB.PASS['v'],0.)]
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6);f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    vo=1-s01((rectd(-78,78,-46.5,1.)+1.2*n2)/3.);vo=np.maximum(vo,1-s01((DRL-2.6+.4*n2)/1.6))      # the bed of the tracks : gravel, weeds in tufts
    ton=np.where(rue>.45,236,np.where(dp>.5,13,51));te=t(3.,24,.9,1.9);ga=t(2.4,25,1.,1.9);ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-2.9)/.5)**2)*t(1.6,31,.3,1.)+np.exp(-((dR-.35)/.35)**2)*(dR>0)*t(1.4,32,.7,1.4)*.8;touf=t(1.8,41,1.1,1.9)
    for k_,v in {0:nu*(1-vo)*(28+150*te)+nu*vo*36*te,1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(1-vo)*np.where(ha>.5,150+50*ha,104+16*n2)*(1-.75*te)+nu*vo*touf*110+(1-nu)*np.clip(pied,0,1)*92*(rue<.3),11:nu*np.maximum(200*ga*(1-ha)*(1-vo),232*vo*(1-.7*touf))}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;q=nd.binary_dilation(CREUX,iterations=2);K[8][q]=0;K[10][q]=0;K[7][q]=0
    objets(G);return ZL
I=[];ARB=[];COF=[];BUI=[];SHOP=[*PB.SHOP,None,205]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
bruit_s=lambda u,v:.5+.25*math.sin(u*.21+1.3*math.sin(v*.11))+.25*math.sin(v*.27+1.7*math.sin(u*.07+1))
def objets(G):
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);p1=lambda u,v:(np.array(float(u)),np.array(float(v)));Q=PB.ZQ
    for t,(a,b) in dict(T1=(-73,55),T2=(-56,56),T4=(-64,64),T5=(-64,64)).items():
        for u in range(a,b+1,16): I.append(['gm_voie',u,PB.VOIES[t],0.,0])
        for s,e in((-1,a-8.4),(1,b+8.4)): (t,s)!=('T1',-1) and I.append(['gm_buttoir',e+s*(-.9),PB.VOIES[t],0.,0 if s<0 else 180])
    for k,(a,b) in enumerate(PB.QUAIS.values()):
        for u in range(-48,49,16): I.append([('gm_quai_esc4' if k==3 else 'gm_quai_esc') if u==-32 and k!=2 else ('gm_quai','gm_quai2')[k%2],u,(a+b)/2,Q,0])
        for s in(-1,1): I.append(['gm_rampe',s*60.5,(a+b)/2,Q,0 if s>0 else 180])
        for j,u in enumerate((-52.,-19.,-3.,10.,25.,52.)): k<3 and abs(u-52)>3 or k==3 and I.append(['gm_banc',u+k*1.3,(a+b)/2+(1.6 if j%2 else -1.6),Q,0]);k<3 and u not in(52.,) and I.append(['gm_banc',u+k*1.3,(a+b)/2+(1.4 if (j+k)%2 else -1.4),Q,0])
        for u in(-52.,-24.,-5.5,8.5,20.5,35.5): abs(u)>40 and I.append(['gm_lampe',u,(a+b)/2,Q,0])
    for u,v,a in((-13.,-1.2,8),(6.,-3.6,-12),(28.,-11.2,20),(-22.,-13.6,170),(9.5,-22.8,5),(-5.,-33.2,-8),(33.,-35.6,14)): I.append(['gm_bagages',u,v,Q,a])
    for n,u,v,z,a in PB.MAIN: I.append([('gm_pub2' if n=='gm_pub' and int(u)%2 else n),u,v,z,a])
    for n,u,v,a in json.load(open(D+'donnees/hauts.json')):
        I.append([n,u,v,None,a]);n in('gm_couvert','gm_couvert2','gm_citerne','gm_voiture2','gm_tomb','gm_loco') and I.append(['gm_voie',u,v,None,a])
    m=math.radians(PB.A0+27*2.5);I.append(['gm_loco',PB.ROT[0]+19.6*math.cos(m),PB.ROT[1]+19.6*math.sin(m),-.09,math.degrees(m)]);I.append(['gm_plaque',*PB.ROT,0.,129.5])
    for a,y,g in((-2.6,1.,90),(-1.55,1.,-90),(.6,2.6,90),(1.65,2.6,-90),(-2.6,5.4,90),(-1.55,5.4,-90),(.2,-3.6,0),(.2,-2.55,180)): I.append(['gm_banc',a,11.05+y,Q,g])
    for u,v,a in((-4.7,9.2,75),(4.,17.6,-20),(-3.9,4.9,10)): I.append(['gm_bagages',u,v,Q,a])
    main=lambda:[o for o in I if o[3] is None]
    def lib(u,v,m,rue=.5,mur=.4): return float(PB.drue(*p1(u,v)))>rue and min(float(PB.dpoly(*p1(u,v),PB.contour_b(n))) for n in PB.BAT)>mur and all(math.hypot(u-o[1],v-o[2])>m+PB.HAUTS.get(o[0],(.8,.8))[0]*.85 for o in main()) and all(math.hypot(u-a,v-b)>1.9 for a,b in PO) and math.hypot(u-SHOP[0],v-SHOP[1])>4.2 and float(drail(*p1(u,v)))>4.8 and not(abs(u)<82 and -47<v<1.5) and math.hypot(u-PB.ROT[0],v-PB.ROT[1])>13.5
    PO=PB.portes()
    for n,u,v,a in(('gm_taxi',-14.,30.9,4),('gm_taxi2',-8.,30.7,-3),('gm_taxi',10.6,30.6,2),('gm_taxi2',22.6,26.9,185),('vt_abribus',-27.,25.4,180),('vt_abribus',34.,25.6,172),('vt_banc',-14.,20.5,20),('vt_banc',22.,18.4,-10),('vt_bac',-18.,17.8,0),('vt_bac',-24.,21.6,40),('vt_bac',27.,21.5,-20),('vt_bac',-4.4,24.,0),('vt_bac',4.6,24.,0),('vt_terrasse',-30.,17.2,15),('vt_terrasse',-25.6,16.6,50),('vt_terrasse',-33.6,20.4,0),('vt_velos',32.,17.4,0),('vt_poubelles',19.,15.2,0),('vt_poubelles',-38.5,11.,90),('vt_colonne',-21.,25.,0),('vt_colonne2',12.,24.2,0),('vt_totem',39.,22.6,20),('gm_signal',68.,-10.4,0),('gm_signal',-70.,-12.4,180),('gm_signal',80.,-22.6,180),('gm_signal',-78.,-33.6,0),('gm_traverses',-68.,-20.,12),('gm_traverses',-65.4,-19.4,40),('gm_traverses',79.,-13.,75),('gm_traverses',-20.,-50.5,8),('tf_bobine',66.,-33.6,30),('tf_palette',4.,-50.,15),('tf_caisse_g',2.4,-51.6,40),('tf_caisse_p',5.4,-52.6,10),('tf_chariot',-70.,14.,60),('vt_poubelles',58.,-52.,5),('vt_poubelles',104.,27.,98),('vt_terrasse',86.,14.4,20),('vt_terrasse',92.,14.6,60),('vt_bac',80.,15.,8),('tf_benne',76.6,-52.5,20),('gm_bagages',11.,20.2,30),('gm_bagages',54.6,15.4,70)): I.append([n,u,v,None,a])
    for u,v,a in((-40.,36.,-60),(-24.,32.2,-90),(-8.,31.8,-90),(10.,32.,-90),(26.,32.4,-90),(42.,36.6,-120),(-36.,24.4,60),(38.6,24.8,120)): lib(u,v,.6,.3) and I.append(['vt_lampadaire',u,v,None,a])
    ES=('arbre_erable','arbre_hetre','arbre_peuplier','arbre_bouleau','arbre_erable','arbre_chene');T=[]
    for u,v in((-34.5,15.8),(-19.,21.4),(-12.6,18.),(20.8,17.),(28.4,18.4),(35.,17.)): T.append((u,v));ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])
    P=[(a,b) for a in np.arange(-132,132,3.) for b in np.arange(-60,41,3.)];q.shuffle(P)
    for a,b in P:
        u,v=a+q.uniform(-1,1),b+q.uniform(-1,1)
        if len(T)>=58: break
        if not bool(PB.coeur(G,*p1(u,v))) or any(math.hypot(u-c,v-e)<7.6 for c,e in T) or not lib(u,v,1.5,1.5,4.6) or float(drail(*p1(u,v)))<6.5 or bool(dedans(PB.PLACE,*p1(u,v))) or float(droutes(G,*W(*p1(u,v))))<6.5: continue
        T.append((u,v));ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])
    pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);BN=('buisson_0','buisson_3','buisson_1','buisson_roux','buisson_0','buisson_or');sh.prepare(pav);A=[(a,b) for a in np.arange(-132,132,2.) for b in np.arange(-60,41,2.)];q.shuffle(A)
    for a,b in A:
        u,v=a+q.uniform(-.8,.8),b+q.uniform(-.8,.8)
        if len(BUI)>=90: break
        if bruit_s(u,v)<.54 or not bool(PB.coeur(G,*p1(u,v))) or any(math.hypot(u-c[1],v-c[2])<1.5 for c in BUI) or pav.distance(sh.Point(W(u,v)))<.9 or not lib(u,v,1.1,.8,3.): continue
        BUI.append([BN[(len(BUI)*5+int(u))%6],u,v,round(q.uniform(0,360)),round(q.uniform(.8,1.2),2)])
    for n,k,x,y in(('hall',1,7.4,5.),('aile_o',1,6.,3.),('aile_e',2,-6.,-3.),('tour',5,2.6,-2.8),('tour',2,-2.6,2.8),('cheminots',3,6.,2.),('maison',1,-3.,2.),('depot',0,-12.4,3.2),('depot',1,15.5,2.),('rotonde',0,-14.,17.),('poste',1,3.2,1.2),('atelier',2,-5.,2.),('tri',2,2.,-5.),('cantine',1,-4.,2.)): COF.append((*_w(n,x,y),ZB[n]+PB.BAT[n]['Z'][k]))
    COF.append((PB.UT,-26.,-2.9));COF.append((-12.,-44.+(-.0),1.25))
