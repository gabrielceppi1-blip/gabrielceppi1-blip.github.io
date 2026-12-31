"""courbes.py : redonne au train puis aux routes de belles courbes apres la coupe ; le terrain et ce qui est au bord glissent avec. Ecrit champ_fin.npy (glissement a 1 m), lu par tisse.py."""
import json,numpy as np,os,math,time
if os.path.exists('champ_fin.npy'): os.unlink('champ_fin.npy')
import tisse as TS
from tisse import N,R_,lit
from scipy.sparse import diags,identity
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d,distance_transform_edt,gaussian_filter
t0=time.time();U=TS.U.astype('f4');W=json.load(open('etat_31/pret/m2_reseau.json'))['W'];Q=json.load(open('blocs.json'))
RV=np.array(json.load(open('etat_31/pret/m2_carte.json'))['riviere'])[:,:2];FL=[dict(P=(RV*[1,-1]).tolist(),l=20,nom='riviere',genre='riviere')]
gi,gj=np.meshgrid(np.arange(N)-R_,np.arange(N)-R_,indexing='ij')
# lieux, dans la map serree : distance au lieu le plus proche
bl=np.repeat(np.repeat(TS.BLOC>=0,8,0),8,1)[:N,:N];bn=np.zeros((N,N),bool);I=np.argwhere(bl);u=U[I[:,0],I[:,1]].round().astype(int);k=I+u;k=k[((k>=0)&(k<N)).all(1)];bn[k[:,0],k[:,1]]=1;DB=distance_transform_edt(~bn)
def ax(w): p=np.array(w['P'])*[1,-1];return p+lit(U,p[:,0],p[:,1])
def reg(q):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=max(4,int(d[-1])+1);s=np.linspace(0,d[-1],n);return np.stack([np.interp(s,d,q[:,c]) for c in(0,1)],1)
def rayon(q,b=None):
    q=reg(q);k=7
    if len(q)<3*k: return 99.,q[0]
    q=np.stack([gaussian_filter1d(q[:,c],1.5,mode='nearest') for c in(0,1)],1);a=q[2*k:]-q[k:-k];c=q[k:-k]-q[:-2*k];an=np.abs(np.arctan2(a[:,0]*c[:,1]-a[:,1]*c[:,0],(a*c).sum(1)));m=q[k:-k];hors=DB[np.clip(np.round(m[:,0]).astype(int)+R_,0,N-1),np.clip(np.round(m[:,1]).astype(int)+R_,0,N-1)]>1
    if not hors.any(): return 99.,q[0]
    r=np.where(hors,np.hypot(*a.T)/np.maximum(an,1e-6),99);i=r.argmin();return round(float(r[i]),1),m[i].round()
def lisse(q,L,rail,dmax):
    m=len(q);la=1/L**4;fx=DB[np.clip(np.round(q[:,0]).astype(int)+R_,0,N-1),np.clip(np.round(q[:,1]).astype(int)+R_,0,N-1)]<1
    if not rail: fx[:5]=fx[-5:]=1
    A=(diags([1.,-2.,1.],[0,1,2],shape=(m-2,m)).T@diags([1.,-2.,1.],[0,1,2],shape=(m-2,m))+la*identity(m)).tocsc();f=np.flatnonzero(~fx);g=np.flatnonzero(fx);p=q.copy()
    if len(f)<6: return p*0
    r=la*q[f]-A[f][:,g]@q[g];p[f]=splu(A[f][:,f].tocsc()).solve(r);d=p-q;l=np.hypot(*d.T);return d*np.minimum(1,dmax/np.maximum(l,1e-6))[:,None]
def passe(L_,plein,fin,dmax,rail):
    global U
    S=np.zeros((N,N),'f4');V=np.zeros((N,N,2),'f4')
    for w in L_:
        q=reg(ax(w))
        if len(q)<20: continue
        d=lisse(q,16. if w['nom']=='riviere' else 24. if rail else 11. if w['l']>=6.5 else 7.,rail,dmax);mx=np.hypot(*d.T).max()
        if mx<.25: continue
        a,b=np.floor(q.min(0)-fin).astype(int)+R_,np.ceil(q.max(0)+fin).astype(int)+R_;a=np.clip(a,0,N-1);b=np.clip(b,1,N);o=(slice(a[0],b[0]),slice(a[1],b[1]));P_=np.stack([gi[o].ravel(),gj[o].ravel()],1);e,k=cKDTree(q).query(P_,distance_upper_bound=fin,workers=3);z=np.flatnonzero(np.isfinite(e));t=np.clip((fin-e[z])/(fin-plein),0,1);c=(t*t*(3-2*t)).astype('f4');ta=np.clip(DB[o].ravel()[z]/(3. if rail else 5.),0,1);sh=(b[0]-a[0],b[1]-a[1]);i,j=np.unravel_index(z,sh);c=c*ta;w2=c*c;S[a[0]+i,a[1]+j]+=w2;V[a[0]+i,a[1]+j]+=(w2*c)[:,None]*d[k[z]]
    D=V/np.maximum(S,1e-6)[...,None];D[S<1e-6]=0
    for c in(0,1): D[...,c]=gaussian_filter(D[...,c],1.2)
    x=gi+U[...,0];y=gj+U[...,1];U=(U+lit(D,x,y)).astype('f4');print('bouge',np.hypot(D[...,0],D[...,1]).max().round(1),round(time.time()-t0,1),'s',flush=True)
def etat(t):
    r=[(rayon(ax(w)),w['nom'],w['genre']) for w in W];print(t,'rail',r[0][0][0],r[0][0][1],'; routes sous 10 m :',sum(a[0][0]<10 for a in r[1:]),sorted([(a[0][0],a[1]) for a in r[1:]])[:9]);
    f=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1];print('   plis',int((f<=.02).sum()))
def deplie(tours=30):
    global U
    dr=distance_transform_edt(~bl);li=np.clip(dr/5,0,1).astype('f4')
    for i in range(tours):
        a=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1];m=np.zeros((N,N),'f4');m[:-1,:-1]=a<.08;c=int((a<=0).sum())
        if i==tours-1 or c==0: print('   depliage',i,'reste',c,round(time.time()-t0,1),'s',flush=True);break
        w=np.clip(gaussian_filter(m,5)*9,0,1)*li;o=np.argwhere(w>.02);x0,y0=np.maximum(o.min(0)-20,0);x1,y1=o.max(0)+21;s=(slice(x0,x1),slice(y0,y1))
        for c in(0,1): U[s+(c,)]=U[s+(c,)]*(1-w[s])+gaussian_filter(U[s+(c,)],5)*w[s]
deplie(12);print('riviere',rayon(ax(FL[0])))
for i in range(5): passe(FL,17,50,9,0)
print('riviere',rayon(ax(FL[0])));deplie(12)
f=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1];print('plis',int((f<=0).sum()))
np.save('champ_c.npy',U);np.save('champ_fin.npy',U)
