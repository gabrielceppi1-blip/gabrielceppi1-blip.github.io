"""lieu_vt.py : terrain, matieres du sol et objets de VERTIGE, repere (u, v, z) de plan_vt.py ; tout est lu sur le terrain du moment."""
import json,math,os,random,importlib.util,numpy as np
from scipy import ndimage as nd
import plan_cf as PB
from plan_cf import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='COUP-FRANC'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read();import gzip
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=165;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
sys_=__import__('sys');sys_.path.insert(0,SC+'equipes/vertige/pylib');sys_.path.insert(0,SC+'equipes/stade/donnees')
import shapely as sh
def formes(G):
    """streets, paved ring round the stands and forecourt, pavements of the houses, in true shapes"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(w(P)).buffer(.01) for P in PB.routes(G,175)]);ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT};pel=sh.Polygon(w(PB.PISTE));T=[n for n in PB.BAT if PB.BAT[n]['g']=='T'];im=sh.union_all([b.buffer(1.7 if PB.BAT[n]['g']=='B' else .02,join_style='mitre') for n,b in ba.items() if n not in('scene','regie')]+[pel])
    ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).buffer(2.4).buffer(-2.4).difference(ro.buffer(1.2)).difference(im);ru=sh.union_all([g for g in sh.get_parts(ru) if g.area>30])
    try: VH=[q for q in json.load(open(D+'donnees/bots_cf.json'))['garde']+json.load(open(D+'donnees/ajouts_cf.json')) if q[0].startswith(('cf_car','cf_semi','vt_cami')) and q[3] is None]
    except Exception: VH=[]
    bay=sh.union_all([sh.Polygon(w(PB.tourne(PB.rc(-a-.9,a+.9,-c-.8,c+.8),q[1],q[2],q[4]))) for q in VH if q[0] in PB.HAUTS for a,c in(PB.HAUTS[q[0]],)]+[sh.Point(0,0).buffer(.01)])
    pl=sh.union_all([sh.Polygon(w(PB.PLACE)).buffer(2.),sh.union_all([ba[n].buffer(5.2) for n in T]+[pel.buffer(3.)]).buffer(5.).buffer(-5.)]).difference(ru).difference(im).difference(ro.buffer(5.))
    tr=sh.union_all([ru.buffer(1.7),sh.union_all([ba[n].buffer(3.) for n in ba if n not in T]),bay]).buffer(1.2).buffer(-1.2).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(im);tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>1.])
    return dict(rue=ru,trot=tr,place=pl,axes=AX,routes=ro,bati=im)
FO={};NIV={}
contour=PB.contour_l;dedans=PB.dedans
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()));RU=PB.drue(U,V)
def empreinte(): return DBM
BATS=[];ZB={}
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the square)"""
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);co=PB.coeur(G,U,V);dr=droutes(G,_x,_y);pl=dedans(PB.PISTE,U,V);ZL=round(float(np.median(h0[pl])),2);h=h0-ZL
    hs=nd.gaussian_filter(h,9.)*.75;ZB.clear();gr={}
    for n,b in PB.BAT.items(): ZB[n]=.05 if b['g']!='B' else round(float(np.median(hs[DB[n]<1.5]))+.10,2)
    n1,n2=bruit(5.,1),bruit(2.2,2);cible=hs+.10*n1*s01((RU-1.)/3.)*s01((DBM-4)/4.)*(~pl)
    k=1-s01((np.minimum.reduce([PB.dpoly(U,V,PB.PISTE)]+[DB[n] for n in PB.BAT if PB.BAT[n]['g']=='T'])-5.)/14.);cible=cible*(1-k)-.02*k
    poi=np.zeros(U.shape);som=np.zeros(U.shape)
    for n,d in DB.items(): e=1-s01((d-2.4)/6.);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);som_=w;cible_=ZB[n]-(.17 if PB.BAT[n]['g']=='B' else .07);som+=som_;gr['_']=gr.get('_',0)+som_*cible_
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;du=np.minimum.reduce([np.where(d<-.4,-1.,1.) for d in DB.values()]);cible=np.where(du<0,cible-.5,cible);cible=np.where(DB['piscine']<-1.5,cible-1.4,cible);cible=np.where(PB.dpoly(U,V,PB.PISTE)<-.6,-.12,cible)
    m=s01((dr-4.4)/4.)*np.where(De,1.,0.);m0_=m;m=nd.gaussian_filter(np.maximum(s01((nd.distance_transform_edt(co))/7.),(DBM<5.)*1.)*m,1.)*(dr>4.4);HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0)
    # the streets lie 12 cm lower than the pavements; the step fades where they meet the road round the town
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12
    objets(G)
    # le jeu ne penche pas un objet : le sol est mis a plat sous chaque grand objet (sauf la chaussee), et se raccorde en 2 m
    import sys as _sy;obj=[[q[0],q[1],q[2],q[4]] for q in I if q[3] is None and q[0] in PB.HAUTS]+([[q[0],q[1],q[2],q[4]] for q in json.load(open(D+'donnees/ajouts_cf.json')) if q[3] is None] if 'pose' not in _sy.argv and os.path.exists(D+'donnees/ajouts_cf.json') else [])
    libre=s01((dR-.2)/1.4)*s01((DBM-2.6)/1.2)*s01((dr-4.6)/1.5);som=np.zeros_like(HB);poi=np.zeros_like(HB);mx=np.zeros_like(HB)
    for q in obj:
        a,b=PB.HAUTS.get(q[0],(.9,.7));t=math.radians(q[3]);X,Y=abs((U-q[1])*math.cos(t)+(V-q[2])*math.sin(t)),abs(-(U-q[1])*math.sin(t)+(V-q[2])*math.cos(t));e=np.hypot(np.maximum(X-a-.35,0),np.maximum(Y-b-.35,0));w=1-s01(e/2.2)
        if (e<=0).sum()<2: continue
        z_=float(np.median(HB[e<=.5]));k_=w**2/(e+.15);som+=k_*z_;poi+=k_;mx=np.maximum(mx,w)
    mx=mx*libre*(PB.dpoly(U,V,PB.PISTE)>.5);HB=np.where(poi>0,HB*(1-mx)+som/np.maximum(poi,1e-9)*mx,HB)
    NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    BATS[:]=[['entrepot_cf_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_cf_pelouse',0,0,0.,0]]
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6)
    f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    ton=np.where(rue>.45,236,np.where(dp>.5,13,51));te=t(3.,24,.9,1.9);ga=t(2.4,25,1.,1.9);ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-2.9)/.5)**2)*t(1.6,31,.3,1.)+np.exp(-((dR-.35)/.35)**2)*(dR>0)*t(1.4,32,.7,1.4)*.8   # weeds at the foot of the walls and along the kerbs
    for k_,v in {0:nu*(28+150*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+50*ha,104+16*n2)*(1-.75*te)+(1-nu)*np.clip(pied,0,1)*92*(rue<.3),11:nu*200*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;K[10][PB.dpoly(U,V,PB.PISTE)<1.]=0;K[8][PB.dpoly(U,V,PB.PISTE)<1.]=0;return ZL
bruit_s=lambda u,v:.5+.25*math.sin(u*.21+1.3*math.sin(v*.11))+.25*math.sin(v*.27+1.7*math.sin(u*.07+1))
I=[];ARB=[];COF=[];BUI=[]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
P0=.05      # the pitch stands 5 cm up
MAIN=[ # what makes the place: name, u, v, turn (z: on the ground, or on the pitch when inside the track)
 ('cf_semi',26.6,-14.5,97),('cf_semi2',29.6,11.5,84),('cf_tunnel',24.6,1.,90),('cf_caisses',24.2,-6.6,80),('cf_caisses',25.4,8.6,20),                                    # behind the stage: lorries, the artists' way
 ('cf_mobile',-3.,14.5,-128),('cf_mobile2',-4.5,-15.5,-52),('cf_son',6.4,15.6,-75),('cf_son',6.8,-15.4,-100),('cf_barrieres',8.4,3.6,90),('cf_barrieres',8.2,-3.6,92),('cf_tente',-14.4,8.2,6),('cf_pub',-1.,3.6,92),('cf_pub2',-1.6,-6.,96),  # the audience side
 ('cf_tv',-24.,-15.6,12),('cf_tv',-32.6,-9.4,98),('cf_tente2',-24.4,-8.6,12),('cf_caisses',-18.6,-12.2,60),                                                             # television village
 ('cf_rouleaux',-33.4,5.6,20),('cf_rouleaux',-27.,13.6,-64),('cf_rouleaux',-34.6,14.6,84),('cf_terre',-24.4,5.,14),('cf_rouleaux',-19.6,17.4,8),('cf_pub',-36.6,-1.,86),   # turf being relaid
 ('cf_but',-40.7,0.,90),('cf_but',-12.,-19.,170),('cf_banc',-24.,24.9,0),('cf_banc',2.,24.9,0),('cf_pub',-13.,-25.3,0),('cf_pub2',12.,-25.2,0),('cf_pub',18.,25.4,180),('cf_pub2',-39.,24.6,40),('cf_pub',32.,-20.,70),('cf_mobile',32.,22.,-40),
 ('cf_ecran',34.6,31.2,-38),('cf_portique',11.6,-32.6,8),('cf_ballon',12.6,-63.,0),('cf_drapeaux',36.6,-37.,6),('cf_guichets',17.6,-41.6,186),('cf_guichets',40.4,-51.,82),('cf_car',46.4,-59.6,72),('cf_car2',29.6,-68.,4),('cf_car3',1.6,-66.6,-68),('vt_etals',18.,-66.,10),('cf_tente2',35.,-43.6,-10),('vt_kiosque',6.,-57.5,20),('cf_fresque2',-7.,-71.5,16),('vt_camion_glace',39.6,-62.4,120),      # forecourt
 ('cf_car',-41.,60.6,4),('cf_car2',-13.,67.2,3),('cf_car3',14.,62.6,-4),('cf_car',28.,71.,-38),('cf_car2',-57.,68.6,34),('cf_fresque',-13.,55.2,3),('cf_fresque',30.,53.6,-10),('cf_rideau',-53.,58.,64),('cf_rideau',-27.,72.4,20),('cf_rideau2',-1.4,71.6,14),('cf_rideau',2.,72.,-44),('cf_rideau2',26.,60.6,52),('cf_rideau',52.5,64.,86),('cf_rideau2',-22.,95.,-40),('cf_fresque2',-99.,16.,60),              # coach park along the north street
 ('cf_mur_tir',-94.,-8.,84),('cf_mur_tir',-82.,-8.,92),('cf_but',-88.,-14.,0),('cf_but',-88.,-1.6,180),('cf_fresque2',-88.,30.,30),('cf_fresque',-76.,-30.4,8),('cf_tente',-92.,-26.,12),                                              # small training ground, west
 ('cf_mur',74.,2.,82),('cf_mur2',74.,17.6,20),('cf_fresque2',70.,-18.,-14),('vt_camionnette',86.,-14.6,-14),('cf_car3',84.,24.,10),('cf_mur',56.6,-24.4,60),('cf_rideau',98.,26.,86),('cf_rideau2',58.,-50.,-14),('vt_camionnette2',60.,-31.6,76)]
def objets(G):
    """the hand-made list: [name, u, v, z or None = on the ground, turn]"""
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);BT={n:PB.contour_b(n) for n in PB.BAT};PO=PB.portes()
    dp=lambda u,v:float(PB.dpoly(np.array(u,float),np.array(v,float),PB.PISTE))
    def pris(n,u,v,a,m=.25):
        hx,hy=PB.HAUTS.get(n,(.6,.6));t=math.radians(a);K=[(u+x*math.cos(t)-y*math.sin(t),v+x*math.sin(t)+y*math.cos(t)) for x in np.linspace(-hx,hx,7) for y in(-hy,0,hy)];A,B=np.array(K).T
        if min(float(PB.dpoly(A,B,c).min()) for c in BT.values())<m or n not in('cf_portique',) and float(PB.drue(A,B).min())<.3 or min(math.hypot(a_-u_,b_-v_) for a_,b_ in PO for u_,v_ in K)<1.5: return True
        for o in I:
            h2=PB.HAUTS.get(o[0],(.6,.6));t2=math.radians(o[4]);X=(A-o[1])*math.cos(t2)+(B-o[2])*math.sin(t2);Y=-(A-o[1])*math.sin(t2)+(B-o[2])*math.cos(t2)
            if ((abs(X)<h2[0]+.3)&(abs(Y)<h2[1]+.3)).any(): return True
        return False
    RATE.clear()
    for n,u,v,a in MAIN:
        k=next(((du,dv) for r in(0,1.,2.,3.,4.,5.) for t in range(8 if r else 1) for du,dv in((r*math.cos(t*.785),r*math.sin(t*.785)),) if not pris(n,u+du,v+dv,a)),None)
        if k is None: RATE.append((n,u,v));continue
        u,v=round(u+k[0],2),round(v+k[1],2);I.append([n,u,v,P0 if dp(u,v)<-.3 else None,a])
    for P,w in PB.RUES:
        s=6.;P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=0
        while s<d[-1]-3:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]]);c=f(s)+n*(w+.8)*(1 if k%2 else -1);pris('vt_lampadaire',*c,0,.5) or I.append(['vt_lampadaire',round(c[0],2),round(c[1],2),None,round(math.degrees(math.atan2(n[1],n[0])),1)]);g=f(s+5.)+n*w*.3;I.append(['vt_plaque',round(g[0],2),round(g[1],2),None,k*37%360]);k+=1;s+=18.
    for n,u,v,a in(('vt_banc',8.,-61.,120),('vt_banc',17.,-60.6,-130),('vt_bac',24.,-60.,10),('vt_bac',10.,-47.,80),('vt_bac',45.,-46.,60),('vt_terrasse',14.,-51.,5),('vt_terrasse',12.6,-55.,30),('vt_terrasse',-66.,-59.,10),('vt_terrasse',-46.,-61.,40),('vt_velos',36.,-57.,-11),('vt_velos',-72.,-42.,80),('vt_poubelles',2.,-48.,90),('vt_poubelles',58.6,-3.,86),('vt_poubelles',-22.,56.6,3),('vt_banc',-44.,-34.,40),('vt_banc',-60.,38.8,0),('vt_bac',-52.,40.,0),('vt_bac',28.,34.,30),('vt_terrasse',6.,83.6,8),('vt_terrasse',24.,84.,-20),('vt_bac',50.,24.,80),('vt_bac',61.,-9.,84)): pris(n,u,v,a,.4) or I.append([n,u,v,None,a])
    C=contour(G);pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);sh.prepare(pav);ES=('arbre_erable','arbre_hetre','arbre_bouleau','arbre_peuplier','arbre_erable','arbre_chene');T=[]
    A=[(a,b) for a in np.arange(-120,112,2.6) for b in np.arange(-98,102,2.6)];q.shuffle(A);BN=('buisson_0','buisson_3','buisson_1','buisson_roux','buisson_0','buisson_or');lib=lambda u,v,m:pav.distance(sh.Point(W(u,v)))>m and all(math.hypot(u-o[1],v-o[2])>m*.6+PB.HAUTS.get(o[0],(.7,.7))[0] for o in I) and bool(dedans(C,np.array(u),np.array(v)))
    for a,b in A:
        u,v=a+q.uniform(-1,1),b+q.uniform(-1,1)
        if len(T)<92 and lib(u,v,1.5) and all(math.hypot(u-c,v-e)>6.6 for c,e in T) and float(droutes(G,*W(np.array(u),np.array(v))))>6.5: T.append((u,v));ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))]);continue
        if len(BUI)<130 and bruit_s(u,v)>.50 and lib(u,v,.9) and all(math.hypot(u-c[1],v-c[2])>1.5 for c in BUI) and all(math.hypot(u-c,v-e)>1.6 for c,e in T) and float(droutes(G,*W(np.array(u),np.array(v))))>6: BUI.append([BN[(len(BUI)*5+int(u))%6],u,v,round(q.uniform(0,360)),round(q.uniform(.8,1.2),2)])
RATE=[]
