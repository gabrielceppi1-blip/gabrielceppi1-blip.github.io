# passe rapide : une ligne par image (déplacement global, zoom, lumière du centre) + attaques du son
import sys,subprocess,numpy as np
src,out=sys.argv[1:3];W,H=160,90
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-vn','-ac','1','-ar','16000','-f','s16le','-'],stdout=subprocess.PIPE).stdout,dtype=np.int16).astype(np.float32)/32768
np.save(out+'_son.npy',a)
p=subprocess.Popen(['ffmpeg','-v','error','-threads','4','-i',src,'-an','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**7)
win=np.outer(np.hanning(64),np.hanning(128));fy=np.fft.fftfreq(64)[:,None];fx=np.fft.rfftfreq(128)[None]
def pc(A,B):
 a=np.fft.rfft2((A-A.mean())*win);b=np.fft.rfft2((B-B.mean())*win);r=a*np.conj(b);r/=np.abs(r)+1e-3;c=np.fft.irfft2(r,s=(64,128));i=np.unravel_index(c.argmax(),c.shape);y,x=i
 def sub(m,l,r):d=l-2*m+r;return 0 if abs(d)<1e-9 else .5*(l-r)/d
 m=c[y,x];dy=y+sub(m,c[y-1,x],c[(y+1)%64,x]);dx=x+sub(m,c[y,x-1],c[y,(x+1)%128]);return(dx-128 if dx>64 else dx),(dy-64 if dy>32 else dy),m
L=[];old=None
while True:
 b=p.stdout.read(W*H*3)
 if len(b)<W*H*3:break
 f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32);g=f.mean(2);t=g[2:66,16:144]
 dx=dy=m=0
 if old is not None:dx,dy,m=pc(t,old)
 c=g[25:65,50:110];jaune=((f[...,0]>225)&(f[...,1]>190)).sum()
 L.append((dx,dy,m,g.mean(),c.mean(),(c>235).sum(),g[50:88,60:100].mean(),np.abs(t-old).mean() if old is not None else 0,jaune,g[28:50,10:150].std()));old=t
np.save(out+'_img.npy',np.array(L,np.float32));print(len(L))
