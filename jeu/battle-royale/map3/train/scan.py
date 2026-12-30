"""scan.py x0 x1 y0 y1 : les endroits plats et libres pour un quai de 110 m (hors ville, hors maisons, hors routes)"""
import sys,math,numpy as np,outil_leger as OL
_z=np.load('base_train.npz');z={k:_z[k] for k in('dV','dB','dR')};g=lambda n,x,y:z[n][np.round((x+1280)/2).astype(int),np.round((y+1280)/2).astype(int)]
def scan(x0,x1,y0,y1,pas=10):
    o=[]
    for x in range(x0,x1,pas):
        for y in range(y0,y1,pas):
            for a in range(0,180,15):
                t=np.arange(-56,57,8);X=x+t*math.cos(math.radians(a));Y=y+t*math.sin(math.radians(a))
                if g('dV',X,Y).min()<1 or g('dB',X,Y).min()<8 or g('dR',X,Y).min()<8 or np.hypot(X-165,Y-70).max()>812: continue
                h=OL.sol(X,Y);o.append((round(float(np.ptp(h)),1),x,y,a,round(float(h.mean()),1),int(g('dV',X,Y).min())))
    return sorted(o)
if __name__=='__main__':
    for r in scan(*map(int,sys.argv[1:5]))[:14]: print(r)
