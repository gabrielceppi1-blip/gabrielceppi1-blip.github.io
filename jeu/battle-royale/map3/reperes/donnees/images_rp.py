"""images_rp.py : pierre moussue, cuivre vert, toile de l'ecran (Melies, 1902, domaine public), cartes du ciel, touffe d'herbe, enseignes -> pret/rp_*.webp"""
import numpy as np,math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'reperes/';O=D+'pret/';F_=S+'ferme/pret/';rg=np.random.default_rng(5);t=1024
lis=lambda f,q:np.asarray(Image.open(f).convert('RGB').resize((q,q),Image.LANCZOS),'f4')
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
def sort(a,f,q=82): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
s01=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
p=np.tile(lis(F_+'bo_pie_col.webp',t//2),(2,2,1));y=1-(np.arange(t)[:,None]+.5)/t      # 4 x 4 m ; y=0 au sol
m=s01((.62-y*1.25+.13*doux(t,26)+.10*doux(t,7)+.05*doux(t,2))/.34)[...,None]*np.clip(.78+.1*doux(t,3),.4,.95)[...,None];l=(p@np.array([.3,.59,.11]))[...,None]/p.mean()
mou=np.array((92,108,50),'f4')*(.55+.5*l)*(1+.12*doux(t,2.2))[...,None];g=1-.22*s01((.22-y)/.22)[...,None];sort((p*(1-m)+mou*m)*g,'rp_mou_col.webp',80)
# pierre de taille vieillie (3 m) : blonde, coulures, lichen
q=lis(F_+'bo_taille_col.webp',t);l=(q@np.array([.3,.59,.11]))[...,None];l=l/l.mean();sa=s01((doux(t,30)*.5+doux(t,8)*.5-.35)/1.5)[...,None];li_=s01((doux(t,7)*.6+doux(t,2)*.5-1.15)/.5)[...,None]
yy=(np.arange(t)[:,None]+.5)/t*3;xx=(np.arange(t)[None]+.5)/t*3;jo=np.exp(-(np.minimum(yy%.5,.5-yy%.5)/.012)**2)*np.ones((1,t));dec=np.floor(yy/.5)%2*.5;jv=np.exp(-(np.minimum((xx+dec)%1,1-(xx+dec)%1)/.012)**2);jo=np.maximum(jo,jv)[...,None]
c=np.array((206,188,150),'f4')*(.45+.55*l)*(1+.05*doux(t,18))[...,None];c=c*(1-sa*.38);c=c*(1-li_*.7)+np.array((132,134,92),'f4')*li_*.7;sort(c*(1-.42*jo),'rp_taille_col.webp',80)
# cuivre : bandes de 50 cm, joint debout, vert-de-gris, coulures sombres, un peu de metal brun
x=(np.arange(t)[None]+.5)/t*8;f=x-np.floor(x);k=np.floor(x).astype(int)%8;j=np.exp(-(np.minimum(f,1-f)/.035)**2);cl=np.exp(-((f-.07)/.03)**2)
co=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-20*((np.fft.fftfreq(t)[:,None]*70)**2+(np.fft.fftfreq(t)[None]*2.2)**2))).real;co/=co.std()
c=np.array((104,158,136),'f4')*(1+rg.uniform(-.06,.06,8)[k]+.05*doux(t,22)+.06*co)[...,None];br=s01((doux(t,14)*.6+co*.6-1.15)/.9)[...,None];c=c*(1-br*.75)+np.array((112,86,58),'f4')*br*.75;h=np.exp(-(((np.arange(t)[:,None]/t*4+.5*(k%2))%1-.5)/.012)**2)
sort(c*(1-.42*j+.16*cl-.25*h)[...,None],'rp_cuivre_col.webp',82)
# la toile de l'ecran : le film, ou l'affiche WPA deja au credit
src=D+'essai/film/lune.jpg'
if os.path.exists(src):
    im=Image.open(src).convert('L');k=960/im.width;im=im.resize((960,round(im.height*k)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8));y0=(im.height-768)//2;q=np.asarray(im.crop((0,y0,960,y0+768)),'f4');q=np.clip((q-np.percentile(q,2))/(np.percentile(q,98)-np.percentile(q,2)),0,1);x_=np.arange(960);q=q*s01(np.minimum(x_,959-x_)/70.)[None];a=np.full((768,1536),.03,'f4');a[:,288:1248]=np.maximum(q,.03);a=(a+rg.normal(0,.012,a.shape))[...,None]
else: a=None
if a is not None:
    v=np.clip(1.08-.35*((np.linspace(-1,1,1536)[None]**2+np.linspace(-1,1,768)[:,None]**2)),.4,1)[...,None];e=np.array((30,27,24),'f4')+(np.array((240,230,206),'f4')-np.array((30,27,24),'f4'))*a;e=e*v;px=(np.arange(1536)%192<2)[None,:,None]|(np.arange(768)%192<2)[:,None,None];e=e*(1-.13*px)
    for q in range(9): X=int(rg.uniform(10,1526));e[:,X:X+1]*=1.12
    sort(e,'rp_ecran_col.webp',84)
