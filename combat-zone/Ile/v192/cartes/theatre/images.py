# Our own pictures: the soft beam of a stage light (alpha), and a marble floor laid in diamonds, cream and dark green (veins: marble_01, Poly Haven, CC0).
import numpy as np
from PIL import Image
I='/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/'; rs=np.random.RandomState(4)
H,W=256,128; u=(np.arange(W)+.5)/W*2-1; v=1-(np.arange(H)+.5)/H
def flou(a,sx,sy):
    for ax,s in ((1,sx),(0,sy)):
        k=np.exp(-.5*(np.arange(-3*s,3*s+1)/s)**2); k/=k.sum(); a=np.apply_along_axis(lambda r:np.convolve(np.pad(r,3*s,'wrap'),k,'valid'),ax,a)
    return a
n=flou(rs.rand(H,W),2,16); n=(n-n.mean())/n.std(); m=flou(rs.rand(H,W),5,5); m=(m-m.mean())/m.std()
a=np.clip(1-u[None]**2,0,1)**2.4*np.minimum(1,v[:,None]/.09)*(1/(1+2.4*v[:,None]))*np.clip((1-v[:,None])/.62,0,1)**.8*(1+.075*n+.06*m); a=np.clip(a,0,1); a[:,0]=a[:,-1]=0; a[0]=0; a[-1]=0
o=np.full((H,W,4),255,np.uint8); o[...,3]=(a*255+.5).astype(np.uint8); Image.fromarray(o,'RGBA').save(I+'esct_theatre_faisceau_d.webp','WEBP',quality=60,alpha_quality=88,exact=True,method=6)
T=1024; src=np.asarray(Image.open('/tmp/claude-0/s/676820219990/scratchpad/v192/outils/tex/marble_01_d.jpg').convert('RGB'),np.float32)/255; C=[src[935:1360,655:1080].mean(2),src[935:1360,1230:1655].mean(2)]; C=[np.asarray(Image.fromarray(((c-c.mean())*2.6*127+128).clip(0,255).astype(np.uint8)).resize((512,512),Image.LANCZOS),np.float32)/127-1.008 for c in C]
y,x=np.mgrid[0:T,0:T]; t=T/4; p,q=(x+y)/t/1.,(x-y)/t/1.; i,j=np.floor(p).astype(int),np.floor(q).astype(int); fu,fv=p-i,q-j; paire=(i+j)%2; key=((i%4)*7+(j%4)*13)
out=np.zeros((T,T,3),np.float32); nor=np.zeros((T,T,2),np.float32); g=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))
for k in np.unique(key*2+paire):
    w=(key*2+paire)==k; r=np.random.RandomState(int(k)); c=C[r.randint(2)]; ox,oy=r.randint(0,240,2); a_,b_=fu[w],fv[w]; a_=1-a_ if r.rand()<.5 else a_; s=c[(oy+a_*260).astype(int),(ox+b_*260).astype(int)]; l=r.uniform(.93,1.06); out[w]=(np.array([.86,.82,.74])*l+s[:,None]*.22 if k%2==0 else np.array([.20,.235,.215])*l+np.abs(s)[:,None]*.20*np.array([1,1.02,.95]))
jo=np.clip(1-g/.012,0,1)[...,None]; out=out*(1-jo)+np.array([.34,.32,.29])*jo; sal=flou(rs.rand(256,256),9,9); sal=(sal-sal.min())/(sal.max()-sal.min()); sal=np.asarray(Image.fromarray((sal*255).astype(np.uint8)).resize((T,T),Image.BICUBIC),np.float32)/255; out*=(.86+.2*sal)[...,None]; Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(I+'esct_theatre_marbre_d.webp','WEBP',quality=74,method=6)
h=np.clip(g/.02,0,1); h=np.asarray(Image.fromarray((h*255).astype(np.uint8)).resize((512,512),Image.LANCZOS),np.float32)/255; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.9; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.9; N=np.dstack([-gx,gy,np.ones_like(h)]); N/=np.linalg.norm(N,axis=2,keepdims=True); Image.fromarray(((N*.5+.5)*255).astype(np.uint8)).save(I+'esct_theatre_marbre_n.webp','WEBP',quality=80,method=6)
import os; print([(f,os.path.getsize(I+f)) for f in ('esct_theatre_faisceau_d.webp','esct_theatre_marbre_d.webp','esct_theatre_marbre_n.webp')])
Image.open(I+'esct_theatre_marbre_d.webp').save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/theatre/tmp/marbre.jpg'); Image.fromarray(o[...,3]).save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/theatre/tmp/faisceau.jpg')
# A damask of our own: an ogee net and a pomegranate in two tones, the weave of the cloth and the wear of a century.
from PIL import ImageDraw,ImageFilter
import math
N=512; K=3; g=Image.new('L',(N*K,N*K),0); d=ImageDraw.Draw(g)
def feuille(cx,cy,a,l,w,v=255):
    p=[]; 
    for s in (1,-1):
        for t in (np.linspace(0,1,14) if s>0 else np.linspace(1,0,14)): r=math.sin(t*math.pi)**.8*w*(1-.35*t); x,y=t*l,s*r; p.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)))
    d.polygon(p,fill=v)
