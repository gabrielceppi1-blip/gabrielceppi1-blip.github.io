"""champ.py : le glissement de chaque point de la map. Les lieux glissent d'un bloc, les routes, le rail et la riviere gardent leur largeur, le vide se resserre. Ecrit champ.npz (u sur une grille de 8 m)."""
import json,numpy as np,math,time
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
t0=time.time();S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=S+'final/etat/pret/';R_=1280;h=8.;n=321;PAS=18
Q=json.load(open('blocs.json'));C=json.load(open(P+'m2_carte.json'));W=json.load(open(P+'m2_reseau.json'))['W']
gx=np.arange(n)*h-R_;X0=np.stack(np.meshgrid(gx,gx,indexing='ij'),-1).reshape(-1,2)      # noeud = i*n+j ; x = i, y = j
def poly(c,p):
    c=np.array(c,float);x,y=p[:,0],p[:,1];o=np.zeros(len(p),bool)
    for a,b in zip(c,np.roll(c,-1,0)): k=(a[1]>y)!=(b[1]>y);o^=k&(x<(b[0]-a[0])*(y-a[1])/np.where(b[1]==a[1],1e-9,b[1]-a[1])+a[0])
    return o
PETIT={b['nom'] for b in Q['lieux'] if max(np.ptp(np.array(b['contour']),0))<95};print('flottants',sorted(PETIT))
Q['groupes']+=[b['pts']+b['contour'] for b in Q['lieux'] if b['nom'] in PETIT]
fix=np.zeros(len(X0),bool);D=np.zeros_like(X0);bloc=np.full(len(X0),-1);best=np.full(len(X0),1e9)
for i,b in enumerate(Q['lieux']):
    if b['nom'] in PETIT: continue
    d=cKDTree(np.array(b['pts']+b['contour'])).query(X0)[0];d[poly(b['contour'],X0)]=0;k=(d<9.5)&(d<best);best[k]=d[k];bloc[k]=i;D[k]=b['d']
fix=bloc>=0
bord=(np.abs(X0)>=R_-1e-6).any(1);fix|=bord
# elements
e0=(np.arange(n-1)[:,None]*n+np.arange(n-1)).ravel();EL=np.stack([e0,e0+n,e0+n+1,e0+1],1);ce=X0[EL].mean(1)
E1=np.full(len(EL),1.);E2=E1.copy();G_=np.full(len(EL),.45);di=np.zeros((len(EL),2));di[:,0]=1
wp=[];wd=[];wl=[];wi=[]
for i,w in enumerate(W):
    p=np.array(w['P'])*[1,-1];t=np.gradient(p,axis=0);t/=np.hypot(*t.T)[:,None]+1e-9;wp.append(p);wd.append(t);wl.append(np.full(len(p),w['l']/2+(7 if w['rail'] else 2 if w['l']>=6.5 else 1)));wi.append(np.full(len(p),i))
r=np.array(C['riviere'])[:,:2];r=np.concatenate([a+(b-a)*np.linspace(0,1,6)[:-1,None] for a,b in zip(r,r[1:])]);t=np.gradient(r,axis=0);t/=np.hypot(*t.T)[:,None];wp.append(r);wd.append(t);wl.append(np.full(len(r),17.));wi.append(np.full(len(r),999))
wp,wd,wl,wi=map(np.concatenate,(wp,wd,wl,wi));tw=cKDTree(wp)
nb=tw.query_ball_point(ce,24)
for k,L in enumerate(nb):
    if not L: continue
    L=np.array(L);d=np.hypot(*(wp[L]-ce[k]).T);L=L[d<wl[L]+2.5]
    if not len(L): continue
    a=L[0] if len(L)==1 else L[np.hypot(*(wp[L]-ce[k]).T).argmin()];c=np.abs((wd[L]*wd[a]).sum(1)).min();di[k]=wd[a];E2[k]=25
    if c<.8: E1[k]=30;G_[k]=15          # croisement : tout dur
    else: E1[k]=1.5 if wi[a]!=0 else 8;G_[k]=9 if wi[a]!=0 else 60
gr=[np.array(g) for g in Q['groupes']];grn=[]
for g in gr:
    d=cKDTree(g).query(ce)[0];k=d<5;E1[k]=E2[k]=150;G_[k]=60;grn.append(np.flatnonzero((cKDTree(g).query(X0)[0]<12)&(bloc<0)))
import sys,os
if os.path.exists('c3/petits.json') and len(sys.argv)>1:
    for g,dd in zip(gr,json.load(open('c3/petits.json'))):
        dg=cKDTree(g).query(X0)[0];k=(dg<(9.5 if len(g)>60 else 6))&(bloc<0);D[k]=dd;bloc[k]=900;fix[k]=True
