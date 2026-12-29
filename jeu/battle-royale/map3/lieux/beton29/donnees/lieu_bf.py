"""lieu_bf.py : le terrain et les objets de BETON-FRAIS, repere local (u, v, z) de plan_bf.py. ZL (altitude du z local 0) est pris sur le terrain du moment."""
import json,math,os,gzip,numpy as np
from scipy import ndimage as nd
import plan_bf as PB
from plan_bf import W,L,BAT,BUTTES
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
BR=int(round(PB.O[1]));I0,I1,J0,J1=R_-489-140,R_-489+140,R_-16-140,R_-16+140   # le carre de terrain qu'on peut toucher
yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U=(_x-PB.O[0])*PB._c+(_y-PB.O[1])*PB._s;V=-(_x-PB.O[0])*PB._s+(_y-PB.O[1])*PB._c
def bruit(l,g): r=np.random.default_rng(g).standard_normal(U.shape);b=nd.gaussian_filter(r,l,mode='wrap');return b/b.std()
def rectd(a,b,c,d): dx=np.maximum(a-U,U-b);dy=np.maximum(c-V,V-d);return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
PIED=('bf_portail','bf_palis','bf_mur_l','bf_mur_dalle','bf_tole','bf_mur_coule','bf_banche')      # ils ont un pied enterre : poses a la hauteur moyenne du sol sous leur longueur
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
    n1,n2,n3=bruit(5.5,1),bruit(2.4,2),bruit(12,3);zone=rectd(*PB.PLAT);poids=1-s01(zone/11.);cible=h*(1-poids)+poids*-2.7*s01((U-20)/22.)*s01((2-V)/11.)      # le coin sud-est descend doucement vers la route
    k=np.clip((U+99.)/26.,0,1);zr=7.*(1-k);q=np.maximum(np.abs(V+22.4)-4.1,0);e=np.where((U>-101)&(U<-64),zr-q*.95,-99.);cible=np.where((q<8)&(e>cible-6),np.where(q<=0,np.where((U>-101)&(U<-66),zr,cible),np.maximum(cible,e)),cible)
    pb=empreinte();ond=(.15*n1+.05*n2+.14*n3)*s01((pb-1.)/5.);cible+=ond*np.where(zone<14,1,.5)
    for u,v,rx,ry,hh in BUTTES: f=np.hypot((U-u)/rx,(V-v)/ry)*(1+.10*n1)+.05*n2;cible+=hh*np.clip(1-np.clip(f,0,1)**1.55,0,1)*(1+.07*n2)
    me=np.zeros(U.shape)
    for a,b_,c_,d_,l_,hh in MERL: k=np.clip(((U-a)*(c_-a)+(V-b_)*(d_-b_))/((c_-a)**2+(d_-b_)**2),0,1);f=np.hypot(U-a-k*(c_-a),V-b_-k*(d_-b_))/(l_*(1+.13*n1))+.05*n2;e=hh*np.clip(1-np.clip(f,0,1)**1.7,0,1)*(1+.08*n2+.10*n1);cible+=np.maximum(e-me*0,0);me=np.maximum(me,1-s01((f-1)/.5))
    for n,u,v,zb,a,hu,hv in BAT:      # le sol au pied de chaque batiment
        g=math.radians(a);pp,qq=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);d=np.hypot(U-u,V-v)-hu if 'ronde' in n else np.hypot(np.maximum(abs(pp)-hu,0),np.maximum(abs(qq)-hv,0))
        k=1-s01((d-.8)/4.5);cible=cible*(1-k)+(zb-.03+(.06*n2)*(d>.5))*k
    for n,u,v,z,a in I:               # une assiette plate sous chaque objet pose a la main : rien ne flotte, rien n'est enterre
        if z is not None: continue
        r=dict(bf_grue_mobile=5.6,bf_pelle=4.6,bf_toupie=4.4,bf_bull=3.6,bf_chargeuse=4.,bf_pelle_roues=4.4,bf_benne_jaune=4.2,bf_benne_verte=4.4,bf_rouleau=3.2,bf_cabine=3.4,bf_cabine_verte=3.4).get(n,3.3 if n.startswith(('tf_conteneur','bf_buses','bf_dalles','bf_tubes','bf_ferraille')) else 2.3);d=np.hypot(U-u,V-v);k=1-s01((d-r)/2.4);cible=cible*(1-k)+cible.flat[np.argmin(d)]*k
    m=(1-s01((zone-6)/12.));m=np.maximum(m,(1-s01((pb-4)/6.)));bu=np.zeros(U.shape)
    for u,v,rx,ry,hh in BUTTES: bu=np.maximum(bu,1-s01((np.hypot((U-u)/rx,(V-v)/ry)-1.)/.5))
    m=np.maximum(m,np.maximum(bu,me))*s01((dr-4.4)/3.4)*np.maximum(De,(bu>.2)|(me>.2))
    m=nd.gaussian_filter(m,.8)*(dr>4.4);hn=h*(1-m)+cible*m;H[I0:I1,J0:J1]=np.where(m>1e-3,hn+ZL,h0)
    # ---------- les matieres : terre, gravier, beton en taches, herbe aux bords ----------
    K=S[:,I0:I1,J0:J1];dedans_=De&(dr>4.);pe=np.hypot(*np.gradient(H[I0:I1,J0:J1]));t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));ga=t(2.6,11,.0,.9);te=t(3.4,12,-1.2,.3);ha=t(3.,13,.4,1.3);bo=1-s01((dr-4.)/9.);co=nd.distance_transform_edt(De);lis=1-s01(co/16.);pied=np.exp(-((pb-1.6)/1.3)**2)
    A=np.clip(.92*te+.35,0,1)*(1-.55*bo*ha);her=np.clip(.55*ha*lis*bo+.45*bo*ha+.5*pied*t(1.6,14,.5,1.2),0,.55);dal=np.clip(np.exp(-(np.maximum(pb-.5,0)/3.2)**2)*t(2.2,15,-.7,.5)+.35*t(4.2,16,1.3,1.9)*(1-lis),0,1)*.8*(pe<.3)*(pb>0);gr=np.clip(ga*.95*(1-her)+.35*bo,0,1)
    pose_={4:np.maximum(K[4],238.),9:K[9]*.25,0:A*140*(1-.35*gr),1:(105+85*t(4.,17,-.6,.8))*(1-.7*her),2:90*s01((pe-.55)/.6)*ha,5:0,7:dal*205*(1-.5*her),8:np.where(her>.45,150+60*her,100*her/.45)*(1-.8*dal),11:gr*225*(1-dal)}
    al=np.full(U.shape,1e9)
    for w_,ax in PB.ALLEES:
        for a,b in zip(ax,ax[1:]): t_=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1);al=np.minimum(al,np.hypot(U-a[0]-t_*(b[0]-a[0]),V-a[1]-t_*(b[1]-a[1]))-w_)
    al=1-s01((al-.2)/2.2)
    for k in pose_: pose_[k]=pose_[k]*(1-al)+(240*al if k==11 else 60*al if k==0 else 0)
    mm=s01((dr-3.9)/1.6)*nd.gaussian_filter(dedans_.astype(float),2.)*(De)
    for k,v in pose_.items(): K[k][:]=np.clip(K[k]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][(mm>.5)]=158;K[10][mm>.5]=(K[10][mm>.5]*.3).astype('u1')
    return ZL
