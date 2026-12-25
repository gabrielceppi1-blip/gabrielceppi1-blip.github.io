"""The one picture of all the vehicles (4096², alpha = roughness; under 28/255: chrome) and the grain (512²: fine noise, scratches and runs, rust, cracks of the panes)."""
import os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
V='/tmp/claude-0/s/676820219990/scratchpad/v25/vehicules';F=V+'/dl/full/';OUT=V+'/sortie/images/';os.makedirs(OUT,exist_ok=True)
SLOTS=dict(I1=(0,0,2048,2048),I2=(2048,0,2048,2048),L=(0,2048,2048,2048),B=(2048,2048,1024,1024),RB=(3072,2048,1024,1024),TR=(2048,3072,1024,1024),RO=(3072,3072,512,512),DIV=(3584,3072,512,512),LIV=(3072,3584,1024,512),OU=(0,2048,1024,1024))
FT='/usr/share/fonts/opentype/inter/Inter-';gras=lambda s:ImageFont.truetype(FT+'ExtraBold.otf',s);moyen=lambda s:ImageFont.truetype(FT+'SemiBold.otf',s)
rng=np.random.default_rng(11)
def bruit(n,b,seed=None):
    "tiling noise n x n, exponent b, 0..1"
    g=np.random.default_rng(seed) if seed is not None else rng;f=np.fft.fftfreq(n)*n;r=np.hypot(*np.meshgrid(f,f));r[0,0]=1;z=np.fft.ifft2(np.exp(2j*np.pi*g.random((n,n)))*r**-b).real;z-=z.min();return z/z.max()
def lire(f,s):return np.asarray(Image.open(F+f).convert('RGB').resize(s,Image.LANCZOS)).astype(np.float32)
COL=np.zeros((4096,4096,3),np.float32)+60;RUG=np.zeros((4096,4096),np.float32)+190
def pose(n,c,r):
    x,y,w,h=SLOTS[n];COL[y:y+h,x:x+w]=c;RUG[y:y+h,x:x+w]=r
def src(n,p,base,mr,gain,ton,rmin=95,met=True,noir=0):
    s=SLOTS[n][2:];a=lire(f'{p}/textures/{base}',s);m=lire(f'{p}/textures/{mr}',s) if mr else None;l=a.mean(2,keepdims=True);sat=a-l;c=(l*gain+noir)*np.array(ton)+sat*1.1;r=np.maximum(m[...,1],rmin) if m is not None else np.full(s[::-1],190.);
    if met and m is not None:r=np.where((m[...,2]>150)&(l[...,0]>105),18,r)
    pose(n,np.clip(c,0,235),r)
E_=lambda p,n:p+'/textures/'+n
src('I1','09d718c9','UCB_Interiors_1_baseColor.jpeg','UCB_Interiors_1_metallicRoughness.png',2.3,(1.03,1.,.95),120,noir=8)
src('I2','122a22d2','UCB_Interiors_2_baseColor.jpeg','UCB_Interiors_2_metallicRoughness.png',2.3,(1.03,1.,.95),120,noir=8)
src('L','122a22d2','UCB_Lights_and_Glass_Transperent_baseColor.jpeg',None,1.15,(1,1,1));x,y,w,h=SLOTS['L'];RUG[y:y+h,x:x+w]=42
src('B','122a22d2','UCB_BOTTOM_baseColor.jpeg','UCB_BOTTOM_metallicRoughness.png',1.45,(1.02,1.,.95),90,noir=10)
src('RB','122a22d2','RB1c_Tire_1k_baseColor.jpeg','RB1c_Tire_1k_metallicRoughness.png',1.5,(1.03,1.,.95),150,noir=16)
src('RO','67beae18','RO1a_Tire_baseColor.jpeg','RO1a_Tire_metallicRoughness.png',1.5,(1.03,1.,.95),150,noir=16)
for i in range(4):
    a=lire(f'd891c103/textures/Tractor_0{i+1}_baseColor.jpeg',(512,512));m=lire(f'd891c103/textures/Tractor_0{i+1}_metallicRoughness.png',(512,512));x,y=2048+i%2*512,3072+i//2*512;l=a.mean(2,keepdims=True);COL[y:y+512,x:x+512]=np.clip(l*1.55+(a-l)*1.75+12,0,235);RUG[y:y+512,x:x+512]=np.maximum(m[...,1],60)
