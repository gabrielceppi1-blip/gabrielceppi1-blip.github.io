import sys
from lire import *
from trous import analyse
from pieges import pieges
from rives import rives
from joints import joints
from scipy import ndimage as nd
H=np.load(sys.argv[1] if len(sys.argv)>1 else 'sol_neuf.npy'); M=np.load('masques.npz'); fixe=M['fixe']; H1=H0()
print('--- rives'); r,T,zone,nx,ny=rives(H); x,z=r[:,1]-448,r[:,0]-448; o=np.argsort(-T[2]); vu=[]
for i in o:
    if all(np.hypot(x[i]-a,z[i]-b)>22 for a,b in vu): vu.append((x[i],z[i])); print('  x %d z %d %s +1 %.1f +2 %.1f +3 %.1f +6 %.1f | -1 %.1f -2 %.1f'%(x[i],z[i],zone[i],*[T[k][i] for k in(1,2,3,6,-1,-2)]),'fixe' if fixe[r[i][0]-3:r[i][0]+4,r[i][1]-3:r[i][1]+4].any() else '')
    if len(vu)>12: break
print('--- cuvettes'); analyse(H); print('--- pieges'); pieges(H,hub=(150,-84)); print('--- joints'); joints(H)
gy,gx=np.gradient(H); s=np.hypot(gx,gy); W=H<0; d=nd.distance_transform_edt(~W); m=(d<30)&~W; gy,gx=np.gradient(H1); s1=np.hypot(gx,gy); print('a moins de 30 m de l eau, pente>1.32: avant %d m2, maintenant %d ; >2.0: %d -> %d'%((s1[m]>1.32).sum(),(s[m]>1.32).sum(),(s1[m]>2).sum(),(s[m]>2).sum()))
lab,n=nd.label((s>1.32)&m,np.ones((3,3))); L=[]
for k,sl in enumerate(nd.find_objects(lab),1): q=lab[sl]==k; c=np.argwhere(q).mean(0); L.append((int(q.sum()),round(c[1]+sl[1].start-448),round(c[0]+sl[0].start-448),H[sl][q].min().round(1),H[sl][q].max().round(1),s[sl][q].max().round(1)))
L.sort(reverse=1); print('pans raides pres de l eau',n,L[:14])
D=abs(H-H1); q=np.argwhere((D>.3)&fixe); print('fixe qui bouge',len(q),[(int(b)-448,int(a)-448,round(float((H-H1)[a,b]),1)) for a,b in q[::max(1,len(q)//25)]])
