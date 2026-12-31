"""images_pk.py : terre brune, vieux bitume, peinture du terrain, fresque, lettres, epaves -> pret/pk_*.webp. bash py.sh images_pk.py"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'petits4/';O=D+'pret/'
from lettres_pk import CEL
def doux(s,g,t=1024,sy=None): z=np.fft.ifft2(np.fft.fft2(np.random.default_rng(g).normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]*(sy or s))**2+(np.fft.fftfreq(t)[None]*s)**2)*20)).real;return z/z.std()
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
pas=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
def norm(h,f,k): gy,gx=np.gradient(h);n=np.dstack([-gx*k,gy*k,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);sort(n*127.5+127.5,f,82)
def fissures(n,g,t=1024):
    p=np.random.default_rng(g).uniform(0,t,(n,2));P=np.concatenate([p+(i*t,j*t) for i in(-1,0,1) for j in(-1,0,1)]);yy,xx=np.mgrid[:t,:t];q=np.stack([xx+9*doux(26,g+1),yy+9*doux(26,g+2)],-1).reshape(-1,2);d=cKDTree(P).query(q,2)[0];return (d[:,1]-d[:,0]).reshape(t,t)
# terre brune : cailloux noyes, plaques plus sombres, traces d'herbe rase
c=np.asarray(Image.open(S+'petits2/pret/pu_cour_col.webp').convert('L').resize((1024,1024)),float);f=np.fft.fft2(c)*np.exp(-((np.fft.fftfreq(1024)[:,None]*30)**2+(np.fft.fftfreq(1024)[None]*30)**2)*20);d=np.clip(c/np.fft.ifft2(f).real,.6,1.45)
z=pas(doux(150,1),-1.2,1.4)[...,None];m=pas(doux(60,2)+.5*doux(12,3),1.0,2.2)[...,None]*.55;b=np.array((118,92,66.))*(1-z)+np.array((92,70,50.))*z;b=b*(1-m)+np.array((86,88,50.))*m;sort(b*(1+(d-1)*1.15)[...,None]*(1+.035*doux(3,4))[...,None],'pk_terre_col.webp')
norm(2.6*d+.35*doux(20,5),'pk_terre_nor.webp',1.6);sort(np.dstack([np.full((1024,1024),245.),np.full((1024,1024),236.),np.zeros((1024,1024))]).astype(float)[::4,::4],'pk_terre_arm.webp')
# vieux bitume gris : grain, reprises plus sombres, fissures fines
F=fissures(26,11);k=(F<2.4)*pas(doux(120,14),-.3,.5);r=pas(doux(200,15),.7,1.0)*.5;g=(98+5*doux(140,16)+4.5*doux(2,17)+3*doux(5,18))*(1-.16*r)*(1-.42*k);tache=pas(doux(70,19),1.5,2.4)*.14;g=g*(1-tache);BI=np.dstack([g*1.04,g,g*.93]);sort(BI,'pk_bitume_col.webp');norm(-3.*k+.22*doux(2,17)+.8*doux(30,20),'pk_bitume_nor.webp',1.2)
# peinture usee du terrain de basket
u=pas(doux(40,21)+.8*doux(6,22)+.4*doux(2,23),1.15,2.0)[...,None]*.8;gr=(g/98)[...,None]**.7
for n,co in(('jeu',(62,112,110.)),('cle',(168,88,58.))): sort((np.array(co)*(1+.05*doux(90,24))[...,None]*(1-u)+BI*u)*gr,'pk_%s_col.webp'%n)
# la fresque, 13 x 2,5 m : soleil, collines, riviere, feuilles, oiseaux ; aucun texte
w,h=4096,788;im=Image.new('RGB',(w,h));dr=ImageDraw.Draw(im);X=np.arange(0,w+8,8)
for i,co in enumerate(((58,150,168),(96,176,180),(150,202,186),(214,220,180),(246,214,150),(248,186,120))): dr.rectangle((0,i*h*.105,w,h),fill=co)
sx,sy=1380,560
for i in range(24): a=math.pi*(1+i/23.5);dr.polygon([(sx,sy),(sx+1500*math.cos(a),sy+1500*math.sin(a)),(sx+1500*math.cos(a+.062),sy+1500*math.sin(a+.062))],fill=(250,204,132) if i%2 else (252,222,160))
for ra,co in((430,(238,126,74)),(340,(246,164,64)),(250,(250,204,84)),(150,(254,236,170))): dr.ellipse((sx-ra,sy-ra,sx+ra,sy+ra),fill=co)
def colline(y,am,la,ph,co,am2=0.): dr.polygon([(0,h),*[(int(x),y-am*math.sin(x/la+ph)-am2*math.sin(x/la*2.7+ph*2)) for x in X],(w,h)],fill=co)
def mont(P,co,cl): dr.polygon(P,fill=co);a,b,c_=P;m=((a[0]+c_[0])/2-60,b[1]+(a[1]-b[1])*.42);dr.polygon([b,(b[0]+(c_[0]-b[0])*.36,b[1]+(c_[1]-b[1])*.36),(b[0]+30,b[1]+(a[1]-b[1])*.24),(b[0]-40,b[1]+(a[1]-b[1])*.40),(b[0]+(a[0]-b[0])*.30,b[1]+(a[1]-b[1])*.30)],fill=cl)
for P,co in(([(1900,640),(2280,170),(2700,640)],(48,112,132)),([(2350,640),(2760,250),(3150,640)],(36,92,116)),([(200,640),(560,260),(980,640)],(44,104,126))): mont(P,co,(244,238,214))
colline(520,46,420,.4,(92,152,110),16);colline(590,40,300,2.1,(52,118,96),14);colline(640,30,520,4.,(226,148,64),8)
for i,co in enumerate(((36,110,140),(66,156,172),(238,232,206),(30,92,124))): colline(680+i*30,13,60+8*i,i*1.7,co,0)
def feuille(x,y,l,a,co,ne,la=.26):
    ax=np.array((math.cos(a),math.sin(a)));no=np.array((-ax[1],ax[0]));t=np.linspace(0,1,24);o=np.sin(np.pi*t**.8)*la*l;P=[np.array((x,y))+ax*l*s+no*q for s,q in zip(t,o)]+[np.array((x,y))+ax*l*s-no*q for s,q in zip(t[::-1],o[::-1])];dr.polygon([tuple(p) for p in P],fill=co);dr.line([(x,y),tuple(np.array((x,y))+ax*l*.94)],fill=ne,width=9)
    for s in np.linspace(.2,.8,6):
        for e in(-1,1): p=np.array((x,y))+ax*l*s;q=p+ax*l*.13+no*e*math.sin(math.pi*s**.8)*la*l*.78;dr.line([tuple(p),tuple(q)],fill=ne,width=6)
for x,y,l,a,co,ne in((3560,800,640,-2.0,(34,120,92),(150,206,140)),(3700,800,720,-1.45,(232,108,72),(252,206,150)),(3860,800,600,-.95,(246,184,76),(200,104,52)),(3420,810,430,-2.5,(250,206,96),(214,130,60)),(4010,800,420,-.5,(52,146,150),(190,226,204)),(120,800,520,-1.2,(232,108,72),(252,206,150)),(60,800,560,-1.75,(34,120,92),(150,206,140)),(260,810,400,-.7,(250,206,96),(214,130,60))): feuille(x,y,l,a,co,ne)
for x,y,q in((1900,150,1.),(2090,100,.7),(1780,250,.6),(3250,130,.9),(3420,210,.6)): dr.polygon([(x,y),(x-120*q,y-62*q),(x-26*q,y-20*q),(x+8*q,y-10*q),(x+26*q,y-20*q),(x+126*q,y-52*q),(x+30*q,y+16*q),(x,y+30*q)],fill=(250,246,232))
im=im.resize((2048,394),Image.LANCZOS);a=np.asarray(im,float);n1=np.tile(doux(3,31),(1,2))[:394,:2048];n2=np.tile(doux(50,32),(1,2))[:394,:2048];n3=np.tile(doux(9,33),(1,2))[:394,:2048];ba=np.linspace(0,1,394)[:,None];e=pas(n2+.5*n3+1.6*ba**6,1.9,2.1)[...,None];a=a*(.93+.025*n1+.03*n2)[...,None];a=a*(1-e)+np.array((176,168,152.))*(1+.05*n1)[...,None]*e;sort(a,'pk_fresque_col.webp',88)
# lettres
im=Image.new('RGB',(2048,2048),(236,228,206));d=ImageDraw.Draw(im);FS='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def texte(s,c,col,kw=.9,kh=.7):
    x0,y0,w_,h_=c;z=int(h_*1.3)
    while True:
        fo=ImageFont.truetype(FS,z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<w_*kw and b[3]-b[1]<h_*kh or z<9: break
        z-=3
    d.text((x0+w_/2-(b[0]+b[2])/2,y0+h_/2-(b[1]+b[3])/2),s,font=fo,fill=col)
def plaque(k,s,fond,encre,b=10,**q): x,y,w,h=CEL[k];d.rectangle((x,y,x+w,y+h),fill=fond);d.rectangle((x+14,y+14,x+w-15,y+h-15),outline=encre,width=b);texte(s,CEL[k],encre,**q)
plaque('casse','LA  CASSE',(238,176,44),(34,38,42),14,kw=.8,kh=.62);plaque('atelier','ATELIER',(240,234,214),(46,78,98),kw=.8,kh=.6);x,y,w,h=CEL['numero'];d.rectangle((x,y,x+w,y+h),fill=(240,234,214));texte('48',CEL['numero'],(46,78,98),.86,.8)
x,y,w,h=CEL['danger'];d.rectangle((x,y,x+w,y+h),fill=(246,206,52));d.rectangle((x+10,y+10,x+w-11,y+h-11),outline=(30,30,30),width=8);d.polygon([(x+w*.56,y+24),(x+w*.36,y+h*.42),(x+w*.49,y+h*.42),(x+w*.42,y+h*.70),(x+w*.64,y+h*.32),(x+w*.51,y+h*.32)],fill=(30,30,30));texte('DANGER',(x,y+h*.70,w,h*.26),(30,30,30),.8,.8)
# panneau d'outils : chaque outil a sa place
x,y,w,h=CEL['outils'];d.rectangle((x,y,x+w,y+h),fill=(196,168,124));d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=(120,86,54),width=14)
for i in range(7): X_=x+70+i*62;l=150+i*24;d.line((X_,y+70,X_,y+70+l),fill=(150,156,162),width=17);d.ellipse((X_-23,y+48,X_+23,y+94),fill=(150,156,162));d.ellipse((X_-10,y+60,X_+10,y+82),fill=(196,168,124))
for i in range(6): X_=x+560+i*66;d.rectangle((X_-13,y+56,X_+13,y+156),fill=((200,54,40),(240,180,50),(48,96,130))[i%3]);d.line((X_,y+156,X_,y+276+10*(i%2)),fill=(160,166,170),width=11)
for i in range(3): X_=x+130+i*170;d.rectangle((X_-11,y+410,X_+11,y+596),fill=(150,96,52));d.rectangle((X_-52,y+376,X_+46,y+424),fill=(92,98,104))
d.arc((x+610,y+340,x+840,y+570),200,520,fill=(48,96,130),width=24);d.line((x+880,y+330,x+960,y+590),fill=(92,98,104),width=22)
x,y,w,h=CEL['raie'];d.rectangle((x,y,x+w,y+h),fill=(236,226,196));[d.polygon([(x+i*96,y+h),(x+i*96+48,y+h),(x+i*96+96,y),(x+i*96+48,y)],fill=(34,38,42)) for i in range(22)];im.save(O+'pk_lettres_col.webp',quality=88,method=5)
# epaves : les vraies voitures gratuites, repeintes en couleurs passees, avec des plaques de rouille
import colorsys
for n,src,t0,co in(('rouge','gm_taxi','j',(150,52,40)),('creme','gm_taxi2','j',(204,192,160)),('bleu','break_bleu','b',(62,98,142)),('brun','auto2_berline_epave',None,None),('vert','gm_taxi2','j',(82,122,92)),('blanc','tv_citadine',None,None)):
    a=np.asarray(Image.open(S+'transport/pret/tv_%s_col.webp'%src).convert('RGB').resize((512,512),Image.LANCZOS),float);M_=a.max(2);mi=a.min(2);sa=(M_-mi)/np.maximum(M_,1)
    if t0: k=pas(sa,.45,.65)*(a[...,2]<a[...,0]*.75 if t0=='j' else a[...,0]<a[...,2]*.75);l=M_/max(1.,np.median(M_[k>.5]));p=np.array(co)*np.clip(l,.2,1.25)[...,None];a=a*(1-k[...,None])+p*k[...,None]
    else: k=pas(M_,60,110)
    ru=pas(doux(22,40+len(n),512)+.6*doux(5,41,512),1.0,1.7)*k*.85;a=a*(1-ru[...,None])+np.array((112,64,38.))*(1+.12*doux(3,42,512))[...,None]*ru[...,None];g_=a.mean(2,keepdims=True);sort((a*.88+g_*.12)*.94,'pk_ep_%s_col.webp'%n,82)
import os;print(sorted((f,os.path.getsize(O+f)//1024) for f in os.listdir(O) if f.endswith('.webp')))
# toles peintes (bleu gris, bleu clair) et sol de beton cire, plus sombre que le beton du jeu
a=np.asarray(Image.open(O+'pk_tole_verte_col.webp').convert('RGB'),float);l=a.mean(2);l=l/np.median(l);v=pas(np.abs(a-np.median(a.reshape(-1,3),0)).sum(2),70,170)[...,None]
for n,co in(('bleue',(70,104,126)),('claire',(150,178,188))): sort((np.array(co)*np.clip(l,.45,1.4)[...,None])*(1-v*.55)+a*v*.55,'pk_tole_%s_col.webp'%n)
g=(92+4*doux(160,51)+3*doux(30,52)+2.5*doux(2,53))*(1-.20*pas(doux(60,54),1.1,2.2))*(1-.30*(F<1.6)*pas(doux(120,55),.4,1.));sort(np.dstack([g*1.03,g,g*.94]),'pk_sol_col.webp')
