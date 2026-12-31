"""matieres_gf.py : matieres du stade GRAND-FRISSON (dessinees ici, plus le grain des photos CC0 du temoin) et sa feuille d'enseignes, tout invente. Ecrit pret/gf_*.webp"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/fete29/pret/';T='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/pret/'
def br(t,l,g,ax=None): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l if ax is None else ax,mode='wrap');return b/b.std()
def sav(n,a,q=78): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(O+n+'.webp',quality=q,method=5)
def nor(n,h,k,q=74): gx=(np.roll(h,1,1)-np.roll(h,-1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k;v=np.dstack([gx,-gy,np.ones_like(h)]);v/=np.linalg.norm(v,axis=2,keepdims=True);sav(n,v*.5+.5,q)
t=512
for k,(n,c) in enumerate((('blanc',(242,234,214)),('ciel',(126,206,204)),('soleil',(246,202,92)),('abricot',(224,104,88)))):      # smooth paint: cream, turquoise, yellow, coral red
    a=np.array(c)/255*np.ones((t,t,3));l=1+.030*br(t,38,k+1)+.016*br(t,5,k+11)+.012*br(t,.8,k+21);a*=l[...,None];p=np.clip(br(t,9,k+41)-1.7,0,1)[...,None];sav('gf_%s_col'%n,a*(1-p*.35)+np.array([.80,.78,.74])*p*.35)
b=br(t,0,60,(2.6,.7));g=np.array([98,150,66])/255*(1+.13*b+.08*br(t,14,61)+.10*br(t,.9,62))[...,None];sav('gf_gazon_col',g,60)
# painted boards, upright, five to the tile, a little worn on the edges
x=np.arange(t)/t*6;f=x%1;id_=np.floor(x).astype(int);ed=(np.minimum(f,1-f)<.022);v=np.random.default_rng(5).uniform(-.055,.055,6)[id_];gr=br(t,0,70,(26,.8));us=np.clip(br(t,0,71,(9,2.2))-1.75,0,1)*np.clip(1.25-np.minimum(f,1-f)*4,0,1)
for n,c in(('brouge',(146,50,40)),('bturq',(84,118,98)),('bcreme',(244,234,208)),('bjaune',(244,190,66))):
    a=np.array(c)/255*(1+v+.022*gr+.03*br(t,30,72)+0*x)[...,None];w_=np.array([176,142,104])/255*(1+.12*gr)[...,None];m=np.clip(us*1.1,0,.85)[...,None];a=a*(1-m)+w_*m;a*=np.where(ed,.62,1.)[None,:,None];sav('gf_%s_col'%n,a,74)
nor('gf_bois_nor',np.where(ed,0.,1.)[None]*np.ones((t,1))+.05*gr,.7,64)
y,x=np.mgrid[0:256,0:256]/256;m=.80+.10*np.clip(np.sin((x+y)*2*np.pi*2)*3,-1,1)+.05*np.clip(np.sin((x+y)*2*np.pi*5+1)*2,-1,1);sav('gf_miroir_col',np.dstack([m*.93,m*.99,m*1.0]),80)
s=np.array([226,190,132])/255*(1+.06*br(t,.9,80)+.05*br(t,9,81)+.05*br(t,34,82))[...,None];sav('gf_sciure_col',s,66)
sav('gf_lisse_arm',np.dstack([np.ones((64,64)),np.full((64,64),.82),np.zeros((64,64))]),70)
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

FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';FC=FS if os.path.exists(FS) else FC
I=Image.new('RGBA',(1024*K,1280*K),(0,0,0,0));d=Plume(I);ROU,CRE,TUR,JAU,NUI,BLE,VER,ORA=(204,50,44),(252,242,214),(40,150,156),(248,198,58),(52,46,62),(48,112,184),(70,150,82),(238,128,50)
o=lambda c:c+(255,)
def rond(x,y,r,c,e=None,w=2): d.ellipse([x-r,y-r,x+r,y+r],fill=o(c),**(dict(outline=o(e),width=w) if e else {}))
def etoile(x,y,r,c,n=5,k=.42,a0=-math.pi/2): d.polygon([(x+(r if i%2==0 else r*k)*math.cos(a0+math.pi*i/n),y+(r if i%2==0 else r*k)*math.sin(a0+math.pi*i/n)) for i in range(2*n)],fill=o(c))
def ens(x,y,w,h,s,f,e,cad=True,am=True):
    d.rectangle([x+1,y+1,x+w-2,y+h-2],fill=o(f));d.rectangle([x+3,y+3,x+w-4,y+h-4],outline=o(e),width=1.6)
    if am:
        n=round(w/13);[rond(x+8+(w-16)*i/n,yy,2.5,CRE if f!=CRE else JAU,NUI,.7) for i in range(n+1) for yy in(y+8,y+h-9)]
    k=int(h*.60)
    while True:
        g=ImageFont.truetype(FC,k);q=d.textbbox((0,0),s,font=g)
        if q[2]-q[0]<w-36: break
        k-=1
    f!=CRE and d.text((x+w/2+1.6,y+h/2+1.6),s,font=g,fill=o(NUI),anchor='mm');d.text((x+w/2,y+h/2),s,font=g,fill=o(e),anchor='mm')
ens(0,0,1024,112,'GRAND-FRISSON',ROU,CRE);[etoile(x,56,30,JAU) for x in(70,954)]
RB,VB,BB_=(132,42,34),(36,72,54),(42,74,106)      # fonds passes, lettres creme : lisibles de loin (29 dec.)
for i,(s,f,e) in enumerate((('CIRQUE FARANDOLE',RB,CRE),('LE MANOIR GROGNON',RB,CRE),('PALAIS DES GLACES',BB_,CRE),('AUTOS TAMPONNEUSES',RB,CRE),('LE GRAND HUIT',VB,CRE),('LA GRANDE GAUFRERIE',RB,CRE),('SALLE DE JEUX',VB,CRE),('LE CARROUSEL',BB_,CRE))): ens(i%2*512,112+i//2*80,512,80,s,f,e)
for i,(s,f,e) in enumerate((('CAISSES',RB,CRE),('TIR AUX BALLONS',VB,CRE),('PÊCHE AUX CANARDS',BB_,CRE),('GAUFRES CHAUDES',RB,CRE),('BARBE À PAPA',BB_,CRE),('LOTERIE',BB_,JAU),('DIRECTION',VB,CRE),('CANTINE',VB,CRE),('ATELIER',VB,CRE),('SECOURS',CRE,ROU),('LA GRANDE CHUTE',RB,CRE),('LE TOBOGGAN',BB_,CRE),('SORTIE',VER,CRE),('PRIVÉ : FORAINS',NUI,CRE),('LES TASSES',BB_,CRE),('LES AVIONS',BB_,CRE))): ens(i%4*256,432+i//4*64,256,64,s,f,e)
def roue(x,y,r,c=ROU,n=12):
    d.line([(x,y),(x-r*.62,y+r*1.28)],fill=o(CRE),width=max(1.5,r*.07));d.line([(x,y),(x+r*.62,y+r*1.28)],fill=o(CRE),width=max(1.5,r*.07));d.ellipse([x-r,y-r,x+r,y+r],outline=o(c),width=max(1.5,r*.08));d.ellipse([x-r*.8,y-r*.8,x+r*.8,y+r*.8],outline=o(CRE),width=max(1,r*.03))
    for i in range(n): a=6.2832*i/n;X,Y=x+r*math.cos(a),y+r*math.sin(a);d.line([(x,y),(X,Y)],fill=o(CRE),width=max(1,r*.03));rond(X,Y+r*.07,r*.12,(JAU,TUR,CRE,ORA)[i%4],NUI,.8)
    rond(x,y,r*.13,JAU,NUI,1)
def tente(x,y,w,h,c=ROU):
    n=8;[d.polygon([(x-w/2+w*i/n,y),(x-w/2+w*(i+1)/n,y),(x-w/2+w*(i+1)/n,y-h*.4),(x-w/2+w*i/n,y-h*.4)],fill=o((c,CRE)[i%2])) for i in range(n)];[d.polygon([(x-w*.56+w*1.12*i/n,y-h*.38),(x-w*.56+w*1.12*(i+1)/n,y-h*.38),(x,y-h)],fill=o((c,CRE)[i%2])) for i in range(n)];d.line([(x,y-h),(x,y-h*1.2)],fill=o(NUI),width=1.2);d.polygon([(x,y-h*1.2),(x+w*.12,y-h*1.13),(x,y-h*1.06)],fill=o(JAU))
def clown(x,y,r):
    [rond(x+s*r*.95,y-r*.15+k*r*.35,r*.42,ORA) for s in(-1,1) for k in(-1,0,1)];rond(x,y,r,CRE,NUI,1.5);[rond(x+s*r*.38,y-r*.25,r*.2,(255,255,255),NUI,1.2) for s in(-1,1)];[rond(x+s*r*.36,y-r*.22,r*.09,NUI) for s in(-1,1)];d.pieslice([x-r*.62,y-r*.3,x+r*.62,y+r*.78],10,170,fill=o(ROU));d.pieslice([x-r*.45,y-r*.1,x+r*.45,y+r*.55],14,166,fill=o((255,255,255)));rond(x,y+r*.05,r*.22,ROU,NUI,1);d.polygon([(x-r*.42,y-r*.86),(x+r*.42,y-r*.86),(x+r*.1,y-r*1.75)],fill=o(TUR));rond(x+r*.1,y-r*1.75,r*.14,JAU)
def cheval(x,y,k,c=CRE):
    p=lambda *q:[(x+a*k,y+b*k) for a,b in q];d.polygon(p((-30,-4),(-26,-14),(-4,-12),(12,-15),(22,-34),(26,-40),(29,-35),(42,-24),(40,-17),(30,-21),(26,-8),(20,4),(12,8),(-20,8)),fill=o(c),outline=o(NUI));[d.line(p(*q),fill=o(c),width=5*k) for q in(((-24,4),(-34,14),(-28,26)),((-16,6),(-10,18),(-18,26)),((14,4),(28,12),(22,24)),((20,2),(36,4),(38,16)))];d.polygon(p((-8,-14),(8,-15),(10,2),(-8,3)),fill=o(ROU));d.line(p((22,-36),(12,-18)),fill=o(JAU),width=5*k);d.line(p((-30,-6),(-42,4),(-40,18)),fill=o(JAU),width=5*k);d.line(p((0,-50),(0,40)),fill=o(JAU),width=2.4*k);rond(x+31*k,y-29*k,1.8*k,NUI)
def ballons(x,y,r,n=5): [(d.line([(x+(i-n/2)*r*1.1,y-(i*7%5)*r*.5),(x,y+r*5)],fill=o(NUI),width=.9),rond(x+(i-n/2)*r*1.1,y-(i*7%5)*r*.5,r,(ROU,JAU,TUR,ORA,BLE)[i%5],NUI,.8)) for i in range(n)]
def rayons(x0,y0,x1,y1,cx,cy,a,b_):
    d.rectangle([x0,y0,x1,y1],fill=o(a));R_=900;J=Image.new('RGBA',I.size,(0,0,0,0));dd=ImageDraw.Draw(J)
    for i in range(0,24,2): dd.polygon([(cx*K,cy*K)]+[((cx+R_*math.cos(6.2832*(i+q)/24))*K,(cy+R_*math.sin(6.2832*(i+q)/24))*K) for q in(0,1)],fill=o(b_))
    bx_=(int(x0*K),int(y0*K),int(x1*K),int(y1*K));I.paste(J.crop(bx_),bx_[:2],J.crop(bx_))
Y=688
for i in range(8): x=i*128+64;rond(x,Y+64,60,(ROU,TUR,JAU,CRE,ROU,TUR,JAU,ROU)[i],NUI,2);rond(x,Y+64,53,(CRE,CRE,CRE,TUR,CRE,CRE,ROU,CRE)[i])
etoile(64,Y+66,48,ROU);roue(192,Y+58,34,ROU,8);cheval(318,Y+66,1.05,(236,170,96));clown(448,Y+74,30);[rond(576,Y+64,r,c) for r,c in((50,ROU),(38,CRE),(26,ROU),(13,JAU))];d.polygon([(676,Y+60),(728,Y+60),(702,Y+112)],fill=o(ORA));[rond(702+a,Y+b_,17,c) for a,b_,c in((-13,48,ROU),(13,48,TUR),(0,28,JAU))];ballons(832,Y+48,13);d.text((960,Y+64),'?',font=ImageFont.truetype(FC,84),fill=o(ROU),anchor='mm')
for m,x in((0,0),(1,512)):                                            # two painted scenes
    y=816;rayons(x+1,y+1,x+511,y+207,x+256,y+190,(150,214,226) if m==0 else JAU,(190,232,236) if m==0 else (252,216,110));d.polygon([(x+1,y+207)]+[(x+1+510*i/20,y+176-10*math.sin(i*.5+m)) for i in range(21)]+[(x+511,y+207)],fill=o(VER))
    if m==0:
        roue(x+150,y+82,66,ROU,12);tente(x+300,y+180,130,92);P=[(x+360+150*i/30,y+120-46*math.sin(i*.45)*(1-i/60)) for i in range(31)];[d.line([(a,b_),(a,y+185)],fill=o(CRE),width=2) for a,b_ in P[::2]];d.line(P,fill=o(ROU),width=5);tente(x+52,y+186,70,50,TUR);ballons(x+236,y+40,8);tente(x+440,y+194,80,44,JAU)
    else: cheval(x+110,y+118,1.7);cheval(x+256,y+104,1.7,(120,196,196));cheval(x+402,y+118,1.7,(240,150,120));[d.polygon([(x+i*32+1,y+1),(x+i*32+31,y+1),(x+i*32+16,y+24)],fill=o((ROU,CRE)[i%2])) for i in range(16)]
AF=(('CE SOIR','FARANDOLE',ROU,(222,84,70)),('NOUVEAU','GRAND HUIT',TUR,(72,176,178)),('GOÛTEZ','LA GAUFRE',JAU,(252,214,110)),('OSEZ','LE MANOIR',VER,(104,176,110)),('GAGNEZ','LE GROS LOT',BLE,(84,144,206)),('TOURNEZ','LE CARROUSEL',ORA,(246,160,92)))
for i,(s1,s2,c,c2) in enumerate(AF):
    x=i*160;y=1024;rayons(x+1,y+1,x+159,y+255,x+80,y+130,c,c2);d.rectangle([x+5,y+5,x+154,y+250],outline=o(CRE),width=2.5)
    (lambda:clown(x+80,y+140,38),lambda:roue(x+80,y+112,46,ROU,12),lambda:(d.rectangle([x+42,y+84,x+118,y+160],fill=o((226,160,80)),outline=o(NUI),width=2),[d.rectangle([x+48+17*a,y+90+17*b_,x+60+17*a,y+102+17*b_],fill=o((186,112,48))) for a in range(4) for b_ in range(4)],rond(x+80,y+92,20,CRE)),lambda:(d.pieslice([x+40,y+72,x+120,y+152],180,360,fill=o(CRE)),d.polygon([(x+40,y+111),(x+120,y+111),(x+120,y+172),(x+107,y+156),(x+93,y+172),(x+80,y+156),(x+67,y+172),(x+53,y+156),(x+40,y+172)],fill=o(CRE)),[rond(x+80+q*16,y+108,7,NUI) for q in(-1,1)],d.pieslice([x+62,y+110,x+98,y+140],0,180,fill=o(ROU))),lambda:etoile(x+80,y+118,58,JAU),lambda:cheval(x+78,y+124,1.45))[i]()
    for s,yy,k in((s1,28,20),(s2,214,30)):
        while d.textbbox((0,0),s,font=ImageFont.truetype(FC,k))[2]>138: k-=1
        d.text((x+81.2,y+yy+1.2),s,font=ImageFont.truetype(FC,k),fill=o(NUI),anchor='mm');d.text((x+80,y+yy),s,font=ImageFont.truetype(FC,k),fill=o(CRE),anchor='mm')
A=np.asarray(I,'f4')/255;u=np.asarray(Image.fromarray(br(320,6,90).astype('f4')).resize((1024*K,1280*K),Image.BILINEAR),'f4');A=A.copy();A[...,:3]*=(1+.025*u)[...,None];Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'gf_signes_col.webp',quality=82,method=5)
Image.fromarray((np.clip(A,0,1)*255).astype('u1')).convert('RGB').resize((1024,1280)).crop((0,0,1024,1280)).save(O+'../essai/signes.png')
