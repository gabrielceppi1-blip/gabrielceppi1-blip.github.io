"""a quick drawing of the ground from an eye (no trees, no houses): shapes only. python rendu.py out.jpg nom..."""
import sys,math
from lire import *
from scipy import ndimage as nd
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/neuf'); from apercu_2 import paint,shade,cast
FAB='/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/'
def scene(H,K):
    c,w=paint(H,K); L=(.5+.75*shade(H,z=1.1)-.22*cast(H))[...,None]; g,gx=np.gradient(H); r=np.random.default_rng(3).random(H.shape)*.16+.92; return np.maximum(H,0),(np.where(w[...,None],c*.92,c*L*r[...,None])).clip(0,255),w
def rendu(S_,eye,tgt,fov=62,W=640,HH=360,far=420):
    T,C,w=S_; ex,ey,ez=eye; dx,dy,dz=tgt[0]-ex,tgt[1]-ey,tgt[2]-ez; yaw=math.atan2(dx,-dz); pit=math.atan2(dy,math.hypot(dx,dz)); f=HH/2/math.tan(math.radians(fov/2)); img=np.zeros((HH,W,3)); sky=np.linspace(0,1,HH)[:,None,None]; img[:]=np.array([150,176,205])*(1-sky)+np.array([208,214,214])*sky
    col=np.arange(W); a=yaw+np.arctan((col-W/2)/f); hor=HH/2+math.tan(pit)*f; yb=np.full(W,HH); t=.4
    while t<far:
        q=t/np.cos(a-yaw); X=ex+np.sin(a)*q; Z=ez-np.cos(a)*q; c=[Z+448,X+448]; ok=(abs(X)<448)&(abs(Z)<448); h=np.where(ok,nd.map_coordinates(T,c,order=1,mode='nearest'),-99); y=np.clip(hor-(h-ey)/t*f,0,HH).astype(int); i=np.clip(np.round(c[0]).astype(int),0,896),np.clip(np.round(c[1]).astype(int),0,896); k=C[i]; m=1-math.exp(-t*.0022); k=k*(1-m)+np.array([190,200,210])*m
        for x in np.nonzero(ok&(y<yb))[0]: img[y[x]:yb[x],x]=k[x]; yb[x]=y[x]
        t+=max(.12,t*.012)
    return img
if __name__=='__main__':
    V={v[0]:v for v in json.load(open('vues.json'))}; K0=np.load(FAB+'kinds.npz'); K0={k:K0[k] for k in K0.files}; K1=np.load('kinds_neuf.npz'); K1={k:K1[k].astype(float) for k in K1.files}; H=np.fromfile('../avant/hauteur_2.bin','<u2').reshape(N,N)/65535*160-16; G=np.fromfile((__import__('os').environ.get('OU',F))+'hauteur_2.bin','<u2').reshape(N,N)/65535*160-16; A,B=scene(H,K0),scene(G,K1); L=[]
    for n in sys.argv[2:]:
        _,x,z,h,tx,tz,th,fov=(V[n]+[62])[:8]; at=lambda S_,x,z:max(0,float(nd.map_coordinates(S_[0],[[z+448],[x+448]],order=1)[0])); L.append(np.concatenate([rendu(S_,(x,at(S_,x,z)+h,z),(tx,at(S_,tx,tz)+th,tz),fov) for S_ in(A,B)],1))
    Image.fromarray(np.concatenate(L).clip(0,255).astype(np.uint8)).save(sys.argv[1],quality=88)
