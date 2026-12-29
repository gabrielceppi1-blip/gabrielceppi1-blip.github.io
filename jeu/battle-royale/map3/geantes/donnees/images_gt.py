"""images_gt.py : carrelages, et une planche peinte par nous (numeros d etage, noms, tableaux, tapis, plans, livres) -> pret/gt_*.webp, lettres_gt.py"""
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'geantes/';O=D+'pret/';rg=np.random.default_rng(11)
def sort(a,f,q=86): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
F_='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';FS='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
VERT,CRE,OR,BRI,NUIT,OCR=(38,74,56),(238,226,198),(190,146,70),(150,62,44),(44,66,92),(196,140,66)
t=1024;yy,xx=(np.mgrid[0:t,0:t]+.5)/128;k=(np.floor(xx)+np.floor(yy))%2;f=np.minimum(np.minimum(xx%1,1-xx%1),np.minimum(yy%1,1-yy%1));v=(1+rg.uniform(-.05,.05,(8,8)))[np.floor(yy).astype(int),np.floor(xx).astype(int)]
for n,a,b in(('damier',(228,218,194),(70,96,82)),('tomette',(206,186,152),(158,92,66))): sort(np.where(k[...,None]==0,np.array(a,'f4'),np.array(b,'f4'))*(v*(1-.4*np.exp(-(f/.012)**2))*(1+.03*doux(t,20)+.02*doux(t,4)))[...,None],'gt_%s_col.webp'%n)
im=Image.new('RGB',(2048,2048),CRE);d=ImageDraw.Draw(im);CEL={}
def tx(s,x0,y0,w_,h_,co,fo=F_,mx=.84,my=.6):
    z=int(h_*1.3)
    while True:
        q=d.textbbox((0,0),s,font=ImageFont.truetype(fo,z))
        if q[2]-q[0]<w_*mx and q[3]-q[1]<h_*my: break
        z-=2
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=ImageFont.truetype(fo,z),fill=co)
CO=(VERT,BRI,NUIT,OCR)
for i in range(17):       # numeros : 9 par ligne de 224
    x,y=i%9*224,i//9*224;CEL['n%d'%i]=(x,y,224,224);d.rectangle((x,y,x+223,y+223),fill=CO[i%4]);d.rectangle((x+10,y+10,x+213,y+213),outline=CRE,width=5);tx(str(i) if i else 'RDC',x,y,224,224,CRE,FS,.7,.56)
def plaque(n,s,x,y,w,h,fo,co,f2=F_): CEL[n]=(x,y,w,h);d.rectangle((x,y,x+w-1,y+h-1),fill=fo);d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=co,width=5);tx(s,x,y,w,h,co,f2)
plaque('ainee',"L’AÎNÉE",0,450,1024,200,VERT,(226,190,110));plaque('cadette',"LA CADETTE",1024,450,1024,200,VERT,CRE)
for i,(n,s) in enumerate((('courrier','COURRIER'),('gardien','GARDIEN'),('linge','BUANDERIE'),('toit','TOIT ▲'))): plaque(n,s,i*512,652,512,120,CRE,VERT,FS)
def tab(n,x,y,w,h,fn): CEL[n]=(x,y,w,h);q=Image.new('RGB',(w,h),CRE);fn(ImageDraw.Draw(q),w,h);im.paste(q.filter(ImageFilter.GaussianBlur(1.1)),(x,y))
def pays(ciel,sol,sh):
    def f(q,w,h):
        r=np.random.default_rng(sh)
        for j in range(h): a=j/h;q.line((0,j,w,j),fill=tuple(int(c*(1-a)+e*a) for c,e in zip(ciel,(246,226,184))))
        q.ellipse((w*.62,h*.18,w*.62+h*.2,h*.38),fill=(250,238,206))
        for k_ in range(5):
            y0=h*(.42+.12*k_);p=r.uniform(0,6);P=[(x,y0+math.sin(x/w*5+p)*h*.05+math.sin(x/w*13+p*2)*h*.015) for x in range(0,w+9,8)];g=.55+.14*k_;q.polygon(P+[(w,h),(0,h)],fill=tuple(int(c*(1.35-g*.6)) for c in sol))
        for k_ in range(26): x,y=r.uniform(0,w),r.uniform(h*.6,h*.95);q.line((x,y,x,y-r.uniform(8,26)),fill=tuple(int(c*.5) for c in sol),width=3)
    return f