X=X0.copy();gp=[(-.57735,-.57735),(.57735,-.57735),(.57735,.57735),(-.57735,.57735)];fr=np.flatnonzero(~np.repeat(fix,2));num=np.full(2*len(X0),-1);num[fr]=np.arange(len(fr));dof=np.stack([EL*2,EL*2+1],-1).reshape(-1,8)
print('pret',round(time.time()-t0,1),'s ; libres',len(fr),'elements durs',int((E2>1).sum()))
A0=h*h
for s in range(PAS):
    x=X[EL];K=np.zeros((len(EL),8,8));c,si=di.T;J_=None
    # etat : combien chaque case est deja serree (elle durcit)
    d1=x[:,2]-x[:,0];d2=x[:,3]-x[:,1];ar=.5*(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/A0;ker=np.clip(ar,.03,4)**-2.2
    e1,e2,g=E1*np.maximum(ker,.25),E2*np.where(E2>1,1,np.maximum(ker,.25)),G_*np.where(G_>1,1,np.maximum(ker,.25))
    T=np.zeros((len(EL),3,3));T[:,0]=np.stack([c*c,si*si,c*si],1);T[:,1]=np.stack([si*si,c*c,-c*si],1);T[:,2]=np.stack([-2*c*si,2*c*si,c*c-si*si],1)
    nu=.1*np.minimum(e1,e2);DL=np.zeros((len(EL),3,3));DL[:,0,0]=e1;DL[:,1,1]=e2;DL[:,0,1]=DL[:,1,0]=nu;DL[:,2,2]=g;Dm=np.einsum('kba,kbc,kcd->kad',T,DL,T)
    for a,b in gp:
        dn=np.array([[-(1-b),(1-b),(1+b),-(1+b)],[-(1-a),-(1+a),(1+a),(1-a)]])/4;J=np.einsum('ab,kbc->kac',dn,x);det=J[:,0,0]*J[:,1,1]-J[:,0,1]*J[:,1,0];det=np.maximum(det,1e-3);iv=np.stack([np.stack([J[:,1,1],-J[:,0,1]],1),np.stack([-J[:,1,0],J[:,0,0]],1)],1)/det[:,None,None]
        d=np.einsum('kab,bc->kac',iv,dn);Bm=np.zeros((len(EL),3,8));Bm[:,0,0::2]=d[:,0];Bm[:,1,1::2]=d[:,1];Bm[:,2,0::2]=d[:,1];Bm[:,2,1::2]=d[:,0];K+=np.einsum('kba,kbc,kcd->kad',Bm,Dm,Bm)*det[:,None,None]
    U=np.zeros(2*len(X0));U.reshape(-1,2)[fix]=D[fix]/PAS
    I=np.repeat(dof,8,1).ravel();Jd=np.tile(dof,(1,8)).ravel();V=K.ravel();ro=num[I]>=0;f=np.zeros(len(fr));k2=ro&(num[Jd]<0);np.add.at(f,num[I[k2]],-V[k2]*U[Jd[k2]]);k1=ro&(num[Jd]>=0)
    M=coo_matrix((V[k1],(num[I[k1]],num[Jd[k1]])),shape=(len(fr),)*2).tocsc();U[fr]=splu(M,permc_spec='MMD_AT_PLUS_A',options=dict(SymmetricMode=True),diag_pivot_thresh=0.).solve(f)
    Xn=X+U.reshape(-1,2)
    # la direction des routes suit
    a_=Xn[EL];gu=((a_[:,1]+a_[:,2]-a_[:,0]-a_[:,3])/(2*h)),((a_[:,2]+a_[:,3]-a_[:,0]-a_[:,1])/(2*h));
    if s==0: di0=di.copy()
    di=gu[0]*di0[:,:1]+gu[1]*di0[:,1:];di/=np.hypot(*di.T)[:,None]+1e-9
    X=Xn;d1=a_[:,2]-a_[:,0];d2=a_[:,3]-a_[:,1];ar=.5*(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/A0;print(s,'aire min',ar.min().round(3),'retournees',int((ar<=0).sum()),'mediane dans le jeu',np.median(ar[np.hypot(*(ce-[120,50]).T)<900]).round(2),round(time.time()-t0,1),'s',flush=True)
u=X-X0
if len(sys.argv)<2:
    json.dump([u[cKDTree(g).query(X0)[0]<12].mean(0).round().tolist() for g in gr],open('c3/petits.json','w'));print('PETITS')
    sys.exit()
np.savez('c4/champ.npz',u=u.reshape(n,n,2),h=h,bloc=bloc.reshape(n,n))
