"""lieu_fs.py : le terrain et les objets de FORT-SILENCE, repere local (u, v, z) de plan_fs.py ; ZL (altitude du z local 0) est lu sur le terrain du moment."""
import json,math,os,gzip,numpy as np
from scipy import ndimage as nd
import plan_fs as PB
from plan_fs import W,L,BAT,MUR
PB._c,PB._s,PB.TOUR=1.,0.,0.
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));OR=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/origines.json'))
I0,I1,J0,J1=R_-820-130,R_-820+130,R_+10-130,R_+10+130
yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U=(_x-PB.O[0]).astype(float);V=(_y-PB.O[1]).astype(float)
def bruit(l,g): r=np.random.default_rng(g).standard_normal(U.shape);b=nd.gaussian_filter(r,l,mode='wrap');return b/b.std()
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
def droutes(G,x,y):
    D=np.full(np.shape(x),1e9)
    for r in G['routes']:
        P=[q[:2] for q in (r['pts'] if isinstance(r,dict) else r)]
        if min(math.hypot(a-PB.O[0],b-PB.O[1]) for a,b in P)>190: continue
        for a,b in zip(P,P[1:]): t=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);D=np.minimum(D,np.hypot(x-a[0]-t*(b[0]-a[0]),y-a[1]-t*(b[1]-a[1])))
    return D
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def contour(G): return [tuple(p) for p in MUR]
def lieu(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']=='FORT-SILENCE')['contour']]
def seg(u,v,a,b,s=False): k=((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2);t=np.clip(k,0,1);d=np.hypot(u-a[0]-t*(b[0]-a[0]),v-a[1]-t*(b[1]-a[1]));return (d,k) if s else d
def dmur(u,v): d=np.min([seg(u,v,a,b) for a,b in zip(MUR,MUR[1:]+MUR[:1])],0);return np.where(dedans(MUR,u,v),d,-d)     # positif dedans
def allonge(a,b,k): l=math.dist(a,b);return (b[0]+(b[0]-a[0])*k/l,b[1]+(b[1]-a[1])*k/l)
CR=(PB.CHAP[0]+.6*math.cos(math.radians(PB.CHAP[2])),PB.CHAP[1]+.6*math.sin(math.radians(PB.CHAP[2])));SOUS=[*PB.COULOIRS,(PB.N1,CR)];TROU=[(PB.PM,PB.PW),(PB.PQ,PB.PN)]
def dsous(u,v): return np.min([seg(u,v,a,b) for a,b in SOUS]+[np.hypot(u-c[0],v-c[1])-r for c,r in((PB.DON,4.6),(PB.N1,.8),(PB.N3,.8),(PB.PM,.8),(PB.PQ,.8))],0)
def dbat(u,v):
    d=np.full(np.shape(u),1e9)
    for n,a_,b_,z,a,hu,hv in BAT:
        g=math.radians(a);p,q=(u-a_)*math.cos(g)+(v-b_)*math.sin(g),-(u-a_)*math.sin(g)+(v-b_)*math.cos(g);d=np.minimum(d,np.hypot(u-a_,v-b_)-hu if 'ronde' in n or 'tour' in n else np.hypot(np.maximum(abs(p)-hu,0),np.maximum(abs(q)-hv,0)))
    return np.minimum(d,seg(u,v,(-49,-31),(-41.5,-31.))-6.5)
def dref(u,v): return np.min([seg(u,v,a,b)-.5 for a,b,h in PB.REFENDS]+[np.maximum(abs(u-c[0]),abs(v-c[1]))-1.5 for c in(PB.N1,PB.N3,PB.PM,PB.PQ)],0)
def empreinte(m=0.,sauf=()): return pres(U,V)
def pres(u,v): return np.minimum(np.minimum(dbat(u,v),dref(u,v)),np.maximum(dmur(u,v)-3.,-dmur(u,v)-.9))
def refait(H,S,G):
    """change H et S sur place ; rend ZL"""
    h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);ZL=float(np.median(h0[np.hypot(U,V)<40]));nat=h0-ZL;n1,n2,n3=bruit(5.,1),bruit(2.2,2),bruit(11,3);dm=dmur(U,V);db=dbat(U,V);ds=dsous(U,V);P=np.minimum(db,dref(U,V))
    ond=(.13*n1+.05*n2+.15*n3)*s01((np.minimum(P,dm-2.6)-.8)/4.);ded=np.minimum(ond,.42);pied=np.clip(nat,-3.3,-1.)+.16*n1+.06*n2;k=s01((-dm-3.)/11.);deh=pied*(1-k)+nat*k
    # la porte : fosse, tete de pont, chemin jusqu'a la route
    g=math.radians(PB.PORTE[2]);p=(U-PB.PORTE[0])*math.cos(g)+(V-PB.PORTE[1])*math.sin(g);q=-(U-PB.PORTE[0])*math.sin(g)+(V-PB.PORTE[1])*math.cos(g)
    f=(1-s01((abs(q+10.3)-5.2)/3.))*(1-s01((abs(p)-17)/9.));deh=deh*(1-f)+(-6.3+.15*n1)*f;t=(1-s01((np.hypot(p,np.minimum(q+20.,0)*0+(q+22.))-4.5)/5.));deh=np.where(q<-18.4,deh*(1-t)+(-2.28)*t,deh)
    R=[a for r in G['routes'] for a in (r['pts'] if isinstance(r,dict) else r) if math.hypot(a[0]-PB.O[0],a[1]-PB.O[1])<118 and a[1]<730];fin=min(R,key=lambda a:math.hypot(a[0]+4,a[1]-714));fu,fv=L(fin[0],fin[1]);tp=(PB.PORTE[0]+22*math.sin(g),PB.PORTE[1]-22*math.cos(g));mi=((tp[0]+fu)/2+7,(tp[1]+fv)/2+2);l1,l2=math.dist(tp,mi),math.dist(mi,(fu,fv));zf=fin[2]-ZL;chem=np.full(U.shape,1e9)
    for a,b,s0,s1 in((tp,mi,0,l1/(l1+l2)),(mi,(fu,fv),l1/(l1+l2),1)): d,t_=seg(U,V,a,b,True);z=-2.28+(zf+2.28)*(s0+(s1-s0)*np.clip(t_,0,1));k=1-s01((d-2.4)/4.5);deh=np.where(q<-18.4,deh*(1-k)+z*k,deh);chem=np.minimum(chem,d)
    for a,b in TROU:       # la sortie des couloirs : une tranchee a ciel ouvert qui remonte
        e=allonge(a,b,15.);d,t_=seg(U,V,b,e,True);z=PB.ZT-.04+np.clip(t_,0,1)*1.1;k=1-s01((d-1.9)/2.6);bas=t_>-.2;deh=np.where(bas,np.minimum(deh,deh*(1-k)+z*k),deh)
    w=s01((dm-.15)/1.1);h=ded*w+np.minimum(deh,-.55)*(1-w)*(dm>-3)+deh*(1-w)*(dm<=-3);h=np.where((P<.9)&(dm>1.2)&(db<.9),-.06,h)
    h=np.where((ds<2.75)&(dm>-1.),-4.35,h)
    for a,b in TROU: d,t_=seg(U,V,a,allonge(a,b,2.),True);l=math.dist(a,b);h=np.where((d<2.4)&(t_*(l+2)>l-2.7)&(dm>-3.),PB.ZT-.05,h)
    m=np.maximum(np.where(dm>-14,1.,0),np.maximum((chem<7)*1.,((abs(p)<27)&(q<-2)&(q>-26))*1.));m=nd.gaussian_filter(m,1.6)*s01((dr-4.4)/3.);m=np.where(dm>-3.,1.,m);H[I0:I1,J0:J1]=np.where(m>1e-3,h0*(1-m)+(h+ZL)*m,h0)
    # ---------- les matieres : terre, herbe, paves par taches
    K=S[:,I0:I1,J0:J1];pe=np.hypot(*np.gradient(H[I0:I1,J0:J1]));t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));ga=t(2.4,11,.2,1.);te=t(3.2,12,-.9,.6);ha=t(2.8,13,.1,1.1);bm=np.exp(-(np.maximum(np.minimum(np.maximum(dm-2.8,-dm-.4),P),0)/2.2)**2);axe=np.minimum(seg(U,V,(0,-56),(2,-14)),chem);pav=np.clip(np.exp(-(np.maximum(P-.4,0)/3.)**2)*t(2.,15,-.6,.5)*.9+np.exp(-(axe/3.2)**2)*t(1.8,16,-.8,.4)+t(4.,17,1.,1.6)*.7,0,1)*(dm>2.)*(pe<.4);pav=np.maximum(pav,np.exp(-(chem/2.2)**2)*t(1.8,18,-.7,.5)*.8)
    global PAVE;PAVE=np.where((dm>2.95)|(dm<-19.),pav,0)*(ds>5.2)*(db>.1);her=np.clip(.62*ha+.75*bm*t(1.6,14,-.4,.8)+.4*s01((pe-.3)/.5),0,1)*(1-.75*pav);cache=(ds<4.4)&(dm>1.2)|(db<.3)|(dm>-.6)&(dm<2.9);her=np.where(cache,0,her)
    P_={0:np.clip(.35+.6*te*(1-.6*ha),0,1)*220*(1-.4*pav),1:22*ga,2:120*s01((pe-.7)/.6),5:0*ga,7:pav*215*(1-.45*her),8:np.where(her>.42,150+100*her,118*her/.42),11:ga*170*(1-pav)*(1-.6*her)}
    mm=nd.gaussian_filter(((dm>-9)|(chem<4))*1.,3.)*s01((dr-3.9)/1.6);mm=np.where(cache,1.,mm)
    for k,v in P_.items(): K[k][:]=np.clip(K[k]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.5]=13;K[10][mm>.5]=(K[10][mm>.5]*.3).astype('u1');return ZL