# The words of the tyre go: the flank is the same all the way round.
x,y,w,h=SLOTS['RB'];Z=COL[y:y+h,x:x+w];Y,X=np.mgrid[0:h,0:w];cx,cy=.4155*w,.594*h;R=np.hypot(X-cx,Y-cy);k=(R>.262*w)&(R<.383*w);prof=np.array([np.median(Z[(abs(R-r)<1.5)&(Y<h*.99)&(X<w*.80)].mean(1)) if r<.41*w else 40 for r in range(int(.45*w))]);v=prof[np.clip(R,0,len(prof)-1).astype(int)];n_=bruit(1024,1.2,5)[:h,:w];Z[k]=(v*(.92+.16*n_)+6*np.cos(R*.55)*((R>.30*w)&(R<.345*w)))[k][:,None]*np.array([1.03,1.,.95])
x,y,w,h=SLOTS['RO'];Z=COL[y:y+h,x:x+w];Y,X=np.mgrid[0:h,0:w];cx,cy=.385*w,.40*h;R=np.hypot(X-cx,Y-cy);k=(R>.213*w)&(R<.355*w);n2=bruit(512,1.2,6);Z[k]=((50+8*np.cos(R*.9)*(R>.29*w)-9*(R>.29*w))*(.9+.2*n2))[k][:,None]*np.array([1.03,1.,.95]);RUG[y:y+h,x:x+w][k]=205
# ---------- Our own pictures ----------
def planche(n,fond=(0,0,0)):s=SLOTS[n][2:];return Image.new('RGB',s,fond)
def fin(n,im,rug=80,use=.10):
    a=np.asarray(im).astype(np.float32);h,w=a.shape[:2];z=np.tile(bruit(512,1.1,7),(2,2))[:h,:w];pose(n,np.clip(a*(1-use+2*use*z[...,None]),0,240),np.full((h,w),float(rug)) if np.isscalar(rug) else rug)
# plates: 8 of 248 x 58, badges
im=planche('DIV',(120,120,118));d=ImageDraw.Draw(im);PL=['418 VC 27','073 VC 91','552 VC 14','236 VC 80','901 VC 33','647 VC 05','120 VC 68','385 VC 49']
for i,t in enumerate(PL):
    x,y=i%2*256,i//2*64;d.rounded_rectangle((x+3,y+3,x+252,y+60),7,fill=(226,222,204),outline=(40,44,40),width=3);d.rectangle((x+8,y+8,x+40,y+55),fill=(38,82,62));d.polygon([(x+12,y+38),(x+21,y+20),(x+26,y+29),(x+30,y+23),(x+37,y+38)],fill=(226,222,204));d.text((x+24,y+47),'VAL',font=gras(11),fill=(226,222,204),anchor='mm');d.text((x+146,y+33),t,font=gras(38),fill=(30,34,32),anchor='mm')
RUGD=np.full((512,512),90.)
def marque(x,y,g):
    d.rectangle((x,y,x+127,y+127),fill=(52,54,56));c=(208,210,212)
    if g==0:d.ellipse((x+8,y+8,x+119,y+119),outline=c,width=10);[d.rectangle((x+a,y+b,x+a+10,y+127-b),fill=c) for a,b in((40,38),(59,26),(78,38))]                       # ARVANE
    if g==1:d.polygon([(x+64,y+6),(x+116,y+36),(x+116,y+92),(x+64,y+122),(x+12,y+92),(x+12,y+36)],outline=c,width=10);d.rectangle((x+36,y+38,x+92,y+50),fill=c);d.rectangle((x+58,y+38,x+70,y+96),fill=c)   # TORMEL
    if g==2:d.rounded_rectangle((x+8,y+26,x+119,y+101),36,outline=c,width=10);d.polygon([(x+30,y+82),(x+52,y+46),(x+64,y+64),(x+78,y+44),(x+98,y+82)],fill=c)              # KERDAL
