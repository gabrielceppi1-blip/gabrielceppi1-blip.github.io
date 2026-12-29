"""monte_cf.py [noms] : chaque batiment seul, sur sol plat : quels niveaux atteint-on a pied, et ou s'arrete la montee. Petite grille (moins de 0,5 Go)."""
import sys,json,math,numpy as np
import plan_cm as PB
N_=sys.argv[1:] or list(PB.BAT);sys.argv=['x','../essai/pret']
from verifie_cm import nuage,inonde,E
for n in N_:
    Q=nuage('entrepot_cm_'+n);lo=Q[:,:2].min(0)-3.;NX,NY=[int(v) for v in np.ceil((Q[:,:2].max(0)+3.-lo)/E)];NZ=96;V=np.zeros((NX,NY,NZ),bool);I=np.floor((Q-[lo[0],lo[1],-3.])/E+1e-4).astype(int);w=((I>=0)&(I<[NX,NY,NZ])).all(1);V[tuple(I[w].T)]=True
    P=PB.BAT[n]['P'];X,Y=np.meshgrid(lo[0]+(np.arange(NX)+.5)*E,lo[1]+(np.arange(NY)+.5)*E,indexing='ij');V[...,:12]|=(PB.dpoly(X,Y,list(P))>-.3)[...,None]
    c=V.copy()
    for a in((1,0),(-1,0),(0,1),(0,-1)): c|=np.roll(V,a,(0,1))
    vu=inonde(V,c,5,5,12,3);z=[];o=[]
    for q in PB.BAT[n]['Z']: k=int((q+3)/E+1e-4)+1;m=vu[:,:,k-1:k+2].any(2);z.append('%.1f:%d'%(q,m.sum()*E*E))
    j=np.argwhere(vu);t=j[np.argsort(-j[:,2])[:1]][0];print('%-10s'%n,' '.join(z),'| plus haut atteint z %.2f en x %.1f y %.1f'%(t[2]*E-3,lo[0]+t[0]*E,lo[1]+t[1]*E),'| par metre',[int(vu[:,:,k:k+4].any(2).sum()*E*E) for k in range(12,72,4)],flush=True)
    if 'coupe' in __import__('os').environ:
        i,j,k=t[0],t[1],t[2]
        for y in range(max(0,j-7),min(NY,j+8)): print(''.join('#' if c[i+x,y,k+4:k+8].any() else 'o' if vu[i+x,y,k-3:k+3].any() else '.' for x in range(-10,11) if 0<=i+x<NX),' V',[int(q) for q in np.nonzero(V[i,y,k-6:k+14])[0]])
