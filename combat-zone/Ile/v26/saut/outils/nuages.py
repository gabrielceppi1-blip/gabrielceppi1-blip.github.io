"""python nuages.py : from the photographs of skies, the clouds alone: red = how much light they show, green = how thick they are, blue = fine detail. They are lit again by the hour."""
import numpy as np
from PIL import Image,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/v26/saut/data/';H=1088;W=4096
def lis(n): v=np.asarray(Image.open(S+f'ciel26_{n}.webp').convert('RGB'),np.float32)/255;return v*v*8
s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fl(a,r): return np.asarray(Image.fromarray(a.astype(np.float32)).filter(ImageFilter.GaussianBlur(r))) if 0 else __import__('scipy.ndimage',fromlist=['x']).gaussian_filter(a,(r,r),mode=('nearest','wrap'))
el=90-np.arange(H)/H*95.625;az=np.arange(W)/W
def fait(n,sortie,soleil,plein=False,lo=.10,hi=.62):
    c=lis(n);l=c@np.array([.25,.6,.15],np.float32);r=(c[...,2]-c[...,0])/np.maximum(c[...,2],1e-3)
    a0,e0=soleil;d=np.arccos(np.clip(np.sin(np.radians(el))[:,None]*np.sin(np.radians(e0))+np.cos(np.radians(el))[:,None]*np.cos(np.radians(e0))*np.cos((az-a0)*2*np.pi)[None],-1,1))*57.3
    if plein: a=np.ones_like(l);b=l
    else:
        ref=np.percentile(np.where(d>25,r,np.nan)[:,::8],0,axis=1) if 0 else np.nanpercentile(np.where(d>22,r,np.nan)[:,::8],88,axis=1);ref=np.maximum(fl(np.repeat(ref[:,None],4,1),18)[:,0],.12);a=1-r/ref[:,None];a=s(lo,hi,a)*s(3.,11.,d);b=l
    m=a>.5 if not plein else a>0;g=fl(np.where(m,b,0),60)/np.maximum(fl(m.astype(np.float32),60),1e-3);# local mean: the light of the old sun is taken away, the shape stays
    q=np.log2(np.maximum(b,1e-3)/np.maximum(g,1e-3));glob=np.log2(np.maximum(g,1e-3)/np.median(g[m]));sh=np.clip(.5+.30*q+.10*np.clip(glob,-1.5,1.5),0,1);de=np.clip(.5+.8*(q-fl(q,3)),0,1)
    o=np.dstack([sh,a,de]);im=Image.fromarray((o*255).astype(np.uint8));im.save(S+sortie+'.webp',quality=90,method=5);im.resize((2048,544),Image.LANCZOS).save(S+sortie+'_p.webp',quality=84);import os;print(sortie,'couvre %.2f'%a[:900].mean(),os.path.getsize(S+sortie+'.webp')//1024,'Ko')
fait('c_leger','nuees26_leger',(.5947,48.2));fait('c_haut','nuees26_haut',(.6025,12.3),lo=.05,hi=.55);fait('c_gros','nuees26_gros',(.6006,7.4),lo=.05,hi=.5);fait('c_plein','nuees26_plein',(.58,22.9),plein=True)
