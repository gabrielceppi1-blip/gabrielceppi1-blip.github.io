from lire import *
H=H0(); print(H.min(),H.max(), (H<0).mean())
gy,gx=np.gradient(H); sl=np.hypot(gx,gy)
L=np.array([-.6,.7,-.4]); n=np.stack([-gx,np.ones_like(gx),-gy],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); L/=np.linalg.norm(L); s=np.clip(n@L,0,1)
c=np.stack([np.interp(H,[0,5,30,70,144],a) for a in ([90,110,130,150,250],[130,130,110,140,250],[70,80,80,130,255])],-1)*(.3+.9*s[...,None])
w=H<0; d=np.clip(-H/10,0,1)[...,None]; c=np.where(w[...,None],np.array([90,170,200])*(1-d)+np.array([10,40,110])*d,c)
c[(H<0.3)&(H>=0)]=[255,230,80]
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('../vues/h.png')
print(PL.keys()); print({k:len(v) for k,v in PL['inst'].items()})
