import time,io,zlib,numpy as np
from base import *
from PIL import Image
try:
    import zopfli.zlib as zz
except Exception as e: print(e);zz=None
import deflate
for n in('plus_vehicules.bin','plus_maison_san_01.bin','perso.bin','m2_voies.bin.gz'):
    b=brut(E[n][3]);
    raw=zlib.decompress(b,15+32) if n.endswith('.gz') else zlib.decompress(b)
    if n.endswith('.gz') and E[n][2]: raw=zlib.decompress(zlib.decompress(b),31)
    t=time.time();c=deflate.zlib_compress(raw,12);t1=time.time()-t;r=''
    if len(raw)<1.2e7: t=time.time();q=zz.compress(raw,numiterations=5);r=(round(len(q)/len(b),4),round(time.time()-t,1))
    print(n,len(raw)//1000,len(b)//1000,'z9',round(len(zlib.compress(raw,9))/len(b),4),'libdeflate12',round(len(c)/len(b),4),round(t1,1),'zopfli5',r)
def ec(a,b): d=np.abs(a.astype(int)-b);return [round(float(d[...,k].mean()),2) for k in range(a.shape[2])],int(np.percentile(d,99)),int(d.max())
for n in('kit_brique_arm.webp','sol_gravier_arm.webp','kit_crepi_arm.webp'):
    b=brut(E[n][3]);im=Image.open(io.BytesIO(b));a=np.array(im)
    for q,aq in((90,80),(85,75),(80,72),(75,70)):
        o=io.BytesIO();t=time.time();im.save(o,'WEBP',quality=q,alpha_quality=aq,method=6,exact=True);x=o.getvalue();print(n,len(b)//1000,(q,aq),len(x)//1000,*ec(a,np.array(Image.open(io.BytesIO(x)))),round(time.time()-t,1))
for n in('kit_brique_nor.webp','sol_gravier_nor.webp','heros_homme_a_n.webp','maison_bardage_nor.webp' if 'maison_bardage_nor.webp' in E else 'p_h_corps_n.webp'):
    if n not in E: continue
    b=brut(E[n][3]);im=Image.open(io.BytesIO(b)).convert('RGB');a=np.array(im)
    for q in(90,85,80,75,65):
        o=io.BytesIO();t=time.time();im.save(o,'WEBP',quality=q,method=6);x=o.getvalue();print(n,len(b)//1000,q,len(x)//1000,*ec(a,np.array(Image.open(io.BytesIO(x)).convert('RGB'))),round(time.time()-t,1))