# quatre cartes du ciel
im=Image.new('RGB',(1024,512),(206,190,152));d=ImageDraw.Draw(im);fo=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',19)
for q,nom in enumerate(('CIEL D’HIVER','CIEL DE PRINTEMPS','CIEL D’ÉTÉ','CIEL D’AUTOMNE')):
    cx=128+256*q;cy=236;R=112;d.rectangle((cx-124,6,cx+123,505),fill=(222,208,172),outline=(96,74,44),width=3);d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(30,52,84),outline=(150,116,60),width=3);[d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(82,108,140)) for r in(36,74)];[d.line((cx,cy,cx+R*math.cos(a),cy+R*math.sin(a)),fill=(60,84,116)) for a in np.arange(0,6.2,math.pi/6)]
    for _ in range(90): a,r=rg.uniform(0,6.28),R*.97*math.sqrt(rg.uniform());z=rg.choice([0,0,1,1.6]);d.ellipse((cx+r*math.cos(a)-z,cy+r*math.sin(a)-z,cx+r*math.cos(a)+z,cy+r*math.sin(a)+z),fill=(244,236,206))
    for _ in range(7):
        a,r=rg.uniform(0,6.28),R*rg.uniform(.2,.75);P=[(cx+r*math.cos(a),cy+r*math.sin(a))]
        for _ in range(4): P.append((P[-1][0]+rg.uniform(-24,24),P[-1][1]+rg.uniform(-20,20)))
        P=[p for p in P if math.hypot(p[0]-cx,p[1]-cy)<R-5];len(P)>1 and d.line(P,fill=(226,196,120));[d.ellipse((a_-2.2,b-2.2,a_+2.2,b+2.2),fill=(255,248,220)) for a_,b in P]
    b=d.textbbox((0,0),nom,font=fo);d.text((cx-(b[2]-b[0])/2,34),nom,font=fo,fill=(74,54,32));[d.line((cx-80,y_,cx+80,y_),fill=(150,128,92)) for y_ in range(392,480,14)]
sort(np.asarray(im,'f4')*(1+.025*np.tile(doux(512,8),(1,2)))[...,None],'rp_ciel_col.webp',84)
# touffe d'herbe seche et verte (image trouee)
im=Image.new('RGBA',(256,256),(120,128,62,0));d=ImageDraw.Draw(im)
for _ in range(70): x=rg.uniform(60,196);h=rg.uniform(90,245);b=(x-128)*rg.uniform(.3,1.1);w=rg.uniform(3,5.5);g=rg.uniform(.75,1.15);sec=rg.random()<.35;co_=(int((176 if sec else 108)*g),int((160 if sec else 128)*g),int((92 if sec else 52)*g),255);d.polygon([(x-w,256),(x+b*.4-w*.7,256-h*.6),(x+b,256-h),(x+b*.4+w*.7,256-h*.6),(x+w,256)],fill=co_)
im.save(O+'rp_touffe_col.webp',quality=86,method=5,exact=True)
# enseignes
CRE,ROU,VER=(238,224,192),(158,40,32),(44,78,60);im=Image.new('RGB',(2048,2048),CRE);d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';CEL={'raie':(0,960,2048,64)};d.rectangle((0,960,2048,1024),fill=VER)
for k_,(s,x0,y0,w_,h_,fd,co_) in dict(cine=('LE GRAND ÉCRAN',0,0,2048,330,ROU,CRE),soir=('CE SOIR : LE VOYAGE DANS LA LUNE',0,330,2048,190,CRE,(40,34,30)),buv=('BUVETTE',0,520,1024,200,VER,CRE),entr=('ENTRÉE',1024,520,1024,200,CRE,ROU),proj=('PROJECTION',0,720,1024,200,CRE,VER),obs=('OBSERVATOIRE',1024,720,1024,200,CRE,VER)).items():
    CEL[k_]=(x0,y0,w_,h_);d.rectangle((x0,y0,x0+w_-1,y0+h_-1),fill=fd);d.rectangle((x0+10,y0+10,x0+w_-11,y0+h_-11),outline=co_,width=7);z=h_
    while True:
        fo=ImageFont.truetype(F,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*.86 and q[3]-q[1]<h_*.56: break
        z-=3
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=co_)
sort(np.asarray(im.resize((1024,1024),Image.LANCZOS),'f4')*(1+.02*doux(1024,7)+.02*doux(1024,1.5))[...,None],'rp_lettres_col.webp',87);open(D+'donnees/lettres_rp.py','w').write('CEL='+repr(CEL)+'\n')
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O)) if f.endswith('.webp')})
