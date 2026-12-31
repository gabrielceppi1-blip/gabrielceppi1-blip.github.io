"""images_lc.py : planches rayees bleu/creme et rouge/creme, planches unies, crepi blanc et rouge du phare, bardeaux bleus et rouges, ponton, enseignes -> pret/lc_*.webp. Les autres images viennent de la ferme et du kit batir (noms bo_*, im_*)."""
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'lac/';O=D+'pret/';F_=S+'ferme/pret/';W=np.array([.3,.59,.11],'f4');rg=np.random.default_rng(7)
lis=lambda f,t=None:np.asarray((lambda i:i if t is None else i.resize((t,t),Image.LANCZOS))(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def teint(a,ton,k=.7,c=.25,lo=.55,hi=1.4): l=a@W;l=np.clip(l/l.mean(),lo,hi)**k;m=np.clip(a/a.reshape(-1,3).mean(0),.6,1.5);return np.array(ton,'f4')*l[...,None]*(1-c+c*m)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
BLEU,ROUG,CRE=np.array((64,96,78),'f4'),np.array((178,58,46),'f4'),np.array((236,222,192),'f4');BOIS=np.array((176,150,116),'f4')
# planches verticales de 20 cm (2 m, 10 planches) : grain du bois, joint sombre, peinture usee par le sel
t=1024;g=lis(F_+'bo_bv_col.webp',t)@W;import PIL.ImageFilter as PF
g=g-np.asarray(Image.fromarray(np.clip(g,0,255).astype('u1')).filter(PF.GaussianBlur(26)),'f4');g=1+np.clip(g/g.std()*.045,-.16,.12);xx=(np.arange(t)[None]+.5)/t*10;k=np.floor(xx).astype(int)%10;f=xx-np.floor(xx);joint=1-.52*np.exp(-(np.minimum(f,1-f)/.022)**2);var=1+rg.uniform(-.05,.05,10)[k]
us=doux(t,3)*.6+doux(t,1.2)*.5+doux(t,20)*.7;us=np.clip(us-1.45,0,1)[...,None]*.75
for n,a,b in(('rb',BLEU,CRE),('rr',ROUG,CRE),('cv',CRE,CRE),('bl',BLEU,BLEU)):
    c=np.where((k%2==0)[...,None],a,b)*np.ones((t,t,1),'f4')*(g*joint*var)[...,None];sort(c*(1-us)+BOIS*g[...,None]*us,'lc_%s_col.webp'%n,85)
h=(joint*g);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.2;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.2;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);sort(np.asarray(Image.fromarray(np.clip(n*127.5+127.5,0,255).astype('u1')).resize((512,512)),'f4'),'lc_pl_nor.webp',82);a=np.zeros((64,64,3),'f4');a[...,0]=235;a[...,1]=205;sort(a,'lc_pl_arm.webp')
# crepi du phare (3 m) : taches de sel, petites ecailles qui montrent le mur creme dessous
e=lis(S+'batir/pret/im_enduit_col.webp',t);ec=np.clip(doux(t,4)*.7+doux(t,14)*.8-2.0,0,1)[...,None]
sort(np.asarray(teint(e,(224,206,172),.9,.2,.55,1.3))*(1+.05*doux(t,60)+.03*doux(t,9))[...,None]*(1-ec*.16),'lc_cb_col.webp',84)      # enduit a la chaux, patine
for n,ton in(('cg',(188,58,46)),): c=teint(e,ton,.8,.15,.6,1.25)*(1+.035*doux(t,40)+.02*doux(t,6))[...,None];sort(c*(1-ec)+np.array((214,196,164),'f4')*ec,'lc_%s_col.webp'%n,84)
sort(teint(lis(F_+'bo_toi_col.webp'),(82,104,96),.85,.12),'lc_tb_col.webp',84);sort(teint(lis(F_+'bo_toi_col.webp'),(184,72,56),.85,.12),'lc_tr_col.webp',84)
# lames du ponton : 16 lames de 15 cm sur 2,4 m, en longueur (verticales dans l'image), un bout de lame par lame, jamais aligne avec sa voisine
nl=16;yy,xx=np.mgrid[0:t,0:t].astype('f4');xx=(xx+.5)/t*nl;k=xx.astype(int)%nl;f=xx-np.floor(xx);bout=((np.arange(nl)*7%nl+rg.uniform(.15,.85,nl))/nl*t)[k];dy=np.abs((yy-bout+t/2)%t-t/2)
fi=lambda sx,sy:(lambda z:z/z.std())(np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-20*((np.fft.fftfreq(t)[:,None]*sy)**2+(np.fft.fftfreq(t)[None]*sx)**2))).real)
gr=fi(1.2,60)*.05+fi(3.5,130)*.055+fi(.7,8)*.02;ton_=(1+rg.uniform(-.085,.085,nl))[k];chaud=rg.uniform(-.03,.03,nl)[k]
rai=1-.72*np.exp(-(np.minimum(f,1-f)/.026)**2);bo=1-.62*np.exp(-(dy/2.4)**2);clou=np.zeros((t,t),'f4')
for c_ in(.22,.78): clou=np.maximum(clou,np.exp(-(((f-c_)*t/nl)**2+(dy-11)**2)/7.))
h=rai*bo;c=np.array((190,152,110),'f4')*(h*ton_*(1+gr)*(1-.5*clou))[...,None]*np.stack([1+chaud,np.ones_like(chaud),1-chaud],-1);sort(c,'lc_po_col.webp',86)
h=h*(1+gr*.5);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);sort(np.asarray(Image.fromarray(np.clip(n*127.5+127.5,0,255).astype('u1')).resize((512,512)),'f4'),'lc_po_nor.webp',82)
# enseignes : fond creme, lettres bleues ; numeros des cabines
B=np.zeros((2048,2048,3),'f4')+CRE*.99;B*=(1+.02*doux(2048,30)+.015*doux(2048,4))[...,None];B[900:964]=BLEU;im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
CEL={'raie':(0,900,2048,64)};T=dict(nom=('LE LAC',0,0,2048,300,(44,74,58)),cafe=('HANGAR À BATEAUX',0,300,2048,300,(44,74,58)),sec=('BAIGNADE',0,600,1024,200,(178,46,36)))
for k_,(s,x0,y0,w_,h_,co) in T.items():
    CEL[k_]=(x0,y0,w_,h_);m=8 if h_>180 else 6;d.rectangle((x0+m,y0+m,x0+w_-m-1,y0+h_-m-1),outline=co,width=m);z=h_
    while True:
        fo=ImageFont.truetype(F,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*(.84 if h_>180 else .7) and q[3]-q[1]<h_*.60: break
        z-=3
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=co)
im.save(O+'lc_lettres_col.webp',quality=86,method=5);open(D+'donnees/lettres_lc.py','w').write('CEL='+repr(CEL)+'\n')
# saule : longues tiges qui pendent ; roseaux et massettes (images trouees)
from PIL import ImageFilter
def troue(im,f): a=np.asarray(im).astype('f4');v=a[...,3]>127;a[~v,:3]=a[v][:,:3].mean(0)*.8;Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=88,method=5,exact=True)
R_=np.random.default_rng(11);im=Image.new('RGBA',(1024,1024),(96,124,56,0));d=ImageDraw.Draw(im)
for k in range(46):
    x=R_.uniform(20,1004);L_=R_.uniform(560,1015);f_=R_.uniform(0,6.28);am=R_.uniform(4,16);g=R_.uniform(.72,1.12);X=lambda y:x+am*math.sin(y/190+f_)
    d.line([(X(y),y) for y in range(0,int(L_),16)],fill=(118,112,58,255),width=4)
    for y in np.arange(4,L_,9.):
        for s_ in(-1,1):
            l=R_.uniform(34,54)*(1-.45*(y/L_)**3);w=R_.uniform(5.5,8.);an=R_.uniform(.32,.62);x0=X(y);x1=x0+s_*l*math.sin(an);y1=y+l*math.cos(an);xm=(x0+x1)/2+s_*2;ym=(y0:=y)+(y1-y)/2;nx,ny=(y1-y0)/l*w,-(x1-x0)/l*w;c=g*R_.uniform(.84,1.16);d.polygon([(x0,y0),(xm+nx/1.6,ym+ny/1.6),(x1,y1),(xm-nx/1.6,ym-ny/1.6)],fill=(int(118*c),int(146*c),int(66*c),255))
