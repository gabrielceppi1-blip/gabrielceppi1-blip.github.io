"""Matieres du kit TOLE-FROIDE : photos CC0 de Poly Haven, eclaircies, fissurees, repeintes ; ecrit D/pret/tf_*.webp"""
import numpy as np, sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/';M=D+'mat/';O=D+'pret_neuf/'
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
# --- grey corrugated sheet : dull zinc, thin runs of rust along the ribs, no blot one could recognise from one sheet to the next
a=ton(im('tftole_col',t),(158,161,157),.35);g3=np.random.default_rng(7)
def fil(n,lmin,lmax,wmin,wmax,g,force=(.25,.6)):
    """runs of rust that start sharp and thin out downwards, closed on the four borders"""
    r=np.random.default_rng(g);M_=np.zeros((t,t),np.float32);yy=np.arange(t)
    for _ in range(n):
        x=r.random()*t;y0=r.random()*t;L_=r.uniform(lmin,lmax)*t;w=r.uniform(wmin,wmax);f=r.uniform(*force);d=(yy-y0)%t;c=np.where(d<L_,np.clip(1-d/L_,0,1)**1.6*np.minimum(1,d/6.),0)*f;ph=r.random()*6.28
        for k in range(-int(w*2)-2,int(w*2)+3): M_[yy,(np.round(x+2.2*np.sin(yy*6.2832/t*3+ph)).astype(int)+k)%t]=np.maximum(M_[yy,(np.round(x+2.2*np.sin(yy*6.2832/t*3+ph)).astype(int)+k)%t],c*np.exp(-(k/w)**2))
    return M_
r=np.clip(fil(46,.10,.42,1.5,5.,71)*(.55+.9*bruit(t,24,72))+np.clip(bruit(t,48,73)-.74,0,1)*1.1,0,1);ro=np.array([.45,.25,.13])*(.75+.5*bruit(t,24,33))[...,None];a=a*(.90+.2*bruit(t,5,34))[...,None];a=a*(1-r[...,None]*.75)+ro*r[...,None]*.75;paquet('tf_tole',a,'tftole',t)
# --- four paints of the containers : the photo gives the grain and the thin scratches ; its big rust patches are taken out (they came back every 2.6 m), true rust is laid by the kit (tf_rouille, never twice the same)
g=im('tfrouille_col',t);l=g@np.array([.2126,.7152,.0722],'f4');flou=lambda a,s:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(s)),'f4')/255;fl=flou(l,3);gr=np.clip((l-fl)*2.2,-.10,.10)
ec=np.clip((bruit(t,64,41)*.7+bruit(t,20,42)*.3-.73)*26,0,1);bo=np.clip(flou(ec,4)*1.6-ec,0,1);pou=np.clip((bruit(t,4,44)-.45)*2,0,1);sal=fil(40,.2,.7,3.,14.,75,(.05,.20))
for nom,c_ in dict(bleu=(44,104,160),orange=(212,108,42),vert=(76,130,78),creme=(212,201,172)).items():
    c0=np.array(c_,'f4')/255;p=c0*(1+gr)[...,None]*(.93+.14*bruit(t,3,43))[...,None];gris=np.array([.70,.69,.65]);p=p*(1-.13*pou[...,None])+gris*.13*pou[...,None];p*=1-sal[...,None]*np.array([.55,.62,.70]);p*=1-.25*bo[...,None];ru=np.array([.38,.21,.12])*(.7+.6*bruit(t,40,46))[...,None];a=p*(1-ec[...,None])+ru*ec[...,None]
    if nom=='bleu': n0=im('tfrouille_nor',t);sv=im;paquet('tf_peint',a,'tfrouille',t,rug=(.35,.42),fort=.45)
    sav('tf_'+nom+'_col',a,86)
