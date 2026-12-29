"""matieres_ht.py : les images neuves de HAUTE-TENSION (beton clair des tours, sa bande rouge, la planche de signes et d'ecrans). Dessinees ici, rien de telecharge. -> pret/ht_*.webp"""
import numpy as np,math,glob,os
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=S+'centrale/pret/'
def ecrit(n,a,q=80): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.webp',quality=q,method=5)
def br(t,l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l,mode='wrap');return b/b.std()
s01=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
b=np.asarray(Image.open(S+'final/pret3/bf_banche_col.webp').convert('RGB').resize((1024,1024),Image.LANCZOS),'f4');lum=b.mean(2)/np.median(b);T=1024;x=np.arange(T)[None,:]/T;y=np.arange(T)[:,None]/T
def tour(n,c,pe,g):
    L=np.clip(lum,.86,1.1);v=np.array(c)*(L*(1+.035*br(T,70,g)+.02*br(T,(3,1),g+1)))[...,None]
    ner=np.minimum((x*6)%1,1-(x*6)%1);v=v*(1+.05*s01((ner-.02)/.03)-.10*np.exp(-(ner/.012)**2))[...,None]          # nervures verticales
    le=np.minimum((y*5)%1,1-(y*5)%1);v=v*(1-.07*np.exp(-(le/.012)**2))[...,None]                                     # levees de coffrage
    co=s01((br(T,(90,3),g+2)-1.0)/1.5)[...,None];v=v*(1-.16*co)+np.array(pe)*.16*co;ecrit(n,v,78)
tour('ht_tour_col',(233,229,217),(120,108,90),5);tour('ht_bande_col',(214,62,46),(96,30,24),25)
def crepi(n,c,g,T=768):
    v=np.array(c)*(1+.03*br(T,60,g)+.022*br(T,9,g+1)+.02*br(T,1.1,g+2))[...,None];co=s01((br(T,(70,2.5),g+3)-1.3)/1.4)[...,None];v=v*(1-.11*co);e=s01((br(T,7,g+4)-2.5)/.25)[...,None];v=v*(1-e)+np.array([188,182,170])*(.95+.04*br(T,1.5,g+5))[...,None]*e;ecrit('ht_crepi_%s_col'%n,v,76)
for n_,c_,g_ in(('blanc',(238,234,223),61),('jaune',(244,204,120),71),('corail',(236,142,112),81),('bleu',(142,188,214),91),('menthe',(168,212,186),101)): crepi(n_,c_,g_)
class D2:
    """draws at twice the size with the numbers of a 1024 sheet"""
    def __init__(s,I): s.d=ImageDraw.Draw(I)
    def _p(s,q): return [2*v for v in q] if not isinstance(q[0],(tuple,list)) else [(2*a,2*b_) for a,b_ in q]
    def textlength(s,q,font): return s.d.textlength(q,font=font)/2
    def __getattr__(s,n): return lambda q,*a,**k:getattr(s.d,n)(tuple(s._p(q)) if n=='text' else s._p(q),*a,**{**k,**({'width':2*k['width']} if 'width' in k else {})})
I=Image.new('RGBA',(2048,2048),(0,0,0,0));d=D2(I)
_o=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if any(k in f for k in('Oswald','Anton','LiberationSansNarrow-Bold'))];F=(sorted(_o)+['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'])[0]
def ens(x,y,w,h,t,fond=None,enc=(245,243,235),bord=None,k=.62):
    if fond: d.rectangle((x+2,y+2,x+w-3,y+h-3),fill=fond+(255,));bord and d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=bord+(255,),width=4)
    s=int(h*k);f=ImageFont.truetype(F,2*s);T_=t.split('\n')
    while max(d.textlength(q,font=f) for q in T_)>w*.88 or s*len(T_)*1.12>h*.9: s-=2;f=ImageFont.truetype(F,2*s)
    for i,q in enumerate(T_): d.text((x+w/2,y+h/2+(i-(len(T_)-1)/2)*s*1.12),q,font=f,fill=enc+(255,),anchor='mm')
R,BLE,C,V,J,N=(200,52,40),(30,98,150),(246,240,222),(34,132,104),(246,190,44),(32,34,38)
ens(0,0,1024,160,'HAUTE-TENSION',BLE,C,J,.8)
def eclair(x,y,s,f=J):
    d.polygon([(x+s/2,y+4),(x+s-4,y+s-8),(x+4,y+s-8)],fill=N+(255,));d.polygon([(x+s/2,y+22),(x+s-20,y+s-17),(x+20,y+s-17)],fill=f+(255,));q=[(.54,.30),(.40,.60),(.50,.60),(.44,.86),(.62,.54),(.52,.54),(.60,.30)];d.polygon([(x+s*a,y+s*b_) for a,b_ in q],fill=N+(255,))
