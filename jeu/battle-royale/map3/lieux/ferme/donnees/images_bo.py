"""images_bo.py : planches rouge oxyde, tuiles, chaume, paille, ble, tomates, tole des silos, enseignes -> pret/bo_*.webp"""
DAL='vt_dalle_col.webp'
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'ferme/';O=D+'pret/';H=D+'essai/ph/';W=np.array([.3,.59,.11],'f4');rg=np.random.default_rng(11)
lis=lambda f,t=None:np.asarray((lambda i:i if t is None else i.resize((t,t),Image.LANCZOS))(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def teint(a,ton,k=.7,c=.25,lo=.55,hi=1.4): l=a@W;l=np.clip(l/l.mean(),lo,hi)**k;m=np.clip(a/a.reshape(-1,3).mean(0),.6,1.5);return np.array(ton,'f4')*l[...,None]*(1-c+c*m)
def nor(h,s): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return n*127.5+127.5
def arm(t,r=225): a=np.zeros((t,t,3),'f4');a[...,0]=235;a[...,1]=r;return a
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
sort(teint(lis(O+'bo_bv_col.webp'),(142,60,43),.75,.12),'bo_rv_col.webp',87)
sort(teint(lis(D+'../scierie/pret/bd_tav_col.webp'),(214,176,112),.8,.2),'bo_toi_col.webp',85)
sort(teint(lis(D+'../scierie/pret/bd_pie_col.webp'),(228,200,154),.75,.2),'bo_pie_col.webp',86)
sort(teint(lis(D+'../scierie/pret/bd_tole_verte_col.webp'),(166,72,52),.8,.1),'bo_tole_verte_col.webp',84)
for n,f,ton in(('tui','red_slate_roof_tiles_01',(140,68,49)),('cha','thatch_roof_angled',(214,174,104))):
    sort(teint(lis(H+f+'_col.jpg',1024),ton,.75,.3),'bo_%s_col.webp'%n,84);sort(lis(H+f+'_nor.jpg',512),'bo_%s_nor.webp'%n,80);q=lis(H+f+'_arm.jpg',512);q[...,0]=np.maximum(q[...,0],180);q[...,1]=np.clip(q[...,1]*.5+120,180,250);q[...,2]=0;sort(q,'bo_%s_arm.webp'%n,78)
sort(teint(lis(H+'farm_soil_col.jpg',768),(150,112,78),.8,.3),'bo_terre_col.webp',80)
def brins(t,n,ang,da,l,ep,tons,fond):
    """thousands of straws, the later ones lighter; the picture repeats on both sides"""
    im=Image.fromarray(np.clip(fond,0,255).astype('u1'));d=ImageDraw.Draw(im);T=np.array(tons,'f4')
    for i in range(n):
        x,y=rg.uniform(0,t,2);a=ang+rg.normal(0,da);L=rg.uniform(*l);k=.62+.45*i/n+rg.uniform(-.14,.14);c=tuple(int(min(255,v*k)) for v in T[rg.integers(len(T))]);dx,dy=math.cos(a)*L/2,math.sin(a)*L/2;w=int(rg.integers(*ep))
        for ox in(-t,0,t):
            for oy in(-t,0,t):
                if -L<x+ox<t+L and -L<y+oy<t+L: d.line((x+ox-dx,y+oy-dy,x+ox+dx,y+oy+dy),fill=c,width=w)
    return np.asarray(im,'f4')
OR=[(236,196,112),(222,178,92),(246,212,136),(206,160,82)]
t=768;p=brins(t,9000,0.,.22,(60,190),(2,5),OR,np.zeros((t,t,3))+(168,126,64));sort(p,'bo_pai_col.webp',82);h=p@W;sort(nor(h/255,3.),'bo_pai_nor.webp',78);sort(arm(128,235),'bo_pai_arm.webp')
# bout de botte roulee : spirale de paille
t=512;y,x=np.mgrid[:t,:t]/(t/2)-1;r=np.hypot(x,y);im=Image.new('RGB',(t,t),(176,134,70));d=ImageDraw.Draw(im)
for i in range(7000):
    q=math.sqrt(rg.uniform(0,1));a=rg.uniform(0,6.3);L=rg.uniform(14,52)/t*2;k=(.62+.4*i/7000)*(.86+.22*math.cos(q*62-a));c=tuple(int(min(255,v*k)) for v in OR[rg.integers(4)]);b=a+L/max(q,.12);P=[((1+q*math.cos(s))*t/2,(1+q*math.sin(s))*t/2) for s in np.linspace(a,b,5)];d.line(P,fill=c,width=int(rg.integers(2,4)))
sort(np.asarray(im,'f4'),'bo_spi_col.webp',84)
# champ fauche : terre blonde, chaumes en rangs (le rang suit u)
t=1024;f=teint(lis(H+'farm_soil_col.jpg',t),(196,156,92),.6,.2);yy=np.arange(t)[:,None]/t*8;f*=(1.06-.20*np.abs(np.sin(yy*math.pi))**6)[...,None];p=brins(t,5200,0.,.5,(10,42),(1,4),OR,f);sort(p,'bo_chp_col.webp',80);h=(p@W)/255;sort(nor(np.asarray(Image.fromarray(h).resize((512,512))),1.6),'bo_chp_nor.webp',74);sort(arm(128,240),'bo_chp_arm.webp')
# tole ondulee creme des silos : ondes couchees tous les 11 cm, joints verticaux, boulons (2 m)
t=1024;yy,xx=np.mgrid[:t,:t]/t;on=np.sin(yy*2*math.pi*18);l=1+.05*on+.025*doux(t,60)+.02*doux(t,8);col=np.array((228,206,164),'f4')*l[...,None];m=np.clip(doux(t,24)-1.3,0,1)[...,None]*.35;col=col*(1-m)+np.array((190,132,92))*m
for X in(0.,.5): w=np.abs(xx-X);col[w<.004]*=.62;b=(np.hypot((xx-X-.02)*1,((yy*18)%1-.25)/18)<.0055);col[b]*=.55
sort(col,'bo_sil_col.webp',84);hh=np.asarray(Image.fromarray((on*.5).astype('f4')).resize((512,512)));sort(nor(hh,1.6),'bo_sil_nor.webp',84);sort(arm(128,150),'bo_sil_arm.webp')
# ---- images decoupees : ble de cote (2 x 1 m), ble de dessus (2,2 m), tomates (1,6 m)
def fini(im,f,col): a=np.asarray(im,'f4');A=a[...,3:]/255;q=np.asarray(im.filter(ImageFilter.GaussianBlur(3)),'f4');k=q[...,3:]/255;c=np.where(A>.05,a[...,:3],np.where(k>.01,q[...,:3]/np.maximum(k,.01),np.array(col,'f4')));c=np.where(k>.01,c,np.array(col,'f4'));Image.fromarray(np.concatenate([np.clip(c,0,255),a[...,3:]],-1).astype('u1'),'RGBA').save(O+f,quality=84,method=5)
w,h=1536,768;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
for i in range(300):
    x=rg.uniform(0,w);H_=rg.uniform(.62,.93)*h;le=rg.normal(0,22);k=.92+.34*i/300;c=tuple(int(min(255,v*k)) for v in OR[rg.integers(4)])+(255,)
    for ox in(-w,0,w):
        X=x+ox
        if not -90<X<w+90: continue
        tx,ty=X+le,h-H_;d.line((X,h,X+le*.35,h-H_*.55,tx,ty),fill=c,width=5);a=math.atan2(-H_*.45,le*.65)+.0;n=8
        for j in range(n):
            s=j*11;cx,cy=tx+math.cos(a)*s,ty+math.sin(a)*s;z=(8.5 if j<n-2 else 6)
            d.ellipse((cx-z,cy-z*1.1,cx+z,cy+z*1.1),fill=tuple(int(min(255,v*k*(1.08 if j%2 else .92))) for v in(244,204,118))+(255,))
            for e in(-1,1): d.line((cx,cy,cx+math.cos(a+e*.42)*34,cy+math.sin(a+e*.42)*34),fill=c,width=2)
        if i%3==0: b=rg.uniform(.25,.55);e=rg.choice((-1,1));d.line((X+le*.2,h-H_*b,X+le*.2+e*38,h-H_*b-46,X+le*.2+e*74,h-H_*b-18),fill=c,width=5)
fini(im,'bo_ble_col.webp',(206,160,82))
t=1024;im=Image.new('RGBA',(t,t),(0,0,0,0));d=ImageDraw.Draw(im)
for i in range(5200):
    y=(rg.integers(4)+.5+rg.normal(0,.24))/4*t;x=rg.uniform(0,t);a=rg.uniform(0,6.3);L=rg.uniform(16,44);k=.90+.36*i/5200;c=tuple(int(min(255,v*k)) for v in OR[rg.integers(4)])+(255,)
    for ox in(-t,0,t):
        for oy in(-t,0,t):
            if -50<x+ox<t+50 and -50<y+oy<t+50: d.line((x+ox,y+oy,x+ox+math.cos(a)*L,y+oy+math.sin(a)*L),fill=c,width=int(5+(i%5)))
fini(im,'bo_bled_col.webp',(206,160,82))
t=1024;im=Image.new('RGBA',(t,t),(0,0,0,0));d=ImageDraw.Draw(im);VR=[(112,172,72),(134,192,86),(94,152,62),(158,208,104)]
def feuille(x,y,a,L,c):
    q=[(0,0)]+[(s,e*(.30 if i%2 else .19)*math.sin(math.pi*min(1,s*.94+.06))) for e,R_ in((1,range(1,8)),(-1,range(7,0,-1))) for i in R_ for s in(i/8,)]+[(0,0)];q.insert(8,(1.,0));d.polygon([(x+(u*math.cos(a)-v*math.sin(a))*L,y+(u*math.sin(a)+v*math.cos(a))*L) for u,v in q],fill=c+(255,));d.line((x,y,x+math.cos(a)*L*.9,y+math.sin(a)*L*.9),fill=tuple(int(v*.78) for v in c)+(255,),width=3)
for i in range(5):
    x=(i+.5)*t/5;d.line((x,t,x+rg.uniform(-10,10),70),fill=(122,142,70,255),width=11)
for j in range(230):
    i=rg.integers(5);x=(i+.5)*t/5;y=rg.uniform(60,t-70);a=rg.uniform(-.5,.75) if rg.uniform()<.5 else math.pi-rg.uniform(-.5,.75);L=rg.uniform(80,150)*(.65+.35*y/t);k=.78+.34*j/230;c=tuple(int(min(255,v*k)) for v in VR[rg.integers(4)]);x+=rg.uniform(-20,20)
    for ox in(-t,0,t): -160<x+ox<t+160 and feuille(x+ox,y,a,L,c)
for j in range(44):
    x=(rg.integers(5)+.5)*t/5+rg.uniform(-60,60);y=rg.uniform(220,t-110);z=rg.uniform(17,27);c=[(206,52,34),(222,84,40),(190,40,28)][rg.integers(3)];d.ellipse((x-z,y-z*.92,x+z,y+z*.92),fill=c+(255,));d.ellipse((x-z*.5,y-z*.6,x-z*.05,y-z*.15),fill=(244,150,120,255))
fini(im,'bo_tom_col.webp',(112,172,72))
# ---- enseignes : planches rouge oxyde, lettres creme
b=lis(O+'bo_br_col.webp').mean(2);b=np.asarray(Image.fromarray(b).resize((1024,340)));b=np.tile(b/b.mean(),(1,2));B=np.zeros((2048,2048,3),'f4')+np.array((150,62,44))
B[0:340]=np.clip(b,.6,1.3)[...,None]**.8*np.array((152,62,44),'f4');B[340:540]=B[:200];B[900:964]=(236,222,186);im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
for s,(x0,y0,w_,h_) in{"BOTTE-D'OR":(0,0,2048,340),'SERRE':(0,340,1024,200),'LAIT - OEUFS':(1024,340,1024,200)}.items():
    d.rectangle((x0+16,y0+16,x0+w_-17,y0+h_-17),outline=(240,214,150),width=8 if h_>300 else 6);z=h_
    while True:
        fo=ImageFont.truetype(F,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*.86 and q[3]-q[1]<h_*.62: break
        z-=4
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=(250,232,188))
im.save(O+'bo_lettres_col.webp',quality=86,method=5);print('images faites')
# ---- 29 dec., 2e passe : peinture creme des boiseries, platre chaud, pavage blond, citronnier, salades
import sys;sys.path.insert(0,D+'donnees')
t=512;a=np.zeros((t,t,3),'f4')+np.array((228,206,166),'f4');a*=(1+.022*doux(t,40)+.018*doux(t,5))[...,None];m=np.clip(doux(t,7)-1.9,0,1)[...,None]*.4;sort(a*(1-m)+np.array((186,160,122))*m,'bo_crm_col.webp',84)
sort(teint(lis(D+'../scierie/pret/bd_plafond_col.webp'),(226,202,160),.5,.1),'bo_plafond_col.webp',84)
import glob;f=next(q for k in('vertige/pret','batir/pret','vertige/donnees','batir/vue/img','transport/pret','final/pret') for q in glob.glob(S+k+'/'+DAL));sort(teint(lis(f),(186,162,122),.75,.15,.45),'bo_dal_col.webp',84)
t=1024;im=Image.new('RGBA',(t,t),(0,0,0,0));d=ImageDraw.Draw(im);VC=[(96,150,62),(118,172,76),(82,132,54),(140,186,92)]
for j in range(420):
    q=math.sqrt(rg.uniform(0,1))*.40*t;a=rg.uniform(0,6.3);k=.72+.4*j/420;feuille(t/2+q*math.cos(a),t*.5+q*.92*math.sin(a),rg.uniform(0,6.3),rg.uniform(70,120),tuple(int(min(255,v*k)) for v in VC[rg.integers(4)]))
    if j%16==9: x,y=t/2+q*math.cos(a),t*.5+q*.92*math.sin(a);d.ellipse((x-20,y-26,x+20,y+26),fill=(246,206,62,255));d.ellipse((x-10,y-16,x-1,y-5),fill=(255,238,150,255))
fini(im,'bo_cit_col.webp',(96,150,62))
w,h=1024,512;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);VS=[(150,196,92),(176,214,112),(128,178,78),(196,226,136)]
for i in range(3):
    for j in range(34):
        x=(i+.5)*w/3;a=-math.pi/2+(1.25-.9*j/34)*(1 if j%2 else -1)*rg.uniform(.75,1.1);L=(.96-.35*j/34)*h*rg.uniform(.55,.72);k=.74+.34*j/34;c=tuple(int(min(255,v*k)) for v in VS[rg.integers(4)]);q=[(s,e*.36*math.sin(math.pi*min(1,.12+s*.80))*(1+.13*(int(s*12)%2))) for e,R_ in((1,range(13)),(-1,range(12,-1,-1))) for z in R_ for s in(z/12,)]
        for ox in(-w,0,w): d.polygon([(x+ox+(u*math.cos(a)-v*math.sin(a))*L,h-6+(u*math.sin(a)+v*math.cos(a))*L) for u,v in q],fill=c+(255,));d.line((x+ox,h-6,x+ox+math.cos(a)*L*.85,h-6+math.sin(a)*L*.85),fill=tuple(int(min(255,v*1.12)) for v in c)+(255,),width=4)
fini(im,'bo_sal_col.webp',(150,196,92))
