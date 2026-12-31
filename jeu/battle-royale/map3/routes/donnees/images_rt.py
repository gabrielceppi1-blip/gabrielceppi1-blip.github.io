"""images_rt.py : les 5 images des routes. Photos CC0 : ambientCG Asphalt015 (grain), Asphalt027C (fissures), Poly Haven (gravier deja dans le jeu). Le reste est calcule."""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/routes/';A=D+'src/acg/x_%s/%s_1K-JPG_%s.jpg';G='/home/user/gabrielceppi1-blip.github.io/fichiers/photos/nature/sol_gravier_'
im=lambda a,k,m='RGB':np.asarray(Image.open(A%(a,a,k)).convert(m),float)/255
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,1)**(1/2.4)-.055)
fl=lambda a,s:nd.gaussian_filter(a,(s,s)+(0,)*(a.ndim-2),mode='wrap');rng=np.random.default_rng(30);u8=lambda a:np.uint8(np.clip(a,0,1)*255+.5)
def bruit(n,s,seed,wrap=True):
    r=np.random.default_rng(seed).normal(size=(n,n));r=nd.gaussian_filter(r,s,mode='wrap' if wrap else 'reflect');return r/r.std()
N=1024
# ---- le bitume : le grain de la photo, sans ses grandes taches (ce sont elles qui se repetent)
C=lin(im('Asphalt015','Color'));C=C/fl(C,28);C=1+(C-1)*.95;C*=np.array([.206,.194,.169]);Image.fromarray(u8(srgb(C))).save(D+'img/sol_bitume_col.webp',quality=86,method=6)
n=im('Asphalt015','NormalGL')*2-1;n[...,:2]-=n[...,:2].mean((0,1));n[...,:2]*=1.15;Image.fromarray(u8(np.dstack([n[...,0]*.5+.5,n[...,1]*.5+.5,np.ones((N,N))]))).save(D+'img/sol_bitume_nor.webp',quality=88,method=6)
h=im('Asphalt015','Displacement','L');h=(h-h.mean())/h.std();H=np.clip(.55+.19*h,0,1);ro=im('Asphalt015','Roughness','L');ro=np.clip(.80+.05*(ro-ro.mean())/ro.std(),0,1)
# les fissures en toile (photo) et les longues (calculees) : 1 = intact ; 8 m de cote, dans les voies rouge et bleue
d=im('Asphalt027C','Displacement','L');k=fl(d,14)-d;c=im('Asphalt027C','Color','L');k=k/k.std()*.7+(fl(c,12)-c)/c.std()*.35;toile=1-np.clip((nd.gaussian_filter(k,1.,mode="wrap")-.62)/.85,0,1)
print('toile couvre',(toile<.5).mean())
px=8./N;I=Image.new('L',(3*N,3*N),255);dr=ImageDraw.Draw(I)
def ligne(x,y,a,L,w,br=.16,nv=0):
    P=[(x,y)];a0=a
    for i in range(int(L/6)):
        a+=rng.normal()*.27+(a0-a)*.24;x+=6*math.cos(a);y+=6*math.sin(a);P.append((x,y))
        if nv<2 and rng.random()<br*.09: ligne(x,y,a+rng.choice([-1,1])*rng.uniform(.6,1.3),L*rng.uniform(.12,.35),w,br,nv+1)
    for ox in(0,N,2*N):
        for oy in(0,N,2*N): dr.line([(p+ox,q+oy) for p,q in P],fill=0,width=w)
