"""essai_esc.py nom… : chaque batiment seul, a plat : ou monte-t-on a pied par ses escaliers ? (grille de 12,5 cm)"""
import sys,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees');N=sys.argv[1:];sys.argv=['x',D+'../final/pret3']
import verifie_vd as V
from scipy import ndimage as nd
E=.125
for n in N:
    b=V.PB.BAT.get(n) or dict(P=V.PB.rc(-8,8,-2.2,2.2),Z=[0.,.36]);k_=n if n in V.KITS else 'entrepot_vd_'+n;X=max(abs(p[0]) for p in b['P'])+2.5;Y=max(abs(p[1]) for p in b['P'])+2.5;Z0=-1.
    a,bb=V.KITS[k_];c=a['col'];T=np.frombuffer(bb,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype('f4');G=np.zeros((int(2*X/E),int(2*Y/E),int((b['Z'][-1]+4)/E)),bool)
    for t in T:
        l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.09)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=(i[w]/m).astype('f4'),(j[w]/m).astype('f4');P=t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]);I=np.floor((P-np.array([-X,-Y,Z0],'f4'))/E).astype(int);k=((I>=0)&(I<G.shape)).all(1);G[tuple(I[k].T)]=True
    k0=int((-.2-Z0)/E);G[:,:,k0]=True;h=np.zeros_like(G);R=2          # corps : rayon 30 cm, haut 1,75 m, marche 40 cm
    di=nd.binary_dilation(G,np.hypot(*np.mgrid[-R:R+1,-R:R+1])[...,None]<=2.3);cs=np.cumsum(di,2,dtype='i2');lib=np.zeros_like(G);lib[:,:,:-15]=(cs[:,:,14:-1]-cs[:,:,3:-12])==0
    sol=np.zeros_like(G);sol[:,:,1:]=G[:,:,:-1]&~G[:,:,1:];ok=sol&lib;vu=np.zeros_like(G);fr=np.zeros_like(G);fr[2:6,2:6]=ok[2:6,2:6];vu|=fr
    for it in range(4000):
        f=fr.copy()
        for s in(1,2,3): f[:,:,s:]|=fr[:,:,:-s];f[:,:,:-s]|=fr[:,:,s:]
        g=np.zeros_like(f);g[1:]|=f[:-1];g[:-1]|=f[1:];g[:,1:]|=f[:,:-1];g[:,:-1]|=f[:,1:];fr=g&ok&~vu
        if not fr.any(): break
        vu|=fr
    z=np.arange(G.shape[2])*E+Z0;m=max(max(abs(q) for q in p) for p in b['P']);print(n,'etages m2',[round(float(vu[:,:,(z>q-.2)&(z<q+.35)].any(2)[int(2.5/E):-int(2.5/E),int(2.5/E):-int(2.5/E)].sum()*E*E)) for q in b['Z']],'plus haut %.2f'%z[vu.any((0,1))].max(),flush=True)
    if len(N)==1 and '-v' not in N:
        k=vu.any((0,1)).nonzero()[0].max();i,j=np.argwhere(vu[:,:,k])[0];print(' bloque vers x %.2f y %.2f z %.2f'%(i*E-X,j*E-Y,z[k]))
        for dz in(.6,1.2,1.8): print('  z+%.1f'%dz,''.join('#' if v else '.' for v in G[:,j,k+int(dz/E)][max(0,i-24):i+24]),'|',''.join('#' if v else '.' for v in G[i,:,k+int(dz/E)][max(0,j-24):j+24]))
