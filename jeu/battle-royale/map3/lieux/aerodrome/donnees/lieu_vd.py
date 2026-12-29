"""lieu_vd.py : terrain, sols et objets de VENT-DEBOUT, repere (u, v, z) de plan_vd.py ; z = 0 : la piste."""
import json,math,os,random,gzip,sys,numpy as np
from scipy import ndimage as nd
import plan_vd as PB
from plan_vd import W,L,O,TOUR,S as SC,D
sys.path.insert(0,D+'pylib');import shapely as sh
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='VENT-DEBOUT'
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
RY=165;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()

def formes(G):
    """runway, taxiways, apron, pavements round the houses, in world metres"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(w(P)).buffer(.01) for P in PB.routes(G,175)]);ba={n:sh.Polygon(w(PB.contour_b(n))).buffer(0) for n in PB.BAT};im=sh.union_all([b.buffer(1. if n not in('hangar','ateliers','pompiers','soufflerie','pompes','jetee') else .1,join_style='mitre') for n,b in ba.items()])
    pi=sh.union_all([sh.LineString(w(P)).buffer(l,cap_style='square') for P,l in PB.PISTE]);ru=sh.union_all([pi]+[sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).buffer(3.).buffer(-3.).difference(ro.buffer(1.2)).difference(im)
    pl=sh.Polygon(w(PB.PLACE)).buffer(-1.5).buffer(1.5).difference(ru).difference(im).difference(ro.buffer(5.))
    tr=sh.union_all([b.buffer(2.6) for n,b in ba.items()]).buffer(1.4).buffer(-1.4).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(im);tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>2.])
    return dict(rue=ru,trot=tr,place=pl,axes=AX+[w(P) for P,_ in PB.PISTE],routes=ro,bati=im)
FO={};NIV={};contour=PB.contour_l;dedans=PB.dedans;R0_=random.Random
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()));RU=np.minimum(PB.drue(U,V),PB.dpiste(U,V))
def empreinte(): return DBM
BATS=[];ZB={}
def crete(u,v):
    """height of the earth banks (merlons): a soft ridge, its top uneven, its ends rounded"""
    z=np.zeros(np.shape(u))
    for k,(P,w,h) in enumerate(PB.MERLONS): d=np.minimum.reduce([PB.dseg(u,v,a,b) for a,b in zip(P,P[1:])]);d=d*(1+.10*np.sin(u*.45+k)+.08*np.sin(v*.6+u*.21+2*k));z=np.maximum(z,h*(1+.10*np.sin(u*.33+v*.27+k*1.3))*s01(1-d/w)**.8)
    return z
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);co=PB.coeur(G,U,V);dr=droutes(G,_x,_y);DP=PB.dpiste(U,V);ZL=round(float(np.median(h0[DP<0])),2);h=h0-ZL;hs=nd.gaussian_filter(h,7.)
    for n,b in PB.BAT.items(): ZB[n]=b['zf']
    n1,n2=bruit(5.,1),bruit(2.2,2);cible=.35*np.clip(hs,-1.2,1.2)*s01((DP-3)/14.)+(.16*n1+.05*n2)*s01((RU-.6)/3.)*s01((DBM-3)/4.);PLm=sh.distance(sh.Polygon([W(*q) for q in PB.PLACE]),sh.points(_x.astype(float),_y.astype(float)))
    k=1-s01(PLm/4.);cible=cible*(1-k)+.02*k;k=1-s01((RU-.2)/3.);cible=cible*(1-k)
    poi=np.zeros(U.shape);so=np.zeros(U.shape);cu=np.zeros(U.shape)
    for n,d in DB.items(): e=1-s01((d-1.6)/6.);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);so+=w;cu+=w*(ZB[n]-.17)
    cible=cible*(1-poi)+cu/np.maximum(so,1e-9)*poi;libre=s01((DBM-1.3)/1.5)
    cible=cible+crete(U,V)*libre*s01((RU+.3)/.8)
    KM,NU_,DE_=np.zeros(U.shape),np.zeros(U.shape),np.zeros(U.shape);f_=D+'donnees/hauts.json'       # flat under every long object: the game cannot tilt them
    for n_,a_,b__,g_ in (json.load(open(f_)) if os.path.exists(f_) else [])+[[q[0],q[1],q[2],q[4]] for q in PB.MAIN if q[3] is None and PB.HAUTS[q[0]][1]>.7]:
        hx,hy=PB.HAUTS[n_][0]+.4,PB.HAUTS[n_][1]+.5
        t_=math.radians(g_);X_,Y_=(U-a_)*math.cos(t_)+(V-b__)*math.sin(t_),-(U-a_)*math.sin(t_)+(V-b__)*math.cos(t_);d_=np.hypot(np.maximum(abs(X_)-hx,0),np.maximum(abs(Y_)-hy,0));w_=(d_<=.7)&(DBM>.3);z_=float(np.mean(cible[w_])) if w_.any() else 0.;k_=1-s01(d_/2.6);KM=np.maximum(KM,k_);NU_+=k_**6*z_;DE_+=k_**6
    cible=cible*(1-KM)+NU_/np.maximum(DE_,1e-9)*KM;cible=np.where(DBM<-.4,cible-.35,cible)
    m=np.where(De,1.,0.)*s01((dr-3.6)/4.);m=nd.gaussian_filter(np.maximum(s01(nd.distance_transform_edt(co)/6.),(DBM<5.)*1.)*m,1.)*(dr>4.4);hb=h*(1-m)+cible*m;HB=np.where(m>1e-3,hb+ZL,h0)
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.05;NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    BATS[:]=[['entrepot_vd_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6);f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    cr=crete(U,V)*libre;ch=np.zeros(U.shape);ton=np.where(rue>.45,236,51);te=np.maximum(t(3.,24,1.1,2.),ch);ga=t(2.4,25,1.2,2.)*(1-ch);ha=np.maximum(t(2.6,23,.9,1.6),s01((cr-.5)/1.2)*t(1.6,29,-.9,.6))*(1-ch);pied=np.exp(-((DBM-2.7)/.5)**2)*t(1.6,31,.3,1.)+np.exp(-((dR-.35)/.35)**2)*(dR>0)*t(1.4,32,.4,1.2)*.9
    for k_,v in {0:nu*(20+165*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(1-ch)*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te)+(1-nu)*np.clip(pied,0,1)*92*(rue<.3),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    bord=np.exp(-((np.minimum(DBM-3.4,np.minimum(dT,dP)-.7))/1.5)**2)*(1-ch)*nu*(mm>.3);K[0][:]=np.clip(K[0]*(1-.85*bord),0,255).astype('u1');K[8][:]=np.clip(np.maximum(K[8],bord*(135+30*n2)),0,255).astype('u1');K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;objets(G);return ZL
I=[];ARB=[];COF=[];BUI=[];SHOP=[*PB.SHOP,None,205]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
bruit_s=lambda u,v:.5+.25*math.sin(u*.21+1.3*math.sin(v*.11))+.25*math.sin(v*.27+1.7*math.sin(u*.07+1))
def objets(G):
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);p1=lambda u,v:(np.array(float(u)),np.array(float(v)));PO=PB.portes();f_=D+'donnees/hauts.json'
    for n,u,v,z,a in PB.MAIN: I.append([n,u,v,z,a])
    if os.path.exists(f_): I.extend([[n,u,v,None,a] for n,u,v,a in json.load(open(f_))])
    for n,u,v,a in PB.MARQ: I.append([n,u,v,.0,a])
    main=lambda:[o for o in I if o[3] is None]
    def lib(u,v,m,mur=.4): return min(float(PB.dpoly(*p1(u,v),PB.contour_b(n))) for n in PB.BAT)>mur and all(math.hypot(u-o[1],v-o[2])>m+min(PB.HAUTS.get(o[0],(.8,.8)))+.3*max(PB.HAUTS.get(o[0],(.8,.8))) for o in main()) and all(math.hypot(u-a,v-b)>1.9 for a,b in PO) and math.hypot(u-SHOP[0],v-SHOP[1])>4.2
    for n,u,v,a in PB.PETITS: I.append([n,u,v,None,a])
    for s in(-1,1): I.extend([['vd_feu',u,PB.VP+s*10.8,None,0] for u in range(-114,138,24)])
    I.extend(PB.cloture());I.extend([list(q[:5]) for q in PB.PORTAILS])
    ES=('arbre_peuplier','arbre_erable','arbre_peuplier','arbre_hetre')      # arbres : une rangee derriere la cloture nord, quelques-uns entre les batiments du sud
    for k,u in enumerate(range(-112,120,16)): ARB.append([ES[k%4],float(u),63.6,round(q.uniform(0,360))])
    for u,v in((-83.,-40.5),(-47.,-39.),(-10.,-38.),(82.,-40.),(108.,-39.5),(121.,-36.)): ARB.append(['arbre_erable',u,v,round(q.uniform(0,360))])
    return
    pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);BN=('buisson_0','buisson_3','buisson_1','buisson_roux','buisson_0','buisson_or');sh.prepare(pav);A=[(a,b) for a in np.arange(-126,142,2.) for b in np.arange(-46,63,2.)];q.shuffle(A)
    for a,b in A:
        u,v=a+q.uniform(-.8,.8),b+q.uniform(-.8,.8);cr=float(crete(*p1(u,v)))
        if len(BUI)>=130: break
        if bruit_s(u,v)<(.54 if cr<1. else .30) or not bool(PB.coeur(G,*p1(u,v))) or any(math.hypot(u-c[1],v-c[2])<1.5 for c in BUI) or pav.distance(sh.Point(W(u,v)))<.9 or abs(u-61)<11 and v>18 or not lib(u,v,1.1,.8): continue
        BUI.append([BN[(len(BUI)*5+int(u))%6],u,v,round(q.uniform(0,360)),round(q.uniform(.8,1.2),2)])
