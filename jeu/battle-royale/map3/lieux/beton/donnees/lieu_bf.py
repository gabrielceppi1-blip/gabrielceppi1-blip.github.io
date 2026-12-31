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
PIED=('bf_palis','bf_mur_l','bf_mur_dalle','bf_tole','bf_mur_coule','bf_banche')      # ils ont un pied enterre : poses a la hauteur moyenne du sol sous leur longueur
def base(n,u,v,a,sol):
    """height of the foot of an object laid on the ground at (u, v), turned by a (local)"""
    g=math.radians(a);c,s=math.cos(g),math.sin(g);l=2.2 if n.startswith(PIED) else 2.6 if n.startswith(('tf_cont','bf_cabine')) else 1.1;p=.12 if n.startswith(PIED) else .9 if n.startswith(('tf_cont','bf_cabine')) else .7
    E=sorted(float(sol(u+x*c-y*s,v+x*s+y*c)) for x in(-l,-l/2,0,l/2,l) for y in(-p,p));return (E[2]*.5+E[5]*.5) if n.startswith(PIED) else E[0]*.6+E[3]*.4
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
MERL=[]
def refait(H,S,G):
    """change H et S sur place ; rend ZL"""
    h0=H[I0:I1,J0:J1].copy();C=contour(G);De=dedans(C,U,V);dr=droutes(G,_x,_y);w_=(U>-60)&(U<30)&(V>-10)&(V<50)&(dr>6);ZL=float(np.median(h0[w_]));h=h0-ZL
    n1,n2,n3=bruit(5.5,1),bruit(2.4,2),bruit(12,3);BA=np.minimum(rectd(-41,38,-72,-14),rectd(2,38,-14,14));raide=((U>-44)&(U<-1.5)&(V>-16))|((U<-40)&(V>-42.5)&(V<-13));la=np.where(raide,1.3,4.6+.9*n1);bas=1-s01(BA/np.maximum(la,1.2));z=-2.6*bas
    zone=np.minimum(np.minimum(rectd(-95,38,-14,62),rectd(-95,-42,-72,-14)),BA);poids=1-s01((zone-0)/11.);nat=h;cible=z*poids+nat*(1-poids)
    
    for i,k_ in ((4,(10,)),(5,(11,)),(6,(12,))):      # base vie et coques : a la hauteur du terrain du moment
        b=BAT[i];q=np.hypot(U-b[1],V-b[2])<max(b[5:7])+1;nz=round(float(np.clip(np.median(nat[q]),-2.,3.5)),1);dz_=nz-b[3];BAT[i]=(*b[:3],nz,*b[4:]);BATS[i][3]=nz
        for j in k_: COF[j]=(*COF[j][:2],COF[j][2]+dz_)
    k=np.clip((U+97.)/31.,0,1);zr=7.*(1-k);q=np.maximum(np.abs(V+22.4)-4.1,0);e=np.where((U>-101)&(U<-64),zr-q*.95,-99.);cible=np.where((q<8)&(e>cible-6),np.where(q<=0,np.where((U>-101)&(U<-66),zr,cible),np.maximum(cible,e)),cible)      # la rampe des camions : 7 m de descente en 31 m
    pb=empreinte();ond=(.15*n1+.05*n2+.14*n3)*s01((pb-1.)/5.);cible+=ond*np.where(zone<14,1,.5)
    for u,v,rx,ry,hh in BUTTES: f=np.hypot((U-u)/rx,(V-v)/ry)*(1+.10*n1)+.05*n2;cible+=hh*np.clip(1-np.clip(f,0,1)**1.55,0,1)*(1+.07*n2)
    me=np.zeros(U.shape)
    for a,b_,c_,d_,l_,hh in MERL: k=np.clip(((U-a)*(c_-a)+(V-b_)*(d_-b_))/((c_-a)**2+(d_-b_)**2),0,1);f=np.hypot(U-a-k*(c_-a),V-b_-k*(d_-b_))/(l_*(1+.13*n1))+.05*n2;e=hh*np.clip(1-np.clip(f,0,1)**1.7,0,1)*(1+.08*n2+.10*n1);cible+=np.maximum(e-me*0,0);me=np.maximum(me,1-s01((f-1)/.5))
    u0,u1,vc,wf,pf=TR;q=np.abs(V-vc-4.2*np.sin(U/8.))-wf-.25*n2;cible-=pf*(1-s01(q/2.1))*s01((U-u0)/6.5)*s01((u1-U)/6.5);u,v,ru,rv,p=FO;f=np.hypot((U-u)/ru,(V-v)/rv)+.06*n1;cible-=p*(1-s01((f-.55)/.5))
    for n,u,v,zb,a,hu,hv in BAT:      # le sol au pied de chaque batiment
        g=math.radians(a);pp,qq=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);d=np.hypot(U-u,V-v)-hu if 'ronde' in n else np.hypot(np.maximum(abs(pp)-hu,0),np.maximum(abs(qq)-hv,0))
        if 'parking' in n: cible=np.where((abs(pp)<hu-.6)&(abs(qq)<hv-.6),-3.05,cible);continue
        k=1-s01((d-.8)/4.5);cible=cible*(1-k)+(zb-.03+(.06*n2)*(d>.5))*k
    k=((U+22)**2<20.2**2)&(V<-41)&(V>-46);cible=np.where(k,np.minimum(cible,-2.62),cible);k=(U>-3)&(U<1.5)&(V>-41.5)&(V<-14.8);cible=np.where(k,np.minimum(cible,-2.62),cible)
    for n,u,v,z,a in I:               # une assiette plate sous chaque objet pose a la main : rien ne flotte, rien n'est enterre
        if z is not None or abs(v+58)<5 and -34<u<20: continue
        r=dict(bf_grue_mobile=5.6,bf_pelle=4.6,bf_toupie=4.4,bf_bull=3.6,bf_chargeuse=4.,bf_pelle_roues=4.4,bf_benne_jaune=4.2,bf_benne_verte=4.4,bf_rouleau=3.2,bf_cabine=3.4,bf_cabine_verte=3.4).get(n,3.3 if n.startswith(('tf_conteneur','bf_buses','bf_dalles','bf_tubes','bf_ferraille')) else 2.3);d=np.hypot(U-u,V-v);k=1-s01((d-r)/2.4);cible=cible*(1-k)+cible.flat[np.argmin(d)]*k
    m=(1-s01((zone-6)/12.));m=np.maximum(m,(1-s01((pb-4)/6.)));bu=np.zeros(U.shape)
    for u,v,rx,ry,hh in BUTTES: bu=np.maximum(bu,1-s01((np.hypot((U-u)/rx,(V-v)/ry)-1.)/.5))
    m=np.maximum(m,np.maximum(bu,me))*s01((dr-4.4)/3.4)*np.maximum(De,(bu>.2)|(me>.2))
    m=nd.gaussian_filter(m,.8)*(dr>4.4);hn=h*(1-m)+cible*m;H[I0:I1,J0:J1]=np.where(m>1e-3,hn+ZL,h0)
    # ---------- les matieres : terre, gravier, beton en taches, herbe aux bords ----------
    K=S[:,I0:I1,J0:J1];dedans_=De&(dr>4.);pe=np.hypot(*np.gradient(H[I0:I1,J0:J1]));t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));ga=t(2.6,11,.0,.9);te=t(3.4,12,-1.2,.3);ha=t(3.,13,.4,1.3);bo=1-s01((dr-4.)/9.);co=nd.distance_transform_edt(De);lis=1-s01(co/16.);pied=np.exp(-((pb-1.6)/1.3)**2)
    A=np.clip(.92*te+.35,0,1)*(1-.55*bo*ha);her=np.clip(.55*ha*lis*bo+.45*bo*ha+.5*pied*t(1.6,14,.5,1.2),0,.55);dal=np.clip(np.exp(-(np.maximum(pb-.5,0)/3.2)**2)*t(2.2,15,-.7,.5)+.35*t(4.2,16,1.3,1.9)*(1-lis),0,1)*.8*(pe<.3)*(pb>0);gr=np.clip(ga*.95*(1-her)+.35*bo,0,1)
    pose_={4:np.maximum(K[4],238.),9:K[9]*.25,0:A*140*(1-.35*gr),1:(105+85*t(4.,17,-.6,.8))*(1-.7*her),2:90*s01((pe-.55)/.6)*ha,5:0,7:dal*205*(1-.5*her),8:np.where(her>.45,150+60*her,100*her/.45)*(1-.8*dal),11:gr*225*(1-dal)}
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
# dehors : des ZONES rangees, une seule matiere par zone, serrees contre une palissade ou un mur
G_=[l.split() for l in """bf_silo 18 -31 12|bf_tas_sable 9.5 -37 20|bf_tas_sable 9.8 -32.4 100|bf_gros_sacs 14 -37.6 8|bf_gros_sacs 16.8 -37.9 -6|bf_gros_sacs 19.7 -37.4 4|bf_betonniere 15.2 -28 60|bf_benne_beton 21.8 -29.4 0|bf_benne_beton 21.9 -32 20|bf_toupie 27 -31 82
bf_ferraille -11.6 -9.6 4|bf_ferraille -11.3 -7.2 1|bf_ferraille -11.8 -4.8 -3|bf_treillis -21.4 -10 88|bf_treillis -23.4 -10.2 94|bf_etabli -22.4 -5.6 6|bf_projecteur -4.6 14 30
bf_parpaings -31 47 3|bf_parpaings -27.8 47.2 -4|bf_parpaings -24.6 46.9 5|bf_parpaings -21.4 47.1 -2|bf_briques -31 50.6 -5|bf_briques -27.8 50.8 4|bf_briques -24.6 50.5 -3|bf_dalles -18 48.6 84|bf_dalles -15.6 48.8 92|bf_tas_bache -34.6 49 85|tf_chariot -19 44.4 30
bf_banche 12.6 27.4 96|bf_banche 14.6 27.6 92|bf_banche 16.6 27.2 98|tf_planches 13 22.6 4|tf_planches 13.1 20.8 -5|tf_planches 13 19 3|bf_etabli 17.6 21.6 80
bf_pelle -72.4 21.4 172|bf_benne_jaune -74 31 -14|bf_gravats -88 29 20|bf_tas_terre -80 30 -20|bf_buse -88.6 7.4 2|bf_buse -85 7.6 -3|bf_buse -81.4 7.3 4|bf_buses_pile -77 8 88|bf_tubes_orange -86 11.6 2|bf_tubes_gris -80 11.4 -3
tf_conteneur_bleu -87 -40.6 2|tf_conteneur_orange -87.2 -43.5 -1|tf_conteneur_creme_ouvert -80.6 -40.8 1|tf_conteneur_vert -80.9 -43.6 3|bf_cabine_verte -68 -30.6 2|bf_panneau -86 -14.4 10|bf_wc -73.6 -30.8 0
bf_bull -57 48 158|bf_rouleau -50.6 55.6 176|bf_benne_verte -82 -30.6 176|bf_buse -30 -55.6 -23
bf_buse -18 -61.3 -18|bf_buse -14.5 -62.1 -7|bf_buse_cassee -2 -59 207|bf_buse 1.4 -57.3 26|bf_pelle_roues -45 -58 14|bf_buses_pile -26 -66.4 86|bf_buses_pile -19.4 -66.8 93|bf_tubes_gris -10 -66 4|bf_tubes_gris -10.1 -68.4 -2|bf_dalles 0 -66 88|bf_dalles 2.6 -66.2 93
tf_benne -55 -47.4 88|tf_benne -52.2 -47.6 94|tf_benne -49.4 -47.3 85|bf_gravats -57 -52.2 20|bf_gravats2 -52 -52.4 -10
bf_cabine 14.4 60 88|bf_cabine 18.2 60.3 93|bf_wc 22.4 57.4 0|bf_panneau 38.4 49 64|tf_caisse_g 30.6 52.6 12|tf_caisse_g 32.2 52.8 -8|auto2_berline_epave 27 60 84
bf_grue_mobile 74 1 -76|bf_dalles 66 -3 4|bf_dalles 66.2 -.8 -3|bf_buses_pile 82 -6 86|bf_buse 87.4 -6.4 4|bf_buse 90.8 -6.2 -4
bf_parpaings 52 30.4 24|bf_parpaings 53.4 27.4 18|bf_briques 50.6 33.6 26|bf_gravats 71 43 30|bf_treillis 67.6 28.4 110
bf_parpaings 83 56 -30|bf_parpaings 81.4 59 -38|bf_briques 84.8 53.2 -33|bf_tas_sable 97 52 10|bf_betonniere 93.4 53.2 40|bf_gros_sacs 100.4 54.4 60|tf_benne 78.4 65.4 58""".replace('\n','|').split('|')]
I+=[[n,float(u),float(v),None,float(a)] for n,u,v,a in G_ if n!='bf_crochet_sol']
g=math.radians(-50);I.append(['bf_crochet',-14+29*math.cos(g),8+29*math.sin(g),43.4,-50.])
BATS=[[n,u,v,z,a] for n,u,v,z,a,_,_ in BAT];(x0,y0,z0),(x1,y1,z1)=PB.PONT;BATS.append(['entrepot_bf_pont',(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,math.degrees(math.atan2(y1-y0,x1-x0))])
COF=[(-41+9.5*math.cos(1.4),20+9.5*math.sin(1.4),Zr[1]),(-41-9.6,20-1.,Zr[2]),(-41+8.,20-6.,Zr[3]),(-41-6.,20+8.4,Zr[4]),(-41-3.,20-9.,Zr[5]),(-11.,27.,Zc[1]),(-2.,38.,Zc[2]),(-9.,31.5,Zc[4]),(-37.6,-38.6,-2.58),(-13.,-17.4,-2.58),(28.5,48.,4.2),(60.,35.,4.7),(94.,61.,1.7),(-12.6,-59.,-4.2)]
def clotures(G,co,hand,KITS):
    """the closed fences of reseau_bf.py, cleared of what stands in their way"""
    import reseau_bf as RB
    def pb(u,v): return min(math.hypot(u-b[1],v-b[2])-b[5] if 'ronde' in b[0] else (lambda g:max(abs((u-b[1])*math.cos(g)+(v-b[2])*math.sin(g))-b[5],abs(-(u-b[1])*math.sin(g)+(v-b[2])*math.cos(g))-b[6]))(math.radians(b[4])) for b in PB.BAT)
    B=[]
    for n,u,v,z,a in hand:
        if z is None: t=KITS[n][0]['taille'] if n in KITS else [-2,-1,0,2,1,1];B.append((u,v,math.radians(a),t))
    def occupe(u,v,a,l):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        for bu,bv,g,t in B:
            if abs(bu-u)+abs(bv-v)>16: continue
            for k in(-1,-.5,0,.5,1):
                x,y=u+k*l*c-bu,v+k*l*s-bv;p,q=x*math.cos(g)+y*math.sin(g),-x*math.sin(g)+y*math.cos(g)
                if t[0]-.05<p<t[3]+.05 and t[1]-.05<q<t[4]+.05: return True
        return False
    return [list(q) for q in RB.objets(G,L,lambda u,v:bool(dedans(co,np.array(u),np.array(v))),pb,lambda u,v:float(droutes(G,*W(np.array(u),np.array(v)))),occupe)]
