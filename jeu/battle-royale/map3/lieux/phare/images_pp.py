"""images_pp.py : crepi blanc casse, panneaux emailles blancs et rouges, peintures unies, damier, beton, bitume, tole turquoise, lettres -> pret/pp_*.webp. Le reste (bo_*, im_*) vient de la ferme et du kit batir."""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'phare/';O=D+'pret/';F_=S+'ferme/pret/';W=np.array([.3,.59,.11],'f4');rg=np.random.default_rng(11)
lis=lambda f,t=None:np.asarray((lambda i:i if t is None else i.resize((t,t),Image.LANCZOS))(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
def etire(t,sx,sy): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-20*((np.fft.fftfreq(t)[:,None]*sy)**2+(np.fft.fftfreq(t)[None]*sx)**2))).real;return z/z.std()
def nor(h,f,k=2.,t2=512): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);sort(np.asarray(Image.fromarray(np.clip(n*127.5+127.5,0,255).astype('u1')).resize((t2,t2)),'f4'),f,82)
def arm(f,ru,o=240): a=np.zeros((64,64,3),'f4');a[...,0]=o;a[...,1]=ru*255;sort(a,f)
C3=lambda *c:np.array(c,'f4');CRE,ROU,TUR=C3(243,230,203),C3(192,44,36),C3(92,176,172);t=1024
# crepi blanc casse, coulures douces
e=lis(S+'batir/pret/im_enduit_col.webp',t)@W;e=np.clip(e/e.mean(),.7,1.25)**.55;cou=np.clip(etire(t,6,120)-1.4,0,1)*.07;sort(CRE*(e*(1+.02*doux(t,30))*(1-cou))[...,None],'pp_cr_col.webp');sort(C3(244,232,206)*(1+.012*doux(t,18)+.008*doux(t,2))[...,None],'pp_in_col.webp')
q=lis(F_+'bo_br_col.webp');l=q@W;m=q/np.maximum(q.reshape(-1,3).mean(0),1);l=np.clip(l/l.mean(),.45,1.6);sort(C3(188,98,68)*l[...,None]**.75*(.6+.4*np.clip(m,.6,1.5)),'pp_br_col.webp',86);sort(C3(238,226,200)*(.35+.65*l[...,None]**.45),'pp_bb_col.webp',84)
# panneaux emailles : 2 m, plaques de 1 x 0,5 m, joints fins, quatre vis
yy,xx=np.mgrid[0:t,0:t].astype('f4')/t;j=lambda a,n,l:np.exp(-(np.minimum(a*n%1,1-a*n%1)/n*2./l)**2);jo=np.maximum(j(xx,2,.007),j(yy,4,.007));sale=np.clip(etire(t,2.5,40)-1.2,0,1)*.10;ton=1+rg.uniform(-.018,.018,(4,2))[(yy*4).astype(int)%4,(xx*2).astype(int)%2]
vis=np.zeros((t,t),'f4')
for dx in(.05,.45): 
    for dy in(.03,.22): vis=np.maximum(vis,np.exp(-(((xx%.5)-dx)**2+((yy%.25)-dy)**2)*4/(.006**2)))
