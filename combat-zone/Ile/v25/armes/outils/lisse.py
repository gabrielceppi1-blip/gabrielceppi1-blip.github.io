"""Wipes the maker's marks left in two pictures of the 1.9 weapons: new files, never written in place."""
from PIL import Image,ImageFilter
import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';O=S+'v25/armes/f/'
def uni(n,B):
    a=np.array(Image.open(S+'plus21/'+n).convert('RGB')).astype(np.float32);N=a.shape[0]
    for x0,y0,x1,y1 in B:
        b0,b1,d0,d1=[int(v*N) for v in(y0,y1,x0,x1)];q=Image.fromarray(a[b0:b1,d0:d1].astype(np.uint8));m=np.asarray(q.filter(ImageFilter.MedianFilter(31)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32);e=np.minimum(np.minimum(np.arange(b1-b0),np.arange(b1-b0)[::-1])[:,None],np.minimum(np.arange(d1-d0),np.arange(d1-d0)[::-1])[None])/3.;e=np.clip(e,0,1)[...,None];a[b0:b1,d0:d1]=a[b0:b1,d0:d1]*(1-e)+m*e
    Image.fromarray(a.astype(np.uint8)).save(O+'.t.webp',quality=86);__import__('os').rename(O+'.t.webp',O+n);print(n)
uni('ArmeVP45_nor.webp',[(.372,.80,.425,.875),(.60,.80,.672,.885),(.288,.02,.312,.085),(.288,.31,.312,.43),(.522,.37,.545,.47)])
uni('plus_armes_a_ArmeM16_nor.webp',[(.645,.005,.68,.10),(.81,.355,.915,.46)])
