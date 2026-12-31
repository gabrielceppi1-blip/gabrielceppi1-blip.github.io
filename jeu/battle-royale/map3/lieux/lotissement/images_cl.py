"""images_cl.py : clins de bois sauge et creme, volets, pierre 2, haie, fleurs, enseigne ; le reste vient de la ferme (memes matieres, copiees sous le nom cl_) -> pret/cl_*.webp"""
import numpy as np,math,shutil,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'lotissement/';O=D+'pret/';W=np.array([.3,.59,.11],'f4');rg=np.random.default_rng(11);FE=S+'ferme/pret/'+'b'+'o_'
for n in('bh','bv','pl','pou','cour','pie','eco'): [shutil.copyfile(FE+n+'_%s.webp'%k,O+'cl_%s_%s.webp'%(n,k)) for k in('col','nor','arm')]
for n in('tui',): [shutil.copyfile(FE+n+'_%s.webp'%k,O+'cl_%s_%s.webp'%(n,k)) for k in('nor','arm')]
for n in('taille','crm','dal','plafond','bout'): shutil.copyfile(FE+n+'_col.webp',O+'cl_%s_col.webp'%n)
lis=lambda f,t=None:np.asarray((lambda i:i if t is None else i.resize((t,t),Image.LANCZOS))(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def teint(a,ton,k=.7,c=.25,lo=.55,hi=1.4): l=a@W;l=np.clip(l/l.mean(),lo,hi)**k;m=np.clip(a/a.reshape(-1,3).mean(0),.6,1.5);return np.array(ton,'f4')*l[...,None]*(1-c+c*m)
def nor(h,s): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return n*127.5+127.5
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
def fini(im,f,col): a=np.asarray(im,'f4');A=a[...,3:]/255;q=np.asarray(im.filter(ImageFilter.GaussianBlur(3)),'f4');k=q[...,3:]/255;c=np.where(A>.05,a[...,:3],np.where(k>.01,q[...,:3]/np.maximum(k,.01),np.array(col,'f4')));c=np.where(k>.01,c,np.array(col,'f4'));Image.fromarray(np.concatenate([np.clip(c,0,255),a[...,3:]],-1).astype('u1'),'RGBA').save(O+f,quality=84,method=5)
# clins : 14 planches qui se recouvrent sur 2 m, ombre sous chaque recouvrement, joints decales
t=1024;N=14;yy,xx=np.mgrid[:t,:t]/t;f=(yy*N)%1;k=(yy*N).astype(int);ton=rg.uniform(-.035,.035,N)[k];g=np.asarray(Image.fromarray(rg.normal(0,1,(t,24)).astype('f4')).resize((t,t),Image.BICUBIC));l=1+ton+.022*g+.02*doux(t,40)-.46*np.exp(-f/.055)+.05*f
for i in range(N):
    for X in rg.uniform(0,1,2): l[(k==i)&(np.abs(xx-X)<.0012)]*=.72
for n,c in(('cls',(140,158,128)),('clc',(226,212,182))): sort(np.array(c,'f4')*l[...,None],'cl_%s_col.webp'%n,86)
h=(f**1.0)*.55+.012*g;sort(nor(np.asarray(Image.fromarray(h.astype('f4')).resize((512,512))),2.2),'cl_clins_nor.webp',84);a=np.zeros((64,64,3),'f4');a[...,0]=235;a[...,1]=205;sort(a,'cl_clins_arm.webp')
sort(teint(lis(O+'cl_bv_col.webp'),(150,72,54),.75,.12),'cl_rv_col.webp',85);sort(teint(lis(O+'cl_bv_col.webp'),(112,134,104),.7,.10),'cl_sa_col.webp',85)
sort(teint(lis(O+'cl_pie_col.webp'),(214,204,180),.8,.2),'cl_pi2_col.webp',86);sort(teint(lis(FE+'tui_col.webp'),(164,112,90),.75,.35),'cl_tui_col.webp',84)
# briques plus claires et bitume gris chaud (rien de sombre)
sort(teint(lis(S+'batir/pret/im_rouge_col.webp'),(178,106,84),.75,.3),'cl_brq_col.webp',86);sort(teint(lis(S+'batir/pret/im_chamois_col.webp'),(208,172,132),.75,.3),'cl_bra_col.webp',86);sort(teint(lis(S+'batir/vue/img/route.webp'),(138,132,122),.7,.25),'cl_rue_col.webp',84)
# haie : feuilles serrees, en couches (1,2 m)
VR=[(92,124,62),(108,142,74),(80,108,54),(124,156,88)]
def feuille(d,x,y,a,L,c,gr=.34):
    q=[(0,0)]+[(s,e*gr*math.sin(math.pi*min(1,s*.94+.06))) for e,R_ in((1,range(1,8)),(-1,range(7,0,-1))) for i in R_ for s in(i/8,)]+[(0,0)];q.insert(8,(1.,0));d.polygon([(x+(u*math.cos(a)-v*math.sin(a))*L,y+(u*math.sin(a)+v*math.cos(a))*L) for u,v in q],fill=c);d.line((x,y,x+math.cos(a)*L*.9,y+math.sin(a)*L*.9),fill=tuple(int(v*.84) for v in c[:3])+c[3:],width=2)
t=768;im=Image.new('RGB',(t,t),(52,84,38));d=ImageDraw.Draw(im);n=5200
for i in range(n):
    x,y=rg.uniform(0,t,2);a=rg.uniform(0,6.3);L=rg.uniform(20,36);k=.62+.44*i/n+rg.uniform(-.07,.07);c=tuple(int(min(255,v*k)) for v in VR[rg.integers(4)])
    for ox in(-t,0,t):
        for oy in(-t,0,t): -40<x+ox<t+40 and -40<y+oy<t+40 and feuille(d,x+ox,y+oy,a,L,c)
p=np.asarray(im,'f4');sort(p,'cl_haie_col.webp',80);sort(nor(np.asarray(Image.fromarray((p@W/255).astype('f4')).resize((384,384))),1.8),'cl_haie_nor.webp',76)
# frange de la haie (1,2 x 0,3 m) et massif de fleurs (2 x 0,6 m), decoupes
w,h=1024,256;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
for i in range(560):
    x=rg.uniform(0,w);y=h-rg.uniform(0,.62)**1.2*h;a=-math.pi/2+rg.normal(0,.7);k=.78+.3*i/560;c=tuple(int(min(255,v*k)) for v in VR[rg.integers(4)])+(255,);L=rg.uniform(34,62)
    for ox in(-w,0,w): -70<x+ox<w+70 and feuille(d,x+ox,y,a,L,c)
fini(im,'cl_fra_col.webp',(92,138,58))
w,h=1536,460;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);FL=[(244,236,214),(214,112,88),(250,246,234),(226,150,120)]
for i in range(760):
    x=rg.uniform(0,w);y=h-rg.uniform(0,.74)*h*(.8+.2*math.sin(x/w*6.283*4));a=-math.pi/2+rg.normal(0,.8);k=.72+.36*i/760;c=tuple(int(min(255,v*k)) for v in VR[rg.integers(4)])+(255,);L=rg.uniform(40,80)
    for ox in(-w,0,w): -90<x+ox<w+90 and feuille(d,x+ox,y,a,L,c,.24)
for i in range(150):
    x=rg.uniform(0,w);y=h*rg.uniform(.12,.62);z=rg.uniform(13,21);c=FL[int(x/w*8)%4]
    for ox in(-w,0,w):
        for q in range(6): b=q*1.047+i;e=(x+ox+math.cos(b)*z*.72,y+math.sin(b)*z*.72);d.ellipse((e[0]-z*.5,e[1]-z*.5,e[0]+z*.5,e[1]+z*.5),fill=tuple(int(v*(.9+.1*(q%2))) for v in c)+(255,))
        d.ellipse((x+ox-z*.34,y-z*.34,x+ox+z*.34,y+z*.34),fill=(240,196,84,255))
fini(im,'cl_fle_col.webp',(92,138,58))
b=lis(O+'cl_bh_col.webp').mean(2);b=np.asarray(Image.fromarray(b).resize((1024,170)));B=np.zeros((1024,1024,3),'f4')+np.array((104,126,98));B[:170]=np.clip(b/b.mean(),.6,1.3)[...,None]**.7*np.array((104,126,98),'f4');B[450:482]=(236,222,186);im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);d.rectangle((8,8,1015,161),outline=(240,226,186),width=4);fo=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',112);q=d.textbbox((0,0),'CLAIR-ALLÉE',font=fo);d.text((512-(q[0]+q[2])/2,85-(q[1]+q[3])/2),'CLAIR-ALLÉE',font=fo,fill=(250,240,212));im.save(O+'cl_lettres_col.webp',quality=86,method=5)
[shutil.copyfile(S+'batir/vue/img/kit_ardoise_%s.webp'%k,O+'kit_ardoise_%s.webp'%k) for k in('col','nor','arm')]
print('images',len(os.listdir(O)))