for q in range(4): ligne(rng.uniform(0,N),rng.uniform(0,N),rng.normal()*.12+math.pi*(q%2),rng.uniform(600,1000),1)
for q in range(3): ligne(rng.uniform(0,N),rng.uniform(0,N),math.pi/2+rng.normal()*.2,rng.uniform(260,520),1,.2)
L_=np.asarray(I)[N:2*N,N:2*N];di=nd.distance_transform_edt(np.tile(L_,(3,3))>0)[N:2*N,N:2*N]*px;longue=np.clip(di/.07,0,1)
arm=np.dstack([toile,ro,longue,.25+.75*H]);Image.fromarray(u8(arm),'RGBA').save(D+'img/sol_bitume_arm.webp',quality=90,method=6,alpha_quality=80)
# ---- la planche : 4 nids-de-poule de 2 m, les dessins peints, les traces de pneus, une tache d'huile
W_,H_=2048,1024;COL=np.zeros((H_,W_,4));NOR=np.zeros((H_,W_,3));NOR[...,2]=1;HT=np.ones((H_,W_))
gc=lin(np.asarray(Image.open(G+'col.webp').convert('RGB').resize((1024,1024),3),float)/255);gh=np.asarray(Image.open(G+'arm.webp').resize((1024,1024),3),float)[...,3]/255
cr=1-toile;M=512;yy,xx=np.mgrid[0:M,0:M];mm=2./M
FORMES=[[(0,0,.40,.30)],[(-.16,.05,.30,.24),(.20,-.05,.27,.22)],[(0,0,.29,.27),(.36,.30,.12,.10)],[(-.05,-.10,.46,.24),(.16,.18,.26,.18),(-.42,.30,.08,.08)]]
for q,F in enumerate(FORMES):
    X,Y=(xx-M/2)*mm,(yy-M/2)*mm;b1,b2,b3=(bruit(M,s,90+q*7+i,0) for i,s in enumerate((26,9,3)))
    f=np.full((M,M),9.)
    for a,b,r,s in F: f=np.minimum(f,(np.hypot((X-a)/r,(Y-b)/s)-1)*min(r,s))
    f=f+.034*b1+.018*b2+.007*b3                    # metres du bord : dedans < 0
    et=f-.06-.05*np.clip(b1+.4*b2,-1,1.4)          # la couche du dessus est partie un peu plus loin
    g0=np.roll(gh,(q*211,q*137),(0,1))[:M*2:2,:M*2:2];g1=np.roll(gc,(q*211,q*137),(0,1))[:M*2:2,:M*2:2]
    fond=.10+.16*np.clip(1+f/.22,0,1)**2+.16*(g0-.5);ma=.62+.03*b3;pas=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    z=1-(1-ma)*(1-pas(-.012,.012,et));z=z+(fond-z)*(1-pas(-.045,.006,f))          # 1 = la route, 0 = 8 cm plus bas
    fi=np.roll(cr,(q*301,q*83),(0,1))[:M,:M];fi=nd.zoom(fi,.999,order=1)[:M,:M] if 0 else fi;bord=np.exp(-np.clip(et,0,9)/.17);ck=np.clip(fi*1.6,0,1)*bord*(et>0);z=z-.14*ck
    caillou=(g0>.60+.30*np.clip(et/.45,0,1))*(et>0)*(np.random.default_rng(q).random((M,M))*0+1)*pas(.52,.30,et)*(bruit(M,11,300+q,0)>.55);z=z+.10*caillou
    gy,gx=np.gradient(nd.gaussian_filter(z,.7)*.08,mm);nn=np.dstack([-gx,gy,np.ones((M,M))]);nn/=np.linalg.norm(nn,axis=2)[...,None]      # vert vers le haut de l'image
    ded=1-pas(-.03,.0,f);mar=(1-pas(-.012,.012,et))*(1-ded);c0=np.array([.060,.057,.052])*(1+.22*b3[...,None]*.6)*(.8+.7*g0[...,None])
    cc=g1*np.array([1.0,.86,.68])*.62;cc=cc*(.16+.84*pas(.0,.17,-f))[...,None]
    col=np.array([.17,.155,.13])*np.ones((M,M,1));col=np.where(caillou[...,None]>0,g1*.95,col);col=col*(1-mar[...,None])+c0*1.25*mar[...,None];col=col*(1-ded[...,None])+cc*ded[...,None]
    paroi=np.maximum(np.exp(-(f/.026)**2),.8*np.exp(-(et/.012)**2));col=col*(1-.85*paroi[...,None]);col=col*(1-ck[...,None])+.028*ck[...,None]
    pous=.34*np.exp(-np.clip(et,0,9)/.13)*np.clip(.6+.5*b2,0,1)*(et>0);al=np.maximum.reduce([ded,mar,ck*.92,caillou*.95,pous]);t=np.minimum.reduce([xx,yy,M-1-xx,M-1-yy])*mm;al=al*np.clip(t/.10,0,1)
    o=q*M;COL[:M,o:o+M,:3]=srgb(col);COL[:M,o:o+M,3]=al;NOR[:M,o:o+M]=nn;HT[:M,o:o+M]=np.clip(z,0,1)
P=Image.new('L',(W_*2,H_*2),0);p=ImageDraw.Draw(P);BL=Image.new('L',(W_*2,H_*2),0);pb=ImageDraw.Draw(BL)          # dessine 2 fois plus grand
FN='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def texte(t,x,y,w,h):
    f=ImageFont.truetype(FN,300);b=f.getbbox(t);T=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(T).text((-b[0],-b[1]),t,font=f,fill=255);P.paste(T.resize((w*2,h*2),Image.LANCZOS),(x*2,y*2))