# ---------- les objets : [nom, u, v, z ou None = pose sur la terre, tour]. Tout est en LIGNES le long des allees, une matiere par ligne ----------
I=[];lig=lambda n,u,v,du,dv,k,a:I.extend([n,round(u+du*i,2),round(v+dv*i,2),None,float(a)] for i in range(k))
lig('bf_parpaings',-65.6,-13,0,5.2,5,90);lig('bf_bois',-65.6,14,0,6,4,90)                    # ouest, le long de la cloture
lig('bf_briques29',-50,42,5.2,0,5,0);lig('bf_dalles',-20,42,6.6,0,4,0);lig('bf_bois',8,42,6,0,4,0)          # nord, derriere l'hotel de ville
lig('bf_pierre',-47,-12.5,4.6,0,3,0);lig('bf_pierre',-28,-12.5,4.6,0,3,0)                      # le parvis : pierres de taille en attente
lig('bf_parpaings',-15,-12.5,5.2,0,4,0)                                                        # devant l'aile en travaux
lig('bf_parpaings',-60,-58,5.2,0,4,0);lig('bf_briques29',-65.4,-52,0,5.2,4,90)                   # autour du petit immeuble
lig('bf_buses_pile',4,-59.6,6.2,0,4,0);lig('bf_buses_pile',33.4,-30,0,-7.4,3,0);lig('bf_gros_sacs',8.6,-30.5,3.2,0,4,0)      # sud-est : tuyaux ; centrale : sacs
lig('bf_banche',-19.6,-32,0,-7.4,4,90);lig('bf_dalles',-10.4,-33,0,-7,4,90)                    # le long de l'allee sud : coffrages, dalles
lig('bf_dalles',-65,-31,7,0,4,0);lig('bf_buse',54.4,3,0,7.4,4,90)                              # sud-ouest ; est : buses en ligne derriere la base vie
I+=[['bf_benne_jaune',36,41.6,None,-90.],['bf_benne_jaune',42,41.6,None,-90.],['bf_bull',48.4,42,None,-90.],['bf_pelle',55,41.6,None,-90.],['bf_toupie',-1.6,-45,None,90.]]
I+=[['bf_projecteur',-62.5,38,None,-45.],['bf_projecteur',22.5,38,None,-135.],['bf_projecteur',-33.6,-31,None,60.],['bf_projecteur',22.6,-28,None,120.],['bf_panneau',-20,-62,None,0.],['bf_wc',49.4,8,None,-90.],['bf_wc',49.4,11,None,-90.]]
def dans_(b,l): q=next(q for q in BAT if q[0].endswith(b));I.extend(PB.bout(b,l,q[1],q[2],q[3],q[4]))
dans_('chantier',[('bf_parpaings',3,-4.6,.3,0),('bf_parpaings',8.6,-4.6,.3,0),('bf_gros_sacs',3,4.6,.3,0),('bf_gros_sacs',7,4.6,.3,0),('bf_briques29',-8.6,-5.2,4.85,0),('bf_briques29',3,-4.8,4.85,0),('bf_etabli',8.6,4.6,4.85,0),('bf_briques29',-8.6,-5.2,8.85,0),('bf_gros_sacs',3,4.6,8.85,0),('bf_treillis',8.6,-4.6,8.85,0),('bf_benne_beton',-8.8,-4.6,12.45,0),('bf_parpaings',-8.8,4.6,12.45,0)])
dans_('brique',[('bf_parpaings',-3,-3.6,.3,0),('bf_parpaings',3,-3.6,.3,0),('bf_etabli',8.8,3.6,.3,0),('bf_gros_sacs',-3,3.6,3.9,0),('bf_briques29',3,3.6,3.9,0),('bf_briques29',8.8,-3.6,3.9,0)])
g=math.radians(137.7);I.append(['bf_crochet',19+29*math.cos(g),-5+29*math.sin(g),43.4,137.7])
BATS=[[n,u,v,z,a] for n,u,v,z,a,_,_ in BAT]
COF=[(-47,20.5,.3),(-26,8,.3),(-48,20,4.85),(-38.5,9,4.85),(-26.5,20,4.85),(2,21,.3),(-16.5,8.5,4.85),(4,8.5,8.85),(-16.5,21,12.45),(-60,-39.5,.3),(-40,-39.5,3.9),(41.6,27,.16),(41.6,5,.16),(11,-42,.1)]
VUES_=0
def clotures(G,co,hand,KITS):
    """one clean fence, three gates. The struts are inside (left of the way round)"""
    C=PB.CLOS;O=[]
    for a,b in zip(C,C[1:]+C[:1]):
        lg=math.dist(a,b);d=((b[0]-a[0])/lg,(b[1]-a[1])/lg);an=math.degrees(math.atan2(d[1],d[0]));T=[(a,b)]
        for m in PB.PORTES:
            t=(m[0]-a[0])*d[0]+(m[1]-a[1])*d[1]
            if abs((m[0]-a[0])*d[1]-(m[1]-a[1])*d[0])<.3 and 0<t<lg: T=[(a,(m[0]-d[0]*5.15,m[1]-d[1]*5.15)),((m[0]+d[0]*5.15,m[1]+d[1]*5.15),b)];O.append(['bf_portail',round(m[0],2),round(m[1],2),None,round(an,1)])
        for p,q in T:
            l=math.dist(p,q);n=math.ceil(l/4.04)
            for k in range(n): t=(k+.5)/n;O.append(['bf_palis_cn' if (k+2)%6==0 else 'bf_palis_c',round(p[0]+(q[0]-p[0])*t,2),round(p[1]+(q[1]-p[1])*t,2),None,round(an,1)])
    return O
