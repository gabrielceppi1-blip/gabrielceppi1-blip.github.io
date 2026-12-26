# flux.py <extrait> <sortie.npy> : par image, mouvement du décor (dx,dy en degrés, zoom, roulis en degrés), arme, flamme, croix de touche
import sys,subprocess,numpy as np
src,out=sys.argv[1:3];W,H=944,538;F=W/2/(np.tan(np.radians(32.5))*4/3);N=64
p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',src,'-an','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8)
X=[x for x in range(40,W-N-40,72)];Y=[y for y in range(56,360,60)]
B=[(x,y) for y in Y for x in X if not(y+N>300 and 330<x+N/2<W)] # pas l'arme
B=[(x,y) for x,y in B if not(abs(x+32-W/2)<90 and abs(y+32-H/2)<70) and not(x<230 and y<120)]
A=[(x,y) for y in(330,390,450) for x in(400,464,528,592,656)]
win=np.outer(np.hanning(N),np.hanning(N))
def pc(P,Q):
 a=np.fft.rfft2((P-P.mean((1,2),keepdims=True))*win);b=np.fft.rfft2((Q-Q.mean((1,2),keepdims=True))*win);r=a*np.conj(b);r/=np.abs(r)+30.;c=np.fft.irfft2(r,s=(N,N));k=c.reshape(len(P),-1).argmax(1);y,x=k//N,k%N;i=np.arange(len(P));m=c[i,y,x]
 def s(l,r):d=l-2*m+r;return np.where(np.abs(d)<1e-9,0,.5*(l-r)/np.where(np.abs(d)<1e-9,1,d))
 dy=y+s(c[i,y-1,x],c[i,(y+1)%N,x]);dx=x+s(c[i,y,x-1],c[i,y,(x+1)%N]);return np.where(dx>N/2,dx-N,dx),np.where(dy>N/2,dy-N,dy),m
def cut(g,L):return np.stack([g[y:y+N,x:x+N] for x,y in L])
cx=np.array([x+32-W/2 for x,y in B]);cy=np.array([y+32-H/2 for x,y in B]);O=[];old=None;ref=None
while True:
 b=p.stdout.read(W*H*3)
 if len(b)<W*H*3:break
 f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32);g=f.mean(2);row=[0]*14
 if old is not None:
  dx,dy,m=pc(cut(g,B),cut(old,B));tex=cut(g,B).std((1,2));w=(m>.12)&(tex>6)
  z=r=tx=ty=0
  for it in range(5):
   if w.sum()<8:break
   n=w.sum();M=np.zeros((2*n,4));M[:n,0]=1;M[n:,1]=1;M[:n,2]=cx[w];M[n:,2]=cy[w];M[:n,3]=-cy[w];M[n:,3]=cx[w];v=np.r_[dx[w],dy[w]];q=np.linalg.lstsq(M,v,rcond=None)[0];tx,ty,z,r=q
   e=np.hypot(tx+z*cx-r*cy-dx,ty+z*cy+r*cx-dy);t=max(1.2,1.6*np.median(e[w]));w=(m>.12)&(tex>6)&(e<t)
  ax,ay,am=pc(cut(g,A),cut(old,A));aw=am>.15
  row[:5]=np.degrees(tx/F),np.degrees(ty/F),z,np.degrees(r),w.sum()
  row[5:8]=(np.median(ax[aw]),np.median(ay[aw]),aw.sum()) if aw.sum()>2 else(0,0,0)
 c=g[H//2-60:H//2+130,W//2-90:W//2+110];row[8]=(c>240).sum();row[9]=c.mean()
 # croix de touche : diagonales blanches autour du centre contre leur voisinage
 k=np.arange(5,13);D=lambda o:np.mean([g[H//2+a*k+o*0,W//2+b*k+o] for a in(-1,1) for b in(-1,1)])
 row[10]=D(0)-.5*(D(5)+D(-5));row[11]=g[60:300,60:880].mean();gb=np.abs(np.diff(g[60:300,60:880],axis=1)).mean();row[12]=gb;row[13]=f[...,0].mean()-f[...,2].mean()
 O.append(row);old=g
np.save(out,np.array(O,np.float32));print(src,len(O))
