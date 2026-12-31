"""iles.py <pret> modele [mini m2] [co] : ilots (triangles relies par les coordonnees d'image) : surface, boite, zone d'image, couleur"""
import sys,os;a_=sys.argv[:];sys.path[:0]=[os.path.dirname(os.path.realpath(__file__))+'/../dessin4'];sys.argv=['x',a_[1],'/x']
from uv import *
from PIL import Image
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
n=a_[2];mi=float(a_[3]) if len(a_)>3 else 1;co=a_[4] if len(a_)>4 else 'near';f=P+json.load(open(P+'m2_paquets.json'))[n][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r')
for k in j['assets'][n]['parts'][co]:
    I=rangs(B,k);p=place(B,k);u=lire(B,k,'u');print({x:k[x] for x in k if x not in('mn','sz')},'gros carres' if 0 else '');q=np.concatenate([np.round(p*1000),np.round(u*2048)],1);_,v=np.unique(q,axis=0,return_inverse=True);v=v.reshape(-1);T=v[I];m=v.max()+1;_,c=connected_components(coo_matrix((np.ones(2*len(T)),(np.r_[T[:,0],T[:,0]],np.r_[T[:,1],T[:,2]])),(m,m)),False);c=c[T[:,0]]
    t=p[I];ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;im=image(j['mats'][k['m']]['couleur']);C=couleurs(B,k,I,im)*255;S=np.bincount(c,ar);print(len(S),'ilots,',round(ar.sum()),'m2')
    for i in np.argsort(-S)[:60]:
        if S[i]<mi: break
        s=c==i;tt=t[s].reshape(-1,3);uu=u[I[s]].reshape(-1,2);no=np.cross(t[s][:,1]-t[s][:,0],t[s][:,2]-t[s][:,0]).sum(0)/2/S[i];print(i,'%.1fm2'%S[i],int(s.sum()),'x%.1f..%.1f y%.1f..%.1f z%.1f..%.1f'%tuple(np.c_[tt.min(0),tt.max(0)].reshape(-1)),'u%.2f..%.2f v%.2f..%.2f'%tuple(np.c_[uu.min(0),uu.max(0)].reshape(-1)),'n',no.round(1),np.average(C[s],axis=0,weights=ar[s]+1e-9).astype(int))