for i in range(3):marque(i*128,256,i)
q_=np.asarray(im.convert('L'))[256:384,:384];RUGD[256:384,:384]=np.where(q_>130,18,150)
for i,t in enumerate(('ARVANE','TORMEL','KERDAL')):d.rectangle((i*170,384,i*170+169,431),fill=(52,54,56));d.text((i*170+85,408),t,font=gras(34),fill=(208,210,212),anchor='mm');RUGD[384:432,i*170:i*170+170]=30
# flat colours for what we build ourselves: 16 squares of 32
PALETTE=dict(noir=((34,35,34),170),gomme=((44,43,40),215),acier=((118,118,114),120),zinc=((150,152,150),95),chrome=((200,202,204),16),bois=((120,98,70),205),creme=((214,206,184),90),rouge=((158,34,28),80),orange=((205,98,26),90),bleu=((38,72,128),80),jaune=((214,168,40),90),vert=((62,88,58),110),gris=((84,86,86),150),rouille=((98,62,40),225),toile=((104,104,84),225),fond=((58,56,52),210))
for i,(n,(c,r)) in enumerate(PALETTE.items()):d.rectangle((i*32,480,i*32+31,511),fill=c);RUGD[480:512,i*32:i*32+32]=r
d.rectangle((384,256,511,383),fill=(120,98,70));[d.rectangle((384,256+i*21,511,257+i*21),fill=(70,56,40)) for i in range(7)];RUGD[256:384,384:512]=205
a=np.asarray(im).astype(np.float32);z=bruit(512,.9,9);pose('DIV',np.clip(a*(.9+.2*z[...,None]),0,240),RUGD)
im=planche('LIV',(214,216,212));d=ImageDraw.Draw(im)
def ligne(y,h,fond,t,c,s,x0=0,x1=512):d.rectangle((x0,y,x1-1,y+h-1),fill=fond);d.text(((x0+x1)//2,y+h//2),t,font=gras(s),fill=c,anchor='mm')
B_=(16,74,86);BL=(226,228,224);OC=(224,150,38);RG=(170,40,24)
ligne(0,64,B_,'POLICE DE VAL-CENDRÉ',BL,39);ligne(64,64,RG,'SECOURS DE VAL-CENDRÉ',BL,36);ligne(128,64,BL,'SOINS DE VAL-CENDRÉ',(24,96,84),40);ligne(192,64,(38,82,62),'VILLE DE VAL-CENDRÉ',(226,222,204),40);ligne(256,64,BL,'LAITERIE DE VAL-CENDRÉ',(36,84,60),36);ligne(320,64,BL,'AUTOCARS DE VAL-CENDRÉ',(150,40,28),36);ligne(384,64,(150,40,28),'TRANSPORTS VAL-CENDRÉ',(236,230,212),36);ligne(448,64,BL,'MENUISERIE DE VAL-CENDRÉ',(110,66,34),32)
d.rectangle((512,128,1023,191),fill=BL);d.text((768,160),'SOINS',font=gras(56),fill=(24,96,84),anchor='mm');m=im.crop((512,128,1024,192)).transpose(Image.FLIP_LEFT_RIGHT);im.paste(m,(512,128))    # read in a mirror
def cretes(y,f,a,b):
    "the band of the town: the ridge above the valley, two colours, drawn by us"
    d.rectangle((512,y,1023,y+63),fill=f);P_=[(0,46),(38,16),(62,34),(96,6),(140,40),(170,24),(214,50),(256,46)]
    for k in(0,256):
        d.polygon([(512+k,y+64)]+[(512+k+x_,y+y_) for x_,y_ in P_]+[(768+k,y+64)],fill=a);d.line([(512+k+x_,y+y_-5) for x_,y_ in P_],fill=b,width=5)
cretes(0,BL,B_,OC);cretes(64,BL,RG,OC)
ligne(192,64,(236,190,40),'NE PAS MONTER',(40,40,38),30,512,768);ligne(192,64,BL,'V4',(168,30,26),52,768,896);ligne(192,64,BL,'V7',(24,58,120),58,896,1024)
d.rectangle((512,256,1023,319),fill=(196,38,30));[d.rectangle((512+i*64,256,512+i*64+31,319),fill=(232,232,226)) for i in range(8)]     # red and white (rear of lorries)
d.rectangle((512,320,1023,383),fill=(60,84,118));d.text((768,352),'VAL-CENDRÉ  ·  COL DES AUGES',font=moyen(30),fill=(236,234,222),anchor='mm')
def ecusson(x,y,f,mot):
    "the crest of Val-Cendré: a round shield, three summits, a river"
    d.rectangle((x,y,x+127,y+127),fill=BL);d.ellipse((x+3,y+3,x+124,y+124),fill=OC);d.ellipse((x+10,y+10,x+117,y+117),fill=f);d.polygon([(x+22,y+78),(x+44,y+44),(x+55,y+58),(x+68,y+30),(x+84,y+58),(x+92,y+48),(x+106,y+78)],fill=BL);d.arc((x+26,y+70,x+66,y+96),180,360,fill=OC,width=6);d.arc((x+62,y+70,x+102,y+96),0,180,fill=OC,width=6);d.text((x+64,y+101),mot,font=gras(17),fill=BL,anchor='mm')
ecusson(512,384,B_,'VAL');ecusson(640,384,RG,'VAL');ecusson(768,384,(24,96,84),'VAL')
fin('LIV',im,78,.05)
im=Image.fromarray(np.clip(np.dstack([COL,RUG]),0,255).astype(np.uint8),'RGBA')
G=np.dstack([bruit(512,.55,1),np.zeros((512,512)),bruit(512,1.45,3),np.zeros((512,512))])
# scratches and runs
s=Image.new('L',(1024,1024),0);d=ImageDraw.Draw(s)
for _ in range(260):
    x,y=rng.integers(0,1024,2);a=rng.normal(0,.5)+(0 if rng.random()<.7 else 1.57);l=rng.integers(20,170);c=int(rng.integers(50,255));x2,y2=x+l*np.cos(a),y+l*np.sin(a)
    for i in(-1024,0,1024):
        for j in(-1024,0,1024):d.line((x+i,y+j,x2+i,y2+j),fill=c,width=int(rng.choice([1,1,1,2])))
G[...,1]=np.asarray(s.resize((512,512),Image.LANCZOS)).astype(float)/255*.75+.25*(bruit(512,.8,4)>.58)
# cracks: borders between the cells round points, thin, around a few stars
p=rng.random((46,2))*512;Y,X=np.mgrid[0:512,0:512];D=np.sort(np.stack([np.hypot((X-a+256)%512-256,(Y-b+256)%512-256) for a,b in p]),0);G[...,3]=np.clip(1.25-(D[1]-D[0])*.55,0,1)
Image.fromarray((np.clip(G,0,1)*255).astype(np.uint8),'RGBA').save(OUT+'grain.png');im.save(OUT+'atlas.png')
c=im.crop((3072,3072,4096,4096)).convert('RGB');c.save(V+'/vues/atlas.jpg',quality=88)
