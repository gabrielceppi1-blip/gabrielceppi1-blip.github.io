"""profil.py <A> <B> [gares.json] : joint les deux moities et la voie gardee de GARE-MINUIT, adoucit, puis calcule la hauteur des rails (pente, passages a niveau ou ponts, tunnels, le moins de terre possible). -> ligne.npy (x,y,z au metre), ligne.json"""
import sys,json,math,numpy as np
from scipy.ndimage import gaussian_filter1d
from numba import njit
from mesure import rayon,pente
from trace_train import metre
import outil_leger as OL
G10=10
def joint(a,b,ia=215,ib=25):
    V=np.load('base_train.npz')['V'];p=metre(np.r_[a[::-1],V[ib:ia,:2][::-1],b],1.);q=np.stack([gaussian_filter1d(p[:,c],26,mode='nearest') for c in(0,1)],1);q[:3]=p[:3];q[-3:]=p[-3:];return metre(q)
def croise(p,W,L=1.):
    """(metre, route, hauteur de la route, angle) de chaque croisement vrai"""
    o=[]
    for w in W:
        if w.get('rail'): continue
        q=np.array(w['P'])*[1,-1];a=q[:-1];d=q[1:]-a
        for i in range(0,len(p)-6,6):
            u=p[i+6]-p[i];e=a-p[i];D=u[0]*d[:,1]-u[1]*d[:,0];D=np.where(abs(D)<1e-9,1e-9,D);t=(e[:,0]*d[:,1]-e[:,1]*d[:,0])/D;s=(e[:,0]*u[1]-e[:,1]*u[0])/D
            for k in np.flatnonzero((t>=0)&(t<1)&(s>=0)&(s<1)): o.append((i+6*float(t[k]),w['nom'],float(w['h'][k]),w['l'],float(np.degrees(np.arcsin(min(1,abs(u[0]*d[k,1]-u[1]*d[k,0])/np.hypot(*u)/np.hypot(*d[k])))))))
    return sorted(o)
DZ,NZ,NK,Z0=.05,1300,6,-1.        # pente : -3 a 3 % par 0,5 ; un cran tous les 10 m (rayon vertical 2 000 m)
@njit
def _dp(n,h,eau,g,zf,cr,nc,ch):
    """modes : 0 ciel ouvert, 1 pont, 2 a 17 tunnel depuis 10 a 160 m. Le vrai minimum, pas une approche."""
    M=18;Q=2*NK+1;I=np.float32(1e9);A=np.full((NZ,Q,M),I,np.float32);B=np.zeros((n,NZ,Q,M),np.uint8)
    for i in range(n):
        N=np.full((NZ,Q,M),I,np.float32)
        for iz in range(NZ):
            z=Z0+iz*DZ;e=h[i]-(z-.35)
            if zf[i]>-50 and abs(z-zf[i])>.1: continue
            if eau[i]>-50 and z<eau[i]+2.2 or abs(e)>14: continue
            C0=(6*abs(e)+1.5*e*e)*(3. if g[i] else 1.)+(0. if -7<e<9 else 400.*abs(e));C1=np.float32(48.) if e<-2.2 else I;C2=np.float32(75.) if e>7. else I
            if eau[i]>-50: C0=I;C1=48.
            if zf[i]>-50: C0=0.;C1=C2=I
            if g[i]: C1=C2=I
            for c in range(nc):
                if cr[c]!=i: continue
                d=z-ch[c]-.3;x=20+90*abs(d) if abs(d)<1.3 else 40 if d>6. else 60 if d<-6.6 else I
                if abs(d)<1.3: C1=C2=I
                C0+=x;C1+=x;C2+=x
            if C0>=I and C1>=I and C2>=I: continue
            for k in range(Q):
                if g[i] and k!=NK: continue
                jz=iz-(k-NK)          # 0,5 % sur 10 m = 0,05 m = un cran
                if i>0 and (jz<0 or jz>=NZ): continue
                for m in range(M):
                    c=C0 if m==0 else C1 if m==1 else C2
                    if c>=I: continue
                    if i==0: N[iz,k,m]=c if m<2 else I;continue
                    b=I;bk=0
                    for dk in(-1,0,1):
                        q=k+dk
                        if q<0 or q>=Q: continue
                        if m==0:
                            for r in(0,1,8,9,10,11,12,13,14,15,16,17):
                                v=A[jz,q,r]
                                if v<b: b=v;bk=(dk+1)*18+r
                        elif m==1:
                            for r in(0,1):
                                v=A[jz,q,r]+(130. if r==0 else 0.)
                                if v<b: b=v;bk=(dk+1)*18+r
                        else:
                            r=0 if m==2 else m-1;v=A[jz,q,r]+(500. if m==2 else 0.)
                            if v<b: b=v;bk=(dk+1)*18+r
                    if b<I: N[iz,k,m]=b+c;B[i,iz,k,m]=bk
        A=N
    o=np.zeros((n,3),np.int32);j=int(A.argmin());f=A.min();iz,k,m=j//(Q*M),j//M%Q,j%M
    for i in range(n-1,-1,-1):
        o[i,0]=iz;o[i,1]=k;o[i,2]=m;bk=B[i,iz,k,m];iz-=k-NK;k+=bk//18-1;m=bk%18
    return o,f
