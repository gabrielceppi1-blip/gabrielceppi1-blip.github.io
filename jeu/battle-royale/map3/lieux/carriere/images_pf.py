"""images_pf.py : roche grise (lisse et a trous de foret), gravier, pierre, bois, tole vert passe, eau turquoise, herbe, enseignes et cadran -> pret/pf_*.webp. Base : images de la ferme (a nous) et rock_07 (Poly Haven, CC0)."""
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'carriere/';O=D+'pret/';rg=np.random.default_rng(11)
def sort(a,f,q=86): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
def lum(f,n=None): q=np.asarray(Image.open(f).convert('RGB'),'f4')@np.array([.3,.59,.11],'f4');return q
def teinte(src,dst,co,g=.85,garde=.25,lo=.35,hi=1.55):
    """same drawing, new colour: co, keeping a little of the first hues"""
    q=np.asarray(Image.open(src).convert('RGB'),'f4');l=q@np.array([.3,.59,.11],'f4');l=np.clip(l/l.mean(),lo,hi)**g;m=np.clip((q/np.maximum(q@np.array([.3,.59,.11],'f4'),8)[...,None])/(q.reshape(-1,3).mean(0)/(q.reshape(-1,3).mean(0)@np.array([.3,.59,.11],'f4'))),.7,1.4);sort(np.array(co,'f4')*l[...,None]*(1-garde+garde*m),dst)
