"""lieu_bf.py : le terrain et les objets de BETON-FRAIS, repere local (u, v, z) de plan_bf.py. ZL (altitude du z local 0) est pris sur le terrain du moment."""
import json,math,os,gzip,numpy as np
from scipy import ndimage as nd
import plan_bf as PB
from plan_bf import W,L,BAT,BUTTES,RONDE,CARRE,PARKING
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
BR=int(round(PB.O[1]));I0,I1,J0,J1=R_-489-140,R_-489+140,R_-16-140,R_-16+140   # le carre de terrain qu'on peut toucher
yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U=(_x-PB.O[0])*PB._c+(_y-PB.O[1])*PB._s;V=-(_x-PB.O[0])*PB._s+(_y-PB.O[1])*PB._c
def bruit(l,g): r=np.random.default_rng(g).standard_normal(U.shape);b=nd.gaussian_filter(r,l,mode='wrap');return b/b.std()
def rectd(a,b,c,d): dx=np.maximum(a-U,U-b);dy=np.maximum(c-V,V-d);return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
def droutes(G,x,y):
    D=np.full(np.shape(x),1e9)
    for r in G['routes']:
        P=[q[:2] for q in (r['pts'] if isinstance(r,dict) else r)]
        if min(math.hypot(a-PB.O[0],b-PB.O[1]) for a,b in P)>190: continue
        for a,b in zip(P,P[1:]): t=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);D=np.minimum(D,np.hypot(x-a[0]-t*(b[0]-a[0]),y-a[1]-t*(b[1]-a[1])))
    return D
def contour(G): q=next(q for q in G['quartiers'] if q['nom']=='BÉTON-FRAIS');return [L(*p[:2]) for p in q['contour']]
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def empreinte(m=0.,sauf=()):
    d=np.full(U.shape,1e9)
    for n,u,v,z,a,hu,hv in BAT:
        if n in sauf: continue
        g=math.radians(a);p,q=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);d=np.minimum(d,np.hypot(U-u,V-v)-hu if 'ronde' in n else np.hypot(np.maximum(abs(p)-hu,0),np.maximum(abs(q)-hv,0)))
    return d
