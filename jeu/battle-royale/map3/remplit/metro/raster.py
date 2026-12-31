"""raster.py : toute la map vue du ciel a 0,5 m : obstacles (>0,25 m au-dessus du sol), dalles, et ce qui descend sous le sol"""
import sys,numpy as np
from numba import njit
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';IC=S+'remplit/metro/'
src=open(S+'remplit/batiments/grille.py').read().split('class Bat')[0].replace("ICI=S+'remplit/batiments/'","ICI=S+'remplit/metro/'").replace('(cache=True)','');g={'__name__':'x','__file__':S+'remplit/batiments/grille.py'};exec(compile(src,'g','exec'),g)
H=g['H'];n=3400;O=np.zeros((n,n),'u1');B=np.zeros((n,n),'f4');X0,Y0=165-850,70-850
@njit(cache=False)
def met(T,H,O,B,X0,Y0,n):
    for t in range(len(T)):
        x=T[t,:,0];y=T[t,:,1];z=T[t,:,2];i0=max(0,int((x.min()-X0)*2));i1=min(n-1,int((x.max()-X0)*2));j0=max(0,int((y.min()-Y0)*2));j1=min(n-1,int((y.max()-Y0)*2))
        d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                px=X0+(i+.5)/2;py=Y0+(j+.5)/2;h=H[min(2560,max(0,int(1280-py+.5))),min(2560,max(0,int(px+1280+.5)))]
                if abs(d)>1e-6 and (i1-i0>1 or j1-j0>1):
                    a=((y[1]-y[2])*(px-x[2])+(x[2]-x[1])*(py-y[2]))/d;b=((y[2]-y[0])*(px-x[2])+(x[0]-x[2])*(py-y[2]))/d;c=1-a-b
                    if a<-.3 or b<-.3 or c<-.3: continue
                    q=a*z[0]+b*z[1]+c*z[2];lo=min(max(q,z.min()),z.max());hi=lo
                else: lo=z.min();hi=z.max()
                if hi-h>.25 and lo-h<4: O[i,j]=1
                if lo-h<B[i,j]: B[i,j]=lo-h
if __name__=='__main__':
    k=0
    for m,p,*_ in g['INST']:
        if abs(p[0]-165)>850 or abs(p[1]-70)>850 or p[2]<-100: continue
        c=g['col'](m)
        if len(c): met(np.asarray(g['tourne'](c,p),'f8'),H,O,B,float(X0),float(Y0),n);k+=1
    np.savez_compressed(IC+'raster.npz',O=O,B=B);print(k,'objets',O.mean(),B.min())