def motif(cx,cy):
    U=N*K/2; up=-math.pi/2
    for i in range(7): a=up+(i-3)*.42; feuille(cx,cy+U*.06,a,U*(.34-.035*abs(i-3)),U*.050)
    d.ellipse([cx-U*.085,cy-U*.06,cx+U*.085,cy+U*.14],fill=0); d.ellipse([cx-U*.062,cy-U*.035,cx+U*.062,cy+U*.115],fill=255)
    for s in (-1,1):
        feuille(cx,cy+U*.12,math.pi/2-s*.95,U*.30,U*.055); feuille(cx,cy+U*.14,math.pi/2-s*.42,U*.20,U*.035); feuille(cx+s*U*.13,cy+U*.02,up+s*1.05,U*.16,U*.032)
    d.line([(cx,cy+U*.12),(cx,cy+U*.33)],fill=255,width=int(U*.016))
for a in (-1,0,1,2):
    for b in (-1,0,1,2): [motif((a+p_)*N*K,(b+q_-.012)*N*K) for p_,q_ in ((0,.25),(0,.75),(.5,.25),(.5,.75),(.25,0),(.25,.5),(.75,0),(.75,.5))]
y=np.linspace(-N*K*.25,N*K*1.25,400)
for k in range(-2,6):          # the ogee net
    for s in (-1,1):
        for off,w in ((0,6),(15,2),(-15,2)):
            x=k*N*K/2+s*(N*K*.25*np.sin(2*np.pi*y/(N*K))*1.)+N*K*.0+off*s; d.line(list(zip(x.tolist(),y.tolist())),fill=255,width=w*K//2)
g=np.asarray(g.resize((N,N),Image.LANCZOS),np.float32)/255; g=np.asarray(Image.fromarray((g*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)),np.float32)/255
yy,xx=np.mgrid[0:N,0:N]; tr=(.5+.5*np.sin(2*np.pi*xx/4))*(g>.5)+(.5+.5*np.sin(2*np.pi*yy/4))*(g<=.5); us=flou(rs.rand(N,N),14,30); us=(us-us.mean())/us.std(); fin=flou(rs.rand(N,N),1,3); fin=(fin-fin.mean())/fin.std()
v=.74+.15*g+.035*(tr-.5)+.030*us+.018*fin; Image.fromarray((np.clip(np.dstack([v,v*.985,v*.97]),0,1)*255).astype(np.uint8)).save(I+'esct_theatre_damas_d.webp','WEBP',quality=72,method=6)
h=g*.9+tr*.10; h=np.asarray(Image.fromarray((h*255).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.55; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.55; M=np.dstack([-gx,gy,np.ones_like(h)]); M/=np.linalg.norm(M,axis=2,keepdims=True); Image.fromarray(((M*.5+.5)*255).astype(np.uint8)).save(I+'esct_theatre_damas_n.webp','WEBP',quality=76,method=6)
print(os.path.getsize(I+'esct_theatre_damas_d.webp'),os.path.getsize(I+'esct_theatre_damas_n.webp')); a=Image.open(I+'esct_theatre_damas_d.webp'); b=Image.new('RGB',(1024,1024)); [b.paste(a,(i*512,j*512)) for i in (0,1) for j in (0,1)]; b.save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/theatre/tmp/damas.jpg')
