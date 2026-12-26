"""enroule.py male|female : the MakeHuman topology laid on the Blender Studio body (CC0) -> sortie/bs_<sexe>.npy (all the points, rest pose = the pose of the sculpture)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,sq,pickle,numpy as np,time
from scipy.spatial import cKDTree
from scipy.optimize import minimize
import scipy.sparse as sp,scipy.sparse.linalg as sl
sx=sys.argv[1];T0=time.time();o=pickle.load(open(mh.C+f'sortie/hbm_{sx}.pkl','rb'));ax=lambda P:np.stack([P[:,0],P[:,2],-P[:,1]],1).astype(float)
TP=ax(o[0][1]);TF=np.array(o[0][2]);y0=TP[:,1].min();TP[:,1]-=y0
def nor(P,F):
    x=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);N=np.zeros_like(P)
    for k in range(4): np.add.at(N,F[:,k],x)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
TN=nor(TP,TF);eyes=[ax(e[1]).mean(0)-[0,y0,0] for e in o[1:]];eyes.sort(key=lambda e:-e[0]);h=np.ptp(TP[:,1]);print('cible',h,eyes)
V=mh.echelle(mh.forme('male',age=.55,muscle=.85,poids=.5,prop=.5) if sx=='male' else mh.forme('female',age=.52,muscle=.65,poids=.48,prop=.5,cup=.45),h)
F=np.array([mh.BF[i] for i in mh.BODY]);n=mh.NB;J=mh.joints(V);K=sq.Corps(J,mh.OS,mh.PAR);Z=K.poids(V,mh.W0);rng=np.random.default_rng(1);ia=rng.choice(n,2500,False);ib=rng.choice(len(TP),3500,False);KT=cKDTree(TP)
def q(x): return dict(clav_l=x[0],clav_r=x[0],bras_l=((x[1],-1,x[2]),(-1,x[3],x[4]),x[5],x[6],x[7]),bras_r=((x[1],-1,x[2]),(-1,x[3],x[4]),x[5],x[6],x[7]),jambe_l=((x[8],-1,x[9]),(1,0,x[10]),x[11]),jambe_r=((x[8],-1,x[9]),(1,0,x[10]),x[11]),pied_l=(x[12],0),pied_r=(x[12],0))
def f(x):
    M=K.pose(q(x));A=sq.peau(V[ia],Z[ia],M);B=sq.peau(V[:n][::3],Z[:n][::3],M);d,_=KT.query(A);e,_=cKDTree(B).query(TP[ib]);return (np.minimum(d,.06)**2).mean()+(np.minimum(e,.06)**2).mean()
b=None
for a in(.35,.6,.9):
    x0=np.array([0,a,0,0,.3,15,0,0,.06,0,.1,4,8.]);D=np.array([6,.2,.15,.3,.3,12,25,10,.05,.05,.1,6,8]);sim=np.vstack([x0]+[x0+D*(np.arange(13)==i) for i in range(13)]);r=minimize(f,x0,method='Nelder-Mead',options=dict(maxfev=420,initial_simplex=sim))
    if b is None or r.fun<b.fun: b=r
r=minimize(f,b.x,method='Powell',options=dict(maxfev=900));print('pose',np.sqrt(r.fun/2),r.x.round(2),round(time.time()-T0,1))
Q=sq.peau(V,Z,K.pose(q(r.x)))
# head: eyes, nose, chin, top on each other (smooth warp, head and neck only)
def reperes(P,ey):
    c=(ey[0]+ey[1])/2;t=P[(abs(P[:,0])<.02)&(P[:,1]>c[1]-.14)&(P[:,2]>c[2]-.06)];z=t[(t[:,1]<c[1]-.015)&(t[:,1]>c[1]-.07)];nez=z[z[:,2].argmax()];m=t[t[:,1]<c[1]-.085];me=m[m[:,2].argmax()];top=P[P[:,1].argmax()];hd=P[P[:,1]>c[1]-.02];s1=hd[hd[:,0].argmax()];s2=hd[hd[:,0].argmin()];ar=hd[hd[:,2].argmin()];return np.array([ey[0],ey[1],nez,me,top,s1,s2,ar])
ey=[Q[mh.CUBE['joint-l-eye']].mean(0),Q[mh.CUBE['joint-r-eye']].mean(0)];a=reperes(Q[:n],ey);t=reperes(TP,eyes);a[4,0]=t[4,0]=a[7,0]=t[7,0]=0;print('tete',np.linalg.norm(a-t,axis=1).round(3))
R=np.linalg.norm(a[:,None]-a[None],axis=2);A=np.block([[R,np.c_[np.ones(8),a]],[np.c_[np.ones(8),a].T,np.zeros((4,4))]]);c=np.linalg.lstsq(A,np.vstack([t-a,np.zeros((4,3))]),rcond=None)[0]
w=np.clip((Q[:,1]-(a[3,1]-.10))/.09,0,1)[:,None];Q=Q+w*(np.linalg.norm(Q[:,None]-a[None],axis=2)@c[:8]+np.c_[np.ones(len(Q)),Q]@c[8:])
# laying: closest point with the same side, stiff then supple
E=np.vstack([F[:,[k,(k+1)%4]] for k in range(4)]);E=np.unique(np.sort(E,1),axis=0);m=len(E);L=sp.csr_matrix((np.r_[np.ones(m),-np.ones(m)],(np.r_[np.arange(m)]*1,E[:,0])) if 0 else (np.r_[np.ones(m),-np.ones(m)],(np.r_[np.arange(m),np.arange(m)],E.T.ravel())),shape=(m,n));G=(L.T@L).tocsc();B=G@G
P=Q[:n].copy();O=P.copy();mains=mh.W0[:n][:,[i for i,x in enumerate(mh.OS) if x[:-5] in('index','middle','ring','pinky','thumb') or x.startswith('hand')]].sum(1)
for it in range(34):
    al=np.interp(it,[0,12,33],[400,30,1.5]);N=nor(P,F);dd,ii=KT.query(P,k=6);cs=(TN[ii]*N[:,None]).sum(2);co=dd+.03*(cs<.4)+9*(cs<-.1);k=co.argmin(1);j=ii[np.arange(n),k];ok=(cs[np.arange(n),k]>.2)&(dd[np.arange(n),k]<np.interp(it,[0,33],[.05,.02]))
    d=TP[j]-P;d=TN[j]*(d*TN[j]).sum(1,keepdims=True)*(1 if it>8 else .7)+(d if it<=22 else 0*d)*.15;wt=np.where(ok,1.,0.)
    U0=P-O;H=sp.diags(wt+1e-4)+al*.05*G+al*.5*B;lu=sl.splu(H.tocsc());U=lu.solve((wt[:,None]*(U0+d)+1e-4*U0));P=O+U
    if it%8==0 or it==33: print(it,'ecart mm',(np.abs((d))[ok].max(1).mean()*1000).round(2),'poses',ok.mean().round(3),round(time.time()-T0,1),flush=True)
D=P-Q[:n];KB=cKDTree(Q[:n]);dd,ii=KB.query(Q[n:],k=24);w=1/(dd+.004)**2;X=Q.copy();X[:n]=P;X[n:]+=(D[ii]*w[:,:,None]).sum(1)/w.sum(1,keepdims=True)
np.save(mh.C+f'sortie/bs_{sx}.npy',X);print('ecart final mm',np.percentile(KT.query(P)[0]*1000,[50,90,99]).round(1),round(time.time()-T0,1))
