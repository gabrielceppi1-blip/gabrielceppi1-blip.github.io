"""nettoie.py : dans l'ancienne map, efface les routes, le rail et leurs talus hors des lieux (hauteurs et couleurs du sol) -> sans.npz"""
import sys,json,gzip,numpy as np,time
from scipy.ndimage import gaussian_filter,distance_transform_edt as edt
from scipy.spatial import cKDTree
from numba import njit
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';A=S+'serre/etat_31/pret/';N,R_=2561,1280;t0=time.time()
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();exec('def lis_sol'+_t.split('def lis_sol')[1].split('PIED=')[0])
C=json.load(open(A+'m2_carte.json'));H,K=lis_sol(A+'m2_sol.bin.gz',C);H=H.astype('f4');W=json.load(open(A+'m2_reseau.json'))['W']
B=np.load(sys.argv[1])['bloc']>=0;bl=np.repeat(np.repeat(B,8,0),8,1)[:N,:N].T[::-1];dl=edt(~bl).astype('f4')
jj,ii=np.meshgrid(np.arange(N)-R_,R_-np.arange(N));P_=np.stack([jj.ravel(),ii.ravel()],1)
M=np.zeros((N,N),bool);V=np.zeros((N,N),bool)
for w in W:
    p=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));fin=30 if w['rail'] else 19;a=np.clip(np.floor(p.min(0)-fin).astype(int),-R_,R_);b=np.clip(np.ceil(p.max(0)+fin).astype(int),-R_,R_);s=(slice(R_-b[1],R_-a[1]+1),slice(a[0]+R_,b[0]+R_+1));q=np.stack([jj[s].ravel(),ii[s].ravel()],1);d,k=cKDTree(p).query(q,distance_upper_bound=fin,workers=4);k=np.minimum(k,len(p)-1);sh=jj[s].shape;d=d.reshape(sh)-w['l']/2;M[s]|=d<(16 if w['rail'] else 9);V[s]|=d<3.2
M&=~bl;V&=~bl;ri=np.array(C['riviere'])[:,:2];dr=cKDTree(ri).query(P_[M.ravel()])[0];z=np.zeros(N*N);z[M.ravel()]=dr;M&=~((z.reshape(N,N)<17)&M)|(V&(H>0));eau=(H<.3)&~V;M&=~eau;print('a refaire',int(M.sum()),round(time.time()-t0,1))
# hauteurs : du plus fin au plus large, puis relaxation
F=np.where(M,0,H).astype('f4');G=(~M).astype('f4');O=H.copy();reste=M.copy()
for s in(3,6,12,24,48):
    w=gaussian_filter(G,s);v=gaussian_filter(F,s)/np.maximum(w,1e-6);k=reste&(w>.22 if s<48 else reste);O[k]=v[k];reste&=~k
@njit
def relax(H,M,n):
    a,b=H.shape
    for t in range(n):
        for i in range(1,a-1):
            for j in range(1,b-1):
                if M[i,j]: H[i,j]+=1.35*(.25*(H[i-1,j]+H[i+1,j]+H[i,j-1]+H[i,j+1])-H[i,j])
relax(O,M,160);g=gaussian_filter(O,2.5);w=np.clip(gaussian_filter(M.astype('f4'),2)*1.3,0,1)*(~bl)*(H>.3);O=O*(1-w)+g*w;print('hauteurs',round(time.time()-t0,1))
# couleurs : on recopie un sol naturel pris a cote (jamais la bande de route)
bon=~(M|bl)&(K[7]<40);i=edt(~bon,return_distances=False,return_indices=True);rng=np.random.default_rng(3);dx,dy=(gaussian_filter(rng.standard_normal((N,N)).astype('f4'),5)*60 for _ in(0,1));a=np.clip(2*i[0]-np.arange(N)[:,None]+dx,0,N-1).astype(int);b=np.clip(2*i[1]-np.arange(N)+dy,0,N-1).astype(int);ok=bon[a,b];a=np.where(ok,a,i[0]);b=np.where(ok,b,i[1]);w=np.clip(gaussian_filter((M|((K[7]>30)&~bl)).astype('f4'),1.5)*1.4,0,1)*(~bl)
for c in range(12): K[c]=np.where(w>0,K[c]*(1-w)+K[c][a,b]*w,K[c]).round().astype('u1')
K[7]=np.where(bl,K[7],np.minimum(K[7],(K[7]*(1-w)).astype('u1')));K[3]=np.where(~bl&(K[7]<8),128,K[3]);K[4]=np.where(M,np.maximum(K[4],215),K[4])
np.savez('sans.npz',H=O.astype('f4'),K=K,bl=bl);print('fait',round(time.time()-t0,1))
