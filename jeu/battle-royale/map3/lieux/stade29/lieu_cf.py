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
sys_=__import__('sys');sys_.path.insert(0,SC+'equipes/vertige/pylib');sys_.path.insert(0,SC+'equipes/stade29/donnees')
import shapely as sh
def formes(G):
    """streets, paved ring round the stands and forecourt, pavements of the houses, in true shapes"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(w(P)).buffer(.01) for P in PB.routes(G,175)]);ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT};pel=sh.Polygon(w(PB.PISTE));T=[n for n in PB.BAT if PB.BAT[n]['g']=='T'];im=sh.union_all([b.buffer(1.7 if PB.BAT[n]['g']=='B' else .02,join_style='mitre') for n,b in ba.items() ]+[pel])
    ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).buffer(2.4).buffer(-2.4).difference(ro.buffer(1.2)).difference(im);ru=sh.union_all([g for g in sh.get_parts(ru) if g.area>30])
    VH=[(n,u,v,None,a) for n,u,v,a in MAIN if n.startswith(('cf_car','tv_','break','gm_','fourgon','vt_cami'))]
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
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;du=np.minimum.reduce([np.where(d<-.4,-1.,1.) for d in DB.values()]);cible=np.where(du<0,cible-.5,cible);cible=np.where(PB.dpoly(U,V,PB.PISTE)<-.6,-.12,cible)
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
def _pubs():
    """low boards in two straight lines along the touch lines, a gap to run through every other board"""
    o=[]
    for v,a in((25.6,0),(-25.6,180)):
        for i,u in enumerate((-37.,-31.8,-23.,-17.8,-9.,3.,11.8,17.,25.8) if v>0 else (-37.,-31.8,-23.,11.8,17.,25.8)): o.append(('cf_pubbas' if i%2 else 'cf_pubbas2',u,v,a))
    return o
def _grilles():
    o=[]
    for p,q,g in(((-36.4,-40.5),(-56.5,-25.5),0),((24.4,-40.5),(44.5,-25.5),0),((-28.4,40.),(-56.5,25.5),1),((16.4,40.),(44.5,25.5),1)):
        L_=math.dist(p,q);a=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))
        for s in((3.2,9.4,L_-9.4,L_-3.2) if g else (3.2,9.4,L_-3.2)): o.append(('cf_grille',round(p[0]+(q[0]-p[0])*s/L_,2),round(p[1]+(q[1]-p[1])*s/L_,2),round(a,1)))
    return o
MAIN=_pubs()+[('cf_but',-40.8,0.,90),('cf_but',28.8,0.,270),('cf_banc',-15.,-25.8,180),('cf_banc',3.,-25.8,180),('cf_rouleau',-37.6,17.2,0),('cf_rouleau',-34.4,17.2,0),('cf_tondeuse',-30.6,17.2,0),
 ('cf_mat',-43.,-32.,45),('cf_mat',31.,-32.,-45),('cf_mat',-40.,31.,135),('cf_mat',28.,31.,-135),('cf_tableau',-70.,0.,90)]+_grilles()+[
 ('cf_ballon',-6.,-63.,0),('cf_drapeaux',-23.,-52.5,0),('cf_drapeaux',11.,-52.5,0),
 *[(n,u,v,0) for v in(-59.,-67.) for n,u in(('vt_bac',-24.),('vt_banc',-20.5),('vt_bac',-17.),('vt_bac',5.),('vt_banc',8.5),('vt_bac',12.))],
 ('vt_terrasse',36.4,-58.,0),('vt_terrasse',36.4,-65.,0),('vt_poubelles',34.,-49.,0),('vt_velos',26.,-49.4,0),
 ('cf_car',-34.,61.9,2),('cf_car2',-18.,62.5,2),('cf_car',-2.,62.7,0),
 ('tv_citadine',70.8,30.,102),('break_bleu',71.6,20.,96),('gm_taxi',71.8,10.,94),
 ('break_bleu',66.8,-40.,94),('tv_citadine',66.,-48.,94),('fourgon',65.6,-56.4,94),('vt_camionnette',-83.6,-46.,-74)]
def objets(G):
    """the list by hand: every row is straight; then lamps, plates and trees in rows along the streets"""
    I.clear();ARB.clear();COF.clear();BUI.clear();RATE.clear();BT={n:PB.contour_b(n) for n in PB.BAT};PO=PB.portes();dp=lambda u,v:float(PB.dpoly(np.array(u,float),np.array(v,float),PB.PISTE))
    def pris(n,u,v,a,m=.25):
        hx,hy=PB.HAUTS.get(n,(.6,.6));t=math.radians(a);K=[(u+x*math.cos(t)-y*math.sin(t),v+x*math.sin(t)+y*math.cos(t)) for x in np.linspace(-hx,hx,7) for y in(-hy,0,hy)];A,B=np.array(K).T
        if min(float(PB.dpoly(A,B,c).min()) for c in BT.values())<m: return 'mur'
        if float(PB.drue(A,B).min())<.3: return 'rue'
        if min(math.hypot(a_-u_,b_-v_) for a_,b_ in PO for u_,v_ in K)<1.5: return 'porte'
        for o in I:
            h2=PB.HAUTS.get(o[0],(.6,.6));t2=math.radians(o[4]);X=(A-o[1])*math.cos(t2)+(B-o[2])*math.sin(t2);Y=-(A-o[1])*math.sin(t2)+(B-o[2])*math.cos(t2)
            if ((abs(X)<h2[0]+.02)&(abs(Y)<h2[1]+.02)).any(): return o[0]
        return ''
    for n,u,v,a in MAIN:
        k=pris(n,u,v,a)
        if k: RATE.append((n,u,v,k));continue
        I.append([n,u,v,P0 if dp(u,v)<-.3 else None,a%360])
    shop=[L(s[0],s[1]) for s in G['shops']]
    for P,w in PB.RUES:
        s=6.;P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=0;f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])])
        while s<d[-1]-3:
            a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]]);c=f(s)+n*(w+.8)*(1 if k%2 else -1);pris('vt_lampadaire',*c,0,.5) or I.append(['vt_lampadaire',round(c[0],2),round(c[1],2),None,round(math.degrees(math.atan2(n[1],n[0])),1)]);g=f(s+5.)+n*w*.3
            if k%2==0 and math.hypot(g[0]+80,g[1]+11)>4: I.append(['vt_plaque',round(g[0],2),round(g[1],2),None,k*37%360])
            k+=1;s+=18.
    C=contour(G);pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);sh.prepare(pav)
    def arbre(n,u,v,r=0):
        x,y=W(u,v)
        if pav.distance(sh.Point(x,y))<1.4 or not bool(dedans(C,np.array(u),np.array(v))) or float(droutes(G,np.array(x),np.array(y)))<6.5 or any(math.hypot(u-a,v-b)<9 for a,b in shop) or any(math.hypot(u-q[1],v-q[2])<6. for q in ARB) or any(math.hypot(u-o[1],v-o[2])<PB.HAUTS.get(o[0],(.7,.7))[0]+2.2 for o in I): return
        ARB.append([n,round(u,2),round(v,2),r])
    for i,(P,w) in enumerate(PB.RUES):       # two rows of the same tree along each street, 9 m apart, 6.5 m off the kerb
        P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])])
        for k,s in enumerate(np.arange(5.,d[-1]-4,9.)):
            a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]])
            for q in(1,-1): c=f(s)+n*(w+6.5)*q;arbre('arbre_erable' if i==0 else 'arbre_peuplier',*c,(k*67+q*31)%360)
    for u in np.arange(-100,-86,8.): [arbre('arbre_hetre',u,v,int(u*v)%360) for v in np.arange(-56,70,11.)]      # the wood behind, in lines
    for v in(74.,84.): [arbre('arbre_hetre',u,v,int(u*7+v)%360) for u in np.arange(-66,70,11.)]
    for u in(112.,): [arbre('arbre_hetre',u,v,int(v*13)%360) for v in np.arange(0,80,10.)]
RATE=[]