F=S+'ferme/pret/bo_%s_col.webp'
for n,co,g in(('pie',(168,167,162),.9),('taille',(188,187,181),.8),('cour',(126,126,122),.95),('dal',(146,145,140),.85),('pou',(126,90,60),.85),('bh',(144,108,76),.9),('bv',(126,99,75),.95),('pl',(150,116,84),.9)): teinte(F%n,'pf_%s_col.webp'%n,co,g)
# roche
t=1024;l=lum(S+'batir/vue/img/rock_07_diff_1k.webp');l=np.tile(l/l.mean(),(2,2))[:t,:t];yy,xx=np.mgrid[0:t,0:t]/t;st=np.sin((yy*7+.35*doux(t,60)*.12)*2*math.pi);b=np.clip(l,.5,1.4)**.24*(1+.075*doux(t,70)+.02*doux(t,14)+.018*doux(t,2)+.03*st);b/=b.mean()
col=np.array((146,148,144),'f4')*b[...,None];m=np.clip(doux(t,34)-1.1,0,1)[...,None]*.35;col=col*(1-m)+np.array((112,124,92),'f4')*b[...,None]*m;fi=np.exp(-(np.abs(doux(t,26))/.018)**2)*(doux(t,50)>.3);col*=(1-.24*fi)[...,None];sort(col,'pf_roche_col.webp')
nr=np.tile(np.asarray(Image.open(S+'batir/vue/img/rock_07_nor_gl_1k.webp').convert('RGB'),'f4')/127.5-1,(2,2,1))[:t,:t];enc=lambda n:(n/np.linalg.norm(n,axis=2,keepdims=True)+1)*127.5;nr[...,:2]*=.62;sort(enc(nr),'pf_roche_nor.webp',90)
ar=np.tile(np.asarray(Image.open(S+'batir/vue/img/rock_07_arm_1k.webp').convert('RGB'),'f4'),(2,2,1))[:t,:t];ar[...,0]=np.clip(ar[...,0]*.5+128,0,255);ar[...,1]=np.clip(ar[...,1],190,250);ar[...,2]=0;sort(ar,'pf_roche_arm.webp',80)
# trous de foret : un demi tube tous les 37,5 cm, du haut en bas
f=(xx*8)%1-.5;tu=np.clip(1-(np.abs(f)/.11)**2,0,1)*(np.clip(np.sin(yy*2*math.pi*1+np.floor(xx*8)*1.9)*2+1.4,0,1));c2=col*(1-.26*tu)[...,None];sort(c2,'pf_foret_col.webp');n2=nr.copy();n2[...,0]+=np.where(tu>0,-f/.11*.9*tu**.5*(tu>0),0)*-1;sort(enc(n2),'pf_foret_nor.webp',90)
# tole ondulee vert passe : 24 ondes sur 2 m, rouille en bas et aux joints
k=24;on=np.sin(xx*k*2*math.pi);j=np.exp(-(np.minimum(yy%.5,.5-yy%.5)/.006)**2);rou=np.clip((doux(t,18)+.9*np.exp(-((yy%.5)/.05))-.95)*1.3,0,1);co=np.array((112,140,120),'f4')*(1+.13*on+.05*doux(t,50)+.03*doux(t,6)+.03*doux(t,2))[...,None];co=co*(1-rou[...,None]*.7)+np.array((132,92,66),'f4')*(1+.1*doux(t,4)+.1*on)[...,None]*rou[...,None]*.7;co*=(1-.4*j)[...,None];sort(co,'pf_tole_col.webp')
n3=np.dstack([-np.cos(xx*k*2*math.pi)*.75,0*xx,np.ones_like(xx)]);sort(enc(n3),'pf_tole_nor.webp',90)
for n_,co in(('trace',(101,101,98)),): teinte(F%'cour','pf_%s_col.webp'%n_,co,.95)
for n_,z_ in(('cour',1024),('trace',512)): Image.open(O+'pf_%s_col.webp'%n_).resize((z_,z_),Image.LANCZOS).save(O+'pf_%s_col.webp'%n_,quality=84,method=5)
t=512;yy,xx=np.mgrid[0:t,0:t]/t;ca=np.abs(doux(t,16));R_=np.clip(np.hypot(xx-.5,yy-.5)*2+.05*doux(t,40),0,1)[...,None]**1.7;sort((np.array((30,112,118),'f4')*(1-R_)+np.array((104,176,166),'f4')*R_)*(1+.03*doux(t,30)+.05*np.exp(-(ca/.12)**2))[...,None],'pf_eau_col.webp',86)      # turquoise, plus profond au milieu
h=doux(t,1.2)*.16+doux(t,5)*.10+doux(t,30)*.06;sort(np.array((92,112,48),'f4')*(1+h)[...,None]+np.array((26,18,4),'f4')*np.clip(doux(t,12),0,2)[...,None]*.4,'pf_herbe_col.webp',84)
# enseignes : bois vert passe, lettres claires ; cadran
VERT,CRE=(52,82,64),np.array((232,230,220),'f4');B=np.zeros((2048,2048,3),'f4')+np.array(VERT,'f4');B*=(1+.05*doux(2048,30)+.03*doux(2048,4))[...,None];B[1980:2044]=VERT;im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);FO='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';CL_=(236,233,222)
CEL={'raie':(0,1980,2048,64)};T=dict(nom=('PIERRE-FENDUE',0,0,2048,300),bureau=('BUREAU',0,300,1024,260),forge=('FORGE',1024,300,1024,260))
for k_,(s,x0,y0,w_,h_) in T.items():
    CEL[k_]=(x0,y0,w_,h_);m=8;d.rectangle((x0+m,y0+m,x0+w_-m-1,y0+h_-m-1),outline=CL_,width=7);z=h_
    while True:
        fo=ImageFont.truetype(FO,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*.86 and q[3]-q[1]<h_*.6: break
        z-=3
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=CL_)
CEL['heure']=(1224,1400,480,480);cx,cy,r=1464,1640,236;d.rectangle((1224,1400,1703,1879),fill=(244,242,232));d.ellipse((cx-r+6,cy-r+6,cx+r-6,cy+r-6),outline=VERT,width=10);fo=ImageFont.truetype(FO,54)
for i in range(60): a=i*math.pi/30;q=r-20 if i%5 else r-36;d.line((cx+q*math.sin(a),cy-q*math.cos(a),cx+(r-10)*math.sin(a),cy-(r-10)*math.cos(a)),fill=VERT,width=3 if i%5 else 10)
for i,s in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')): a=i*math.pi/6;q=d.textbbox((0,0),s,font=fo);d.text((cx+(r-70)*math.sin(a)-(q[0]+q[2])/2,cy-(r-70)*math.cos(a)-(q[1]+q[3])/2),s,font=fo,fill=(36,44,40))
for a,l_,w_ in((math.radians(305),104,18),(math.radians(60),158,12)): d.line((cx-24*math.sin(a),cy+24*math.cos(a),cx+l_*math.sin(a),cy-l_*math.cos(a)),fill=(30,34,32),width=w_)
d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=(30,34,32));im.save(O+'pf_lettres_col.webp',quality=88,method=5);open(D+'donnees/lettres_pf.py','w').write('CEL='+repr(CEL)+'\n');print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko')
