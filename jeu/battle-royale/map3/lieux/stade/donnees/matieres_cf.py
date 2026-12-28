"""matieres_cf.py : matieres du stade COUP-FRANC (dessinees ici, plus le grain des photos CC0 du temoin) et sa feuille d'enseignes, tout invente. Ecrit pret/cf_*.webp"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade/pret/';T='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/pret/'
def br(t,l,g,ax=None): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l if ax is None else ax,mode='wrap');return b/b.std()
def sav(n,a,q=78): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(O+n+'.webp',quality=q,method=5)
def nor(n,h,k,q=74): gx=(np.roll(h,1,1)-np.roll(h,-1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k;v=np.dstack([gx,-gy,np.ones_like(h)]);v/=np.linalg.norm(v,axis=2,keepdims=True);sav(n,v*.5+.5,q)
t=512
# smooth render, four clear colours: soft clouds, faint rain streaks, hardly any grain
for k,(n,c) in enumerate((('blanc',(238,234,224)),('ciel',(158,198,220)),('soleil',(240,200,104)),('abricot',(236,160,116)))):
    a=np.array(c)/255*np.ones((t,t,3));l=1+.030*br(t,38,k+1)+.016*br(t,5,k+11)+.012*br(t,.8,k+21);a*=l[...,None];p=np.clip(br(t,9,k+41)-1.7,0,1)[...,None];sav('cf_%s_col'%n,a*(1-p*.35)+np.array([.80,.78,.74])*p*.35)
# mown turf: blades only, the bands come from two tints in the model
b=br(t,0,60,(2.6,.7));g=np.array([98,150,66])/255*(1+.13*b+.08*br(t,14,61)+.10*br(t,.9,62))[...,None];g[...,0]*=1+.07*br(t,26,63);sav('cf_gazon_col',g,72);nor('cf_gazon_nor',b,.35,66)
r=np.array([204,104,70])/255*(1+.05*br(t,.9,64)+.045*br(t,30,65)+.03*br(t,4,66))[...,None];sav('cf_piste_col',r,74)
# ribbed cladding, white
x=np.arange(t)/t*8%1;h=np.clip(np.minimum(x,1-x)*7-.7,0,1)*np.ones((t,1));e=(np.abs(x-.15)<.035)|(np.abs(x-.85)<.035);a=np.array([232,234,232])/255*(1-.13*e+.02*br(t,20,67))[...,None];sav('cf_bardage_col',a,76);nor('cf_bardage_nor',h,.9)
sav('cf_lisse_arm',np.dstack([np.ones((64,64)),np.full((64,64),.82),np.zeros((64,64))]),70)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FC='/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
import os
FC=FC if os.path.exists(FC) else F;K=3
class Plume:      # draws the same sheet K times finer
    def __init__(s,I): s.d=ImageDraw.Draw(I)
    def e(s,v): return [s.e(q) for q in v] if isinstance(v,list) else tuple(s.e(q) for q in v) if isinstance(v,tuple) else v*K
    def textbbox(s,p,t,font): return [q/K for q in s.d.textbbox(p,t,font=font)]
    def text(s,p,t,**k): s.d.text(s.e(p),t,**k)
    def regular_polygon(s,c,n,**k): s.d.regular_polygon(s.e(tuple(c)),n,**k)
    def __getattr__(s,m):
        def f(p,*a,**k):
            if 'width' in k: k['width']=max(1,int(k['width']*K))
            return getattr(s.d,m)(s.e(p),*a,**k)
        return f
_tt=ImageFont.truetype
class ImageFont: truetype=staticmethod(lambda p,t:_tt(p,int(t*K)))
I=Image.new('RGBA',(1024*K,1280*K),(0,0,0,0));d=Plume(I);BLE,JAU,BLA,COR,VER,CIE,NUI=(34,92,168),(250,196,50),(250,248,240),(226,92,66),(56,140,84),(140,196,226),(36,48,72)
def ens(x,y,w,h,s,f,e,cad=True):
    d.rectangle([x+1,y+1,x+w-2,y+h-2],fill=f+(255,));cad and d.rectangle([x+5,y+5,x+w-6,y+h-6],outline=e+(255,),width=3);k=int(h*.66)
    while True:
        g=ImageFont.truetype(FC,k);q=d.textbbox((0,0),s,font=g)
        if q[2]-q[0]<w-28: break
        k-=2
    d.text((x+w/2,y+h/2),s,font=g,fill=e+(255,),anchor='mm')
ens(0,0,1024,112,'STADE COUP-FRANC',BLE,BLA,False)
for i,(s,f,e) in enumerate((("TRIBUNE D'HONNEUR",BLE,BLA),('KOP NORD',JAU,NUI),('TRIBUNE VISITEURS',COR,BLA),('TRIBUNE POPULAIRE',VER,BLA))): ens(i%2*512,112+i//2*80,512,80,s,f,e)
for i,(s,f,e) in enumerate((('GUICHETS',BLE,BLA),('BUVETTE',COR,BLA),('VESTIAIRES',BLA,BLE),('BOUTIQUE DU CLUB',JAU,NUI),('SECOURS',BLA,(200,50,50)),('GYMNASE',CIE,NUI),('DOJO',BLA,NUI),('CENTRE DE FORMATION',BLE,BLA),('CENTRE DE SOINS',BLA,VER),('FOOT À CINQ',VER,BLA),('GUINGUETTE',JAU,(150,60,40)),('ATELIER DU STADE',NUI,JAU))): ens(i%4*256,272+i//4*64,256,64,s,f,e)
for i,(s,f,e) in enumerate((('OSTREVAL  ÉNERGIE',JAU,NUI),('BOISSONS LUMÉO',COR,BLA),('KOBA  LA SUPÉRETTE',BLA,(200,56,44)),('CYCLES ROVAN',CIE,NUI),('RADIO DES TOITS 98.4',BLE,JAU),('MATÉRIAUX BRUMAL',VER,BLA))): ens(i%2*512,464+i//2*64,512,64,s,f,e,False)
def blason(x,y,s,f,e):
    P=[(x+.12*s,y+.08*s),(x+.88*s,y+.08*s),(x+.88*s,y+.55*s),(x+.5*s,y+.95*s),(x+.12*s,y+.55*s)];d.polygon(P,fill=f+(255,));d.polygon([(x+.5*s,y+.08*s),(x+.88*s,y+.08*s),(x+.88*s,y+.55*s),(x+.5*s,y+.95*s)],fill=e+(255,));d.line(P+[P[0]],fill=BLA+(255,),width=5);d.ellipse([x+.3*s,y+.24*s,x+.7*s,y+.64*s],fill=BLA+(255,));d.polygon([(x+(.5+.11*math.sin(a*1.2566))*s,y+(.44-.11*math.cos(a*1.2566))*s) for a in range(5)],fill=NUI+(255,))
for i,s in enumerate('ABCDEF'): ens(128*i,656,128,128,s,(BLE,JAU,COR,VER,BLA,CIE)[i],(BLA,NUI,BLA,BLA,BLE,NUI)[i])
blason(768,656,128,BLE,JAU);blason(896,656,128,VER,CIE)
# the mural: runners and a goalkeeper in flat colours
d.rectangle([0,784,1023,1023],fill=(246,226,178,255));d.ellipse([360,800,660,1100],fill=JAU+(255,));[d.polygon([(k*128-60,1023),(k*128+60,880+(k*37)%60),(k*128+190,1023)],fill=((178,206,160),(150,190,170))[k%2]+(255,)) for k in range(9)];d.rectangle([0,1000,1023,1023],fill=(104,160,84,255))
def joueur(x,y,s,c,c2,A,sens=1):
    def m(P,w,k):
        P=[(x+p[0]*s*sens,y-p[1]*s) for p in P];d.line(P,fill=k+(255,),width=int(w*s),joint='curve');[d.ellipse([p[0]-w*s/2,p[1]-w*s/2,p[0]+w*s/2,p[1]+w*s/2],fill=k+(255,)) for p in P]
    H,E,j1,j2,b1,b2=A;pe=(188,126,88);m([E]+b2,.13,pe);m([H]+j2,.17,c2);m(j2[-2:],.13,BLA);m([H,E],.34,c);m([H]+j1,.18,c2);m(j1[-2:],.13,BLA);m([E]+b1,.13,pe);t=(E[0]+.06,E[1]+.27);d.ellipse([x+(t[0]*sens-.13)*s,y-(t[1]+.14)*s,x+(t[0]*sens+.13)*s,y-(t[1]-.14)*s],fill=pe+(255,));d.pieslice([x+(t[0]*sens-.14)*s,y-(t[1]+.16)*s,x+(t[0]*sens+.14)*s,y-(t[1]-.12)*s],180,360,fill=(70,44,34,255))
CO=((0,.85),(.16,1.35),[(.36,.55),(.62,.20)],[(-.22,.5),(-.62,.52)],[(.42,1.1),(.62,1.3)],[(-.16,1.15),(-.30,.88)]);TI=((0,.85),(-.10,1.36),[(.42,.62),(.86,.78)],[(-.10,.45),(-.18,.05)],[(-.45,1.5),(-.75,1.4)],[(.25,1.2),(.45,1.4)]);GA=((0,.95),(.35,1.3),[(-.3,.75),(-.72,.70)],[(-.25,.55),(-.60,.35)],[(.75,1.55),(1.02,1.75)],[(.72,1.35),(1.02,1.52)])
joueur(110,1004,118,BLE,JAU,CO);joueur(300,1004,122,COR,BLA,CO,-1);joueur(500,1004,128,BLE,JAU,TI);joueur(735,1004,120,VER,NUI,GA);joueur(925,1004,116,BLE,JAU,CO,-1)
for x,y,r in((625,890,17),(868,806,17),(190,992,15)): d.ellipse([x-r,y-r,x+r,y+r],fill=BLA+(255,),outline=NUI+(255,),width=3);d.regular_polygon((x,y,r*.45),5,fill=NUI+(255,))
# giant screen, tactics board, team list
d.rectangle([0,1024,447,1279],fill=(28,70,132,255));d.rectangle([0,1024,447,1072],fill=JAU+(255,));d.text((224,1048),'MATCH DE GALA',font=ImageFont.truetype(F,32),fill=NUI+(255,),anchor='mm');blason(24,1100,110,BLE,JAU);blason(314,1100,110,VER,CIE);d.text((224,1156),'2 - 1',font=ImageFont.truetype(F,84),fill=BLA+(255,),anchor='mm');d.text((224,1244),"73'   CE SOIR : CONCERT",font=ImageFont.truetype(F,22),fill=JAU+(255,),anchor='mm')
d.rectangle([449,1025,703,1183],fill=(70,140,90,255));[d.rectangle(q,outline=BLA+(255,),width=3) for q in([459,1035,693,1173],[459,1070,500,1138],[652,1070,693,1138])];d.line([(576,1035),(576,1173)],fill=BLA+(255,),width=3);d.ellipse([552,1080,600,1128],outline=BLA+(255,),width=3);[d.ellipse([x-6,y-6,x+6,y+6],fill=c+(255,)) for x,y,c in((520,1060,JAU),(520,1150,JAU),(545,1104,JAU),(610,1060,COR),(625,1120,COR),(600,1150,COR))];d.line([(545,1104),(600,1075),(640,1090)],fill=JAU+(255,),width=4)
for i,(f,s) in enumerate(((COR,'10'),(BLE,'7'),(JAU,'9'),(VER,'1'))): x=448+i*64;d.polygon([(x+4,1196),(x+20,1188),(x+44,1188),(x+60,1196),(x+56,1218),(x+48,1214),(x+48,1272),(x+16,1272),(x+16,1214),(x+8,1218)],fill=f+(255,));d.text((x+32,1238),s,font=ImageFont.truetype(F,26),fill=BLA+(255,),anchor='mm')
for i,(a,b_,c1,c2,s) in enumerate(((704,1024,BLE,JAU,'DERBY'),(864,1024,COR,BLA,'GALA'),)): d.rectangle([a+1,b_+1,a+158,b_+254],fill=c1+(255,));d.ellipse([a+30,b_+40,a+130,b_+140],fill=c2+(255,));d.polygon([(a+80+34*math.sin(k*1.2566),b_+90-34*math.cos(k*1.2566)) for k in range(5)],fill=NUI+(255,));d.text((a+80,b_+190),s,font=ImageFont.truetype(F,38),fill=c2+(255,),anchor='mm');d.text((a+80,b_+226),'SAMEDI 20 H',font=ImageFont.truetype(F,17),fill=BLA+(255,),anchor='mm')
A=np.asarray(I,'f4')/255;A=A.copy();u=np.asarray(Image.fromarray(br(320,6,90).astype('f4')).resize((1024*K,1280*K),Image.BILINEAR),'f4');A[...,:3]*=(1+.03*u)[...,None];Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'cf_signes_col.webp',quality=84,method=4,exact=True);print('ok')
