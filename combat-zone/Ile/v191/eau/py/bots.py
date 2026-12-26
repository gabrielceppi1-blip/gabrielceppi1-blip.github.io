"""the squares of 2 m where the bots may walk, by the ground alone (as in ia.js), and the largest piece"""
from lire import *
from scipy import ndimage as nd
G=np.load('sol_neuf.npy')
def grille(H):
    c=np.arange(448)*2+1.; Z,X=np.meshgrid(c,c,indexing='ij'); at=lambda z,x:nd.map_coordinates(H,[z.clip(0,896),x.clip(0,896)],order=1); t=at(Z,X); w=(t<-.7)|(np.hypot(at(Z,X+1)-at(Z,X-1),at(Z+1,X)-at(Z-1,X))>2.5); br=np.zeros_like(w)
    for r,f in zip(PL['routes'],PL['ponts']):      # the bridges can be walked
        for i in range(len(r)-1):
            if f and(f[i] or f[i+1]):
                for u in np.linspace(0,1,6): x,y=r[i][0]+(r[i+1][0]-r[i][0])*u,r[i][1]+(r[i+1][1]-r[i][1])*u; br[int((448-y)//2),int((x+448)//2)]=1
    w&=~nd.binary_dilation(br); lab,n=nd.label(~w); s=np.bincount(lab.ravel()); s[0]=0; return (~w).sum(),s.max(),n,lab==s.argmax()
a,b=grille(H0()),grille(G); print('cases libres %d -> %d ; plus grand morceau %d -> %d ; morceaux %d -> %d'%(a[0],b[0],a[1],b[1],a[2],b[2])); print('cases qui n etaient pas reliees et le sont: %d ; l etaient et ne le sont plus: %d'%((b[3]&~a[3]).sum(),(a[3]&~b[3]).sum()))
q=np.argwhere(a[3]&~b[3]); print([(int(x*2+1-448),int(z*2+1-448)) for z,x in q[::max(1,len(q)//20)]])
