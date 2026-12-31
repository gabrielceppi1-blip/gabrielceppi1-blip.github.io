"""sortie.py : de chaque metre de la voie, peut-on partir a pied (saut de 1,1 m) tout droit, en biais a 45 degres ou le long (escalier), jusqu'a 14 m de la voie ? -> longueurs sans sortie"""
import sys,os,json,math
W=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[W+'../chasse3'];os.environ.update(SORT=W+'tmp_p1',PRET=W+'essai/pret',CARTE=W+'essai/pret',DATA=W+'essai/data')
from marche import *
A=charge();ro=len(json.load(open(S_+'OB.json')))-1;J=json.load(open(E+'train/ligne.json'));V=np.array(J['voie'],float);t=np.gradient(V[:,:2],axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
@njit(parallel=True)
def part(V,t,T,K,c,L,H,tr,ro):
    o=np.zeros((len(V),6,3))
    for i in prange(len(V)):
        for a in range(6):
            s=1. if a<3 else -1.;b=(a%3-1)*.8;dx,dy=-t[i,1]*s+t[i,0]*b,t[i,0]*s+t[i,1]*b;n=math.hypot(dx,dy);dx/=n;dy/=n
            z=appui(V[i,0],V[i,1],V[i,2]+1.2,T,c,L,H,tr);bon=True
            for p in range(1,81):
                x,y=V[i,0]+dx*p*.25,V[i,1]+dy*p*.25;f=appui(x,y,z+1.1,T,c,L,H,tr)
                if f<-1e8 or touche(x,y,f+.5,f+1.65,.27,T,K,c,L,ro,-1)[0]<.27: bon=False;o[i,a,1]=p*.25;o[i,a,2]=f-z;break
                z=f
            o[i,a,0]=bon
    return o
MT=np.zeros_like(A[5]);R=part(V,t,*A[:5],MT,ro);ok=R[:,:,0].any(1);k=np.where(ok)[0];g=np.diff(np.r_[0,k,len(V)-1]);print('metres avec sortie directe',int(ok.sum()),'sur',len(V))
for j in np.argsort(-g)[:12]:
    a=0 if j==0 else k[j-1];print('sans sortie directe',int(g[j]),'m : metres',int(a),'a',int(a+g[j]),V[int(a)][:2].round(),'gares/tunnels',[q[0] for q in J['gares'] if a<=q[1]<=a+g[j]],[q for q in J['tunnels'] if q[0]<a+g[j] and q[1]>a])
np.savez(W+'sortie.npz',R=R,V=V)