TR=(-36.,25.,-58.,1.9,1.9)      # tranchee : u0,u1,v,demi-fond,profondeur sous le sol bas
FO=(-84.,19.,8.5,6.5,2.3)       # fosse : u,v,ru,rv,profondeur
# merlons (levees de terre) : u0,v0,u1,v1,demi-largeur,hauteur
MERL=[(-60,-40,-58.5,-66,4.6,2.9),(-31,-52.8,-7,-52.6,3.2,2.3),(1,-52.4,19,-52.9,3.2,2.5),(-93,3,-80,1,4.4,2.8),(73,-11,76,6,4.6,2.8),(50,64,70,60,4.4,2.8),(8.5,19,9.5,-2,3.6,2.6),(-30,56,-12,60,4.2,2.7),(108,24,92,38,4.4,2.8)]
def refait(H,S,G):
    """change H et S sur place ; rend ZL"""
    h0=H[I0:I1,J0:J1].copy();C=contour(G);De=dedans(C,U,V);dr=droutes(G,_x,_y);w_=(U>-60)&(U<30)&(V>-10)&(V<50)&(dr>6);ZL=float(np.median(h0[w_]));h=h0-ZL
    n1,n2,n3=bruit(5.5,1),bruit(2.4,2),bruit(12,3);BA=np.minimum(rectd(-41,38,-72,-14),rectd(2,38,-14,14));raide=((U>-44)&(U<-1.5)&(V>-16))|((U<-40)&(V>-42.5)&(V<-13));la=np.where(raide,1.3,4.6+.9*n1);bas=1-s01(BA/np.maximum(la,1.2));z=-2.6*bas
    zone=np.minimum(np.minimum(rectd(-95,38,-14,62),rectd(-95,-42,-72,-14)),BA);poids=1-s01((zone-0)/11.);nat=h;cible=z*poids+nat*(1-poids)
    
    for i,k_ in ((4,(10,)),(5,(11,)),(6,(12,))):      # base vie et coques : a la hauteur du terrain du moment
        b=BAT[i];q=np.hypot(U-b[1],V-b[2])<max(b[5:7])+1;nz=round(float(np.clip(np.median(nat[q]),-2.,3.5)),1);dz_=nz-b[3];BAT[i]=(*b[:3],nz,*b[4:]);BATS[i][3]=nz
        for j in k_: COF[j]=(*COF[j][:2],COF[j][2]+dz_)
    pb=empreinte();ond=(.15*n1+.05*n2+.14*n3)*s01((pb-1.)/5.);cible+=ond*np.where(zone<14,1,.5)
    for u,v,rx,ry,hh in BUTTES: f=np.hypot((U-u)/rx,(V-v)/ry)*(1+.10*n1)+.05*n2;cible+=hh*np.clip(1-np.clip(f,0,1)**1.55,0,1)*(1+.07*n2)
    me=np.zeros(U.shape)
    for a,b_,c_,d_,l_,hh in MERL: k=np.clip(((U-a)*(c_-a)+(V-b_)*(d_-b_))/((c_-a)**2+(d_-b_)**2),0,1);f=np.hypot(U-a-k*(c_-a),V-b_-k*(d_-b_))/(l_*(1+.13*n1))+.05*n2;e=hh*np.clip(1-np.clip(f,0,1)**1.7,0,1)*(1+.08*n2+.10*n1);cible+=np.maximum(e-me*0,0);me=np.maximum(me,1-s01((f-1)/.5))
    u0,u1,vc,wf,pf=TR;q=np.abs(V-vc-1.1*np.sin(U/9.))-wf-.25*n2;cible-=pf*(1-s01(q/2.1))*s01((U-u0)/6.5)*s01((u1-U)/6.5);u,v,ru,rv,p=FO;f=np.hypot((U-u)/ru,(V-v)/rv)+.06*n1;cible-=p*(1-s01((f-.55)/.5))
    for n,u,v,zb,a,hu,hv in BAT:      # le sol au pied de chaque batiment
        g=math.radians(a);pp,qq=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);d=np.hypot(U-u,V-v)-hu if 'ronde' in n else np.hypot(np.maximum(abs(pp)-hu,0),np.maximum(abs(qq)-hv,0))
        if 'parking' in n: cible=np.where((abs(pp)<hu-.6)&(abs(qq)<hv-.6),-3.05,cible);continue
        k=1-s01((d-.8)/4.5);cible=cible*(1-k)+(zb-.03+(.06*n2)*(d>.5))*k
    k=((U+22)**2<20.2**2)&(V<-41)&(V>-46);cible=np.where(k,np.minimum(cible,-2.62),cible);k=(U>-3)&(U<1.5)&(V>-41.5)&(V<-14.8);cible=np.where(k,np.minimum(cible,-2.62),cible)
    for n,u,v,z,a in I:               # une assiette plate sous chaque objet pose a la main : rien ne flotte, rien n'est enterre
        if z is not None or abs(v+58)<3 and abs(u)<25: continue
        r=dict(bf_grue_mobile=5.6,bf_pelle=4.6,bf_toupie=4.4,bf_bull=3.6,bf_chargeuse=4.,bf_pelle_roues=4.4,bf_benne_jaune=4.2,bf_benne_verte=4.4,bf_rouleau=3.2,bf_cabine=3.4,bf_cabine_verte=3.4).get(n,3.3 if n.startswith(('tf_conteneur','bf_buses','bf_dalles','bf_tubes','bf_ferraille')) else 2.3);d=np.hypot(U-u,V-v);k=1-s01((d-r)/2.4);cible=cible*(1-k)+cible.flat[np.argmin(d)]*k
    m=(1-s01((zone-6)/12.));m=np.maximum(m,(1-s01((pb-4)/6.)));bu=np.zeros(U.shape)
    for u,v,rx,ry,hh in BUTTES: bu=np.maximum(bu,1-s01((np.hypot((U-u)/rx,(V-v)/ry)-1.)/.5))
    m=np.maximum(m,np.maximum(bu,me))*s01((dr-4.4)/3.4)*np.maximum(De,(bu>.2)|(me>.2))
    m=nd.gaussian_filter(m,.8)*(dr>4.4);hn=h*(1-m)+cible*m;H[I0:I1,J0:J1]=np.where(m>1e-3,hn+ZL,h0)
    # ---------- les matieres : terre, gravier, beton en taches, herbe aux bords ----------
    K=S[:,I0:I1,J0:J1];dedans_=De&(dr>4.);pe=np.hypot(*np.gradient(H[I0:I1,J0:J1]));t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));ga=t(2.6,11,.0,.9);te=t(3.4,12,-1.2,.3);ha=t(3.,13,.4,1.3);bo=1-s01((dr-4.)/9.);co=nd.distance_transform_edt(De);lis=1-s01(co/16.);pied=np.exp(-((pb-1.6)/1.3)**2)
    A=np.clip(.92*te+.35,0,1)*(1-.55*bo*ha);her=np.clip(.75*ha*lis+.65*bo*ha+.8*pied*t(1.6,14,.1,.9)+.5*s01((pe-.25)/.5)*ha,0,1);dal=np.clip(np.exp(-(np.maximum(pb-.5,0)/3.2)**2)*t(2.2,15,-.7,.5)+.75*t(4.2,16,1.0,1.7)*(1-lis),0,1)*(pe<.3)*(pb>0);gr=np.clip(ga*.95*(1-her)+.35*bo,0,1)
    pose_={0:A*150*(1-.35*gr),1:(70+75*t(4.,17,-.6,.8))*(1-.7*her),2:90*s01((pe-.55)/.6)*ha,5:0,7:dal*205*(1-.5*her),8:np.where(her>.45,150+105*her,115*her/.45)*(1-.8*dal),11:gr*225*(1-dal)}
    mm=s01((dr-3.9)/1.6)*nd.gaussian_filter(dedans_.astype(float),2.)*(De)
    for k,v in pose_.items(): K[k][:]=np.clip(K[k]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][(mm>.5)]=158;K[10][mm>.5]=(K[10][mm>.5]*.3).astype('u1')
    return ZL