def paves(seuil=.44):
    '''the worn paving as shapes (x, y of the map), from the same places as the painted one: soft edges, holes where grass comes'''
    import shapely as sh;from shapely.ops import unary_union
    k=nd.zoom(np.pad(PAVE,1),2,order=1)[1:-1,1:-1]>seuil;k=nd.binary_opening(k,iterations=2);I,J=np.nonzero(k);z=260/k.shape[0];P=unary_union(sh.box(J0-R_+J*z,R_-I0-(I+1)*z,J0-R_+(J+1)*z,R_-I0-I*z)).buffer(.9,quad_segs=3).buffer(-1.3,quad_segs=3).buffer(.4,quad_segs=3).simplify(.12);P=[q for q in (P.geoms if P.geom_type=='MultiPolygon' else [P]) if q.area>9];return sh.MultiPolygon([sh.Polygon(q.exterior,[h for h in q.interiors if sh.Polygon(h).area>2.5]) for q in P])
# ---------- les objets : [nom, u, v, z ou None = pose sur la terre, tour] ----------
BATS=[[n,*o] for n,o in OR.items()];cz=lambda c,x,y:(c[0]+x*math.cos(math.radians(c[2]))-y*math.sin(math.radians(c[2])),c[1]+x*math.sin(math.radians(c[2]))+y*math.cos(math.radians(c[2])))
G_="""fs_puits 9.5 -33 20|fs_mur_haut_b 4.4 -44.2 93|tf_sacs -6.5 -51 30|tf_sacs 6 -50.5 -24|fs_tas_a -14 -52 40|fs_blocs_a 15 -48 70|bf_cabine_verte 29.6 -36.6 -36|bf_cabine 19 -25.6 62|tf_caisse_g 27 -20.6 12|tf_caisse_p 35.4 -24.4 50|fs_charrette 11.5 -40.5 -28|fs_bois 5.2 -26.5 100|fs_camp 18.6 -45.6 30|fs_tente_mil 37.4 -35.2 57|fs_fleurs_b 10.6 -36.2 0|fs_fleurs_a 23.5 -36.4 40|fs_fleurs_a 3.8 -35.4 0|fs_mur_haut -2.6 -32 100|fs_fleurs_b -10.5 -44.5 60|fs_herbes_b 26 -48.5 0|fs_bois -27 -39.4 100|fs_fleurs_a -19.6 -31 0|fs_radio 44 -31.5 0|tf_bidons_uses 36.8 -25.6 0|fs_tente 45 -24.5 -70|tf_caisse_g 21 -39 -18|fs_colonne 27.5 -43.5 24|fs_blocs_b 14.6 -22 -30
fs_tente -20.5 -47 14|fs_tente_b -22.5 -36.5 -58|tf_caisse_g -16.5 -39.5 25|tf_sacs -14 -30 -70|fs_tas_b -24 -28 0|fs_pan_b -12 -24 35|tf_caisse_p -27 -44 10|bf_gros_sacs -36 -20 15|fs_coin -44 -13 40|fs_blocs_a -33 -11 110|fs_pan_a -46 1.5 78|fs_colonne -36 7 -52|fs_tas_a -50 8.5 30|fs_puits -43.5 22 0|fs_pan_b -25 11.5 -8|tf_caisse_g -20.5 13.5 40
fs_blocs_b -20 29 14|fs_pan_a -17 24.5 80|tf_sacs -33 38 -40|fs_tas_b -25.5 43 0|fs_coin 6 28.5 -20|bf_barriere 13.6 39 70|fs_blocs_a 24.5 46 30|fs_colonne 33 40.5 -28|fs_tente_b 36 26 34|tf_caisse_g 31.5 31 0|fs_radio 47 22 0|fs_pan_c 45.5 27.5 -62|fs_tas_a 41 7.5 10|tf_palette 27 7.5 30|fs_pan_a 31 1.5 -76|bf_cabine 44.5 -4.5 82|tf_bobine 38 -8 0|tf_caisse_g 40.6 -1 30|fs_tas_b 47.5 -12 0|fs_pan_b 25 -7 48|tf_bidons_bleus 34 -11 0"""
I=[[n,float(u),float(v),None,float(a)] for n,u,v,a in(q.split() for l in G_.split(chr(10)) for q in l.split('|'))]+[['tf_caisse_p',-41.9,-.8,PB.ZT,20.],['tf_bidons_uses',25.1,38.1,PB.ZT,10.],['tf_caisse_p',19.1,28.,PB.ZT,50.],['tf_sacs',5.6,8.6,PB.ZT,30.],['fs_canon',-47.5,-28.5,5.02,190.],['fs_canon',-41.5,-36.5,5.02,250.],['fs_canon',.6,-59.,9.4,-88.],['tf_caisse_p',-44.,-27.,5.02,30.],['tf_sacs',-39.5,-32.5,5.02,60.],['fs_blocs_b',2+13.*math.cos(1.2),4+13.*math.sin(1.2),12.3,40.],['tf_caisse_g',2-14.5,4-6.,12.3,20.],['tf_sacs',2+12.,4-10.,12.3,-40.],['fs_blocs_a',2-9.,4+12.,12.3,10.],['tf_caisse_p',2-11.,4+3.,8.3,15.],['tf_caisse_g',2+2.,4+15.2,4.3,8.],['tf_caisse_p',2+15.,4-3.,8.3,50.],['tf_bidons_uses',2-15.4,4+5.,4.3,0.],['tf_sacs',2+4.,4-14.6,4.3,10.],['tf_caisse_g',2-3.,4-15.4,8.3,80.]]
CA,CH=PB.CASERNE,PB.CHAP;COF=[(2,19.6,4.3),(-13.,7.,8.3),(15.,-2.,8.3),(12.,-6.5,12.3),(2.,-11.,-0+.3),(4.,8.,-3.7),(*cz(CA,3.5,-1.5),3.7),(*cz(CH,3.4,1.2),.3),(18.,51.4,13.8),(40.,-44.2,9.4),(.8,-58.6,5.),(-43.,-28.4,5.02),(27.,-28.,0.),(38.,22.5,0.),(-23.,-41.,0.),(59.,13.,5.)]
SHOP=(-18.,-34.,205.)
cloture=lambda *a:[];palissades=lambda *a:[]