import os;os.unlink(O+'tf_peint_col.webp')
# --- wood: grey planks warmed, new wood of the crates
a=ton(im('tfbois_col',t),(142,114,86),.9,.8);paquet('tf_bois',a,'tfbois',t,fort=1.3)
g=im('tfcaisse_col',t);l=(g@np.array([.4,.5,.1],'f4'));l/=l.mean();a=np.array([.66,.49,.31])*(np.clip(l,.12,1.9)**.75)[...,None]*(.85+.3*bruit(t,5,51))[...,None];paquet('tf_caisse',a,'tfcaisse',t)
# --- our stencils : 4 x 8 cells, drawn twice as fine (the places stay the same : other quarters use them) ; the wear only thins the paint, it never eats a letter
P=2048;FO='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def mot(s,w,h,c,serre=.80,part=(.90,.70)):
    """a word drawn big, squeezed a little like a stencil, laid in w x h"""
    F_=ImageFont.truetype(FO,300);b=F_.getbbox(s);q=Image.new('L',(b[2]-b[0]+20,b[3]-b[1]+20));ImageDraw.Draw(q).text((10-b[0],10-b[1]),s,font=F_,fill=255);r=min(w*part[0]/(q.width*serre),h*part[1]/q.height);q=q.resize((max(1,int(q.width*serre*r)),max(1,int(q.height*r))),Image.LANCZOS);o=Image.new('RGBA',(w,h),c[:3]+(0,));o.paste(Image.new('RGBA',q.size,c),((w-q.width)//2,(h-q.height)//2),q);return o
def feuille(T_,fonds,sortie,taches):
    I=Image.new('RGBA',(P,P));d=ImageDraw.Draw(I);k=P//1024;[f(d,k) for f in fonds]
    for x,y,w,h,s,c,*cadre in T_:
        o=mot(s,w*k,h*k,c);I.alpha_composite(o,(x*k,y*k))
        if cadre: d.rectangle([(x+5)*k,(y+5)*k,(x+w-6)*k,(y+h-6)*k],outline=c,width=6*k)
    x=np.asarray(I).copy();v=np.asarray(I.filter(ImageFilter.GaussianBlur(5)))    # the colour runs a little past the letters : no dark rim from far
    al=x[...,3:4]/255.;m=v[...,3:4]/255.;x[...,:3]=np.where(al>.02,x[...,:3],np.where(m>.002,v[...,:3]/np.maximum(m,.01) if False else v[...,:3],x[...,:3])).clip(0,255).astype('u1')
    us=bruit(P,90,80)*.6+bruit(P,30,81)*.4;gr=np.clip((us-.30)*7,.0,1);rn=bruit(P,6,82);a=x[...,3].astype('f4')*(.80+.20*gr)*(.90+.10*np.clip((rn-.3)*3,0,1));H_=taches[1] if taches else P
    x[:H_,:,3]=a[:H_].astype('u1');x[H_:]=0
    if taches: taches[0](x,k)
    Image.fromarray(x).save(O+sortie+'.webp',quality=88,method=5,exact=True)
B_=(240,236,222,255);N_=(34,34,36,255);R_=(190,52,34,255);J_=(228,166,38,255);BL_=(44,74,104,255)
def fond1(d,k):
    r=lambda q,c:d.rectangle([q[0]*k,q[1]*k,q[2]*k+k-1,q[3]*k+k-1],fill=c);g=lambda q,c:d.polygon([(a*k,b*k) for a,b in q],fill=c)
    r((0,256,1023,383),(224,215,188,255));r((0,256,1023,270),R_)
    for i in range(9): g([(i*128-64,640),(i*128,512),(i*128+64,512),(i*128,640)],J_);g([(i*128,640),(i*128+64,512),(i*128+128,512),(i*128+64,640)],N_)
    d.rectangle([0,640*k,P,P],fill=(0,0,0,0));g([(64,762),(4,652),(124,652)],N_);g([(64,750),(15,658),(113,658)],J_);r((136,648,247,759),R_);r((264,648,499,759),BL_);r((512,640,1023,767),(212,116,40,255))
def tach1(x,k):
    n=256*k;yy,xx=np.mgrid[0:n,0:n]/(n-1.);nb=bruit(n,8,61);nf=bruit(n,3,62);d_=lambda c,s:np.dstack([np.full_like(s,v) for v in c]+[s*255]).clip(0,255).astype('u1');o=768*k
    x[o:o+n,0:n]=d_((98,58,32),coul(n,9,5,.75));s=np.clip((1-np.hypot(xx-.5,yy-.5)*2)*1.8+(nb-.5)*1.6,0,1)*.55;x[o:o+n,n:2*n]=d_((54,49,43),s)
    s=np.clip((yy**1.5)*1.2+(nb-.62)*1.2,0,1)*np.minimum(1,6*np.minimum(xx,1-xx))*.7;x[o:o+n,2*n:3*n]=d_((74,66,51),s);s=np.zeros((n,n))
    for q in(30,190): u=slice(q*k,(q+34)*k);s[:,u]=(.35+.5*bruit(n,12,70+q))[:,u]
    x[o:o+n,3*n:4*n]=d_((38,36,34),s*np.minimum(1,5*np.minimum(yy,1-yy))*(np.sin(yy*170)*.2+.8))
def coul(n,g,nb_,f,h0=.0):
    """true runs : each starts at a point (a bolt, a chip), wide and dark at its head, then a thread that thins out, never the same length"""
    r=np.random.default_rng(g);s=np.zeros((n,n),np.float32);yy=np.arange(n)
    for i in range(nb_):
        x0=(.1+.8*(i+r.uniform(.1,.9))/nb_)*n;y0=(h0+r.uniform(.02,.22))*n;L_=r.uniform(.38,.86)*n;w=r.uniform(.012,.034)*n;t_=np.clip((yy-y0)/L_,0,1);p=np.where((yy>=y0)&(yy<y0+L_),np.clip(1-t_,0,1)**.75*np.clip((yy-y0)/(.012*n),0,1),0)*r.uniform(.6,1.)
        for m in range(1+r.integers(1,4)):
            dx=r.normal(0,w*1.1);ww=w*r.uniform(.25,.8);q=x0+dx+w*.4*np.sin(yy/n*r.uniform(5,14)+m);lo=np.clip(1-t_*r.uniform(.9,2.),0,1);X=np.arange(n)[None]-q[:,None];s=np.maximum(s,np.exp(-(X/(ww*(1.1-.6*t_)[:,None]))**2)*(p*lo**.6)[:,None])
        b=np.hypot((np.arange(n)[None]-x0)/1.25,yy[:,None]-y0)/w;s=np.maximum(s,np.clip(1.5-b+.8*(bruit(n,40,g*7+i)-.5),0,1)*.9)
    return np.clip(s*(.65+.7*bruit(n,32,g+90)),0,1)*f
CT=[(0,0,512,128,'BRUMAL FRET',B_),(512,0,512,128,'VELTORN',B_),(0,128,256,128,'TF 07',B_),(256,128,256,128,'TF 12',B_),(512,128,256,128,'QUAI 3',N_,1),(768,128,256,128,'QUAI 4',N_,1),(0,268,1024,118,'TÔLE-FROIDE',BL_),(0,384,256,128,'22G1',B_),(256,384,256,128,'ATELIER',N_),(512,384,256,128,'HAUT',N_),(768,384,256,128,'2,6 t',B_),(38,650,52,74,'!',N_),(136,648,112,112,'F4',B_),(264,648,236,112,'SORTIE',B_),(512,640,512,128,'ATELIERS MARNAC',B_)]
feuille(CT,[fond1],'tf_signes_col',(tach1,768*2))
# --- second sheet : true rust (3 runs, 2 bitten edges, 2 chips), ends of the piles of planks, earth and moss, two more names
def fond2(d,k): pass
def tach2(x,k):
    n=256*k;yy,xx=np.mgrid[0:n,0:n]/(n-1.);d_=lambda C,s:np.dstack([C if C.ndim==3 else np.broadcast_to(C,(n,n,3)),s*255]).clip(0,255).astype('u1');rz=lambda g:(np.array([112,62,34])*(.62+.8*bruit(n,20,g))[...,None])
    for i,(g,m) in enumerate(((21,4),(34,6),(55,3))): x[0:n,i*n:(i+1)*n]=d_(rz(g),coul(n,g,m,.95))
    b=np.minimum(1,7*np.minimum(xx,1-xx))
    for i,g in enumerate((61,62)): h=.18+.42*bruit(n,7,g)[0][None]*np.ones((n,1))+.22*(bruit(n,18,g+5)-.5)+.12*(bruit(n,50,g+9)-.5);s=np.clip((yy-(1-h))*14,0,1)*b;x[n:2*n,i*n:(i+1)*n]=d_(rz(g),s*.95)
    for i,g in enumerate((71,72)): q=bruit(n,9,g)*.6+bruit(n,34,g+3)*.4;c=np.clip(1-np.hypot(xx-.5,yy-.5)*2.1,0,1);s=np.clip((q+c*.32-.72)*18,0,1);x[n:2*n,(2+i)*n:(3+i)*n]=d_(rz(g),s*.95)
    # the end of a pile : 6 planks x 5 rows, rings, dark gaps
    u_=1024;I=Image.new('RGB',(u_,u_),(38,28,20));d=ImageDraw.Draw(I);r=np.random.default_rng(12);W_,H_=u_/6,u_/5
    for i in range(6):
        for j in range(5):
            t_=Image.new('RGB',(int(W_-16),int(H_-22)));e=ImageDraw.Draw(t_);c=np.array([186,148,104])*r.uniform(.86,1.08);cx,cy=r.uniform(-.3,1.3)*W_,r.choice([-1,1])*r.uniform(.6,1.6)*H_+H_/2;e.rectangle([0,0,*t_.size],fill=tuple(int(v) for v in c));R=max(W_,H_)*3
            while R>6: f=.80+.2*r.random();e.ellipse([cx-R,cy-R,cx+R,cy+R],outline=tuple(int(v*f) for v in c),width=5);R-=r.uniform(9,17)
            for _ in range(r.integers(0,3)): q=r.uniform(0,W_);e.line([(q,0),(q+r.uniform(-20,20),r.uniform(.3,1)*H_)],fill=tuple(int(v*.45) for v in c),width=3)
            I.paste(t_,(int(i*W_+8),int(j*H_+11)))
    a=np.asarray(I.resize((n,n),Image.LANCZOS),'f4')*(.86+.28*bruit(n,6,13))[...,None];x[2*n:3*n,0:n]=d_(a,np.ones((n,n)))
    te=np.array([92,76,52])*(.75+.5*bruit(n,30,14))[...,None];s=np.clip((yy*1.25-.45+(bruit(n,7,15)-.5)*1.1+(bruit(n,40,16)-.5)*.5)*3.2,0,1)*np.minimum(1,6*np.minimum(xx,1-xx));x[2*n:3*n,n:2*n]=d_(te,s*.95)
    mo=np.array([86,96,48])*(.7+.6*bruit(n,36,17))[...,None];s=np.clip((bruit(n,10,18)*.6+bruit(n,44,19)*.4+np.clip(1-np.hypot(xx-.5,yy-.5)*2,0,1)*.35-.72)*12,0,1);x[2*n:3*n,2*n:3*n]=d_(mo,s*.85)
    s=np.zeros((n,n));q=np.random.default_rng(20)
    for _ in range(26): y0=q.random()*n;x0=q.random()*n;L_=q.uniform(.1,.5)*n;m=(np.abs(yy*(n-1)-y0-(xx*(n-1)-x0)*q.uniform(-.12,.12))<q.uniform(.6,1.6)*k)&(xx*(n-1)>x0)&(xx*(n-1)<x0+L_);s[m]=q.uniform(.4,.9)
    x[2*n:3*n,3*n:4*n]=d_(np.array([176,172,160.]),s*b)
feuille([(0,768,512,128,'OSTREVAL',B_),(512,768,512,128,'KOLMARN',B_),(0,896,256,128,'TF 03',BL_),(256,896,256,128,'TF 21',B_),(512,896,512,128,'VELTORN',BL_)],[fond2],'tf_rouille_col',None)
x=np.asarray(Image.open(O+'tf_rouille_col.webp')).copy();tach2(x,2);Image.fromarray(x).save(O+'tf_rouille_col.webp',quality=88,method=5,exact=True)
# --- the wire of the fences : pale zinc, thin ; far away it fades instead of turning into a black board
n=512;yy,xx=np.mgrid[0:n,0:n];p=n/8.;u=(xx+yy)%p;v=(xx-yy)%p;dd=np.minimum(np.minimum(u,p-u),np.minimum(v,p-v))/math.sqrt(2) if 'math' in globals() else np.minimum(np.minimum(u,p-u),np.minimum(v,p-v))/2**.5
s=np.clip(2.1-dd,0,1);c=(np.array([176,180,178])*(1-.32*np.clip(dd/2,0,1))[...,None]*(.9+.2*bruit(n,16,91))[...,None]);Image.fromarray(np.dstack([c,s*255]).clip(0,255).astype('u1')).save(O+'tf_grille_col.webp',quality=90,exact=True);print('fil',round(float(s.mean()),3))
print(sum(os.path.getsize(f) for f in glob.glob(O+'tf_*.webp'))//1024,'Ko')
