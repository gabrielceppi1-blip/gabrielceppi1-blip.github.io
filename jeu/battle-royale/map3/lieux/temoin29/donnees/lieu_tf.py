"""TÔLE-FROIDE sur la nouvelle map : repere local (celui de plan31 : u, v, altitudes locales), terrain, sols. DZ : altitude du jeu = locale + DZ."""
import json,math,gzip,sys,os,numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import plan31 as PL
NOM='TÔLE-FROIDE';LI=next(l for l in json.load(open(D+'../terrain3/donnees/plan3.json'))['lieux'] if l['nom']==NOM)
R_=1280;N=2561;O=(LI['x'],LI['y']);TOUR=LI['tour'];DZ=LI['z']-7.2;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c)
L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
def lis_sol(f,C):
    n=N*N;b=np.frombuffer(gzip.open(f).read(),'u1');d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
def lit(H,x,y):
    """hauteur comme le jeu la dessine : deux triangles par metre, la diagonale tourne"""
    c=np.clip(np.asarray(x,float)+R_,0,2*R_-1e-6);l=np.clip(R_-np.asarray(y,float),0,2*R_-1e-6);j=np.floor(c).astype(int);i=np.floor(l).astype(int);u=c-j;v=l-i;a,b,g,d=H[i,j],H[i,j+1],H[i+1,j],H[i+1,j+1];odd=(i+j)&1
    p=np.where(u+v<1,a+(b-a)*u+(g-a)*v,d+(g-d)*(1-u)+(b-d)*(1-v));q=np.where(v>u,a+(g-a)*v+(d-g)*u,a+(b-a)*u+(d-b)*v);return np.where(odd==1,p,q)
M_=140;I0,I1,J0,J1=int(R_-O[1])-M_,int(R_-O[1])+M_,int(O[0]+R_)-M_,int(O[0]+R_)+M_;BL=(slice(I0,I1),slice(J0,J1))
# les dalles du quartier, en local : nom, u0, v0, z0, rectangle (repere du modele), dessus
SOLS=[('a',17,26,PL.ZA,(-30.,-17.,30.,17.9)),('b',-34,21,PL.ZB,(-18.,-15.,17.,16.)),('c',15,-29,PL.ZC,(-30.,-16.,28.4,15.6)),('q',15,-29,PL.ZQ,(-30.,15.6,29.,24.4)),('d',-33,-21,PL.ZD,(-17.5,-15.,18.,14.))]
RECT=[(u0+a,u0+c,v0+b,v0+d,z,n) for n,u0,v0,z,(a,b,c,d) in SOLS]
RW=3.75                                   # demi-largeur de la chaussee
def axe(u,v):
    """distance a l'axe de la route, et le point de l'axe le plus proche"""
    d=np.full(np.shape(u),1e9);pu=np.zeros(np.shape(u));pv=np.zeros(np.shape(u));A=[(-85,PL.ROUTE[0][1]+3)]+PL.ROUTE+[(85,PL.ROUTE[-1][1])]
    for a,b in zip(PL.ROUTE,PL.ROUTE[1:]):
        t=np.clip(((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1);x,y=a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]);e=np.hypot(u-x,v-y);k=e<d;d=np.where(k,e,d);pu=np.where(k,x,pu);pv=np.where(k,y,pv)
    return d,pu,pv
s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def patch():
    yy,xx=np.mgrid[I0:I1,J0:J1];x,y=xx-R_,R_-yy;return L(x,y)
