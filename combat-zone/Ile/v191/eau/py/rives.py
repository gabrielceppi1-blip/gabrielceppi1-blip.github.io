import sys
from lire import *
from scipy import ndimage as nd
def rives(H,verb=1):
    """each metre of bank: height 1, 2, 3, 6 m inland, depth 1, 2, 4 m out"""
    W=H<0; dl=nd.distance_transform_edt(~W); dw=nd.distance_transform_edt(W); d=np.where(W,-dw+.5,dl-.5); s=nd.gaussian_filter(d,1.2); gy,gx=np.gradient(s); g=np.hypot(gx,gy)+1e-9; nx,ny=gx/g,gy/g
    E=W&(nd.minimum_filter((W*1),3)==0); r=np.argwhere(E); B=abs(r-448).max(1)<=446; r=r[B]; at=lambda k:nd.map_coordinates(H,[r[:,0]+ny[tuple(r.T)]*k,r[:,1]+nx[tuple(r.T)]*k],order=1,mode='nearest')
    T={k:at(k) for k in(1,2,3,4,6,10,-1,-2,-4)}; x,z=r[:,1]-448,r[:,0]-448
    zone=np.where(z>305,'mer',np.where(z>0,'riviere bas',np.where((x>-125)&(z>-140),'lac','gorge')))
    if verb:
        print('rive: %d points'%len(r))
        for zz in np.unique(zone):
            m=zone==zz; print(' ',zz,m.sum(),'pts | +2m: median %.1f p90 %.1f max %.1f'%(np.median(T[2][m]),np.percentile(T[2][m],90),T[2][m].max()),'| +6m: median %.1f p90 %.1f max %.1f'%(np.median(T[6][m]),np.percentile(T[6][m],90),T[6][m].max()),'| falaise (>1.2 m a 1 m ou >2.4 a 2 m): %d%%'%(100*((T[1][m]>1.2)|(T[2][m]>2.4)).mean()),'| fond a 2 m: median %.1f'%np.median(T[-2][m]))
    return r,T,zone,nx,ny
if __name__=='__main__':
    r,T,zone,nx,ny=rives(H0()); x,z=r[:,1]-448,r[:,0]-448; o=np.argsort(-T[3]); vu=[]
    for i in o:
        if all(np.hypot(x[i]-a,z[i]-b)>22 for a,b in vu): vu.append((x[i],z[i])); print('  x %d z %d %s  +1 %.1f +2 %.1f +3 %.1f +6 %.1f +10 %.1f | -1 %.1f -2 %.1f -4 %.1f'%(x[i],z[i],zone[i],*[T[k][i] for k in(1,2,3,6,10,-1,-2,-4)]))
        if len(vu)>24: break