def formes(c1,c2,sh):
    def f(q,w,h):
        r=np.random.default_rng(sh);q.rectangle((0,0,w,h),fill=(236,226,204))
        for k_ in range(9): x,y,s=r.uniform(0,w),r.uniform(0,h),r.uniform(.12,.34)*h;c=(c1,c2,(222,184,104),(70,70,66))[k_%4];(q.ellipse if k_%2 else q.rectangle)((x-s/2,y-s/2,x+s/2,y+s/2),fill=c)
    return f
def ville(q,w,h):
    q.rectangle((0,0,w,h),fill=(224,198,150));r=np.random.default_rng(3)
    for k_ in range(3):
        x=0
        while x<w: b=int(r.uniform(18,46));e=r.uniform(.2,.6)*h*(1-.2*k_);c=int(150-40*k_);q.rectangle((x,h-e-20*k_,x+b,h),fill=(c,int(c*.72),int(c*.55)));[q.point((x+u_,h-e+v_),fill=(244,220,150)) for u_ in range(5,b-4,7) for v_ in range(8,int(e),10)];x+=b+3
def plan(q,w,h):
    q.rectangle((0,0,w,h),fill=(44,78,116));[q.line((i,0,i,h),fill=(62,98,138)) for i in range(0,w,16)];[q.line((0,i,w,i),fill=(62,98,138)) for i in range(0,h,16)]
    for a in((.1,.12,.42,.9),(.55,.25,.9,.9)): q.rectangle((a[0]*w,a[1]*h,a[2]*w,a[3]*h),outline=(232,238,244),width=3);[q.line((a[0]*w,y,a[2]*w,y),fill=(200,214,228)) for y in range(int(a[1]*h),int(a[3]*h),14)]
for i,(n,fn) in enumerate((('t0',pays((120,160,196),(84,116,72),1)),('t1',formes(BRI,NUIT,2)),('t2',ville),('t3',pays((214,150,110),(120,76,58),4)),('t4',formes(VERT,OCR,5)),('t5',plan),('t6',pays((150,180,190),(60,96,110),7)),('t7',formes(NUIT,BRI,8)))): tab(n,i%4*512,780+i//4*340,512,340,fn)
def tapis(a,b,c):
    def f(q,w,h):
        q.rectangle((0,0,w,h),fill=a);[q.rectangle((m,m,w-m,h-m),outline=co,width=l) for m,co,l in((10,c,8),(30,b,10),(52,c,4))]
        for i in range(5): x=w*(i+1)/6;q.polygon([(x,h*.28),(x+w*.06,h/2),(x,h*.72),(x-w*.06,h/2)],fill=b if i%2 else c,outline=CRE)
    return f
for i,c in enumerate((((140,48,40),(60,60,70),(226,200,150)),((52,78,70),(196,150,84),(232,220,190)),((62,80,112),(170,80,58),(230,214,180)),((176,128,70),(94,56,40),(238,226,198)))): tab('r%d'%i,i*512,1470,512,300,tapis(*c))
def livres(q,w,h):
    r=np.random.default_rng(9);q.rectangle((0,0,w,h),fill=(40,28,20));x=2
    while x<w-4: b=int(r.uniform(9,24));e=int(h*r.uniform(.68,.94));c=[(120,60,46),(50,80,68),(58,72,104),(190,150,92),(220,206,176),(92,66,52),(150,48,42)][r.integers(7)];q.rectangle((x,h-e,x+b-2,h),fill=c);q.line((x+2,h-e*.8,x+b-4,h-e*.8),fill=(228,206,150),width=3);x+=b
tab('livres',0,1780,1024,130,livres)
def boites(q,w,h):
    q.rectangle((0,0,w,h),fill=(150,112,60))
    for i in range(8):
        for j in range(4): x,y=i*w/8,j*h/4;q.rectangle((x+4,y+4,x+w/8-4,y+h/4-4),fill=(196,154,88),outline=(110,78,40),width=2);q.rectangle((x+16,y+14,x+w/8-16,y+20),fill=(60,44,26));q.rectangle((x+20,y+30,x+w/8-20,y+44),fill=(238,230,206))
tab('boites',1024,1780,1024,260,boites)
def clefs(q,w,h):
    q.rectangle((0,0,w,h),fill=(108,72,44))
    for i in range(12):
        for j in range(2): x,y=(i+.5)*w/12,(j+.2)*h/2;q.ellipse((x-7,y-3,x+7,y+11),outline=(224,186,100),width=4);q.rectangle((x-2,y+11,x+2,y+34),fill=(224,186,100))
tab('clefs',0,1914,1024,130,clefs)
A=np.asarray(im,'f4');A=A*(1+.02*doux(2048,26)+.014*doux(2048,3))[...,None];sort(A,'gt_lettres_col.webp',88);open(D+'donnees/lettres_gt.py','w').write('CEL='+repr(CEL)+'\n');print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko')