us=np.clip(doux(t,2.5)*.6+doux(t,16)*.8-2.1,0,1)
for n,c in(('em',CRE),('ro',ROU)): a=c*((1-.45*jo)*(1-sale)*ton*(1+.012*doux(t,24))*(1-.3*vis))[...,None];u=(us*.55)[...,None];sort(a*(1-u)+C3(126,92,74)*u,'pp_%s_col.webp'%n,86)
nor(1-.8*jo+.25*vis,'pp_em_nor.webp',3.);arm('pp_em_arm.webp',.42)
# peintures unies
for n,c in(('ru',ROU),('tq',TUR)): a=c*((1+.02*doux(t,24)+.012*doux(t,3))*(1-sale*.6))[...,None];u=(np.clip(us*1.1-.1,0,1)*.5)[...,None];sort(np.asarray(Image.fromarray(np.clip(a*(1-u)+C3(150,132,112)*u,0,255).astype('u1')).resize((512,512),Image.LANCZOS)),'pp_%s_col.webp'%n,86)
# damier creme et rouge brique (2 m, 6 carreaux)
k=((xx*6).astype(int)+(yy*6).astype(int))%2;jd=np.maximum(j(xx,6,.006),j(yy,6,.006));a=np.where(k[...,None]==0,C3(232,222,200),C3(168,60,48))*((1+.03*doux(t,20)+.015*doux(t,3))*(1-.4*jd))[...,None];sort(a,'pp_dam_col.webp',86);nor(1-.5*jd,'pp_dam_nor.webp',2.);arm('pp_dam_arm.webp',.38)
# dalle de beton : 4 m, joints de 2 m, taches, fissures fines
z=np.abs(doux(t,14)+.35*doux(t,4));fi=np.exp(-(z/.018)**2)*np.clip(doux(t,60)-.3,0,1)*.5;jb=np.maximum(j(xx,2,.009),j(yy,2,.009))*.55;ta=np.clip(doux(t,26)-.9,0,1)*.16;gr=1+.035*doux(t,.8)+.03*doux(t,5)+.03*doux(t,50)
h=(1-.55*jb)*(1-fi);sort(C3(206,194,170)*(h*gr*(1-ta*.6))[...,None],'pp_be_col.webp',85);nor(h+.03*doux(t,1.),'pp_be_nor.webp',2.2);arm('pp_be_arm.webp',.86)
# bitume chaud : grains, reprises, fissures
z=np.abs(doux(t,20)+.35*doux(t,5));fi=np.exp(-(z/.014)**2)*np.clip(doux(t,70)-.2,0,1)*.55;g=doux(t,.7);rep=np.clip(doux(t,60)*2-1.6,0,1)*.10;h=(1+.12*g+.035*doux(t,8)+.018*doux(t,60)-rep*.5)*(1-fi);sort(C3(112,106,98)*h[...,None]*np.stack([1+.02*doux(t,40),np.ones((t,t)),1-.02*doux(t,40)],-1),'pp_bi_col.webp',84);nor(h*.7,'pp_bi_nor.webp',1.5);arm('pp_bi_arm.webp',.93)
# tole ondulee turquoise passee
q=lis(F_+'bo_tole_verte_col.webp');l=q@W;l=np.clip(l/l.mean(),.5,1.5)**.7;sort(C3(124,178,172)*l[...,None],'pp_to_col.webp',84)
# lettres
A=2048;B=np.zeros((A,A,3),'f4')+CRE;im=Image.fromarray(np.clip(B*(1+.012*doux(A,20))[...,None],0,255).astype('u1'));d=ImageDraw.Draw(im);import glob
fo=lambda n:next(iter(glob.glob('/usr/share/fonts/**/'+n,recursive=True)));INK,INB,FIN=fo('InterDisplay-Black.otf'),fo('Inter-Bold.otf'),fo('InterDisplay-BlackItalic.otf') if glob.glob('/usr/share/fonts/**/InterDisplay-BlackItalic.otf',recursive=True) else fo('Inter-BlackItalic.otf');rg_=lambda c:tuple(int(v) for v in c)
CEL={'raie':(0,1984,2048,64),'nomv':(0,0,240,1920),'nom':(256,0,1792,256),'garage':(256,256,1024,192),'motel':(256,448,1024,192),'bou':(256,640,1024,192),'prix':(1300,256,748,1000),'cad':(256,832,300,360),'pom':(560,832,300,360),'acc':(256,1200,800,150)};CEL.update({'n%d'%(i+1):(256+150*i,1360,150,150) for i in range(6)})
def boite(k,fond,bord=None,m=8): x,y,w,h=CEL[k];d.rectangle((x,y,x+w-1,y+h-1),fill=rg_(fond));bord is not None and d.rectangle((x+m,y+m,x+w-m-1,y+h-m-1),outline=rg_(bord),width=max(3,m//2))
def mot(s,x,y,w,h,f,co):
    z=int(h*1.3)
    while True:
        F=ImageFont.truetype(f,z);q=d.textbbox((0,0),s,font=F)
        if q[2]-q[0]<=w and q[3]-q[1]<=h or z<12: break
        z-=3
    d.text((x+w/2-(q[0]+q[2])/2,y+h/2-(q[1]+q[3])/2),s,font=F,fill=rg_(co))
d.rectangle((0,1984,2047,2047),fill=rg_(ROU));NR=C3(54,40,36)
boite('nomv',ROU,CRE,10)
for i,c in enumerate('PLEIN-PHARE'): mot(c,38,44+167*i,164,128,INK,CRE)
for k,s,fd,co in(('nom','PLEIN-PHARE',ROU,CRE),('garage','GARAGE',CRE,ROU),('motel','MOTEL',ROU,CRE),('bou','BOUTIQUE',TUR*.8,CRE),('acc','CHAMBRES 1 À 6',CRE,NR)): boite(k,fd,co,10);x,y,w,h=CEL[k];mot(s,x+46,y+h*.21,w-92,h*.58,FIN if k=='nom' else INK,co)
x,y,w,h=CEL['prix'];boite('prix',CRE,ROU,12);d.rectangle((x+24,y+24,x+w-25,y+190),fill=rg_(ROU));mot('PLEIN-PHARE',x+60,y+66,w-120,84,FIN,CRE)
for i,(s,p) in enumerate((('ORDINAIRE','0,98'),('SUPER','1,06'),('GAZOLE','0,74'))): yy_=y+225+i*250;mot(s,x+56,yy_+22,w*.5,54,INB,NR);d.rectangle((x+56,yy_+96,x+w-57,yy_+212),fill=rg_(NR));mot(p,x+110,yy_+112,w-220,84,INK,CRE)
x,y,w,h=CEL['cad'];boite('cad',C3(246,242,230),NR,8);[d.rectangle((x+30,y+34+i*104,x+w-31,y+110+i*104),fill=rg_(NR)) for i in range(2)];mot('04,72',x+44,y+46,w-88,52,INK,CRE);mot('23,50',x+44,y+150,w-88,52,INK,CRE);mot('FRANCS',x+50,y+268,w-100,34,INB,ROU)
x,y,w,h=CEL['pom'];boite('pom',ROU,CRE,8);mot('SUPER',x+30,y+110,w-60,70,INK,CRE);mot('PLEIN-PHARE',x+34,y+230,w-68,30,INB,CRE)
for i in range(6): k='n%d'%(i+1);boite(k,CRE,ROU,6);x,y,w,h=CEL[k];mot(str(i+1),x+30,y+32,w-60,h-64,INK,ROU)
im.save(O+'pp_lettres_col.webp',quality=88,method=5);open(D+'donnees/lettres_pp.py','w').write('CEL='+repr(CEL)+'\n');im.resize((700,700)).save(D+'essai/lettres.jpg')
print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko')
