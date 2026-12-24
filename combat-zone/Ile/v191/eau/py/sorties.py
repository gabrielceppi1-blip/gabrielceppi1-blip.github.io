"""how far a swimmer is from a place where he walks out: slope of the bank gentle from the water to 5 m inland"""
import sys
from lire import *
from scipy import ndimage as nd
import heapq
def sorties(H,verb=1):
    W=H<0; dl=nd.distance_transform_edt(~W); gy,gx=np.gradient(H); s=np.hypot(gx,gy); raide=(s>1.3)&~W; haut=nd.maximum_filter(np.where(dl<5.5,raide,0),5)>0; bord=(dl>0)&(dl<1.5); E=bord&~haut
    prof=H<-1.05; q=[]; D=np.full(H.shape,1e9)
    for a,b in np.argwhere(E): D[a,b]=0; q.append((0.,int(a),int(b)))
    heapq.heapify(q); Wl=(H<.05)
    while q:
        d,a,b=heapq.heappop(q)
        if d>D[a,b]: continue
        for da,db,l in((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)):
            c,e=a+da,b+db
            if 0<=c<N and 0<=e<N and Wl[c,e] and d+l<D[c,e]: D[c,e]=d+l; heapq.heappush(q,(d+l,c,e))
    rive=W&(nd.distance_transform_edt(W)<3); v=D[rive]; r=np.argwhere(rive); B=abs(r-448).max(1)<=434; r=r[B]; v=v[B]; o=np.argsort(-v); L=[]
    for i in o:
        x,z=r[i][1]-448,r[i][0]-448
        if v[i]<12.5: break
        if all(np.hypot(x-a,z-b)>25 for a,b,_ in L): L.append((int(x),int(z),round(float(v[i]),1)))
    print('rive: nageur a plus de 12.5 m d une sortie facile: %.1f%% des rives, pire %.0f m'%(100*(v>12.5).mean(),v.max()),L[:12]); return D
if __name__=='__main__': print('avant'); sorties(H0()); print('maintenant'); sorties(np.load(sys.argv[1] if len(sys.argv)>1 else 'sol_neuf.npy'))