eclair(0,160,192);ens(192,160,384,192,'DANGER\nDE MORT',J,N,N);ens(576,160,448,96,'SALLE DE CONTRÔLE',C,BLE,BLE);ens(576,256,448,96,'BUREAUX',V,C,C);ens(0,352,512,96,'ATELIER',R,C,C);ens(512,352,512,96,'LA CANTINE',C,R,R)
for i in range(3): ens(i*128,448,128,128,str(i+1),C,BLE,BLE,.9)
for i in range(5): ens(384+i*128,448,128,64,'T%d'%(i+1),J,N,N,.8)
ens(384,512,320,64,'PARC À BOIS',V,C,C);ens(704,512,320,64,'ACCUEIL',BLE,C,C)
rng=np.random.default_rng(4)
for i in range(4):          # ecrans clairs : courbes, barres, schema du reseau, jauges
    x0,y0=i*256,576;d.rectangle((x0,y0,x0+255,y0+159),fill=(26,34,40,255));d.rectangle((x0+6,y0+6,x0+249,y0+153),fill=((214,238,244),(232,244,226),(246,240,220),(222,232,250))[i]+(255,))
    if i==0:
        for k,c in enumerate((R,BLE,V)): p=[(x0+14+j*9,y0+80+40*math.sin(j/3.2+k*1.7)*(.5+.2*k)) for j in range(26)];d.line(p,fill=c+(255,),width=5)
    if i==1: [d.rectangle((x0+18+j*28,y0+140-int(h),x0+36+j*28,y0+142),fill=(V,J,BLE,R)[j%4]+(255,)) for j,h in enumerate(rng.uniform(30,115,8))]
    if i==2: [d.line([(x0+20,y0+30+j*32),(x0+120,y0+30+j*32),(x0+120+j*26,y0+80),(x0+236,y0+80)],fill=(R,BLE,V,N)[j]+(255,),width=5) for j in range(4)];[d.ellipse((x0+14+j*52,y0+122,x0+34+j*52,y0+142),fill=(V,V,J,R)[j]+(255,)) for j in range(4)]
    if i==3: [(d.ellipse((x0+18+j*78,y0+36,x0+82+j*78,y0+100),outline=BLE+(255,),width=8),d.line([(x0+50+j*78,y0+68),(x0+50+j*78+int(22*math.cos(j+3.6)),y0+68+int(22*math.sin(j+3.6)))],fill=R+(255,),width=5),d.rectangle((x0+20+j*78,y0+114,x0+80+j*78,y0+132),fill=(V,J,V)[j]+(255,))) for j in range(3)]
d.rectangle((0,736,511,863),fill=(206,212,208,255))            # pupitre : boutons et voyants
for j in range(16):
    for k in range(4): c=((R,V,J,BLE,(250,250,244))[int(rng.integers(5))]);x0,y0=10+j*31,744+k*30;(d.ellipse if (j//4+k)%2 else d.rectangle)((x0+4,y0+4,x0+22,y0+22),fill=c+(255,),outline=N+(255,),width=2)
ens(512,736,512,64,'EAU DE REFROIDISSEMENT',k=.8);ens(512,800,256,64,'SORTIE',V,C,C);ens(768,800,256,64,'11 000 V',J,N,N)
for i in range(16): d.polygon([(i*32,864),(16+i*32,864),(i*32,926),(-16+i*32,926)],fill=(246,190,44,255))
ens(512,864,512,64,'DÉFENSE DE GRIMPER',C,R,R);ens(0,928,512,96,'KILOWATTS & CIE',k=.85);ens(512,928,512,96,'MENU : FRITES',(40,70,60),C,C)
A=np.asarray(I,'f4').copy();n=br(2048,4,51)+.8*br(2048,20,52);A[...,:3]*=(.97+.03*br(2048,8,53))[...,None];A[...,3]*=1-s01((n-2.1)/.5)*.7;Image.fromarray(np.clip(A,0,255).astype('u1')).save(O+'ht_signes_col.webp',quality=80,method=5,exact=True)
print(F,{f:os.path.getsize(O+f)//1000 for f in sorted(os.listdir(O)) if f.endswith('.webp')})
