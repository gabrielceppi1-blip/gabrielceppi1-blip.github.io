"""Matieres du kit TOLE-FROIDE : photos CC0 de Poly Haven, eclaircies, fissurees, repeintes ; ecrit D/pret/tf_*.webp"""
import numpy as np, sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/';M=D+'mat/';O=D+'pret/'
rng=np.random.default_rng(31)
def im(n,t,c='RGB'): return np.asarray(Image.open(M+n+'.jpg').convert(c).resize((t,t),Image.LANCZOS),np.float32)/255
def sav(n,a,q=82): Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(O+n+'.webp',quality=q,method=4,exact=True)
def bruit(t,f,g):
    r=np.random.default_rng(g);o=np.zeros((t,t),np.float32);k=1.;s=0
    for i in range(4):
        n=f*2**i;a=r.random((n,n)).astype('f4');a=np.pad(a,1,mode='wrap');b=np.asarray(Image.fromarray(a).resize(((t*(n+2))//n,)*2,Image.BICUBIC));m=t//n;b=b[m:m+t,m:m+t];b=np.pad(b,((0,t-b.shape[0]),(0,t-b.shape[1])),mode='wrap');o+=b*k;s+=k;k*=.55
    return o/s
def ton(a,cible,sat=1.,gam=1.):
    l=a@np.array([.2126,.7152,.0722],'f4');a=l[...,None]+(a-l[...,None])*sat;a=np.clip(a,0,1)**gam;return a*(np.array(cible,'f4')/255/a.reshape(-1,3).mean(0))
def fissures(t,n,g,l=1.):
    """cracks that walk, branch and close on the borders"""
    r=np.random.default_rng(g);I=Image.new('L',(t,t));d=ImageDraw.Draw(I);k=t/2048
    def va(x,y,a,L,w):
        i=0
        while i<L:
            a+=r.normal(0,.33);s=r.uniform(8,26)*k;X,Y=x+np.cos(a)*s,y+np.sin(a)*s
            for u in(-t,0,t):
                for v in(-t,0,t): d.line([(x+u,y+v),(X+u,Y+v)],fill=int(150+105*r.random()),width=max(1,int(w*k*r.uniform(.6,1.5))))
            x,y=X,Y;i+=s
            if r.random()<.045 and w>1.6: va(x,y,a+r.choice([-1,1])*r.uniform(.6,1.3),(L-i)*.55,w*.6)
    for _ in range(n): va(*r.random(2)*t,r.random()*6.28,r.uniform(.5,1.2)*t,r.uniform(2.5,5.5)*l)
    return np.asarray(I.filter(ImageFilter.GaussianBlur(.8*k)),'f4')/255
def paquet(nom,col,src,t=1024,creux=None,h=None,rug=None,q=82,fort=1.):
    sav(nom+'_col',col,q);n=im(src+'_nor',t)*2-1;n[...,:2]*=fort;arm=im(src+'_arm',t);H=im(src+'_disp',t,'L') if h is None else h;H=(H-H.min())/(np.ptp(H)+1e-6)
    if creux is not None:
        c=np.asarray(Image.fromarray(creux).resize((t,t),Image.LANCZOS)) if creux.shape[0]!=t else creux
        gx=np.roll(c,1,1)-np.roll(c,-1,1);gy=np.roll(c,1,0)-np.roll(c,-1,0);n[...,0]-=gx*1.6;n[...,1]+=gy*1.6;arm[...,0]*=1-.7*c;arm[...,1]=np.maximum(arm[...,1],c);H=H*(1-.7*c)
    n/=np.linalg.norm(n,axis=2,keepdims=True);sav(nom+'_nor',n*.5+.5,84)
    if rug is not None: arm[...,1]=np.clip(arm[...,1]*rug[0]+rug[1],0,1)
    sav(nom+'_arm',np.dstack([arm[...,0],arm[...,1],np.zeros_like(H),.25+.75*H]),76);print(nom,col.shape[0],(col.reshape(-1,3).mean(0)*255).round())
# --- the yard: worn concrete slab, joints every 4 m, cracks, tyre dust
t=2048;a=ton(im('tfsol_col',t),(158,149,133),.55,.8);b=ton(im('tfcour_col',t),(166,160,148),.8);m=np.clip((bruit(t,4,5)-.42)*4,0,1)[...,None];a=a*(1-m*.6)+b*m*.6;c=fissures(t,9,3);f2=fissures(t,16,8,.45)*.6;c=np.maximum(c,f2);j=np.zeros((t,t),'f4');j[:7]=j[-7:]=1;j[:,:7]=j[:,-7:]=1;c=np.maximum(c,j*.95)
a*=(1-.72*c)[...,None];h=np.asarray(Image.fromarray((c*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)),'f4')/255;a*=(1-.45*h)[...,None]*np.array([1,.97,.92]);v=bruit(t,3,9);a*=(.84+.32*v)[...,None];paquet('tf_sol',a,'tfsol',1024,c,q=80)
# --- the walls of concrete: pale, stained, cracked
t=1024;a=ton(im('tfmur_col',t),(172,164,150),.75,.85);c=fissures(t,4,21,1.);s=bruit(t,3,22);a*=(1-.6*c)[...,None]*(.82+.36*s)[...,None];paquet('tf_beton',a,'tfmur',t,c)
# --- brick, and brick once whitewashed
a=ton(im('tfbrique_col',2048),(146,94,70),1.02,1.);a*=(.80+.4*bruit(2048,3,4))[...,None];paquet('tf_brique',a,'tfbrique',1024,q=80,fort=1.25)
a=ton(im('tfchaux_col',t),(206,192,160),.75);br=ton(im('tfbrique_col',t),(150,92,68),1.2);paquet('tf_chaux',a,'tfchaux',t,fort=1.3)
# --- grey corrugated sheet, eaten by rust
a=ton(im('tftole_col',t),(150,154,152),.5);r=np.clip((bruit(t,4,31)*.7+bruit(t,16,32)*.3-.55)*9,0,1);ro=np.array([.44,.23,.11])*(.6+.8*bruit(t,24,33))[...,None];a=a*(1-r[...,None]*.8)+ro*r[...,None]*.8;paquet('tf_tole',a,'tftole',t)
# --- four paints of the containers, from one photo: paint faded, chips, streaks of rust
g=im('tfrouille_col',t);l=g@np.array([.2126,.7152,.0722],'f4');pe=np.clip(np.clip((g[...,0]/(g[...,1]+.02)-1.2)*3.4,0,1)*np.clip((l-.045)*16,0,1)*1.5,0,1);ml=(l*pe).sum()/pe.sum()
ec=np.clip((bruit(t,20,41)*.6+bruit(t,6,42)*.4-.70)*22,0,1);pe=pe*(1-ec);cou=np.asarray(Image.fromarray(1-pe).resize((t,t)));dn=np.zeros_like(cou);x=cou.copy()
for k in range(90): x=np.roll(x,1,0)*.975;dn=np.maximum(dn,x*.24)
for nom,c_ in dict(bleu=(46,108,164),orange=(214,112,44),vert=(80,134,80),creme=(214,202,170)).items():
    c0=np.array(c_,'f4')/255;p=c0*(np.clip(l/ml,.3,1.5)**.55)[...,None]*(.90+.20*bruit(t,3,43))[...,None];p=p*.9+.1*np.array([.62,.6,.56])*bruit(t,5,44)[...,None]*1.4;p*=1-dn[...,None]*np.array([.30,.52,.66]);ru=np.array([.36,.19,.10])*(.55+.9*bruit(t,30,45))[...,None];a=p*pe[...,None]+ru*(1-pe[...,None])
    if nom=='bleu': paquet('tf_peint',a,'tfrouille',t,rug=(.8,.12))
    sav('tf_'+nom+'_col',a)
import os;os.unlink(O+'tf_peint_col.webp')
# --- wood: grey planks warmed, new wood of the crates
a=ton(im('tfbois_col',t),(142,114,86),.9,.8);paquet('tf_bois',a,'tfbois',t,fort=1.3)
g=im('tfcaisse_col',t);l=(g@np.array([.4,.5,.1],'f4'));l/=l.mean();a=np.array([.66,.49,.31])*(np.clip(l,.12,1.9)**.75)[...,None]*(.85+.3*bruit(t,5,51))[...,None];paquet('tf_caisse',a,'tfcaisse',t)
# --- our stencils: 4 x 8 cells
P=1024;I=Image.new('RGBA',(P,P));d=ImageDraw.Draw(I);fo=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Italic' not in f and 'Oblique' not in f];fo=(sorted([f for f in fo if 'Condensed' in f or 'Narrow' in f]) or sorted(fo))[0]
def T(x,y,w,h,s,c,cadre=False):
    z=h
    while z>8:
        F_=ImageFont.truetype(fo,int(z));b=d.textbbox((0,0),s,font=F_)
        if b[2]-b[0]<w*.92 and b[3]-b[1]<h*.84: break
        z-=2
    d.text((x+(w-b[2]-b[0])/2,y+(h-b[3]-b[1])/2),s,font=F_,fill=c)
    if cadre: d.rectangle([x+4,y+4,x+w-5,y+h-5],outline=c,width=6)
B_=(238,232,214,255);N_=(34,34,36,255);R_=(190,52,34,255);J_=(228,166,38,255)
T(0,0,512,128,'BRUMAL FRET',B_);T(512,0,512,128,'NORDAL',B_);T(0,128,256,128,'TF 07',B_);T(256,128,256,128,'TF 12',B_);T(512,128,256,128,'QUAI 3',N_,True);T(768,128,256,128,'QUAI 4',N_,True)
d.rectangle([0,256,1023,383],fill=(222,212,184,255));d.rectangle([0,256,1023,274],fill=R_);T(0,274,1024,108,'TÔLE-FROIDE',(44,74,104,255))
T(0,384,256,128,'22G1',B_);T(256,384,256,128,'ATELIER',N_);T(512,384,256,128,'HAUT',N_);T(768,384,256,128,'2,6 t',B_)
for i in range(8): d.polygon([(i*128-64,640),(i*128,512),(i*128+64,512),(i*128,640)],fill=J_);d.polygon([(i*128,640),(i*128+64,512),(i*128+128,512),(i*128+64,640)],fill=N_)
d.polygon([(64,640+118),(4,640+10),(124,640+10)],fill=J_);T(34,650,60,70,'!',N_);d.rectangle([136,648,248,760],fill=R_);T(136,648,112,112,'F4',B_);d.rectangle([264,648,500,760],fill=(44,74,104,255));T(264,648,236,112,'SORTIE',B_)
d.rectangle([512,640,1023,767],fill=(214,120,40,255));T(512,640,512,128,'ATELIERS MARNAC',B_)
x=np.asarray(I).copy();x[768:]=0
# stains and running rust, soft
yy,xx=np.mgrid[0:256,0:256]/255.;nb=bruit(256,8,61);nf=bruit(256,3,62)
s=np.clip(1-yy,0,1)**1.2*np.clip((bruit(256,16,63).mean(0)[None]*1.0+nf*.5-.62)*5,0,1)*np.minimum(1,8*np.minimum(xx,1-xx));x[768:1024,0:256]=np.dstack([np.full_like(s,96),np.full_like(s,54),np.full_like(s,28),s*225]).astype('u1')
s=np.clip((1-np.hypot(xx-.5,yy-.5)*2)*1.8+(nb-.5)*1.6,0,1)*.62;x[768:1024,256:512]=np.dstack([np.full_like(s,52),np.full_like(s,46),np.full_like(s,40),s*255]).astype('u1')
s=np.clip((yy**1.5)*1.2+(nb-.62)*1.2,0,1)*np.minimum(1,6*np.minimum(xx,1-xx))*.75;x[768:1024,512:768]=np.dstack([np.full_like(s,70),np.full_like(s,62),np.full_like(s,48),s*255]).astype('u1')
s=np.zeros((256,256));[s.__setitem__((slice(None),slice(int(o),int(o)+34)),(.35+.5*bruit(256,12,70+int(o)))[:,int(o):int(o)+34]) for o in(30,190)];s*=np.minimum(1,5*np.minimum(yy,1-yy))*(np.sin(yy*170)*.2+.8);x[768:1024,768:1024]=np.dstack([np.full_like(s,38),np.full_like(s,36),np.full_like(s,34),s*200]).astype('u1')
al=x[:768,:,3].astype('f4');us=np.asarray(Image.fromarray(bruit(1024,24,80)).crop((0,0,1024,768)));x[:768,:,3]=(al*np.clip((us-.36)*9,.12,1)).astype('u1');Image.fromarray(x).save(O+'tf_signes_col.webp',quality=86)
import os;print(sum(os.path.getsize(f) for f in glob.glob(O+'tf_*.webp'))//1024,'Ko')