def refait(H,S):
    """le sol du quartier : a 8 cm sous chaque dalle, rejoint la chaussee en pente douce, a plat sous ce qui ne penche pas ; la chaussee ne bouge pas"""
    u,v=patch();h0=H[BL].copy();h=h0-DZ;dr,pu,pv=axe(u,v);hr=lit(H,*W(pu,pv))-DZ;best=np.full(u.shape,1e9);z=np.zeros(u.shape);ins=np.zeros(u.shape,bool)
    for a,b,c,d,q,n in RECT:
        if n=='a': a=-17.2                    # la bande de terre au pied du mur de la terrasse est au niveau de la cour
        e=np.hypot(np.maximum(0,np.maximum(a-u,u-b)),np.maximum(0,np.maximum(c-v,v-d)));k=e<best-1e-6;best[k]=e[k];z[k]=q
    for a,b,c,d,q,n in sorted(RECT,key=lambda r:-r[4]):    # sous le bord d'une dalle haute le sol est deja au niveau de la basse : la marche du terrain reste cachee dessous
        if n=='a': a=-17.2
        e=np.hypot(np.maximum(0,np.maximum(a-u,u-b)),np.maximum(0,np.maximum(c-v,v-d)));k=(best<=1e-6)&(e<1.7)&(q<z-.3);z[k]=q
    hors=best>1e-6;idw=(z*np.maximum(0,dr-RW)+hr*best)/(np.maximum(0,dr-RW)+best+1e-6);a=(1-s01((dr-8.)/4.))*(1-s01((best-6)/5.))*s01((dr-RW+.4)/.8)*(np.abs(u)<56);h=np.where(hors,h+(idw-h)*a,z-.05)
    k=hors&(best<1.6)&(dr>RW+.8);h[k]=h[k]+(np.clip(h[k],z[k]-.6,z[k]+.02)-h[k])*(1-s01((best[k]-.3)/1.3))*(a[k]<.5)
    k=hors&(best<.95);h[k]=np.minimum(h[k],z[k]-.01)      # la maille du terrain fait 1 m : au ras d'une dalle il ne remonte jamais au-dessus d'elle
    for pu_,pv_,l,w,t,zp in PLATS:
        g=math.radians(t);x_=(u-pu_)*math.cos(g)+(v-pv_)*math.sin(g);y_=-(u-pu_)*math.sin(g)+(v-pv_)*math.cos(g);e=np.hypot(np.maximum(0,np.abs(x_)-l/2-.7),np.maximum(0,np.abs(y_)-w/2-.7));zp=float(zp) if zp is not None else float(lit(H,*W(*axe(np.array(pu_*1.),np.array(pv_*1.))[1:]))-DZ);m=hors&(dr>RW-.3);h[m]=(h+(zp-h)*(1-s01(e/1.3)))[m]
    # un muret, une remorque ne penche pas : son morceau de sol est aplani, a la hauteur moyenne de la terre qu'il couvre
    for n,pu_,pv_,z_,t in PL.INST:
        if n.startswith(('tf_palissade','tf_mur_','tf_remorque','tf_passerelle')) or z_ is not None and z_>10.5 or any(a-.3<pu_<b+.3 and c-.3<pv_<d+.3 for a,b,c,d,q,_ in RECT): continue
        l,w,_=PL.emprise(n);g=math.radians(t);x_=(u-pu_)*math.cos(g)+(v-pv_)*math.sin(g);y_=-(u-pu_)*math.sin(g)+(v-pv_)*math.cos(g);e=np.hypot(np.maximum(0,np.abs(x_)-l/2-.6),np.maximum(0,np.abs(y_)-w/2-.6));m=hors&(dr>RW-.3)
        if (m&(e<=0)).any(): zp=h[m&(e<=0)].mean();h[m]=(h+(zp-h)*(1-s01(e/1.2)))[m]
    h=np.where((dr<RW-.2)&hors,h0-DZ,h);H[BL]=h+DZ;G=S[:,I0:I1,J0:J1];r=np.random.default_rng(5).random(u.shape)
    G[10][~hors]=0;G[8][~hors]=0;b=hors&(best<1.5)&(dr>RW+1.2);G[10][b]=np.where(r[b]<.7,190,60).astype('u1');G[8][b]=np.where(r[b]<.5,190,G[8][b]).astype('u1');return H,S
PLATS=[]                                  # rempli par plan31 : (u, v, longueur, largeur, tour, altitude locale ou None = celle de la route)
if hasattr(PL,'PLATS'): PLATS=PL.PLATS
def terrain(base=None):
    """le terrain fini, a partir de la base du moment (celle ou l'ancien TOLE-FROIDE est pose)"""
    P=base or D+'../temoin/base/pret3/';C=json.load(open(P+'m2_carte.json'));H,S=lis_sol(P+'m2_sol.bin.gz',C);H=H.copy();return refait(H,S)

def coins(n,u,v,a):
    l,w,_=PL.emprise(n);g=math.radians(a);c,s=math.cos(g),math.sin(g);x,y=np.meshgrid(np.linspace(-l/2,l/2,7),np.linspace(-w/2,w/2,5));x,y=x.ravel(),y.ravel();return u+x*c-y*s,v+x*s+y*c
def zfin(H,n,u,v,z,a):
    """altitude locale d'un objet : celle du plan sur une dalle ou un toit, sinon le point le plus bas du sol dessous"""
    if z is not None and (z>10.5 or n.startswith(('tf_palissade','tf_mur_','tf_passerelle')) or any(q[0]-.3<u<q[1]+.3 and q[2]-.3<v<q[3]+.3 for q in RECT)): return z
    return round(float(np.min(lit(H,*W(*coins(n,u,v,a)))))-DZ-.01,3)
def objets(H): return [(n,u,v,zfin(H,n,u,v,z,a),a) for n,u,v,z,a in PL.INST]
