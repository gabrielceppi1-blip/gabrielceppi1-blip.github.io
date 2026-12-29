"""tisse.py : le champ de glissement, en clair. T(points) -> nouveaux points ; tour(points) -> rotation en radians ; inverse() -> pour chaque metre du sol neuf, d'ou il vient."""
import numpy as np,os
from numba import njit,prange
D=os.path.dirname(os.path.abspath(__file__))+'/';N,R_=2561,1280
z=np.load(D+'champ.npz');u8=z['u'];BLOC=z['bloc']
def monte(a):      # Catmull-Rom, 8 m -> 1 m, axe 0
    p=np.concatenate([a[:1],a,a[-1:]]);i=np.arange(N);k=np.minimum(i//8,a.shape[0]-2);t=((i-k*8)/8.)[:,None,None];P0,P1,P2,P3=p[k],p[k+1],p[k+2],p[k+3]
    return .5*((2*P1)+(-P0+P2)*t+(2*P0-5*P1+4*P2-P3)*t*t+(-P0+3*P1-3*P2+P3)*t**3)
U=np.load(D+'champ_fin.npy').astype(float) if os.path.exists(D+'champ_fin.npy') else monte(monte(u8).transpose(1,0,2)).transpose(1,0,2)     # U[i=x+1280][j=y+1280]
def lit(F,x,y):
    a=np.clip(np.asarray(x,float)+R_,0,N-1.0001);b=np.clip(np.asarray(y,float)+R_,0,N-1.0001);i,j=a.astype(int),b.astype(int);s,t=a-i,b-j
    if F.ndim==3: s,t=s[...,None],t[...,None]
    return (F[i,j]*(1-s)+F[i+1,j]*s)*(1-t)+(F[i,j+1]*(1-s)+F[i+1,j+1]*s)*t
def T(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float);u=lit(U,x,y);return x+u[...,0],y+u[...,1]
def tour(x,y,e=2.):
    x,y=np.asarray(x,float),np.asarray(y,float);a,b=T(x+e,y),T(x-e,y);c,d=T(x,y+e),T(x,y-e);return np.arctan2((a[1]-b[1])-(c[0]-d[0]),(a[0]-b[0])+(c[1]-d[1]))
@njit(cache=True)
def _inv(U,N,R,M):
    SX=np.full((N,N),np.nan,np.float32);SY=np.full((N,N),np.nan,np.float32)      # [i=x][j=y]
    for pa in range(2):
     for i in range(N-1):
        for j in range(N-1):
            if pa and not M[i,j]: continue
            px=(i+U[i,j,0],i+1+U[i+1,j,0],i+1+U[i+1,j+1,0],i+U[i,j+1,0]);py=(j+U[i,j,1],j+U[i+1,j,1],j+1+U[i+1,j+1,1],j+1+U[i,j+1,1]);sx=(i,i+1,i+1,i);sy=(j,j,j+1,j+1)
            for t in((0,1,2),(0,2,3)):
                x0,y0,x1,y1,x2,y2=px[t[0]],py[t[0]],px[t[1]],py[t[1]],px[t[2]],py[t[2]];d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
                if d<=1e-9: continue
                for a in range(max(0,int(np.ceil(min(x0,x1,x2)-1e-6))),min(N-1,int(np.floor(max(x0,x1,x2)+1e-6)))+1):
                    for b in range(max(0,int(np.ceil(min(y0,y1,y2)-1e-6))),min(N-1,int(np.floor(max(y0,y1,y2)+1e-6)))+1):
                        w1=((a-x0)*(y2-y0)-(x2-x0)*(b-y0))/d;w2=((x1-x0)*(b-y0)-(a-x0)*(y1-y0))/d
                        if w1<-1e-5 or w2<-1e-5 or w1+w2>1.00001: continue
                        SX[a,b]=sx[t[0]]+w1*(sx[t[1]]-sx[t[0]])+w2*(sx[t[2]]-sx[t[0]]);SY[a,b]=sy[t[0]]+w1*(sy[t[1]]-sy[t[0]])+w2*(sy[t[2]]-sy[t[0]])
    return SX,SY
def inverse():
    M=np.load(D+'voies_masque.npy') if os.path.exists(D+'voies_masque.npy') else np.zeros((N,N),bool)      # les routes se dessinent en dernier : rien ne les recouvre
    X,Y=_inv(U.astype(np.float64),N,R_,M);n=int(np.isnan(X).sum())
    if n:
        from scipy.ndimage import distance_transform_edt as dt
        i=dt(np.isnan(X),return_distances=False,return_indices=True);X,Y=X[tuple(i)],Y[tuple(i)]
    r=np.round(X),np.round(Y);k=(abs(X-r[0])<2e-3)&(abs(Y-r[1])<2e-3);X[k],Y[k]=r[0][k],r[1][k];return X,Y,n      # indices (x+1280, y+1280) de la source
