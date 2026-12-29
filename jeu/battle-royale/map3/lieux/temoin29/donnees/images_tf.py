"""images_tf.py : tole a joints debout vert d'eau, fer vert d'eau, lettres peintes de TOLE-FROIDE. Se relance sans degat."""
import numpy as np,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/pret/';r=np.random.default_rng(4);N=1024
g=np.asarray(Image.open(P+'tf_creme_col.webp').convert('L').resize((N,N)),float);g=np.clip(g/g.mean(),.80,1.12);nr=np.asarray(Image.open(P+'tf_peint_nor.webp').convert('RGB').resize((N,N)),float)/127.5-1
def fl(a,k): return np.asarray(Image.fromarray(((a-a.min())/(np.ptp(a)+1e-9)*255).astype('u1')).filter(ImageFilter.GaussianBlur(k)),float)/255
x=np.arange(N);d=(x+128)%256-128;v=np.repeat(np.array([1.,.955,1.03,.98]),256)[None];v=np.roll(v,128,1);st=np.asarray(Image.fromarray((r.random((8,N))*255).astype('u1')).resize((N,N),Image.BICUBIC),float)/255
c=(.55*g+.45)*v*(.95+.10*st)*np.where((d>3)&(d<9),.66,1.)[None]*np.where((d<-1)&(d>-7),1.13,1.)[None]
for k in range(4):
    y=int(r.integers(40,N-40));a,b=(k*256-125)%N,(k*256+125)%N;m=np.zeros(N,bool)
    if a<b: m[a:b]=1
    else: m[a:]=1;m[:b]=1
    c[y:y+3,m]*=.72;c[y+3:y+5,m]*=1.08
def ecr(c,t,n,s=N): Image.fromarray(np.clip(c[...,None]*np.array(t,float),0,255).astype('u1')).resize((s,s),Image.LANCZOS).save(P+n,quality=88)
ecr(c,(128,172,157),'tf_zinc_col.webp');ecr(g,(112,160,146),'tf_fer_col.webp',512)
dh=-d/18.*np.exp(-(d/7.)**2)*2.6;n=np.stack([nr[...,0]*.5-dh[None],nr[...,1]*.5,np.ones((N,N))],2);n/=np.linalg.norm(n,axis=2)[...,None];Image.fromarray(((n+1)*127.5).astype('u1')).save(P+'tf_zinc_nor.webp',quality=92)
F=sorted([q for q in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'LiberationSansNarrow-Bold.' in q or 'LiberationSans-Bold.' in q],key=len,reverse=True)[0]
CEL=dict(nomg=(0,0,1024,160,'TÔLE-FROIDE',0),tole=(0,160,512,192,'TÔLE',0),froide=(512,160,512,192,'FROIDE',0),h7=(0,352,512,128,'HALLE 7',1),h12=(512,352,512,128,'HALLE 12',1),bureaux=(0,480,512,128,'BUREAUX',1),glaciere=(512,480,512,128,'GLACIÈRE',1),quai=(0,608,512,128,'QUAI NORD',1))
A=np.zeros((768,1024,4),'u1');us=fl(r.random((768,1024)),2.2);us=(us-us.mean())/us.std()
for k,(a,b,w,h,t,pl) in CEL.items():
    s=3;im=Image.new('L',(w*s,h*s),0);dr=ImageDraw.Draw(im);f=ImageFont.truetype(F,300);q=dr.textbbox((0,0),t,font=f);tw,th=q[2]-q[0],q[3]-q[1];L=Image.new('L',(tw+8,th+8),0);ImageDraw.Draw(L).text((4-q[0],4-q[1]),t,font=f,fill=255);e=int(h*s*(.20 if pl else .07));ww=min(w*s-2*e,int((h*s-2*e)*tw/th*(1.25 if pl else 1.6)));L=L.resize((ww,h*s-2*e),Image.LANCZOS);im.paste(L,((w*s-ww)//2,e));m=np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
    if pl: bd=np.zeros((h,w),bool);bd[8:12,8:-8]=bd[-12:-8,8:-8]=1;bd[8:-8,8:12]=bd[8:-8,-12:-8]=1;m=np.maximum(m,bd);z=np.zeros((h,w,4));z[...,:3]=np.array([52,92,82])+(np.array([240,232,208])-np.array([52,92,82]))*m[...,None];z[...,3]=255;z[:2]=z[-2:]=0;z[:,:2]=z[:,-2:]=0
    else: z=np.zeros((h,w,4));z[...,:3]=(44,82,73);z[...,3]=255*m*np.clip(1.25+us[b:b+h,a:a+w]*.22,.35,1.)
    A[b:b+h,a:a+w]=np.clip(z,0,255)
A[A[...,3]==0,:3]=(44,82,73);Image.fromarray(A,'RGBA').save(P+'tf_lettres_col.webp',quality=92,exact=True);print('images',F.split('/')[-1])

# carrelage des halles froides : damier creme et vert d'eau, joints sombres, use
n=8;p=N//n;i,j=np.meshgrid(np.arange(N)//p,np.arange(N)//p,indexing='ij');vt=.93+.12*r.random((n,n))[i,j];dam=((i+j)%2)[...,None];col=np.where(dam,np.array([146,182,168.]),np.array([222,215,196.]))*vt[...,None]*(.72*g+.28)[...,None]*(1-.10*np.clip((fl(r.random((N,N)),9)-.5)*2,0,1))[...,None]
a,b=np.arange(N)%p,np.arange(N)%p;jo=np.minimum(np.minimum(a,p-1-a)[:,None],np.minimum(b,p-1-b)[None]);col=np.where((jo<2)[...,None],col*.0+np.array([112,112,104.]),col);Image.fromarray(np.clip(col,0,255).astype('u1')).save(P+'tf_carreaux_col.webp',quality=88)
hh=np.clip(jo/5.,0,1);gy,gx=np.gradient(hh);nn=np.stack([-gx*1.6+nr[...,0]*.15,gy*1.6+nr[...,1]*.15,np.ones((N,N))],2);nn/=np.linalg.norm(nn,axis=2)[...,None];Image.fromarray(((nn+1)*127.5).astype('u1')).save(P+'tf_carreaux_nor.webp',quality=90);print('carreaux')