# ---------- les objets : [nom, u, v, z ou None = pose sur la terre, tour] ----------
Zr,Zc=RONDE['niveaux'],CARRE['niveaux'];I=[]
def r_(k,l): I.extend([n,-41+r*math.cos(math.radians(a)),20+r*math.sin(math.radians(a)),Zr[k],t] for n,r,a,t in l)
def c_(k,l): g=math.radians(14);I.extend([n,-5+x*math.cos(g)-y*math.sin(g),33+x*math.sin(g)+y*math.cos(g),Zc[k],t+14] for n,x,y,t in l)
def p_(z,l): I.extend([n,-22+x,-28+y,z,t] for n,x,y,t in l)
r_(0,[('bf_parpaings',9.4,110,24),('bf_briques',9.6,22,100),('bf_gravats',9.3,334,60),('bf_etabli',9.8,75,-20),('bf_gros_sacs',4.7,183,10),('bf_banche_seule',8.6,252,75),('bf_betonniere',10.4,140,35)])
r_(1,[('bf_briques',9.6,58,-35),('tf_palette',9.2,130,40),('bf_ferraille',9.,168,80),('tf_sacs',10.2,248,-20),('bf_parpaings',9.4,298,35),('bf_etabli',4.6,2,88),('tf_caisse_p',4.4,120,20)])
r_(2,[('bf_gros_sacs',9.6,92,5),('bf_banche',9.,158,70),('tf_caisse_g',10.4,216,33),('bf_gravats',9.2,290,20),('tf_bidons_uses',10.8,334,0),('bf_parpaings',9.2,52,-30),('tf_planches',4.6,185,86)])
r_(3,[('bf_parpaings',9.4,110,18),('bf_etabli',9.8,200,110),('tf_bobine',9.4,240,10),('bf_briques',9.2,322,-40),('tf_planches',9.4,72,-18),('tf_caisse_g',4.6,0,8)])
r_(4,[('tf_planches',9.4,122,30),('bf_gros_sacs',9.4,230,40),('bf_banche_seule',8.8,264,-10),('tf_caisse_p',10.2,160,15),('bf_treillis',9.2,350,80),('bf_parpaings',4.7,178,92)])
r_(5,[('bf_banche',8.6,204,115),('bf_ferraille',8.8,142,52),('bf_parpaings',8.4,306,30),('tf_bidons_bleus',6.4,95,0),('bf_benne_beton',6.6,246,0),('tf_palette',9.6,175,12)])
c_(0,[('bf_parpaings',-6.2,-4.4,12),('bf_betonniere',5.8,-5.2,-40),('bf_tas_sable',6.2,3.4,20),('bf_etabli',.1,3.8,4),('bf_gravats2',-.2,-5.,70)])
c_(1,[('bf_briques',-6.2,-5.,-10),('tf_sacs',.2,-4.6,25),('bf_gravats',6.2,-4.4,-15),('bf_parpaings',-.4,4.2,82)])
c_(2,[('bf_etabli',-6.6,-4.6,80),('tf_caisse_g',.2,-5.2,14),('bf_briques',-.2,5.,-8),('bf_gros_sacs',6.8,-5.4,30)])
c_(3,[('tf_planches',-6.2,-5.,8),('bf_parpaings',-1.8,-4.6,70),('bf_ferraille',-.8,4.6,4),('bf_treillis',6.8,-2.4,-60)])
c_(4,[('bf_banche',-6.2,-4.8,10),('bf_benne_beton',1.2,-6.2,0),('bf_briques',-1.2,6.2,75),('tf_bobine',6.2,-4.4,25),('tf_sacs',-8.8,-.4,80)])
p_(-2.58,[('tf_bidons_bleus',-16.2,-8.4,30),('tf_caisse_g',-14.2,-11.4,8),('bf_parpaings',-8.4,-9.2,12),('bf_gravats2',2.4,-9.,40),('bf_dalles',9.,-9.2,-14),('tf_palette',15.4,-11.4,25),('bf_betonniere',16.4,-1.4,60),('bf_briques',-2.6,-3.2,78),('tf_sacs',3.,2.8,-25),('bf_etabli',-9.2,1.4,10),('bf_barriere',-14.6,2.4,84),('tf_bobine',-1.2,9.8,0),('tf_caisse_g',8.6,11.6,-5),('tf_caisse_p',9.9,8.,30),('bf_gros_sacs',10.6,1.6,15),('bf_gravats',6.2,-2.5,-20),('tf_bidons_uses',17.4,10.6,0)])
p_(.3,[('bf_mur_coule',-8.,-3.4,24),('bf_banche',-14.,-8.4,82),('bf_ferraille',.6,-9.8,12),('bf_dalles',13.,-2.6,74),('bf_parpaings',-17.,3.2,18),('bf_projecteur',16.8,11.4,200),('bf_treillis',-3.,12.8,6),('bf_benne_beton',9.4,8.6,0),('bf_tubes_gris',2.,8.6,-32)])
G_=[l.split() for l in """bf_silo 18 -30 12|bf_toupie 25 -36 118|bf_tas_sable 11.6 -35.5 30|bf_tas_sable 8.8 -31 100|bf_gros_sacs 20.4 -24.6 20|bf_betonniere 14 -25.6 60|bf_parpaings 8 -24 -12|bf_etabli 28 -27 75|tf_bidons_uses 23.4 -28.8 0|bf_benne_beton 14.6 -31 0
bf_mur_coule -21.5 .6 28|bf_banche -6.8 2.6 -35|bf_ferraille -2.4 13.6 -20|bf_treillis -23.4 10.6 60|bf_parpaings -20 16.4 10|bf_gravats -8.8 17.2 0|tf_sacs .6 5 40|bf_dalles 9 17.4 -66|bf_projecteur 9.6 24.4 30|bf_barriere -26.6 4.4 70|bf_barriere -30.4 1.4 -20|bf_tubes_orange -12.6 -6. 9|bf_tubes_gris -31 -8.4 -12|bf_crochet_sol 0 0 0
bf_briques -21 42 30|bf_tas_bache -26 48 10|tf_benne -16 51 -15|bf_buses_pile -39 44 22|bf_gravats2 -31 38.4 0|bf_rouleau -50 46 200|bf_dalles_glisse -57 40 70|tf_planches -10 55 12|bf_cabine 2 58 -14|bf_parpaings 12 47 40
bf_pelle -70 -21 35|bf_benne_jaune -71 27.5 -62|bf_bull -58 53 150|bf_buse -66 13.6 15|bf_buse -63.6 20.6 -42|bf_buse_cassee -61 7 82|bf_tas_terre -63 -13 20|bf_tubes_orange -59 29 64|bf_parpaings -60 -4 15|bf_gros_sacs -57 1.8 -10|bf_cabine_verte -83 -34 14|bf_wc -78 -39 -15|bf_chargeuse -53 -30 -150|tf_conteneur_bleu_traversant -90 -11 78|bf_briques -68 -34 22|bf_treillis -74 -46 40|tf_bobine -65 -27 0|bf_etabli -80 -27 -60|tf_benne -50 -44 65|bf_buses_pile -86 44 -28|bf_gravats -87 33 0
bf_buse -16.4 -58.9 2|bf_buse -12.8 -59.0 -3|bf_buse -9.1 -58.9 4|bf_buse_cassee 5.6 -57.5 186|bf_buse 9.6 -57.2 8|bf_pelle_roues -43 -62 24|bf_benne_verte 29 -50 100|bf_dalles -20 -66 8|bf_tubes_gris 16 -65.6 -10|bf_tas_terre -5 -50.6 0|bf_parpaings -28 -49 30|bf_treillis 3 -49 -12|bf_buses_pile 24 -66 14|tf_sacs -34 -51 0|bf_gravats2 -14 -48.6 50|bf_ferraille 13 -44 75
bf_grue_mobile 69 -3 -62|bf_panneau 94 -7 128|bf_buse 98 9 32|bf_buse 101 15.6 -52|bf_cabine 50 29 78|tf_conteneur_orange_ouvert 79 30 18|bf_parpaings 71 47 0|bf_dalles 56 19 62|bf_briques 83 53 30|bf_tas_sable 100 49 0|bf_gravats 77 62 0|bf_mur_coule 86 41 -52|bf_tubes_orange 66 56 -24|bf_gros_sacs 53 40 0|bf_tas_bache 88 22 40|tf_benne 60 12 -30|bf_etabli 58 46 20
bf_wc 35 38 -100|bf_panneau 36.5 26 82|tf_benne 13 56 32|tf_caisse_g 28 54 20|tf_caisse_p 29.4 53 -10|auto2_berline_epave 20 58 80|bf_barriere 33 33 80|bf_parpaings 30 4 -20|bf_banche 20 4 62|bf_tas_terre 10 2 30|bf_buses_pile 22 -8 -38|bf_gravats 12 -8 0|bf_mur_coule 28 -14 80|bf_briques 34 -22 10|bf_barriere 33 -4 100""".replace('\n','|').split('|')]
I+=[[n,float(u),float(v),None,float(a)] for n,u,v,a in G_ if n!='bf_crochet_sol']
g=math.radians(-50);I.append(['bf_crochet',-14+29*math.cos(g),8+29*math.sin(g),43.4,-50.])
BATS=[[n,u,v,z,a] for n,u,v,z,a,_,_ in BAT];(x0,y0,z0),(x1,y1,z1)=PB.PONT;BATS.append(['entrepot_bf_pont',(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,math.degrees(math.atan2(y1-y0,x1-x0))])
COF=[(-41+9.5*math.cos(1.4),20+9.5*math.sin(1.4),Zr[1]),(-41-9.6,20-1.,Zr[2]),(-41+8.,20-6.,Zr[3]),(-41-6.,20+8.4,Zr[4]),(-41-3.,20-9.,Zr[5]),(-11.,27.,Zc[1]),(-2.,38.,Zc[2]),(-9.,31.5,Zc[4]),(-37.6,-38.6,-2.58),(-13.,-17.4,-2.58),(28.5,48.,4.2),(60.,35.,4.7),(94.,61.,1.7),(-12.6,-59.,-4.2)]
LIGNES=[([(-58.5,-36),(-58.8,-12),(-58.2,6),(-57.6,26),(-58.4,44),(-57,60)],0),([(-94,-29),(-60,-27)],3),([(-94,33),(-62,31)],6),([(-55,-11.2),(-28,-12.),(-2,-11.6)],1),([(-27,36.5),(-25.6,62)],4),([(9.4,23),(10.2,-12.5)],2),([(-1.,-13),(0,-43)],9),([(-55,-44.6),(-20,-44.4),(3,-43.6),(37,-42.)],7),([(9,45),(8,72)],8),([(12,-13),(36,-16)],5),([(-55,38),(-28,39.4)],2),([(48,20),(60,24),(84,22),(108,22)],1),([(74,12),(75.6,34),(73,58)],5),([(37.6,60),(9,64)],3),([(48,48),(60,48)],0),([(76,48),(108,46)],6),([(-34,-46),(-35.6,-72)],2),([(3,-46),(2,-72)],5),([(46,8),(72,4)],9),([(20,66),(24,90)],1),([(44,66),(52,86)],4),([(38,20),(12,24)],7),([(-94,14),(-78,16)],0),([(-80,-32),(-78,-66)],8)]
MOTIF=['bf_mur_dalle','bf_mur_dalle','bf_mur_dalle_casse','bf_mur_dalle','bf_banche',None,'bf_tole','bf_tole','bf_tole','bf_tole_trou','bf_tole','bf_mur_coule',None,'bf_mur_dalle','bf_mur_dalle_nom','bf_mur_dalle','bf_treillis','bf_tole',None]
def palissades(occupe):
    """the inner fences of the works: they cut the long lines of fire; a gap of 3 m every 20 to 25 m, never two in a row"""
    out=[];q=np.random.default_rng(21)
    for P,k0 in LIGNES:
        P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=0.;k=k0
        while s<d[-1]-2.:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);o=MOTIF[k%len(MOTIF)];k+=1;l=3.1 if o is None else 4.9 if o=='bf_banche' else 5.2 if o=='bf_mur_coule' else 3.2 if o=='bf_treillis' else 4.05;a,b=f(s),f(min(s+l,d[-1]));t=(b-a)/(np.linalg.norm(b-a)+1e-9);c=(a+b)/2;s+=l
            if o and occupe(c[0],c[1]): c=c+np.array([-t[1],t[0]])*q.uniform(-.25,.25);out.append([o,round(float(c[0]),2),round(float(c[1]),2),None,round(math.degrees(math.atan2(t[1],t[0]))+(180 if (k//4)%2 else 0)+float(q.uniform(-3,3)),1)])
    return out
def cloture(G,C,occupe):
    """the fence along the road, 6.6 m inside it: slabs of concrete, then green sheets, with gaps one walks through"""
    out=[];q=np.random.default_rng(8);S1=['bf_mur_dalle']*4+['bf_mur_dalle_casse']+['bf_mur_dalle']*3+['bf_mur_dalle_nom',None]+['bf_tole']*4+['bf_tole_trou','bf_tole',None,'bf_barriere'];k=0
    for r in G['routes']:
        P=np.array([L(*p[:2]) for p in (r['pts'] if isinstance(r,dict) else r)])
        if np.hypot(P[:,0]+20,P[:,1]).min()>115 or len(P)<3: continue
        cen=np.array([-20.,0.]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=3.
        while s<d[-1]-4:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b=f(s),f(s+4.05);t=(b-a)/np.linalg.norm(b-a);n=np.array([-t[1],t[0]]);m=(a+b)/2;n=n if n@(cen-m)>0 else -n;o=S1[k%len(S1)];k+=1;c=m+n*(6.7+.35*math.sin(s/9.));s+=4.05
            if o and occupe(c[0],c[1]) and all(math.hypot(c[0]-e[1],c[1]-e[2])>3.7 for e in out[:-1]): out.append([o,float(c[0]),float(c[1]),None,math.degrees(math.atan2(t[1],t[0]))+(180 if n[0]*-t[1]+n[1]*t[0]>0 else 0)+float(q.uniform(-1.6,1.6))])
    return out
