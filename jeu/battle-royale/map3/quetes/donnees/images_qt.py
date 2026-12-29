"""images_qt.py : les images des quetes, dessinees par nous -> pret/qt_signes_col.webp, qt_rouille_col/_nor/_arm.webp"""
import os,random,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/pret/'
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
im=Image.new('RGB',(1024,1024),(120,118,110));d=ImageDraw.Draw(im);q=random.Random(6)
def txt(x,y,s,n,c): d.text((x,y),s,font=F(n),fill=c,anchor='mm')
# plaque emaillee « 6 »
d.rectangle((0,0,255,255),fill=(28,58,104));d.rectangle((14,14,241,241),outline=(236,234,222),width=7);txt(128,122,'6',190,(238,236,226))
# acces reserve
d.rectangle((256,0,767,255),fill=(226,184,52));d.rectangle((270,14,753,241),outline=(28,28,26),width=8);txt(512,88,'ACCÈS RÉSERVÉ',52,(28,28,26));txt(512,168,"CARTE OBLIGATOIRE",38,(28,28,26))
# photo de famille
d.rectangle((0,256,255,575),fill=(232,224,204));d.rectangle((18,274,237,540),fill=(176,146,104));d.rectangle((18,440,237,540),fill=(120,96,64));d.polygon([(40,372),(96,322),(152,372)],fill=(110,80,56));d.rectangle((52,372,140,450),fill=(198,172,130));d.rectangle((84,402,106,450),fill=(92,66,46));d.ellipse((170,290,222,346),fill=(200,170,124))
for x,h,l,c in((78,118,17,(62,48,36)),(118,108,16,(150,112,82)),(156,72,12,(96,72,50)),(186,54,10,(132,100,70))):
    d.ellipse((x-l*.72,524-h-l*1.5,x+l*.72,524-h),fill=(214,178,138));d.pieslice((x-l*.8,522-h-l*1.7,x+l*.8,524-h),180,360,fill=(56,38,26));d.polygon([(x-l,528),(x-l*.95,526-h),(x+l*.95,526-h),(x+l,528)],fill=c)
d.text((60,548),'été 1987',font=F(18),fill=(70,60,50))
# un plan au mur
d.rectangle((256,256,767,639),fill=(112,102,76))
for i in range(14): y=270+i*27;d.line([(262,y+q.randint(-6,6))]+[(262+k*42,y+18*math.sin(k*.9+i*.5)+q.randint(-5,5)) for k in range(1,13)],fill=(76,64,42),width=2)
d.line([(270,560),(380,470),(500,480),(610,380),(760,340)],fill=(150,60,44),width=6);d.line([(420,262),(440,360),(500,480),(520,632)],fill=(84,110,128),width=8)
for x,y in((380,470),(610,380),(500,480)): d.ellipse((x-13,y-13,x+13,y+13),outline=(170,40,30),width=5)
d.line([(600,300),(640,340)],fill=(170,40,30),width=7);d.line([(640,300),(600,340)],fill=(170,40,30),width=7)
# radio
d.rectangle((0,640,383,863),fill=(92,60,36));d.rectangle((16,656,220,848),fill=(58,44,32))
for x in range(22,216,9): d.line([(x,660),(x,844)],fill=(148,120,78),width=3)
d.rectangle((236,662,368,726),fill=(236,214,150));[d.line([(244+k*12,672),(244+k*12,672+(22 if k%3==0 else 12))],fill=(70,50,30),width=2) for k in range(10)];d.line([(300,664),(300,724)],fill=(190,40,30),width=4)
for x in(268,336): d.ellipse((x-26,756,x+26,808),fill=(38,28,22));d.ellipse((x-16,766,x+16,798),fill=(196,170,110))
# caisse de munitions
d.rectangle((384,640,767,863),fill=(84,92,62));txt(576,712,'7,62',74,(226,218,180));txt(576,796,'300 CARTOUCHES',34,(226,218,180))
# cadran du coffre
d.rectangle((768,640,1023,895),fill=(70,84,78));d.ellipse((784,656,1008,880),fill=(24,26,26));d.ellipse((846,718,946,818),fill=(170,172,168))
for k in range(50):
    a=k*math.pi/25;r=108;l=20 if k%5==0 else 10;d.line([(896+r*math.cos(a),768+r*math.sin(a)),(896+(r-l)*math.cos(a),768+(r-l)*math.sin(a))],fill=(236,234,226),width=3)
# raies
for x in range(-60,1024,60): d.polygon([(x,960),(x+30,960),(x+94,896),(x+64,896)],fill=(24,24,22))
R=Image.new('RGB',(1024,64),(226,176,40));r=ImageDraw.Draw(R);[r.polygon([(x,64),(x+32,64),(x+96,0),(x+64,0)],fill=(26,26,24)) for x in range(-128,1024,64)];im.paste(R,(0,896))
# billets, lingots
d.rectangle((768,0,1023,127),fill=(116,146,104));d.rectangle((780,12,1011,115),outline=(62,92,60),width=5);d.ellipse((860,28,932,100),fill=(178,196,158));d.rectangle((880,0,912,127),fill=(230,222,196))
d.rectangle((768,128,1023,255),fill=(212,164,58));d.rectangle((784,144,1007,239),outline=(244,212,120),width=5);txt(896,192,'999,9',50,(140,96,24))
a=np.asarray(im).astype(float);n=nd.gaussian_filter(np.random.default_rng(3).standard_normal((1024,1024)),2.2,mode='wrap');a=a*(1+.10*n[...,None]/n.std()*.6);g=nd.gaussian_filter(np.random.default_rng(4).standard_normal((1024,1024)),26,mode='wrap');a*=1-.10*np.clip(g/g.std(),0,2)[...,None]
Image.fromarray(np.clip(a,0,255).astype('u1')).save(D+'qt_signes_col.webp',quality=90)
# fer rouille
N=512;b=lambda s,l:(lambda k:k/k.std())(nd.gaussian_filter(np.random.default_rng(s).standard_normal((N,N)),l,mode='wrap'))
t=np.clip(.5+.28*b(1,14)+.16*b(2,4)+.08*b(3,1),0,1)[...,None];c=np.array([48,34,27])*(1-t)+np.array([98,58,36])*t;v=np.clip(b(5,20)-.75,0,1)[...,None];c=c*(1-v)+np.array([66,70,58])*v;c*=1+.06*b(6,.8)[...,None];Image.fromarray(np.clip(c,0,255).astype('u1')).save(D+'qt_rouille_col.webp',quality=88)
h=.6*b(1,14)+.5*b(2,4)+.35*b(3,1);gx,gy=np.gradient(h);nz=np.ones_like(h);v_=np.stack([-gy*.55,gx*.55,nz],-1);v_/=np.linalg.norm(v_,axis=-1,keepdims=True);Image.fromarray(((v_*.5+.5)*255).astype('u1')).save(D+'qt_rouille_nor.webp',quality=92)
rg=np.clip(.82-.14*v[...,0]+.05*b(3,1),.4,1);Image.fromarray((np.stack([np.clip(1-.12*np.clip(-h,0,2),0,1),rg,.25+.3*v[...,0]],-1)*255).astype('u1')).save(D+'qt_rouille_arm.webp',quality=88);print('images OK')
