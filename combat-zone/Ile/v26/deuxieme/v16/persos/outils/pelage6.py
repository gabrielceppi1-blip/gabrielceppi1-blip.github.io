"""The coat of the dogs again: real hairs that lie down from the spine, bare patches, wet wounds. tmp/p_chien0*.webp -> f/p_chien.webp, f/p_chien_n.webp"""
import numpy as np
from PIL import Image,ImageFilter
import scipy.ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'; R=np.random.default_rng(6); n=1024
c=np.asarray(Image.open(D+'tmp/p_chien0.webp').convert('RGB')).astype(float)
nu=lambda k:(np.asarray(Image.fromarray((R.random((k,k))*255).astype('u1')).resize((n,n),Image.BICUBIC)).astype(float)*.62+np.asarray(Image.fromarray((R.random((k*4,k*4))*255).astype('u1')).resize((n,n),Image.BICUBIC)).astype(float)*.38)/255
# The old red patches give way to the coat that surrounds them.
red=nd.binary_dilation((c[...,0]>c[...,1]*1.9+14)&(c[...,1]<70),iterations=5); w=(~red).astype(float); b=np.stack([nd.gaussian_filter(c[...,i]*w,14)/np.maximum(1e-3,nd.gaussian_filter(w,14)) for i in range(3)],-1); m=nd.gaussian_filter(red.astype(float),2)[...,None]; c=c*(1-m)+b*m
teeth=np.zeros((n,n),bool); teeth[360:640,0:240]=c[360:640,0:240].min(-1)>150; rose=(c[...,0]>c[...,1]+28)&(c[...,0]>170)&(c[...,2]>c[...,1]); peau=nd.binary_dilation(teeth|rose,iterations=4)
# Hairs: noise combed along the way the coat lies.
y,x=np.mgrid[0:n,0:n].astype(float); vx=(x-512)/512+.16*(nu(9)-.5)*4; vy=(y-150)/700+.25+.16*(nu(9)-.5)*4; l=np.hypot(vx,vy)+1e-6; vx/=l; vy/=l; z=R.random((n,n)); z2=nd.zoom(R.random((n//2+1,n//2+1)),2,order=1)[:n,:n]; h=np.zeros((n,n)); h2=np.zeros((n,n))
for k in range(-8,9): h+=nd.map_coordinates(z,[y+vy*k,x+vx*k],order=1,mode='wrap')*(1-abs(k)/9); h2+=nd.map_coordinates(z2,[y+vy*k*1.3,x+vx*k*1.3],order=1,mode='wrap')*(1-abs(k)/9)
f=lambda a:(a-a.mean())/a.std(); H=np.clip(f(h)*.78+f(h2)*.34,-2.4,2.4); a=nu(5); q=nu(15); t=nu(44)
nu_=np.clip((nu(11)-.60)*8,0,1)*np.clip((t-.25)*4,0,1); k=np.where(peau,0,1)[...,None]
o=c*np.array([1.04,1.0,.95])*(1+.20*H[...,None]*k)+k*7*(1+H[...,None])*np.array([1.05,1,.92]); bare=(np.array([116,92,86])*(.72+.42*q)[...,None])*(1+.06*H[...,None]); o=o*(1-nu_[...,None]*.85*k)+bare*nu_[...,None]*.85*k; o*=(.80+.34*a)[...,None]
s=np.clip((nu(17)-.715)*14,0,1)*np.clip((t-.2)*4,0,1); bord=np.clip((nu(17)*0+s),0,1); s=nd.gaussian_filter(s,1.2); lis=nd.gaussian_filter(s,5); o=o*(1-lis[...,None]*.55)+np.array([44,14,10])*lis[...,None]*.55; o=o*(1-s[...,None]*.92)+(np.array([84,15,12])*(.5+.75*t)[...,None])*s[...,None]*.92
Image.fromarray(np.clip(o,0,255).astype('u1')).save(D+'f/p_chien.webp',quality=88,method=5)
e=H*1.15*k[...,0]*(1-nu_*.8)*(1-s)-s*3.2+t*1.2*nu_; gx,gy=np.gradient(e,axis=1)*.75,np.gradient(e,axis=0)*.75; N=np.dstack([-gx,gy,np.ones((n,n))]); N/=np.linalg.norm(N,axis=2)[...,None]; ro=np.clip(176-22*H*k[...,0],110,235)*(1-nu_*.3); ro=np.where(peau,96,ro)*(1-s)+58*s; r=np.dstack([(N[...,0]*.5+.5)*255,(N[...,1]*.5+.5)*255,ro]); Image.fromarray(np.clip(r,0,255).astype('u1')).save(D+'f/p_chien_n.webp',quality=86,method=5); print('ok')