def hauteurs(p,gares=(),W=None):
    P=p[::G10];n=len(P);X=croise(p,W);s=np.arange(n)*G10;V=np.load('base_train.npz')['V'];g=np.array([any(abs(a-q)<=50 for q in gares) for a in s]);zf=np.full(n,-99.)
    h=np.mean([OL.sol(*np.clip(p[np.clip(s+d,0,len(p)-1)].T,-1270,1270)) for d in(-4,0,4)],0)
    for i in range(n):
        k=int(np.hypot(*(V[:,:2]-P[i]).T).argmin())
        if 60<=k<=190 and np.hypot(*(V[k,:2]-P[i]))<3: zf[i]=V[k,2]
    X=[x for x in X if zf[min(n-1,int(round(x[0]/G10)))]<-50]
    o,f=_dp(n,h,np.asarray(OL.eau(*P.T)),g,zf,np.array([min(n-1,int(round(x[0]/G10))) for x in X]),len(X),np.array([x[2] for x in X]))
    if f>=1e8: print('PAS DE SOLUTION');return None
    z=Z0+o[:,0]*DZ;zz=gaussian_filter1d(np.interp(np.arange(len(p)),s,z),6,mode='nearest');m=o[:,2]
    pl=lambda q:[(int(a)*G10,int(b)*G10) for a,b in zip(np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])==1),np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])==-1))]
    return np.c_[p,zz],pl(m>=2),pl(m==1),[(round(x[0]),x[1],'dessus' if zz[int(x[0])]-x[2]>5 else 'dessous' if zz[int(x[0])]-x[2]<-5 else 'niveau',round(x[4]),round(float(zz[int(x[0])]-x[2]-.3),1)) for x in X],float(f)*10
def terre(L,tun,pont):
    """metres cubes : plate-forme de 6 m, talus 1,5 pour 1 ; hors tunnels et ponts"""
    e=OL.sol(L[:,0],L[:,1])+0-(L[:,2]-.35);hors=np.zeros(len(L),bool)
    for a,b in[*tun,*pont]: hors[a:b]=1
    e[hors]=0;a=np.abs(e);S=6*a+1.5*a*a;return dict(deblai=int(S[e>0].sum()),remblai=int(S[e<0].sum()),coupe_max=round(float(e.max()),1),remblai_max=round(float(-e.min()),1),largeur_max=round(float((6+3*a).max()),1),metres_a_reprendre=int((a>.4).sum()))
