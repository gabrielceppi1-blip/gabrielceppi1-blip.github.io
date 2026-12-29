"""images_pv.py : terre brune et sa frange, pierre plus sombre, beton, choux, tournesols, enseignes -> pret/pv_*.webp"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=S+'petits3/pret/';I1=S+'petits1/pret/pt_';W=np.array([.3,.59,.11],'f4');F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
sv=lambda a,f,q=84:Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5);op=lambda f:np.asarray(Image.open(f).convert('RGB'),'f4');rg=np.random.default_rng(5)
def br(h,w,l,g):
    q=np.fft.ifft2(np.fft.fft2(np.random.default_rng(g).normal(0,1,(h,w)))*np.exp(-((np.fft.fftfreq(h)[:,None]**2+np.fft.fftfreq(w)[None]**2)*2*(math.pi*l)**2))).real;return q/q.std()
a=op(I1+'cour_col.webp');l=a@W;l/=l.mean();t=np.asarray(Image.open(S+'ferme/pret/bo_terre_col.webp').convert('L').resize((768,768)),'f4');t=np.tile(t/t.mean(),(2,2))
k=np.clip(1+(l-1)*1.5,.5,1.5)*np.clip(1+(t-1)*.55,.6,1.45)*(1+.05*br(1536,1536,60,1));T=k[...,None]*np.array((112,87,61),'f4');sv(T,'pv_cour_col.webp',82);print('terre',T.mean((0,1)).round())
w,h=1332,166;x=np.asarray(Image.fromarray(np.clip(T,0,255).astype('u1')).resize((666,666),Image.LANCZOS));x=np.tile(x,(1,2,1))[:h];y=np.linspace(0,1,h)[:,None]
m=y+.17*br(h,w,14,2)+.11*br(h,w,5,3)+.05*br(h,w,2,4);al=(m<.62)*(y<.97)|(y<.05);im=np.dstack([x,al*255]).astype('u1');Image.fromarray(im,'RGBA').resize((1024,128),Image.LANCZOS).save(O+'pv_frange_col.webp',quality=86,method=5,exact=True)
sv(op(S+'ferme/pret/bo_terre_col.webp')*np.array((.50,.47,.45)),'pv_terre_col.webp',80)
p=op(I1+'pie_col.webp');g=(p@W)[...,None];q=(p*.55+g*.45)*np.array((.74,.73,.72))*(1-.10*np.clip(br(1024,1024,40,6),0,2)[...,None]);sv(q,'pv_pie_col.webp',82)
p=op(I1+'taille_col.webp');g=(p@W)[...,None];sv((p*.5+g*.5)*np.array((.80,.79,.77))*(1+.05*br(512,512,9,7)[...,None]),'pv_taille_col.webp',84)
n=1024;c=1+.05*br(n,n,50,8)+.035*br(n,n,8,9)+rg.normal(0,.018,(n,n));z=rg.random((n,n))>.9993;z=np.asarray(Image.fromarray((z*255).astype('u1')).filter(ImageFilter.MaxFilter(5)),'f4')/255;c-=.22*z;xx=np.arange(n)[None];c-=.10*(np.abs(xx%512-256)<2);c-=.05*np.clip(br(n,n//8,3,10).repeat(8,1)[:n,:n],0,2)*np.linspace(.2,1,n)[:,None];sv(c[...,None]*np.array((166,161,150)),'pv_bet_col.webp',82)
# feuille de chou : cote et nervures claires, bord ondule
n=512;y,x=np.mgrid[:n,:n]/n;u=(x-.5)*2;v=1-y;d=np.abs(u);c=np.stack([70+36*v+14*br(n,n,20,11),112+34*v+14*br(n,n,20,11),72+20*v+8*br(n,n,20,11)],-1);ner=np.exp(-(d/.035)**2)
for i in range(7): ner=np.maximum(ner,.75*np.exp(-((v-(.08+i*.13)-.55*d)/.012)**2)*(d<.9))
c=c*(1-.55*ner[...,None])+np.array((196,214,170))*.55*ner[...,None];c*=(1-.25*np.exp(-(v/.12)**2))[...,None];sv(c,'pv_chou_col.webp',84)
# fleur de tournesol (en haut) et feuille (en bas), detourees
n=512;im=Image.new('RGBA',(n,2*n),(226,160,24,0));dr=ImageDraw.Draw(im)
for r0,k_,co in((250,26,(224,150,14)),(236,26,(248,190,30)),(214,24,(255,208,52))):
    for i in range(k_):
        g=2*math.pi*(i+(.5 if k_==26 and r0==236 else 0))/k_;P=[(256+math.cos(g+da)*rr,256+math.sin(g+da)*rr) for rr,da in((100,-.13),(170,-.11),(r0,0),(170,.11),(100,.13))];dr.polygon(P,fill=(*co,255))
dr.ellipse((146,146,366,366),fill=(84,52,24,255))
for i in range(420): r=108*math.sqrt(i/420);g=i*2.39996;x_,y_=256+r*math.cos(g),256+r*math.sin(g);c_=(120,78,34) if r>66 else (62,40,20);dr.ellipse((x_-3,y_-3,x_+3,y_+3),fill=(*c_,255))
P=[(256,1016),(120,930),(70,800),(130,660),(256,524),(382,660),(442,800),(392,930)];a_=np.array(im);a_[n:,:,:3]=(74,118,44);im=Image.fromarray(a_);dr=ImageDraw.Draw(im);dr.polygon(P,fill=(80,128,48,255));dr.line((256,1016,256,540),fill=(150,182,92,255),width=9);[dr.line((256,980-i*70,256+s*(150-i*12),900-i*70),fill=(132,168,80,255),width=5) for i in range(6) for s in(-1,1)]
im.save(O+'pv_soleil_col.webp',quality=86,method=5,exact=True)
# enseignes
bois=np.asarray(Image.open(I1+'bh_col.webp').convert('RGB').resize((1024,340)),'f4')@W;bois=np.tile(bois/bois.mean(),(1,2));B=np.zeros((2048,2048,3),'f4')+np.array((170,40,30));FD=[(46,62,84),(44,88,58),(196,122,22)]
for y0,c in zip((0,340,680),FD): B[y0:y0+340]=np.clip(bois,.6,1.35)[...,None]**.8*np.array(c,'f4')
im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im)
for s,(x0,y0,w_,h_) in{'PÉAGE':(0,0,2048,340),'LE POTAGER':(0,340,2048,340),'CHANTIER':(0,680,2048,340)}.items():
    d.rectangle((x0+16,y0+16,x0+w_-17,y0+h_-17),outline=(240,224,184),width=8);z=h_
    while True:
        fo=ImageFont.truetype(F,z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<w_*.86 and b[3]-b[1]<h_*.62: break
        z-=4
    d.text((x0+w_/2-(b[0]+b[2])/2,y0+h_/2-(b[1]+b[3])/2),s,font=fo,fill=(250,238,208))
im.resize((1024,1024),Image.LANCZOS).save(O+'pv_lettres_col.webp',quality=86,method=5);print('images')
