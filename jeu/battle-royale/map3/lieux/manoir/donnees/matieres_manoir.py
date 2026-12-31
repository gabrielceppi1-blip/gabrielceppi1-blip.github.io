"""matieres_manoir.py : images du manoir (29 dec., morceau « manoir ») : pierre claire en grand appareil, pierre de taille unie, ardoise chaude, parquets cires, marbre chaud, acajou sombre, velours, tableaux vernis. Partent de nos images (avant_dehors/, avant_interieurs/, kit batir)."""
from PIL import Image,ImageFilter;import numpy as np,json
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';M=S+'manoir/';O=M+'pret/';K=S+'batir/pret/'
lis=lambda f,t=None:np.asarray((lambda i:i.resize((t,t),3) if t else i)(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
W=np.array([.3,.59,.11],'f4')
def passe(a,ton,k,garde=.3):
    l=a@W;r=(l/l.mean())**k;c=a-l[...,None];c-=c.mean((0,1));return r[...,None]*np.array(ton,'f4')+garde*c
a=lis(M+'avant_interieurs/ml_pierre_col.webp');l=a@W;m=np.median(l);j=np.clip((m*.80-l)/45,0,1)[...,None]      # j : les joints
sort(np.array((200,178,138),'f4')+.42*np.clip(a-a.mean((0,1)),-40,40)*(1-j)-np.array((66,60,50),'f4')*j,'ml_mur_col.webp',86)
sort(passe(lis(K+'im_enduit_col.webp',512),(224,208,174),.75),'ml_taille_col.webp')
sort(passe(lis(M+'avant_dehors/ml_ardoise_col.webp'),(125,111,93),1.05,.25),'ml_ardoise_col.webp')
sort(passe(lis(M+'avant_interieurs/ml_parquet_col.webp'),(150,108,70),.62,.45),'ml_parquet2_col.webp');sort(passe(lis(S+'vertige/pret/vt_parquet_col.webp'),(146,107,72),.7,.45),'ml_plancher_col.webp')
sort(passe(lis(M+'avant_interieurs/ml_marbre_col.webp'),(152,138,113),.7,.4),'ml_marbre2_col.webp');sort(passe(lis(M+'avant_interieurs/ml_acajou_col.webp'),(92,58,40),1.1,.5),'ml_acajou2_col.webp')
sort(np.random.default_rng(9).normal(1,.05,(64,64))[...,None]*np.array((150,108,52),'f4'),'ml_laiton_col.webp')
t=256;x=np.arange(t)/t*2*np.pi;f=.74+.17*np.sin(x*3+.6*np.sin(x))+.09*np.sin(x*7+1);r=np.random.default_rng(3).normal(1,.035,(t,t));sort((f[None]*r)[...,None]*np.array((120,32,28),'f4'),'ml_velours_col.webp')
im=Image.open(M+'avant_interieurs/ml_signes_col.webp').convert('RGBA');b=np.asarray(im,'f4').copy();rg=np.random.default_rng(5)
for n,(x0,y0,w,h) in json.load(open(M+'donnees/signes.json')).items():
    if n not in('p0','p1','p2','p3','q0','q1','q2','q3','q4','grand'): continue
    e=int(min(w,h)*.09);z=b[y0+e:y0+h-e,x0+e:x0+w-e,:3];H,L=z.shape[:2];q=Image.fromarray(z.astype('u1')).filter(ImageFilter.GaussianBlur(2));B_=np.asarray(q.filter(ImageFilter.ModeFilter(7)),'f4')
    yy,xx=np.mgrid[-1:1:H*1j,-1:1:L*1j];v=np.clip(1.12-.55*(xx**2+yy**2),.35,1);n1=np.asarray(Image.fromarray((rg.random((max(4,H//10),max(4,L//5)))*255).astype('u1')).resize((L,H),3),'f4')/255;l=B_@W
    c=(B_*.55+l[...,None]*.45)*np.array((1.05,.86,.60),'f4');b[y0+e:y0+h-e,x0+e:x0+w-e,:3]=np.clip(c*v[...,None]*(.72+.5*n1[...,None])+rg.normal(0,4,(H,L,1)),0,255)
Image.fromarray(np.clip(b,0,255).astype('u1')).save(O+'ml_signes_col.webp',quality=88,method=5,exact=True)
print('images ok')
