"""voir.py : rendu simple sans navigateur (vrais triangles, vraies images, lumiere cuite) -> vue.jpg"""
import json,math,sys,os,numpy as np
from PIL import Image
from numba import njit
import plan_mt as P,pose_metro as PM
S=P.S;j=json.load(open('kit/pret/mt_kit.json'));b=open('kit/pret/mt_kit.bin','rb').read();ET=S+'final/etat/pret/';IM={}

def img(m):
    if m not in IM:
        c=j['mats'][m].get('couleur');f=next((q for q in('kit/pret/'+str(c),ET+str(c)) if isinstance(c,str) and os.path.exists(q)),None)
        IM[m]=np.asarray(Image.open(f).convert('RGB').resize((256,256) if 'rame' not in str(c) and 'plan' not in str(c) else (1536,768)),'f4')/255 if f else np.full((256,256,3),1.,'f4')
    return IM[m]
def tris(n,x,y,z,a,niv='near'):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    for L in((niv,'in') if niv=='near' else (niv,)):
        for k in j['assets'][n]['parts'].get(L,[]):
            N=k['n'];v=np.frombuffer(b,'<u2',N*4,k['p']).reshape(-1,4)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']);u=np.frombuffer(b,'<f4',N*2,k['u']).reshape(-1,2);l=(np.frombuffer(b,'u1',N*4,k['k']).reshape(-1,4)[:,:3]/255. if 'k' in k else 0)+np.frombuffer(b,'u1',N*4,k['c']).reshape(-1,4)[:,:1]/255.*np.ones((1,3))*.8+.1
            X=np.frombuffer(b,'<u2' if not k['w'] else '<u4',k['i'],k['x']).reshape(-1,3).astype(int);yield k['m'],np.c_[v[:,0]*c-v[:,1]*s+x,v[:,0]*s+v[:,1]*c+y,v[:,2]+z,u,l][X]
@njit
def trace(T,I,Z,O,f,W,H,flat):
    for t in range(len(T)):
        P0=T[t]
        if min(P0[0,2],P0[1,2],P0[2,2])<.12: continue
        sx=W/2+P0[:,0]/P0[:,2]*f;sy=H/2-P0[:,1]/P0[:,2]*f;d=(sx[1]-sx[0])*(sy[2]-sy[0])-(sx[2]-sx[0])*(sy[1]-sy[0])
        if d>=0 : continue
        for y in range(max(0,int(sy.min())),min(H-1,int(sy.max())+1)+1):
            for x in range(max(0,int(sx.min())),min(W-1,int(sx.max())+1)+1):
                a=((sx[1]-x)*(sy[2]-y)-(sx[2]-x)*(sy[1]-y))/d;b_=((sx[2]-x)*(sy[0]-y)-(sx[0]-x)*(sy[2]-y))/d;c=1-a-b_
                if a<0 or b_<0 or c<0: continue
                w=a/P0[0,2]+b_/P0[1,2]+c/P0[2,2];z=1/w
                if z>=Z[y,x]: continue
                Z[y,x]=z;q=(a*P0[0,3:]/P0[0,2]+b_*P0[1,3:]/P0[1,2]+c*P0[2,3:]/P0[2,2])*z;i=int((q[1]%1.)*(I.shape[0]-1));k=int((q[0]%1.)*(I.shape[1]-1));O[y,x]=I[i,k]*(q[2:5] if not flat else np.ones(3))
def coupe(T,n=.15):
    """decoupe au plan proche"""
    o=[];w=T[:,:,2]>n;o.append(T[w.all(1)])
    for t,k in zip(T[w.any(1)&~w.all(1)],w[w.any(1)&~w.all(1)]):
        p=[]
        for i in range(3):
            A_,B_=t[i],t[(i+1)%3]
            if k[i]: p.append(A_)
            if k[i]!=k[(i+1)%3]: p.append(A_+(B_-A_)*((n-A_[2])/(B_[2]-A_[2])))
        o.append(np.array([[p[0],p[i],p[i+1]] for i in range(1,len(p)-1)]))
    return np.concatenate([q for q in o if len(q)])
A=[(m,*P.A) for m in()];M=[q for q in PM.places()[0] if q[0].startswith('mt_')];W,H=720,430;V=[]
def vue(o,c,ch):
    o,c=np.array(o),np.array(c);d=(c-o)/np.linalg.norm(c-o);r=np.cross(d,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,d);Z=np.full((H,W),1e9);O=np.tile(np.linspace([.55,.68,.82],[.8,.84,.86],H)[:,None],(1,W,1));f=W/2/math.tan(math.radians(ch/2))
    for q in M:
        t=j['assets'][q[0]]['taille'];g=max(1,min(3.2,.55*max(t[3]-t[0],t[4]-t[1])/2));e=math.dist(q[1:4],o)
        if e>130*g: continue
        for m,T in tris(*q,'near' if e<16*g else 'moyen' if e<48*g else 'far'): T=T.copy();p=T[...,:3]-o;T[...,:3]=np.stack([p@r,p@u,p@d],-1);T=T[(T[...,2]>.15).any(1)];len(T) and trace(coupe(T).astype('f8'),img(m).astype('f8'),Z,O,f,W,H,m=='ind_lampe')
    return np.clip(O**.8*1.25,0,1)
w=lambda u,v,z:(*P.monde(P.A,P.AX,u,v),P.ZR+z);k=P.bouche('a1');h=lambda l,t,z:(*k['P'](l,t),P.ZR+z);zt=k['ztop']
L=[vue(w(-17,-6.2,2.55),w(6,3.2,1.9),74),vue(w(-14.6,2.2,2.7),w(0,1.75,2.1),84),vue(w(24,-1.6,1.7),w(60,-1.,1.75),60),vue(w(14.5,6.4,2.55),w(4,2.2,2.2),80)]
Image.fromarray((np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])*255).astype('u1')).save('vue.jpg',quality=84);print('ok')
