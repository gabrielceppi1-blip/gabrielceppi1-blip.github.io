"""images_bd.py : ecorce, sol de la cour, bouts de troncs, enseignes -> pret/bd_*.webp"""
import re,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'scierie/';O=D+'pret/';H=D+'essai/ph/';W=np.array([.3,.59,.11],'f4')
_t=open(S+'hameau/donnees/matieres_hb.py',encoding='utf8').read();exec('lis='+_t.split('\nlis=')[1].split('\ndef sort')[0]);exec('def passe'+_t.split('def passe')[1].split('\nfil=')[0])
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
for n,(f,t,ton,k,g) in dict(eco=('pine_bark',768,(136,104,76),.7,.6),cour=('gravelly_sand',1024,(190,164,124),.6,.5)).items():
    a=lis(H+f+'_col.jpg',t);sort(passe(a,ton,k,g),'bd_%s_col.webp'%n,84);sort(lis(H+f+'_nor.jpg',t//2),'bd_%s_nor.webp'%n,80);q=lis(H+f+'_arm.jpg',t//2);q[...,0]=np.maximum(q[...,0],180);q[...,1]=np.clip(q[...,1]*.5+120,170,250);q[...,2]=0;sort(q,'bd_%s_arm.webp'%n,78)
# bout de tronc : cernes, coeur, fentes, ecorce au bord
t=256;y,x=np.mgrid[:t,:t]/(t/2)-1;r=np.hypot(x+.05,y-.03);an=np.arctan2(y,x);rg=np.random.default_rng(4);w=r+.018*np.sin(3*an+1)+.012*np.sin(7*an);c=.5+.5*np.sin(w*95+1.5*np.sin(w*17));l=1.05-.16*c-.22*np.exp(-(r/.16)**2)+rg.normal(0,.035,(t,t))
for a0 in(.4,2.3,-1.7,-2.6): l-=.28*(np.abs(np.angle(np.exp(1j*(an-a0))))<.022/np.maximum(r,.06)*.35)*(r<.8)
im=np.clip(l,.3,1.2)[...,None]*np.array((214,168,112),'f4');im[np.hypot(x,y)>.93]=np.array((112,82,58));sort(im,'bd_bout_col.webp',84)
# enseignes : planches vert bouteille, lettres creme
bois=np.asarray(Image.open(O+'bd_br_col.webp').convert('RGB').resize((1024,340)),'f4')@W;bois=np.tile(bois/bois.mean(),(1,2));B=np.zeros((2048,2048,3),'f4')+np.array((40,74,54));F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
for y0 in(0,340,680): B[y0:y0+340]=np.clip(bois,.6,1.35)[...,None]**.8*np.array((40,76,55),'f4')
B[900:964]=(236,222,186);im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im)
for s,(x0,y0,w_,h_) in{'BOIS-DEBOUT':(0,0,2048,340),'SCIERIE':(0,340,2048,340),'SÉCHAGE':(0,680,1024,200),'BUREAU':(1024,680,1024,200)}.items():
    d.rectangle((x0+16,y0+16,x0+w_-17,y0+h_-17),outline=(226,206,160),width=8 if h_>300 else 6);z=h_
    while True:
        fo=ImageFont.truetype(F,z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<w_*.86 and b[3]-b[1]<h_*.62: break
        z-=4
    d.text((x0+w_/2-(b[0]+b[2])/2,y0+h_/2-(b[1]+b[3])/2),s,font=fo,fill=(244,228,190))
im.save(O+'bd_lettres_col.webp',quality=86,method=5);print('images faites')
# bois eclaircis (rien de sombre) ; sol de cour en grand : 2 x 2 photos, taches douces, copeaux ; traces de roues un ton plus bas
H2=S+'hameau/pret/hb_';g_=np.array((1.20,1.18,1.12),'f4')
for n in('bv','pl','pou'): sort(np.asarray(Image.open(H2+n+'_col.webp').convert('RGB'),'f4')*g_,'bd_%s_col.webp'%n,86)
sort(np.asarray(Image.open(H2+'br_col.webp').convert('RGB'),'f4')*np.array((1.26,1.24,1.17)),'bd_brc_col.webp',86)
a=np.tile(np.asarray(Image.open(O+'bd_cour_col.webp').convert('RGB').resize((768,768),3),'f4'),(2,2,1));t=1536;rg=np.random.default_rng(8)
def doux(s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
a*=(1+.018*doux(150)+.03*doux(30))[...,None];m=np.clip(doux(60)-1.1,0,1)[...,None]*.16;a=a*(1-m)+a*np.array((.80,.76,.72))*m
im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
for _ in range(900):
    x,y,an,l=rg.uniform(0,t),rg.uniform(0,t),rg.uniform(0,3.14),rg.uniform(4,13);c=tuple(int(v*rg.uniform(.85,1.12)) for v in(222,178,118))
    for ox in(-t,0,t):
        for oy in(-t,0,t): d.line((x+ox,y+oy,x+ox+math.cos(an)*l,y+oy+math.sin(an)*l) if 0 else (x+ox,y+oy,x+ox+np.cos(an)*l,y+oy+np.sin(an)*l),fill=c,width=int(rg.integers(2,5)))
im.save(O+'bd_cour_col.webp',quality=82,method=5);sort(np.asarray(im,'f4')*np.array((.90,.88,.85)),'bd_trace_col.webp',78)
for k in('nor','arm'): z=Image.open(O+'bd_cour_%s.webp'%k).convert('RGB');w=Image.new('RGB',(1024,1024));[w.paste(z.resize((512,512),3),(i*512,j*512)) for i in(0,1) for j in(0,1)];w.save(O+'bd_cour_%s.webp'%k,quality=78,method=5)
