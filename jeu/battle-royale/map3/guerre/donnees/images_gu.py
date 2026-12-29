"""images_gu.py : trois matieres a nous : tole peinte d'avion dehors (carl) et dedans (cari), toile kaki clair (toile). python3 images_gu.py"""
import numpy as np;from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/pret/';r=np.random.default_rng(3);N=1024
def br(f):
    o=np.zeros((N,N));k=1.
    for i in range(5): n=f*2**i;a=r.random((n,n));a=np.pad(a,((0,1),(0,1)),'wrap');o+=np.asarray(Image.fromarray(a.astype('f4')).resize((N+N//n,)*2,Image.BICUBIC))[:N,:N]*k;k*=.55
    return (o-o.min())/np.ptp(o)
def ecrit(n,c,h,ro,me,f=3.):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*f;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*f;v=np.stack([-gx,gy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);s=lambda a,k,k2,q:Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((k2,k2),Image.LANCZOS).save(D+'gu_%s_%s.webp'%(n,k),quality=q,method=6)
    s(c,'col',1024,80);s(v*.5+.5,'nor',512,78);s(np.stack([np.ones_like(h),ro,me],-1),'arm',256,70)
y,x=np.mgrid[0:N,0:N];li=np.minimum(np.minimum(x%512,512-x%512),np.minimum((y+90)%512,512-(y+90)%512));riv=((np.hypot((x%32)-16,((y+90)%512)-14)<3.2)|(np.hypot((x%512)-14,(y%32)-16)<3.2)).astype(float)
a,b,g=br(4),br(16),np.asarray(Image.fromarray((br(8)*255).astype('u1')).filter(ImageFilter.BoxBlur(1)),float)/255;coul=np.asarray(Image.fromarray(br(24).astype('f4')).resize((N,N//24)).resize((N,N)),float)
for n,base,nu in(('carl',(.565,.545,.40),(.60,.60,.57)),('cari',(.60,.645,.50),(.55,.56,.50))):
    c=np.array(base)*(.80+.28*a+.12*b)[...,None];c*=(1-.16*np.clip(coul-.5,0,1)*2)[...,None];c*=(1-.42*np.exp(-li/2.2))[...,None];e=np.clip((b*.6+g*.6-.80)*7,0,1)*(.35+.65*np.exp(-li/40.));e=e[...,None];c=c*(1-e)+np.array(nu)*(.8+.3*b[...,None])*e;c*=(1+.10*riv)[...,None];ecrit(n,c,-np.exp(-li/2.)*1.+riv*.8+a*.3,.62-.18*e[...,0]+.12*b,.05+.5*e[...,0])
tr=(np.sin(x*np.pi/2)*.5+np.sin(y*np.pi/2)*.5);cou=np.minimum(x%512,512-x%512);c=np.array((.62,.565,.405))*(.80+.26*a+.14*b)[...,None]*(1+.03*tr)[...,None];c*=(1-.30*np.exp(-cou/3.))[...,None];ecrit('toile',c,tr*.10+a*1.6-np.exp(-cou/3.)*.8,.92+0*a,0*a)
print('ok')
