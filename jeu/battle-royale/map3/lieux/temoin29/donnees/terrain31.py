"""Le terrain de TOLE-FROIDE : plateformes, talus, route laissee telle quelle. H [N,N] m, S couches [12,N,N]."""
import numpy as np
from plan31 import *
def lis(f,C):
    import gzip
    N=C['N'];n=N*N;b=np.frombuffer(gzip.open(f).read(),np.uint8);d=(b[:n].astype(np.int64)|b[n:2*n].astype(np.int64)<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']).astype('f8'),b[2*n:].reshape(12,N,N).copy()
def ecrit(f,C,H,S):
    import gzip
    N=C['N'];q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype(np.int64);d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),9))
def droute(u,v):
    d=np.full(u.shape,1e9)
    for a,b in zip(ROUTE,ROUTE[1:]): t=np.clip(((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1);d=np.minimum(d,np.hypot(u-a[0]-t*(b[0]-a[0]),v-a[1]-t*(b[1]-a[1])))
    return d
def refait(H,S,R=768):
    i0,i1,j0,j1=R-60,R+150,R+170,R+390;yy,xx=np.mgrid[i0:i1,j0:j1];x=xx-R;y=R-yy;u=(x-O[0]-(y-O[1]))*K;v=(x-O[0]+(y-O[1]))*K;h=H[i0:i1,j0:j1].copy();o=h.copy()
    dr=droute(u,v);best=np.full(u.shape,1e9);z=np.zeros(u.shape)
    for a,b,c,d,q in PADS: e=np.hypot(np.maximum(0,np.maximum(a-u,u-b)),np.maximum(0,np.maximum(c-v,v-d)));m=e<best-1e-6;best[m]=e[m];z[m]=q
    s=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));w=1-s(best/9.);colline=(v>45.4)&(o>ZA+.6)&(u>-17);w[colline]=0;h=o+(z-o)*w
    kr=s((dr-4.4)/3.4);h=o+(h-o)*kr;H[i0:i1,j0:j1]=h
    dans=(best<3.5)&(dr>3.9);G=S[:,i0:i1,j0:j1]
    for k,q in enumerate((0,0,0,229,255,0,0,255,0,0,0,0)):
        if k!=9: G[k][dans]=q
    G[9][dans]=(G[9][dans]*.3).astype('u1')
    # tufts of grass along the fences and the walls
    bo=dans&(best>-.1)&(np.minimum.reduce([np.abs(v+45.6),np.abs(v-43),np.abs(u-46),np.abs(u+51.5),np.abs(v-36.8),np.abs(v+36.2)])<1.9);r=np.random.default_rng(3).random(u.shape)<.7;G[8][bo&r]=170
    return dict(u=u,v=v,dans=best<1.5,dr=dr)
def quartier(x,y,m=1.5):
    u,v=L(x,y);return any(a-m<u<b+m and c-m<v<d+m for a,b,c,d,z in PADS)
