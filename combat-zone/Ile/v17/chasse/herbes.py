# The ferns of the undergrowth were cut straight at one side of their picture: the clean side is used twice, bent a little so that the two halves differ. python3 herbes.py in out
import sys
import numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGBA'),float).copy();N=512
def clair(cell,cote,force,teinte):
    r,c=cell//4,cell%4;q=a[r*N:(r+1)*N,c*N:(c+1)*N].copy()
    if cote=='d': q=q[:,::-1]
    out=np.zeros_like(q);H=N//2
    out[:,:H]=q[:,:H]
    for x in range(H,N):
        u=(x-H)/H;s=1-force*(u*u*(3-2*u));k=N-1-x  # the mirrored column, shorter and shorter
        ys=np.arange(N);src=N-1-(N-1-ys)/s;i=np.clip(np.floor(src).astype(int),0,N-2);f=(src-i)[:,None]
        col=q[i,k]*(1-f)+q[i+1,k]*f;col[src<0]=0;out[:,x]=col
    # Nothing touches the sides.
    m=np.clip((np.minimum(np.arange(N),N-1-np.arange(N))-5)/6.,0,1);out[...,3]*=m[None,:]
    g=out[...,:3].mean(2,keepdims=True);out[...,:3]=np.clip((out[...,:3]*teinte[1]+g*(1-teinte[1]))*teinte[0],0,255)
    a[r*N:(r+1)*N,c*N:(c+1)*N]=out
clair(5,'g',.16,(1,1));clair(6,'g',.14,(.74,.86));clair(8,'g',.18,(1,1))
# The others: the last pixels of each side go away, along the leaves.
rng=np.random.default_rng(4)
for cell in(0,1,2,3,4,7,11):
    r,c=cell//4,cell%4;b=np.interp(np.arange(N),np.arange(0,N+16,16),rng.random(N//16+1))*14+5;x=np.arange(N)[None,:]
    m=np.clip((np.minimum(x,N-1-x)-b[:,None])/5,0,1);a[r*N:(r+1)*N,c*N:(c+1)*N,3]*=m
# The two young trees were cut flat at the top: they are drawn a little smaller and end in a point, leaf after leaf.
for cell in(9,10):
    r,c=cell//4,cell%4;q=a[r*N:(r+1)*N,c*N:(c+1)*N].copy();im=Image.fromarray(q.clip(0,255).astype('uint8'),'RGBA').resize((int(N*.9),int(N*.9)),Image.LANCZOS);o=np.zeros_like(q);z=np.asarray(im,float);d=N-z.shape[0];o[d:,d//2:d//2+z.shape[1]]=z
    y,x=np.mgrid[0:N,0:N];w=np.sqrt(np.clip((y-d)/150.,0,1))*175+np.interp(y,np.arange(0,N+20,20),rng.random(N//20+2)[:len(np.arange(0,N+20,20))])*26-6;o[...,3]*=np.clip((w-abs(x-N/2))/4,0,1)*(y<N)+(y-d>150)*(1-np.clip((w-abs(x-N/2))/4,0,1));a[r*N:(r+1)*N,c*N:(c+1)*N]=o
Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(sys.argv[2],'webp',quality=90,alpha_quality=95,method=6)