def bilan(L,t,v,X,c):
    r,s=rayon(L),pente(L);print('long',len(L)-1,'rayon min',int(r.min()),'a',L[r.argmin(),:2].astype(int).tolist(),'pente max',np.abs(s).max().round(2),'cout',round(c));print(' tunnels',t,'ponts',v,'niveau',sum(x[2]=='niveau' for x in X),X);print(' terre',terre(L,t,v))
GARES=[('VENT-DEBOUT',(665,-385)),('CLAIR-ALLÉE',(400,-447)),('BONNE-AFFAIRE',(15,-320)),('VERTIGE',(8,-60)),('GARE-MINUIT',(431,34)),('TÔLE-FROIDE',(735,-105)),("BOTTE-D'OR",(620,375)),('HAUTE-TENSION',(340,470)),('FORT-SILENCE',(110,605))]
def gares(p,W):
    X=[x[0] for x in croise(p,W)];eau=OL.eau(*p.T)>-50;r=np.minimum(rayon(p,20),2000);h=OL.sol(*p.T);G=[]
    for n,c in GARES:       # la place la plus droite et la plus plate (quai de 90 m) a moins de 90 m du point voulu
        v=int(np.hypot(*(p-c).T).argmin());f=lambda s:(1/r[s-45:s+46]).max()*3000+abs(s-v)/12+np.ptp(h[s-45:s+46])*2+40*sum(abs(x-s)<56 for x in X)+eau[s-45:s+46].sum()
        s=v if n=='GARE-MINUIT' else min(range(max(62,v-75),min(len(p)-62,v+76),2),key=f);G.append((n,s,int(r[s-45:s+46].min())))
    return G
if __name__=='__main__':
    W=json.load(open(OL.S+'final/etat/pret/m2_reseau.json'))['W'];o,e=sys.argv[1].split('+');p=joint(np.load(f'm_{o}_A.npy'),np.load(f'm_{e}_B.npy'));G=gares(p,W);import time;t0=time.time();r=np.minimum(rayon(p,20),2000);X=[x[0] for x in croise(p,W)]
    def note(S): q=hauteurs(p,S,W);return (q[4]/10 if q else 1e9)+sum((1/r[s-45:s+46]).max()*4e4+400*sum(abs(x-s)<54 for x in X)+abs(s-g[1])*.5 for s,g in zip(S,G))
    S=[g[1] for g in G]
    if 'suite' in sys.argv: S=[g[1] for g in json.load(open('ligne.json'))['gares']]          # reprend la recherche la ou elle s'est arretee
    b=note(S);t1=time.time();note(S);print('1 profil',round(time.time()-t1,1),'s, note',round(b))
    for pas in(50,20):              # chaque gare glisse la ou la ligne coute le moins de terre
        for i,g in enumerate(G):
            if g[0]=='GARE-MINUIT': continue
            for d in(-pas,pas):
                while time.time()-t0<38:
                    T=S[:];T[i]+=d
                    if abs(T[i]-g[1])>110 or not 62<=T[i]<=len(p)-62 or i and T[i]-T[i-1]<170 or i+1<len(T) and T[i+1]-T[i]<170: break
                    c=note(T)
                    if c<b: b,S=c,T
                    else: break
    print('note',round(b),round(time.time()-t0),'s');G=[(g[0],s,int(r[s-45:s+46].min())) for g,s in zip(G,S)];q=hauteurs(p,S,W)
    h=OL.sol(*p.T);print('sol aux gares',[(n[:6],h[s-45:s+46].min().round(1),h[s-45:s+46].max().round(1)) for n,s,_ in G]);print('gares',[(n,s,p[s].astype(int).tolist(),r) for n,s,r in G])
    if q: L=q[0];print('m, sol, rail',[(int(s),int(h[s]),round(float(L[s,2]-h[s]),1)) for s in range(0,len(L),60)]);bilan(*q);np.save('ligne.npy',q[0]);json.dump(dict(gares=G,tunnels=q[1],ponts=q[2],croisements=q[3],long=len(q[0])-1,voie=q[0].round(3).tolist()),open('ligne.json','w'),ensure_ascii=False)
