"""marques.py : efface les ecritures des engins. Lettres en relief : petits morceaux plats et sombres de la forme (n0, n1), enleves ; etiquettes de la betonniere : unies."""
import os,shutil,numpy as np
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/'
for n in('pelle','grue_mobile','betonniere','pelle_roues','benne_verte','benne_jaune','bull','rouleau'):
    o=D+'mat/avant_%s.webp'%n
    if os.path.exists(o): shutil.copyfile(o,D+'pret/bf_%s_col.webp'%n)
o=D+'mat/avant_betonniere.webp';a=np.asarray(Image.open(o).convert('RGB')).copy()
for i in range(512,768,64):
    for j in range(256,512,64): a[i:i+64,j:j+64]=np.median(a[i:i+64,j:j+64].reshape(-1,3),0)
Image.fromarray(a).save(D+'pret/bf_betonniere_col.webp',quality=82,method=5)
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
for n in('pelle','grue_mobile','pelle_roues','benne_verte','benne_jaune','bull','toupie','rouleau'):
    f=D+'engins/%s.npz'%n;s=D+'mat/avant_%s.npz'%n
    if not os.path.exists(s): shutil.copyfile(f,s)
    z=dict(np.load(s));im=np.asarray(Image.open(D+'pret/bf_%s_col.webp'%n).convert('RGB')).astype(float);out=[]
    for k in('n0','n1'):
        A=z[k];P=np.round(A[...,:3].reshape(-1,3)/.002).astype('i8');_,ix=np.unique(P,axis=0,return_inverse=True);ix=ix.reshape(-1,3);m=ix.max()+1;g=coo_matrix((np.ones(len(ix)*2),(np.r_[ix[:,0],ix[:,1]],np.r_[ix[:,1],ix[:,2]])),shape=(m,m));_,la=connected_components(g,directed=False);lt=la[ix[:,0]];ot=np.zeros(len(A),bool)
        for c,nb in zip(*np.unique(lt,return_counts=True)):
            if nb<2: continue
            w=lt==c;q=A[w][...,:3].reshape(-1,3);e=np.ptp(q@np.linalg.svd(q-q.mean(0),full_matrices=False)[2].T,axis=0);uv=A[w][...,6:8].reshape(-1,2)%1;col=im[(uv[:,1]*(im.shape[0]-1)).astype(int),(uv[:,0]*(im.shape[1]-1)).astype(int)].mean()
            disque=e[1]>.92*e[0] and e[0]>.3
            if not disque and .05<e[0]<.75 and e[1]>.02 and (e[2]<.012 and col<70 or e[2]<.035 and nb>=(20 if k=='n0' else 8) and (col<95 or nb>90)): ot|=w;k=='n0' and out.append('%d %s %s %d'%(nb,'x'.join('%.2f'%v for v in e[:2]),','.join('%.1f'%v for v in q.mean(0)),col))
        z[k]=A[~ot]
    np.savez_compressed(f,**z);print(n,len(out),'morceaux otes',out[:9])
