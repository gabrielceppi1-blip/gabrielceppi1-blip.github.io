import numpy as np,os
from PIL import Image
n=512;S=2;N=n*S
y,x=np.mgrid[0:N,0:N].astype(float)/S
rng=np.random.default_rng(7)
P=43.0
u=np.stack([x/P,y/P],-1);h=np.array([1,3**.5])
a=np.mod(u,h)-h/2;b=np.mod(u-h/2,h)-h/2
use=((a**2).sum(-1)<(b**2).sum(-1))[...,None];g=np.where(use,a,b);idc=np.floor((u-g)*2+.5)
def hs(v,k): return np.modf(np.abs(np.sin(v[...,0]*k[0]+v[...,1]*k[1])*43758.5453))[0]
r1=hs(idc,(127.1,311.7));r2=hs(idc,(269.5,183.3));r3=hs(idc,(41.3,289.1))
r=.375;d=np.sqrt((g**2).sum(-1));be=np.clip((r+.015-d)/.03,0,1)
m=g/r;q2=np.minimum(1,(m**2).sum(-1));z=np.sqrt(1-q2);nz=z*.85+.15;Nb=np.stack([m[...,0],-m[...,1],nz],-1);Nb/=np.linalg.norm(Nb,axis=-1,keepdims=True)
V=np.array([.10,.12,1.]);V/=np.linalg.norm(V);dv=(Nb*V).sum(-1);f=1-np.abs(dv)
ph=6.2832*(f*1.0+r1*.55)[...,None]+6.2832*np.array([0,.33,.67]);ir=.5+.5*np.cos(ph)
k=(.10+.30*f)[...,None];pe=((1-k)*np.array([.95,.90,.83])+k*ir*np.array([1.05,.92,1.12]))*(.50+.52*z+.12*(r2-.5))[...,None]
ln=np.repeat(rng.random((N//2+1,1)),2,0)[:N]*.6+(rng.random((N,N//40+1)).repeat(40,1)[:,:N])*.4
sw=np.exp(-((x-y*.5-150)/130)**2)
go=np.array([.90,.58,.19])*(.42+.60*ln+.55*sw)[...,None]
se=np.clip((r+.10-d)/.09,0,1)*(1-be);A=go*(1-.78*se)[...,None]*(1-be)[...,None]+pe*be[...,None]
R=2*dv[...,None]*Nb-V
def sp(L,p): L=np.array(L,float);L/=np.linalg.norm(L);return np.maximum(0,(R*L).sum(-1))**p
s1=sp((-.45,.62,.70),70);s2=sp((.62,-.40,.66),26)
E=(np.array([1,.98,.93])*s1[...,None]*1.2+np.array([.95,.74,.5])*s2[...,None]*.24)*be[...,None]
fl=(r2>.95)*be*np.exp(-d*6);E+=fl[...,None]*np.array([1,.97,.9])*.8
c=np.clip(A+E,0,1.3);c=np.clip(c/(1+.10*c)*1.08,0,1)
im=Image.fromarray((c**(1/1.15)*255).astype('uint8')).resize((400,400),Image.LANCZOS)
im.save('f/.nacre.webp',quality=78,method=6);os.replace('f/.nacre.webp','f/menu_vif_nacre.webp');im.save('log/nacre.jpg',quality=88);print(os.path.getsize('f/menu_vif_nacre.webp'))
