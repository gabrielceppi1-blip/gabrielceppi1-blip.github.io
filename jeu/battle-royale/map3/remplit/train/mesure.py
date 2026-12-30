"""mesure.py : rayon (sur 24 m), pente (sur 20 m) d'une voie au pas de 1 m"""
import numpy as np
def rayon(p,k=12):
    p=np.asarray(p)[:,:2];r=np.full(len(p),9999.);a,b,c=p[:-2*k],p[k:-k],p[2*k:];A=np.hypot(*(b-a).T);B=np.hypot(*(c-b).T);D=np.hypot(*(c-a).T);S=np.abs((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0]);r[k:-k]=np.minimum(9999,A*B*D/np.maximum(2*S,1e-6));return r
def pente(p,k=10):
    p=np.asarray(p);s=np.zeros(len(p));s[k:-k]=(p[2*k:,2]-p[:-2*k,2])/(2*k)*100;return s
if __name__=='__main__':
    t=np.linspace(0,3,473);assert abs(np.median(rayon(np.c_[150*np.cos(t),150*np.sin(t)]))-150)<2   # cercle connu
    z=np.load('base_train.npz');V=z['V'];r,s=rayon(V),pente(V);g=lambda n,x,y:z[n][((x+1280)/2).round().astype(int),((y+1280)/2).round().astype(int)]
    x,y=V.T[:2];h=V[:,2]-g('H',x,y);n=len(V)
    for a in range(0,n,120):
        b=min(n,a+120);print(a,V[a].round(0).astype(int).tolist(),'R',int(r[a:b].min()),'pente',np.abs(s[a:b]).max().round(1),'sur sol',h[a:b].min().round(1),h[a:b].max().round(1),'ville',int(g('dV',x,y)[a:b].min()),'bat',int(g('dB',x,y)[a:b].min()),'route',int(g('dR',x,y)[a:b].min()))