texte('P',62,534,132,212);texte('LIVRAISON',272,532,480,88)
# fauteuil : blanc sur carre bleu
pb.rounded_rectangle([16,1552,494,2030],30,fill=255);s=lambda x,y:(16+x*4.78,1552+y*4.78);w_=38
p.ellipse([*s(37,9),*s(51,23)],fill=255);p.line([s(45,26),s(47,54),s(68,54),s(78,80),s(88,76)],fill=255,width=w_,joint='curve');p.line([s(46,38),s(66,38)],fill=255,width=30);p.arc([*s(20,40),*s(70,90)],25,275,fill=255,width=30)
def fleche(cx,quoi):
    X=lambda x,y:((cx+x)*2,(512+y)*2)
    if 'd' in quoi: p.polygon([X(-16,496),X(16,496),X(16,196),X(-16,196)],fill=255);p.polygon([X(-46,206),X(0,16),X(46,206)],fill=255)
    if 't' in quoi: b=0 if 'd' in quoi else -34;p.polygon([X(b-16,496),X(b+16,496),X(b+16,330),X(b+52,262),X(b+52,222),X(b+20,232),X(b-16,300)],fill=255);p.polygon([X(b+50,158),X(b+50,322),X(b+110 if b else 118,240)],fill=255)
fleche(896,'d');fleche(1152,'t');fleche(1408-20,'dt')
p.rectangle([512+8,1792+16,1534-8,2047-16],fill=255)
P=np.asarray(P.resize((W_,H_),Image.LANCZOS),float)/255;BL=np.asarray(BL.resize((W_,H_),Image.LANCZOS),float)/255
b=slice(512,None);a=np.maximum(P,BL)[b];COL[b,:,:3]=srgb(np.where(P[b][...,None]>.02,np.array([.66,.645,.60]),np.array([.035,.12,.36])));m=(P>0)&(P<1)&(BL>0);t=P[...,None];COL[m,:3]=srgb(np.array([.66,.645,.60])*t+np.array([.035,.12,.36])*(1-t))[m]
COL[b,:,3]=a
for i in(0,1):        # traces de pneus : 512 x 128 = 6 m x 0,24 m
    y0,x0=640+i*128,256;v,u=np.mgrid[0:128,0:512];g=nd.gaussian_filter(np.random.default_rng(i).normal(size=(128,512)),(1.2,30));g/=g.std();r=np.clip(1-abs(v-64)/46.,0,1)**.35*(.62+.26*g)*np.clip(u/150.,0,1)*np.clip((512-u)/40.,0,1);r*=.8+.35*(np.sin(v*.42)>-.3);COL[y0:y0+128,x0:x0+512]=np.dstack([np.full((128,512,3),srgb(np.array(.030))),np.clip(r,0,1)*.72])
r=np.hypot(xx-256,yy-256)/256;hu=np.clip(1.05-r*1.35+.17*bruit(M,30,700,0)+.10*bruit(M,8,701,0),0,1);go=(bruit(M,5,702,0)>2.1)*np.clip(1.1-r*1.2,0,1);COL[512:,1536:]=np.dstack([np.full((M,M,3),srgb(np.array(.035))),np.clip(np.clip(hu*1.6,0,1)*.62+go*.5,0,.75)*(r<.97)])
# la couleur sous le bord transparent reste celle du dessin (pas de lisere)
Image.fromarray(u8(COL),'RGBA').save(D+'img/rt_marques_col.webp',quality=86,method=6,alpha_quality=90)
Image.fromarray(u8(np.dstack([NOR[...,0]*.5+.5,NOR[...,1]*.5+.5,NOR[...,2],.25+.75*HT])),'RGBA').save(D+'img/rt_marques_nor.webp',quality=90,method=6,alpha_quality=85)
# une image pour regarder
F=np.array([.17,.163,.15]);V=lin(COL[...,:3])*COL[...,3:]+F*(1-COL[...,3:]);LU=np.clip((NOR@np.array([-.55,.45,.70])),0,1);Image.fromarray(u8(srgb(V*(LU/.7)[...,None]*1.5))).resize((1400,700)).save(D+'essai/planche_marques.jpg',quality=85)
A4=[Image.fromarray(u8(x)).resize((350,350)) for x in(srgb(C),toile,longue,H)];O=Image.new('RGB',(1400,1050));O.paste(Image.open(D+'essai/planche_marques.jpg'),(0,350));[O.paste(i.convert('RGB'),(k*350,0)) for k,i in enumerate(A4)];O.save(D+'essai/images.jpg',quality=85)
