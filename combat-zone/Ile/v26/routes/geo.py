"""The ground, the roads and the rails of MONTAMBRE, read as the game reads them (monde.js, sols_monts.js)."""
import json,numpy as np
P='/tmp/claude-0/s/676820219990/scratchpad/plus25/';N=897
OFF=[-4.35,-3.75,-3.1,-1.9,-.62,.62,1.9,3.1,3.75,4.35];DEMI=3.3
def lire(P=P):
    H=np.frombuffer(open(P+'hauteur_2.bin','rb').read(),np.uint16).reshape(N,N)/65535*160.-16.;return H.astype(np.float64),json.load(open(P+'placements_2.json'))
def terrain(H,x,y):
    c=np.clip(np.asarray(x,float)+448,0,895.99);r=np.clip(-np.asarray(y,float)+448,0,895.99);i=r.astype(int);j=c.astype(int);a=r-i;b=c-j
    return (H[i,j]*(1-b)+H[i,j+1]*b)*(1-a)+(H[i+1,j]*(1-b)+H[i+1,j+1]*b)*a
def lisse(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def axes(r):
    r=np.array(r,float);A=np.vstack([r[:1],r[:-1]]);B=np.vstack([r[1:],r[-1:]]);d=(B-A)[:,:2];l=np.hypot(*d.T);l[l==0]=1;return r,d/l[:,None]
def bords(H,r,f):
    """heights of the ribbon at OFF for each point (as bande()), the ground there, bridge flags"""
    r,d=axes(r);f=np.array(list(f)+[False]*(len(r)-len(f)),bool) if len(f) else np.zeros(len(r),bool);br=f.copy();br[1:]|=f[:-1];br[:-1]|=f[1:];O=np.array(OFF)
    X=r[:,:1]-d[:,1:]*O;Y=r[:,1:2]+d[:,:1]*O;G=terrain(H,X,Y);h=np.where(br[:,None],r[:,2:3],np.maximum(r[:,2:3]-.03,G-np.where(abs(O)>DEMI,.02,0)));bas=np.where(br[:,None],0,lisse(3.,4.35,abs(O))*.03);return X,Y,h+.035-bas,G,br
