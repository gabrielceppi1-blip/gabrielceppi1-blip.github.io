"""cases7.py <pret> modele… : aplats (case de la palette) : surface, boite, couleur"""
import sys,os;a_=sys.argv[:];sys.path[:0]=['f6/../../dessin4','../dessin4'];sys.argv=['x',a_[1],'/x']
from uv import *
for n in a_[2:]:
    co='near'
    if ':' in n: n,co=n.split(':')
    f=P+json.load(open(P+'m2_paquets.json'))[n][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r')
    for k in j['assets'][n]['parts'][co]:
        I=rangs(B,k);t=place(B,k)[I];u=lire(B,k,'u')[I].mean(1);ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;C=couleurs(B,k,I,image(j['mats'][k['m']]['couleur']))*255;q=np.round(u*1000/20).astype(int);U,v=np.unique(q,axis=0,return_inverse=True);v=v.reshape(-1);print('##',n,co,k['m'],len(U),'cases')
        S=np.bincount(v,ar)
        for i in np.argsort(-S)[:26]:
            s=v==i;tt=t[s].reshape(-1,3);print('  u%.2f v%.2f %6.2fm2 %5d'%(*U[i]*.02,S[i],s.sum()),'x%.1f..%.1f y%.1f..%.1f z%.1f..%.1f'%tuple(np.c_[tt.min(0),tt.max(0)].reshape(-1)),np.average(C[s],axis=0,weights=ar[s]+1e-9).astype(int))
