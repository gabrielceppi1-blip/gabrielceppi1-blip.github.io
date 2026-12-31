"""images_pu.py : zinc, cuivre vert, et la planche de lettres et de cadrans -> pret/pu_*.webp. bash py.sh images_pu.py"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/';O=D+'pret/'
from lettres_pu import CEL
rg=np.random.default_rng(5);t=512
def doux(sx,sy,g): z=np.fft.ifft2(np.fft.fft2(np.random.default_rng(g).normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]*sy)**2+(np.fft.fftfreq(t)[None]*sx)**2)*20)).real;return z/z.std()
def sort(a,f,q=86): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
l=1+.03*doux(60,60,1)+.02*doux(6,120,2)+.018*doux(2,2,3);tache=np.clip(doux(40,70,4)-.9,0,1)
sort(l[...,None]*np.array((176,186,192.))*(1-.12*tache[...,None]),'pu_zinc_col.webp');v=np.clip(doux(30,90,6),-1,1.5)[...,None]*.10
sort(l[...,None]*(np.array((124,170,150.))*(1-v)+np.array((160,176,150.))*v*1.2),'pu_cuivre_col.webp')
h=.6*doux(24,60,1)+.10*doux(3,3,3);gy,gx=np.gradient(h);n=np.dstack([-gx*1.1,gy*1.1,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);sort(n*127.5+127.5,'pu_zinc_nor.webp',84)
sort(np.dstack([np.full((t,t),250.),150+18*doux(40,60,7),np.full((t,t),40.)]),'pu_zinc_arm.webp',80)
# grillage clair : la couleur partout, seul le fil est opaque
yy,xx=np.mgrid[:256,:256];w=np.minimum(np.abs((xx+yy)%64-32),np.abs((xx-yy)%64-32));Image.fromarray(np.dstack([np.full((256,256),v,'u1') for v in(196,204,208)]+[np.where(w<5.5,255,0).astype('u1')])).save(O+'pu_fil_col.webp',quality=90,method=5,exact=True)
# lettres et cadrans
im=Image.new('RGB',(2048,2048),(236,228,206));d=ImageDraw.Draw(im);FB='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';FS='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def texte(s,c,F,col,kw=.86,kh=.62,dy=0):
    x0,y0,w_,h_=c;z=int(h_)
    while True:
        fo=ImageFont.truetype(F,z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<w_*kw and b[3]-b[1]<h_*kh or z<9: break
        z-=3
    d.text((x0+w_/2-(b[0]+b[2])/2,y0+h_/2-(b[1]+b[3])/2+dy),s,font=fo,fill=col)
def plaque(k,s,fond,encre,F=FB,b=8):
    x,y,w,h=CEL[k];d.rectangle((x,y,x+w,y+h),fill=fond);d.rectangle((x+14,y+14,x+w-15,y+h-15),outline=encre,width=b);texte(s,CEL[k],F,encre)
plaque('citerne','LA CITERNE',(238,230,208),(38,84,120),FB,10);plaque('pompes','POMPES',(44,92,128),(240,234,216));plaque('transfo','TRANSFO',(44,96,78),(242,234,208))
x,y,w,h=CEL['radio'];d.rectangle((x,y,x+w,y+h),fill=(58,128,176))
for i,c in enumerate('RADIO'): texte(c,(x,y+20+i*(h-40)/5,w,(h-40)/5),FS,(248,246,238),.80,.74)
x,y,w,h=CEL['danger'];d.rectangle((x,y,x+w,y+h),fill=(246,206,52));d.rectangle((x+10,y+10,x+w-11,y+h-11),outline=(30,30,30),width=8);d.polygon([(x+w*.56,y+24),(x+w*.36,y+h*.42),(x+w*.49,y+h*.42),(x+w*.42,y+h*.70),(x+w*.64,y+h*.32),(x+w*.51,y+h*.32)],fill=(30,30,30));texte('DANGER',(x,y+h*.70,w,h*.26),FS,(30,30,30),.8,.8)
def cadran(cx,cy,r,a=.6,fond=(246,242,228)):
    d.ellipse((cx-r-5,cy-r-5,cx+r+5,cy+r+5),fill=(168,132,66));d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=fond)
    for i in range(11): g=math.radians(215-i*25);d.line((cx+r*.78*math.cos(g),cy-r*.78*math.sin(g),cx+r*.94*math.cos(g),cy-r*.94*math.sin(g)),fill=(30,30,30),width=max(2,int(r/18)))
    g=math.radians(215-250*a);d.line((cx,cy,cx+r*.72*math.cos(g),cy-r*.72*math.sin(g)),fill=(190,40,30),width=max(3,int(r/12)));d.ellipse((cx-r*.09,cy-r*.09,cx+r*.09,cy+r*.09),fill=(30,30,30))
x,y,w,h=CEL['cadran'];d.rectangle((x,y,x+w,y+h),fill=(168,132,66));cadran(x+w/2,y+h/2,w*.46,.62)
# tableau electrique : marbre clair, cadrans, couteaux de cuivre, voyants
x,y,w,h=CEL['tableau'];m=Image.fromarray(np.clip((1+.03*doux(30,30,9)+.05*np.clip(doux(8,60,12)-1.2,0,1))[...,None]*np.array((226,224,214.)),0,255).astype('u1')).resize((w,h));im.paste(m,(x,y));d.rectangle((x+4,y+4,x+w-5,y+h-5),outline=(150,120,64),width=8)
for i in range(3): cadran(x+w*(.2+.3*i),y+h*.16,w*.115,(.3,.55,.7)[i])
for i in range(4):
    cx=x+w*(.16+.225*i);d.rectangle((cx-26,y+h*.34,cx+26,y+h*.66),fill=(204,202,194),outline=(120,118,110),width=3);[d.rectangle((cx+q-6,y+h*.37,cx+q+6,y+h*.63),fill=(196,120,62)) for q in(-13,13)];d.rectangle((cx-22,y+h*.47,cx+22,y+h*.50),fill=(40,40,42));d.ellipse((cx-13,y+h*.72,cx+13,y+h*.72+26),fill=((206,52,36),(70,160,84),(70,160,84),(236,190,60))[i])
for i in range(2): d.rectangle((x+w*(.12+.42*i),y+h*.82,x+w*(.46+.42*i),y+h*.92),fill=(246,240,222),outline=(90,80,60),width=3)
# baie de radio : tole bleu clair, cadrans, boutons, voyants
x,y,w,h=CEL['baie'];d.rectangle((x,y,x+w,y+h),fill=(122,150,166))
for j in range(5):
    a=y+10+j*(h-20)/5;b=a+(h-20)/5-8;d.rectangle((x+10,a,x+w-11,b),fill=((222,226,222),(206,214,214))[j%2],outline=(80,100,112),width=4)
    if j in(0,2): [cadran(x+w*(.22+.28*i),(a+b)/2,(b-a)*.36,.3+.2*i) for i in range(3)]
    elif j==1: d.rectangle((x+w*.1,a+18,x+w*.62,b-18),fill=(250,214,130),outline=(60,60,60),width=4);[d.line((x+w*(.12+.02*i),a+26,x+w*(.12+.02*i),a+(46 if i%5 else 62)),fill=(70,50,30),width=2) for i in range(25)];d.line((x+w*.41,a+20,x+w*.41,b-20),fill=(200,40,30),width=4);d.ellipse((x+w*.70,a+22,x+w*.88,a+22+w*.18),fill=(60,62,66))
    else: [d.ellipse((x+w*(.12+.13*i)-13,(a+b)/2-34,x+w*(.12+.13*i)+13,(a+b)/2-8),fill=((214,60,40),(80,170,90),(240,190,60))[(i+j)%3]) for i in range(7)];[d.ellipse((x+w*(.12+.13*i)-16,(a+b)/2+12,x+w*(.12+.13*i)+16,(a+b)/2+44),fill=(60,62,66)) for i in range(7)]
x,y,w,h=CEL['jauge'];d.rectangle((x,y,x+w,y+h),fill=(244,242,232));[d.rectangle((x+8,y+h-20-i*(h-40)/20,x+(w*.75 if i%5==0 else w*.42),y+h-12-i*(h-40)/20),fill=(40,80,112)) for i in range(21)]
x,y,w,h=CEL['raie'];d.rectangle((x,y,x+w,y+h),fill=(236,226,196));im.save(O+'pu_lettres_col.webp',quality=88,method=5)
for k in('bv','bh','pl'): a=np.asarray(Image.open(O+'pu_%s_col.webp'%k).convert('L'),'f4');print(k,a.shape,'dx',round(float(abs(np.diff(a,axis=1)).mean()),2),'dy',round(float(abs(np.diff(a,axis=0)).mean()),2))
for k in('rouge','brun','chamois','blanc'): print(k,np.asarray(Image.open(D+'../batir/pret/im_%s_col.webp'%k).convert('RGB')).reshape(-1,3).mean(0).round())
