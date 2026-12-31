"""terre.py : le terrain de la map serree, SANS aucune route entre les lieux -> base.npz (H, K, eau, lieu), base.png"""
import sys,json,numpy as np,time
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt as edt,label,binary_dilation
from scipy.spatial import cKDTree
from numba import njit
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'serre');import tisse as TS
from tisse import T,N,R_
t0=time.time();z=np.load('sans.npz');H,K=z['H'].astype('f8'),z['K'];JX,JY,JR=165,70,822.;C=json.load(open(S+'serre/etat_31/pret/m2_carte.json'))
SX,SY,tr=TS.inverse();li=2560-SY.T[::-1];co=SX.T[::-1];HN=map_coordinates(H,[li,co],order=1,mode='nearest');KN=np.stack([np.clip(np.round(map_coordinates(K[i].astype('f4'),[li,co],order=1,mode='nearest')),0,255).astype('u1') for i in range(12)])
bl=z['bl'];bs=bl[np.clip(np.round(li).astype(int),0,N-1),np.clip(np.round(co).astype(int),0,N-1)];db=edt(~bs).astype('f4');jj,ii=np.meshgrid(np.arange(N)-R_,R_-np.arange(N));m=np.hypot(jj-JX,ii-JY)<JR+190
r=np.array(C['riviere']);rx,ry=T(r[:,0],r[:,1]);dr=np.full((N,N),99.,'f4');q=np.stack([jj[m],ii[m]],1);dr[m]=cKDTree(np.stack([rx,ry],1)).query(q,workers=4)[0];obj=np.zeros((N,N),bool);nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere')
for n,L in list(C['inst'].items())+[('',[[b['x'],b['y']] for b in C['bat']])]:
    if n.startswith(nat) or n.startswith('mo_'): continue
    for a in L:
        x,y=T(a[0],a[1]);i,j=int(round(R_-y)),int(round(x+R_))
        if 0<=i<N and 0<=j<N: obj[i,j]=1
obj=binary_dilation(obj,iterations=4);libre=m&(dr>13)&~bs&~obj&(HN>.9)
@njit
def adoucit(H,L,p,it):
    n,m=H.shape
    for t in range(it):
        for i in range(1,n-1):
            for j in range(1,m-1):
                if not L[i,j]: continue
                h=H[i,j];s=0.
                for a,b,d in((-1,0,1.),(1,0,1.),(0,-1,1.),(0,1,1.),(-1,-1,1.414),(1,1,1.414),(-1,1,1.414),(1,-1,1.414)):
                    e=H[i+a,j+b]-h
                    if e>p*d: s+=(e-p*d)
                    elif e<-p*d: s+=(e+p*d)
                H[i,j]=h+s*.16
    return H
HF=adoucit(HN.copy(),libre,.60,240);a,b=np.gradient(li);c,d=np.gradient(co);q=a*a+b*b+c*c+d*d;ec=np.sqrt((q+np.sqrt(np.maximum(q*q-4*(a*d-b*c)**2,0)))/2);we=gaussian_filter(np.clip((ec-1.12)/.6,0,1).astype('f4'),5)*np.clip(edt(libre)/12,0,1)*libre
for s in(12,7): HF=HF*(1-we)+gaussian_filter(HF,s)*we
HF=adoucit(HF,libre,.52,200)
# mares coincees : rebouchees
lb,n=label(HF<.6);nb=np.bincount(lb.ravel());ma=(nb[lb]<7000)&(lb>0)&(np.hypot(jj-JX,ii-JY)<JR+60)&(dr>26)&~bs
if ma.any(): big=binary_dilation(ma,iterations=10)&~bs;i_=edt(big,return_distances=False,return_indices=True);HF=np.where(big,np.maximum(HF,np.maximum(1.4,gaussian_filter(HF[tuple(i_)],7))),HF)
# le lit de la riviere, d'un bout a l'autre (les anciens ponts l'avaient bouche)
ri_=np.zeros((N,N));dk,k=cKDTree(np.stack([rx,ry],1)).query(q0:=np.stack([jj[m],ii[m]],1),workers=4);ri_[m]=r[k,2];dk_=np.full((N,N),99.);dk_[m]=dk;lit_=ri_-1.5+np.clip((dk_-7)/6,0,1)**2*2.6+np.clip(dk_-13,0,30)*.62;zr=(dk_<34)&~bs;HF=np.where(zr,np.minimum(HF,lit_),HF)
g=gaussian_filter(HF,1.6);w=np.clip(edt(libre)/5,0,1);HF=HF*(1-w)+g*w;sl=np.hypot(*np.gradient(HF));print('pentes > 35 deg',round(float((sl[libre]>.7).mean()*100),2),'%')
eau=np.zeros((N,N),'f4');dk,k=cKDTree(np.stack([rx,ry],1)).query(np.stack([jj[m],ii[m]],1),workers=4);e=np.where(dk<16,r[k,2],0);eau[m]=e
for l in C['lacs']:
    from PIL import Image,ImageDraw
    I=Image.new('L',(N,N));ImageDraw.Draw(I).polygon([(float(x)+R_,R_-float(y)) for x,y in(T(*p) for p in l['contour'])],fill=1);eau=np.where(np.asarray(I)>0,l['niveau'],eau)
KN[7]=np.where(bs|obj,KN[7],0);KN[3]=np.where(KN[7]<8,128,KN[3])
np.savez('base.npz',H=HF.astype('f4'),HN=HN.astype('f4'),K=KN,eau=eau,bs=bs,libre=libre,dr=dr);print('fait',round(time.time()-t0,1))
