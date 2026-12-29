"""lieu_vt.py : terrain, matieres du sol et objets de VERTIGE, repere (u, v, z) de plan_vt.py ; tout est lu sur le terrain du moment."""
import json,math,os,random,importlib.util,numpy as np
from scipy import ndimage as nd
import plan_vt as PB
from plan_vt import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='VERTIGE'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read();import gzip
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=165;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
sys_=__import__('sys');sys_.path.insert(0,SC+'equipes/vertige/pylib');sys_.path.insert(0,SC+'equipes/vertige/donnees')
import shapely as sh
def formes(G):
    """the town floor in true shapes (world metres, x east, y north): street, pavement, square, gardens, and the axes of the streets"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(p).buffer(.01) for P in PB.routes(G,175) for p in [w(P)]]);ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).buffer(2.4).buffer(-2.4);ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT};im=sh.union_all([b.buffer(1. if n not in('halle','parking') else -.2,join_style='mitre') for n,b in ba.items()])
    pa=ba['parking'];ru=ru.difference(ro.buffer(1.2)).difference(im);ru=sh.union_all([g for g in sh.get_parts(ru) if g.area>30]);pl=sh.Polygon(w(PB.PLACE)).buffer(-2.5).buffer(5.).buffer(-2.5).union(ba['halle'].buffer(5.6,join_style='mitre').buffer(-1).buffer(1)).difference(ru).difference(im).difference(ro.buffer(5.))
    tr=sh.union_all([ru.buffer(2.1),sh.union_all([b.buffer(3.7) for b in ba.values()]),pl.buffer(1.2)]).buffer(1.6).buffer(-1.6).difference(ro.buffer(5.));tr=sh.union_all([sh.Polygon(g.exterior,[r for r in g.interiors if sh.Polygon(r).area>34]) for g in sh.get_parts(tr)]).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(im);tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>1.])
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
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);co=PB.coeur(G,U,V);dr=droutes(G,_x,_y);pl=dedans(PB.PLACE,U,V);ZL=round(float(np.median(h0[pl])),2);h=h0-ZL
    hs=nd.gaussian_filter(h,7.);ZB.clear();gr={}
    for n,b in PB.BAT.items(): ZB[n]=float(np.median(hs[DB[n]<1.5]));b['g'] and gr.setdefault(b['g'],[]).append(n)
    for q in gr.values(): m=np.mean([ZB[n] for n in q]);[ZB.__setitem__(n,m) for n in q]
    for n in ZB: ZB[n]=round(ZB[n]+.12,2)
    ZB.update({n:v for n,v in getattr(PB,'ZFIX',{}).items() if n in ZB});PP=[(u_,v_) for u_,v_ in PB.portes()]
    n1,n2=bruit(5.,1),bruit(2.2,2);cible=hs.copy()
    k=1-s01((PB.dpoly(U,V,PB.PLACE)-0.)/6.);cible=cible*(1-k)+0.*k
    poi=np.zeros(U.shape);som=np.zeros(U.shape)
    for n,d0_ in DB.items(): d=np.minimum.reduce([np.where(d0_<0,d0_,d0_+1.7),*[np.maximum(np.hypot(U-a_,V-b_)+.2,0.) for a_,b_ in PP if float(PB.dpoly(np.array(a_),np.array(b_),PB.contour_b(n)))<3.4]]);e=1-s01((d-2.8)/7.);w=e**2/(np.maximum(d-2.2,0)+.12)**2;poi=np.maximum(poi,e);som_=w;cible_=ZB[n]-.06;som+=som_;gr['_']=gr.get('_',0)+som_*cible_
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;cible=LISSE(cible)
    m=s01((dr-4.4)/4.)*np.where(De,1.,0.);m0_=m;m=nd.gaussian_filter(np.maximum(s01((nd.distance_transform_edt(co))/7.),1-s01((DBM-4.)/5.))*m,1.)*(dr>4.4);HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0)
    # the streets lie 12 cm lower than the pavements; the step fades where they meet the road round the town
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12
    # le jeu ne penche pas un objet : le sol est mis a plat sous chaque grand objet (sauf la chaussee), et se raccorde en 2 m
    import sys as _sy;obj=[]+0*([[q[0],q[1],q[2],q[4]] for q in json.load(open(D+'donnees/ajouts_vt.json')) if q[3] is None] if 'pose' not in _sy.argv and os.path.exists(D+'donnees/ajouts_vt.json') else [])
    libre=s01((dR-.2)/1.4)*s01((DBM-2.6)/1.2)*s01((dr-4.6)/1.5);som=np.zeros_like(HB);poi=np.zeros_like(HB);mx=np.zeros_like(HB)
    for q in obj:
        a,b=PB.HAUTS.get(q[0],(.9,.7));t=math.radians(q[3]);X,Y=abs((U-q[1])*math.cos(t)+(V-q[2])*math.sin(t)),abs(-(U-q[1])*math.sin(t)+(V-q[2])*math.cos(t));e=np.hypot(np.maximum(X-a-.35,0),np.maximum(Y-b-.35,0));w=1-s01(e/2.2)
        if (e<=0).sum()<2: continue
        z_=float(np.median(HB[e<=.5]));k_=w**2/(e+.15);som+=k_*z_;poi+=k_;mx=np.maximum(mx,w)
    mx=mx*libre;HB=np.where(poi>0,HB*(1-mx)+som/np.maximum(poi,1e-9)*mx,HB)
    NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    BATS[:]=[['entrepot_vt_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]
    a,b=PB.tourne([(13,-5)],*[PB.BAT['proue'][q] for q in 'uva'])[0],PB.tourne([(-13,.85)],*[PB.BAT['gradins'][q] for q in 'uva'])[0];BATS.append(['entrepot_vt_pont',(a[0]+b[0])/2,(a[1]+b[1])/2,ZB['proue']+PB.BAT['proue']['Z'][3],math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))])
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6)
    f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,.7),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    ton=np.where(rue>.45,236,np.where(dp>.5,13,51));te=t(3.,24,.9,1.9);ga=t(2.4,25,1.,1.9);ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-2.9)/.5)**2)*t(1.6,31,.3,1.)+np.exp(-((dR-.35)/.35)**2)*(dR>0)*t(1.4,32,.7,1.4)*.8   # weeds at the foot of the walls and along the kerbs
    for k_,v in {0:nu*(26+40*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(138+14*n2)+(1-nu)*np.clip(pied,0,1)*92*(rue<.3),11:nu*14}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    vq=(mm>.4)&(voie>.3);K[3][vq]=ton[vq].astype('u1');K[10][mm>.5]=0
    objets(G);return ZL
VAR=dict(vt_bus=('vt_bus','vt_bus2'),vt_camionnette=('vt_camionnette','vt_camionnette2'),vt_colonne=('vt_totem','vt_colonne','vt_haut','vt_colonne2'),vt_mur2=('vt_mur2b','vt_claustra','vt_mur2','vt_claustra2'),vt_mur3=('vt_mur3b','vt_chantier','vt_mur3','vt_chantier2'),vt_abribus=('vt_abribus','vt_claustra','vt_haut'),vt_camion_glace=('vt_camion_glace','vt_camionnette','vt_haut','vt_camionnette2'))
bruit_s=lambda u,v:.5+.25*math.sin(u*.21+1.3*math.sin(v*.11))+.25*math.sin(v*.27+1.7*math.sin(u*.07+1))
I=[];ARB=[];COF=[];BUI=[]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
def objets(G):
    """the hand-made list, once the heights are known: [name, u, v, z or None = on the ground, turn]"""
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);H_=json.load(open(D+'donnees/hauts.json'));alt={}
    for n,u,v,a in H_: k=alt[n]=alt.get(n,-1)+1;I.append([VAR.get(n,(n,))[k%len(VAR.get(n,(n,)))],u,v,None,round(a+(180 if k%3==1 else 0),1)])
    def lib(u,v,m,rue=.5,mur=.4): return PB.drue(np.array(u),np.array(v))>rue and min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(n))) for n in PB.BAT)>mur and all(math.hypot(u-o[1],v-o[2])>m+(PB.HAUTS.get(o[0].rstrip('2') if o[0] in('vt_bus2','vt_camionnette2') else o[0],(.8,.8))[0]*.85) for o in I if o[3] is None) and all(math.hypot(u-a,v-b)>1.9 for a,b in PO) and math.hypot(u+40,v+1)>5.2
    PLQ=[];PO=PB.portes();I.append(['vt_fontaine',-23.,6.,None,20])
    for P,w in PB.RUES:       # lamps on both sides, one after the other
        s=6.;P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=0
        while s<d[-1]-3:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]]);c=f(s)+n*(w+.7)*(1 if k%2 else -1);lib(*c,1.2,.3) and I.append(['vt_lampadaire',*c,None,math.degrees(math.atan2(n[1],n[0]))]);g=f(s+5.)+n*w*(-.35 if k%2 else .3);PLQ.append(['vt_plaque',*g,None,k*37%360]);g=f(s+9.)+n*(w-.32)*(1 if k%3 else -1);PLQ.append(['vt_grille',*g,None,math.degrees(math.atan2(n[1],n[0]))+90]);k+=1;s+=17.
    for n,u,v,a in(('vt_banc',-30,11,40),('vt_banc',-17,12,-50),('vt_banc',-28,-4,170),('vt_banc',-15,-1,100),('vt_bac',-33,17,10),('vt_bac',-14,15,-40),('vt_bac',-31,-9,5),('vt_bac',-12,-8,60),('vt_terrasse',-44,-15.6,5),('vt_terrasse',-40.5,-16.4,30),('vt_terrasse',-24,-15.5,-10),('vt_terrasse',-8.6,12.,20),('vt_terrasse',-11.4,15.4,50),('vt_velos',-19,-15.6,4),('vt_velos',-36,29,-16),('vt_travaux',-59,-31,80),('vt_travaux',23,49,20),('vt_potelets',-9,3,100),('vt_potelets',-49,3,85),('vt_passage',-59.5,-13,0),('vt_passage',12,3.4,90),('vt_passage',23.6,26,0),('vt_passage',-22,30,0),('vt_passage',20,-12,0),('vt_poubelles',-70,-13.4,-9),('vt_poubelles',14.6,-24,76),('vt_poubelles',26,53,-8),('vt_poubelles',-78.6,14,99),('vt_poubelles',46,-46,10),('tf_benne',-68,46,70),('tf_benne',59,-36,20)): (n in('vt_passage','vt_potelets','vt_travaux') or lib(u,v,1.2,.4)) and I.append([n,u,v,None,a])
    I.extend([q_ for q_ in PLQ if all(math.hypot(q_[1]-o[1],q_[2]-o[2])>1.7+PB.HAUTS.get(o[0],(.4,.4))[0] for o in I)])
    for n,x,y,a in(('vt_etals',-11.5,-5.6,0),('vt_etals',2.,5.8,180),('vt_etals',11.2,-5.4,8),('vt_bac',-1.,-6.,0),('tf_caisse_g',-12.6,3.,20),('tf_caisse_p',12.6,2.6,50),('tf_palette',12.4,4.4,8)): I.append([n,*_w('halle',x,y),ZB['halle']+.0,a+PB.BAT['halle']['a']])
    for k,x,y,n,a in((0,-9.5,-9.4,'vt_camionnette',92),(0,-1.5,-9.4,'auto2_citadine_epave',88),(0,6.4,-9.4,'auto2_berline_epave',-91),(0,14.4,-9.4,'vt_camionnette2',-88),(0,0.,1.2,'tf_bloc',10),(1,-6.8,-9.4,'auto2_berline_epave',90),(1,3.8,-9.4,'vt_camionnette',-92),(1,14.4,-9.4,'auto2_citadine_epave',91),(1,-4.,1.2,'vt_camionnette2',88),(2,-9.5,-9.4,'auto2_citadine_epave',-89),(2,1.2,-9.4,'vt_camionnette2',90),(2,6.6,1.,'auto2_berline_epave',93),(3,-7.,-9.2,'vt_camionnette',88),(3,9.,-9.3,'auto2_citadine_epave',-90),(3,-1.,2.,'tf_bloc',30)): I.append([n,*_w('parking',x,y),ZB['parking']+PB.BAT['parking']['Z'][k],a+PB.BAT['parking']['a']])
    ES=('arbre_erable','arbre_hetre','arbre_peuplier','arbre_bouleau','arbre_erable','arbre_chene');uu=np.arange(-108,96,3.);C=contour(G);T=[]
    for u0 in q.sample([(a,b) for a in uu for b in np.arange(-88,74,3.)],len(uu)*54):
        u,v=u0[0]+q.uniform(-1,1),u0[1]+q.uniform(-1,1)
        if len(T)>=46: break
        if not bool(PB.coeur(G,np.array(u),np.array(v))) or any(math.hypot(u-a,v-b)<8.2 for a,b in T) or not lib(u,v,1.6,1.5,5.) or float(droutes(G,*W(np.array(u),np.array(v))))<6.5 or (dedans(PB.PLACE,np.array(u),np.array(v)) and math.hypot(u+23,v-6)<8): continue
        T.append((u,v));ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])
    pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);BN=('buisson_0','buisson_3','buisson_1','buisson_roux','buisson_0','buisson_or');sh.prepare(pav);A=[(a,b) for a in np.arange(-112,100,2.) for b in np.arange(-92,78,2.)];q.shuffle(A)      # true bushes: thickets in the gardens, along the walls of the pavement
    for a,b in A:
        u,v=a+q.uniform(-.8,.8),b+q.uniform(-.8,.8)
        if len(BUI)>=80: break
        if bruit_s(u,v)<.56 or not bool(PB.coeur(G,np.array(u),np.array(v))) or any(math.hypot(u-c[1],v-c[2])<1.5 for c in BUI) or pav.distance(sh.Point(W(u,v)))<.9 or not lib(u,v,1.2,.8,3.): continue
        BUI.append([BN[(len(BUI)*5+int(u))%6],u,v,round(q.uniform(0,360)),round(q.uniform(.8,1.2),2)])
    for n,k,x,y in(('proue',7,3.,-5.),('proue',2,0.,4.),('barre',5,8.,3.),('gradins',6,9.,-2.),('gradins',2,-8.,-4.),('loft',3,-4.,-6.),('rangee',2,-11.,3.),('angle',4,5.,3.),('hotel',3,6.,2.),('halle',1,-12.,0.),('parking',3,2.,-3.),('marche',0,-6.,2.)): COF.append((*_w(n,x,y),ZB[n]+PB.BAT[n]['Z'][k]))
