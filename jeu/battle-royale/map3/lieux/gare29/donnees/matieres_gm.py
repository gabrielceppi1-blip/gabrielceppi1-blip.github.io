"""matieres_gm.py : la feuille d'affiches et de panneaux de la gare, la faience, le ballast (tout dessine ici, noms inventes) -> pret/gm_*.webp"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/pret/';T='/usr/share/fonts/truetype/dejavu/DejaVu'
F=lambda s,k='Sans-Bold':ImageFont.truetype(T+k+'.ttf',s)
def bruit(t,l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l,mode='wrap');b-=b.min();return b/b.max()
def sav(n,a,q=80): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(O+n+'.webp',quality=q,method=4,exact=True)
def rel(n,H,f): gx=np.roll(H,1,1)-np.roll(H,-1,1);gy=np.roll(H,-1,0)-np.roll(H,1,0);v=np.dstack([gx*f,gy*f,np.ones_like(H)]);v/=np.linalg.norm(v,axis=2,keepdims=True);sav(n+'_nor',v*.5+.5,82)
arm=lambda n,ao,ru:sav(n+'_arm',np.dstack([ao,ru,np.zeros_like(ru)]),78)
# ---- faience : carreaux biseautes blancs, une ligne verte
t=512;y,x=np.mgrid[0:t,0:t];h,l=32,64;r=y//h;xx=(x+(r%2)*32)%l;yy=y%h;d=np.minimum(np.minimum(xx,l-1-xx),np.minimum(yy,h-1-yy));H=np.clip(d/6.,0,1);num=(r*37+((x+(r%2)*32)//l)*91)%17/17.;c=np.array([.93,.92,.87])*(.93+.08*num)[...,None];g=(r%16==5)|(r%16==6);c=np.where(g[...,None],np.array([.20,.50,.42])*(.9+.25*num)[...,None],c);j=(d<1.5)[...,None];c=np.where(j,.62,c)*(.93+.1*bruit(t,30,1))[...,None];sav('gm_faience_col',c,84);rel('gm_faience',H,1.6);arm('gm_faience',.75+.25*H,np.where(d<1.5,.8,.24+.12*bruit(t,5,2)))
# ---- ballast : cailloux serres
rg=np.random.default_rng(4);n=1500;P=rg.random((n,2))*t;Q=np.concatenate([P+[a,b] for a in(-t,0,t) for b in(-t,0,t)]);from scipy.spatial import cKDTree
D,I=cKDTree(Q).query(np.stack([y.ravel(),x.ravel()],1),k=2);e=((D[:,1]-D[:,0])/7.).reshape(t,t).clip(0,1);I=(I[:,0]%n).reshape(t,t);te=rg.random((n,3));H=e**.6*(.6+.5*te[I,0]);c=np.array([.80,.75,.68])*(.66+.5*te[I,1])[...,None]+(te[I,2]>.82)[...,None]*np.array([.10,.03,-.03]);c=c*(.52+.48*e**.5)[...,None]*(.86+.24*bruit(t,40,6))[...,None];sav('gm_ballast_col',c,80);rel('gm_ballast',H,3.);arm('gm_ballast',.4+.6*e,.86+.1*e)
# ---- acier des roues et des rails : gris froid, brosse, sans rouille
t=256;b1,b2=bruit(t,2.2,31),bruit(t,14,32);br=nd.gaussian_filter1d(np.random.default_rng(33).standard_normal((t,t)),9,axis=1,mode='wrap');br/=br.std();c=np.array([.37,.385,.41])*(.80+.22*b2+.14*b1+.05*br)[...,None];sav('gm_acier_col',c,82);rel('gm_acier',.25*br+b1,.35);arm('gm_acier',np.clip(.9+.1*b2,0,1),.40+.22*b2);t=512
# ---- la feuille des signes, 1024 x 1024
_F=F;F=lambda s,k='Sans-Bold':_F(s*4,k)
class Grand:
    def __init__(s,I): s.d=ImageDraw.Draw(I)
    def textlength(s,t,font): return s.d.textlength(t,font=font)/4
    def __getattr__(s,n):
        q=lambda v:[q(e) for e in v] if isinstance(v,list) else tuple(q(e) for e in v) if isinstance(v,tuple) else v*4
        def f(xy,*a,**k): 'width' in k and k.update(width=int(k['width']*4));'radius' in k and k.update(radius=k['radius']*4);return getattr(s.d,n)(q(xy if isinstance(xy,(list,tuple)) else list(xy)),*a,**k)
        return f
I=Image.new('RGBA',(4096,4096),(0,0,0,0));d=Grand(I);k=lambda q:q+(255,)
VE,CR,BL,RO,OC=(34,84,72),(250,240,214),(38,84,128),(190,66,46),(232,176,64)
def ens(x,y,w,h,tx,fo,en,f='Sans-Bold',cad=1):
    d.rectangle([x+1,y+1,x+w-2,y+h-2],fill=k(fo));cad and d.rectangle([x+5,y+5,x+w-6,y+h-6],outline=k(en),width=2);s=int(h*.66)
    while d.textlength(tx,font=F(s,f))>w-26: s-=2
    d.text((x+w/2,y+h/2),tx,font=F(s,f),fill=k(en),anchor='mm')
ens(0,0,1024,128,'GARE-MINUIT',VE,CR,'Serif-Bold')
d.ellipse([2,130,254,382],fill=k(CR),outline=k(VE),width=12)
for i in range(60):
    a=np.radians(i*6);p=lambda r_:(128+r_*np.sin(a),256-r_*np.cos(a));d.line([p(108 if i%5 else 94),p(113)],fill=k((40,44,48)),width=3 if i%5 else 9)
for a,r_,w in((np.radians(354),86,8),(np.radians(-3),58,12)): d.line([(128,256),(128+r_*np.sin(a),256-r_*np.cos(a))],fill=k((40,44,48)),width=w)
d.ellipse([118,246,138,266],fill=k(RO))
d.rectangle([258,130,764,382],fill=k((28,34,40)));d.text((511,150),'DÉPARTS',font=F(24),fill=k(OC),anchor='mm')
for i,(h_,v,q) in enumerate((('00:00','VERTIGE','1'),('00:12','PORT-ROUILLE','2'),('00:25','TÔLE-FROIDE','1'),('00:41','COUP-FRANC','3'),('00:58','FORT-SILENCE','2'),('01:10','BRAISE-NOIRE','4'))): Y=184+i*32;[d.text((X,Y),s,font=F(22,'SansMono-Bold'),fill=k(co),anchor='lm') for X,s,co in((276,h_,OC),(376,v,CR),(720,q,(120,210,170)))]
for i,s in enumerate(('1','2','3','4')): d.rectangle([768+i%2*128,130+i//2*126,768+i%2*128+125,130+i//2*126+122],fill=k(BL));d.text((768+i%2*128+62,130+i//2*126+60),s,font=F(96),fill=k((255,255,255)),anchor='mm')
for i,(s,a,b) in enumerate((('GUICHETS',VE,CR),('SORTIE',(48,128,84),(255,255,255)),('CONSIGNE',OC,(60,40,20)),('PASSAGE',BL,(255,255,255)),('CAFÉ DES VOIES',RO,CR),('COLIS',OC,(50,40,30)),('POSTE 1',(240,236,222),VE),('ROTONDE',(120,60,44),CR),('ATTENTE',BL,CR),('PRESSE',RO,CR),('TAXI',(250,200,60),(30,30,30)),('BUFFET',VE,CR))): ens(i%4*256,386+i//4*62,256,60,s,a,b)
def aff(i,fo,ti,so,f):
    x=i%6*170;Y=576;d.rectangle([x+2,Y,x+167,Y+236],fill=k(fo));f(x,Y);d.rectangle([x+2,Y+186,x+167,Y+236],fill=k(CR));s=22
    while d.textlength(ti,font=F(s))>150: s-=1
    d.text((x+84,Y+203),ti,font=F(s),fill=k((40,50,60)),anchor='mm');d.text((x+84,Y+224),so,font=F(12),fill=k(RO),anchor='mm')
def a0(x,Y): d.ellipse([x+100,Y+20,x+146,Y+66],fill=k(OC));d.polygon([(x+2,Y+186),(x+60,Y+60),(x+100,Y+130),(x+130,Y+90),(x+167,Y+186)],fill=k((92,132,150)));d.polygon([(x+42,Y+100),(x+60,Y+60),(x+80,Y+95),(x+62,Y+106)],fill=k((255,255,255)))
def a1(x,Y): [d.rectangle([x+14+j*30,Y+150-h_,x+38+j*30,Y+186],fill=k(c_)) for j,(h_,c_) in enumerate(((60,RO),(110,CR),(80,OC),(130,VE),(50,BL)))];[d.rectangle([x+20+j*30,Y+158-h_+q*16,x+26+j*30,Y+164-h_+q*16],fill=k((60,60,70))) for j,h_ in enumerate((60,110,80,130,50)) for q in range(max(1,h_//18))]
def a2(x,Y): d.rectangle([x+2,Y+120,x+167,Y+186],fill=k((36,96,130)));d.polygon([(x+30,Y+118),(x+140,Y+118),(x+120,Y+146),(x+50,Y+146)],fill=k(RO));d.polygon([(x+84,Y+20),(x+84,Y+110),(x+136,Y+110)],fill=k((255,255,255)));[d.arc([x+j*34,Y+150,x+34+j*34,Y+170],0,180,fill=k((200,226,236)),width=4) for j in range(5)]
def a3(x,Y): d.ellipse([x+24,Y+24,x+144,Y+144],fill=k(CR));d.rectangle([x+40,Y+70,x+128,Y+150],fill=k(VE));d.rectangle([x+50,Y+80,x+118,Y+112],fill=k((180,214,226)));[d.ellipse([x+52+j*46,Y+124,x+70+j*46,Y+142],fill=k(OC)) for j in(0,1)];d.polygon([(x+30,Y+186),(x+60,Y+150),(x+108,Y+150),(x+138,Y+186)],fill=k((90,80,74)))
def a4(x,Y): [d.pieslice([x+84-a_,Y+100-a_,x+84+a_,Y+100+a_],0+j*30,15+j*30,fill=k(RO)) for a_ in(76,) for j in range(12)];d.ellipse([x+54,Y+70,x+114,Y+130],fill=k(CR))
def a5(x,Y): [d.line([(x+10+j*24,Y+186),(x+84,Y+30)],fill=k(CR),width=3) for j in range(7)];d.polygon([(x+84,Y+30),(x+40,Y+60),(x+128,Y+60)],fill=k(RO));d.rectangle([x+68,Y+60,x+100,Y+186],fill=k(OC))
[aff(*q) for q in((0,(150,200,214),'LES HAUTS','EN 40 MINUTES',a0),(1,(120,176,200),'VERTIGE','LA VILLE EN GRAND',a1),(2,(246,206,130),"PORT-ROUILLE",'LE LARGE A 1 HEURE',a2),(3,(206,96,64),'LIGNE DE MINUIT','ELLE PART A L HEURE',a3),(4,(250,214,120),'COUP-FRANC','SOIR DE MATCH',a4),(5,(110,160,170),'LE PHARE','DERNIER TRAIN 23 H 58',a5))]
d.rectangle([2,820,340,1020],fill=k(CR));L=[(30,980),(60,900),(120,870),(180,900),(230,850),(310,860)];d.line(L,fill=k(RO),width=7);d.line([(60,900),(90,980),(190,990),(300,950)],fill=k(BL),width=7);[d.ellipse([a-8,b-8,a+8,b+8],fill=k((255,255,255)),outline=k((40,40,40)),width=3) for a,b in L+[(90,980),(190,990),(300,950)]];d.text((171,838),'LE RÉSEAU',font=F(18),fill=k((40,50,60)),anchor='mm')
[ens(344+i%3*226,820+i//3*50,222,48,s,a,b,cad=0) for i,(s,a,b) in enumerate((('GM 4207',(70,60,54),CR),('GM 118-3',(40,84,72),CR),('TARE 11 200',(70,60,54),CR),('KIL 24.0',(230,226,214),(40,40,40)),('GM 65001',(170,60,44),CR),('NE PAS TAMPONNER',OC,(50,40,30)),('VOIE 5',BL,(255,255,255)),('ATELIER',(120,60,44),CR),('CANTINE',VE,CR),('BUREAU DE POSTE',OC,(50,40,30)),('LAMPISTERIE',(70,60,54),CR),('CHEF DE GARE',VE,CR)))]
A=np.asarray(I.convert('RGBa').resize((2048,2048),Image.LANCZOS).convert('RGBA'),'f4')/255;A=A.copy();z2=lambda b:nd.zoom(b,2,order=1);A[...,:3]*=(.92+.14*z2(bruit(1024,5,9)))[...,None];u=np.clip((z2(bruit(1024,7,12))-.76)*6,0,.3)[...,None];A[...,:3]=A[...,:3]*(1-u)+.7*u;sav('gm_signes_col',A,84);print('matieres faites')