troue(im,'lc_saule_col.webp');im=Image.new('RGBA',(1024,1024),(110,128,60,0));d=ImageDraw.Draw(im)
for k in range(120):
    x=R_.uniform(60,964);h=R_.uniform(430,940);b_=R_.uniform(-120,120);w=R_.uniform(7,13);c=R_.uniform(.72,1.15);sec=R_.random()<.22;co=(int((176 if sec else 104)*c),int((156 if sec else 134)*c),int((92 if sec else 58)*c),255);P=[(x+b_*(t_/12)**2,1024-h*t_/12) for t_ in range(13)];d.polygon([(p[0]-w*(1-i/12.5)/1.2,p[1]) for i,p in enumerate(P)]+[(p[0]+w*(1-i/12.5)/1.2,p[1]) for i,p in list(enumerate(P))[::-1]],fill=co)
for k in range(11):
    x=R_.uniform(110,914);h=R_.uniform(700,985);b_=R_.uniform(-40,40);d.line([(x,1024),(x+b_*.4,1024-h*.55),(x+b_,1024-h)],fill=(128,132,70,255),width=7);d.rounded_rectangle((x+b_-15,1024-h,x+b_+15,1024-h+118),15,fill=(104,66,38,255));d.line([(x+b_,1024-h),(x+b_+2,1024-h-26)],fill=(150,120,70,255),width=5)
troue(im,'lc_roseau_col.webp')
# seulement pour la visionneuse : l'eau
t=512;c=np.array((74,140,160),'f4')*(1+.07*doux(t,9)+.05*doux(t,3))[...,None];Image.fromarray(np.clip(c,0,255).astype('u1')).save(D+'essai/img/lc_eau_col.webp',quality=80);print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko')
