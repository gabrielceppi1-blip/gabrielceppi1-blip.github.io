"""matieres_cm.py : enduits, pierre, tuiles, tomettes et feuille d'enseignes de CENT-MARCHES, tout dessine ici. Ecrit pret/cm_*.webp"""
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/pret/';t=512
def br(t,l,g,ax=None): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l if ax is None else ax,mode='wrap');return b/b.std()
def sav(n,a,q=76): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(O+n+'.webp',quality=q,method=5)
def nor(n,h,k,q=74): gx=(np.roll(h,1,1)-np.roll(h,-1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k;v=np.dstack([gx,-gy,np.ones_like(h)]);v/=np.linalg.norm(v,axis=2,keepdims=True);sav(n,v*.5+.5,q)
# lime wash: clouds, brush, a few paler worn patches
for k,(n,c) in enumerate(dict(blanc=(242,238,228),creme=(240,224,188),ocre=(230,182,104),corail=(226,146,116),ciel=(166,200,216),eau=(184,210,188)).items()):
    a=np.array(c)/255*np.ones((t,t,3));l=1+.034*br(t,34,k+1)+.018*br(t,6,k+11)+.012*br(t,1.,k+21,(.8,3));a*=l[...,None];p=np.clip(br(t,11,k+41)-1.75,0,1)[...,None];sav('cm_%s_col'%n,a*(1-p*.4)+(np.array(c)/255*.55+.42)*p*.4)
# ashlar of warm limestone: courses of two heights, blocks of uneven length
h=np.zeros((t,t));to=np.zeros((t,t));q=random.Random(4);y=0
for r,H in enumerate((74,54,74,54,74,54,74,54)):
    x=q.randint(0,60);X=[]
    while x<t+60: X.append(x);x+=q.choice((92,118,146))
    X=[v for v in X if v<t-40 or v>=t]
    g=np.ones((H,t));T=np.zeros((H,t));dy=np.minimum(np.arange(H),H-1-np.arange(H))[:,None]
    xs=np.arange(t);b=sorted(set(v%t for v in X));dx=np.min([np.minimum(abs(xs-v),t-abs(xs-v)) for v in b],0)[None];g=np.clip(np.minimum(dy,dx)/3.,0,1)
    for i,v in enumerate(b): m=(xs>=v)&(xs<(b[i+1] if i+1<len(b) else t+1));T[:,m]=q.uniform(-1,1)
    T[:,xs<b[0]]=T[0,-1];h[y:y+H]=g;to[y:y+H]=T;y+=H
a=np.array([226,208,172])/255*(1+.055*to+.03*br(t,3,60)+.035*br(t,.9,61)+.03*br(t,30,62))[...,None];a*=(.80+.20*h)[...,None];sav('cm_pierre_col',a);nor('cm_pierre_nor',nd.gaussian_filter(h,1.)*1.5+.10*br(t,2,63),1.1)
# canal tiles: 8 columns, 8 rows, each row overlaps the next
X,Y=np.meshgrid(np.arange(t)/t*8,np.arange(t)/t*8);cx=X%1;cy=Y%1;H=np.sqrt(np.clip(1-((cx-.5)/.40)**2,0,1))*.8+np.where(abs(cx-.5)>.40,-.25*(1-((abs(cx-.5)-.5)/.10)**2),0)+.35*cy;rg=np.random.default_rng(3);tn=rg.uniform(-1,1,(8,8))[Y.astype(int)%8,X.astype(int)%8];c0=np.array([202,112,72])/255;a=c0*(1+.13*tn+.05*br(t,2,70)+.04*br(t,20,71))[...,None];a*=np.clip(.62+.42*np.sqrt(np.clip(1-((cx-.5)/.46)**2,0,1))-.35*np.clip(1-cy/.09,0,1),.35,1.1)[...,None];li=np.clip(br(t,5,72)-1.5,0,1)[...,None]*.5;sav('cm_tuile_col',a*(1-li)+np.array([.66,.62,.46])*li);nor('cm_tuile_nor',H*9,.55)
# hexagonal floor tiles
s=t/8;yy,xx=np.mgrid[0:t,0:t].astype(float);best=np.full((t,t),1e9);sec=best.copy();idn=np.zeros((t,t));k=0;hh=t/9.142857142857142
for r in range(-1,12):
    for c in range(-1,10):
        px,py=(c+.5*(r%2))*s,r*t/8*.875*8/7/1.0*1.0
        if r>8: continue
        d=np.maximum(abs(xx-px),abs(xx-px)*.5+abs(yy-py)*.866);m=d<best;sec=np.where(m,best,np.minimum(sec,d));idn=np.where(m,(r%8)*17+(c%8)*31,idn);best=np.minimum(best,d)
j=np.clip((sec-best)/3.,0,1);tn=np.sin(idn*12.9)*.5;a=np.array([196,108,78])/255*(1+.12*tn+.03*br(t,3,80))[...,None]*(.72+.28*j)[...,None];sav('cm_tomette_col',a)
sav('cm_lisse_arm',np.dstack([np.ones((64,64)),np.full((64,64),.80),np.zeros((64,64))]),70)
F='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';FC='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';K=3
I=Image.new('RGBA',(1024*K,1280*K),(0,0,0,0));d=ImageDraw.Draw(I);BLE,JAU,BLA,COR,VER,CIE,NUI,BOR=(38,84,140),(240,190,70),(250,246,234),(206,92,68),(48,108,80),(160,200,222),(38,44,58),(128,40,46)
e=lambda *v:[q*K for q in v]
def tx(x,y,s,h,c,w=1e9,f=F):
    h=int(h*K)
    while True:
        g=ImageFont.truetype(f,h);q=d.textbbox((0,0),s,font=g)
        if q[2]-q[0]<w*K: break
        h-=2
    d.text((x*K,y*K),s,font=g,fill=c+(255,),anchor='mm')
def ens(x,y,w,h,s,f,c,cad=True,po=F): d.rectangle(e(x+1,y+1,x+w-2,y+h-2),fill=f+(255,));cad and d.rectangle(e(x+4,y+4,x+w-5,y+h-5),outline=c+(255,),width=2*K);tx(x+w/2,y+h/2,s,h*.62,c,w-26,po)
for i,(s,f,c) in enumerate((('HÔTEL DE VILLE',BLA,NUI),('THÉÂTRE DES MARCHES',BOR,JAU),('CRÉDIT DES MARCHES',VER,JAU),('BIBLIOTHÈQUE',BLA,BLE),('MARCHÉ AUX FLEURS',VER,BLA),('GARAGE DES TERRASSES',COR,BLA))): ens(i%2*512,i//2*80,512,80,s,f,c)
for i,(s,f,c) in enumerate((('BUREAU DE POSTE',JAU,NUI),('CAFÉ DE LA PLACE',BOR,BLA),('LIBRAIRIE',BLE,BLA),('BOULANGERIE',(226,190,120),(92,50,30)),('MERCERIE',COR,BLA),('PENSION BELLEVUE',CIE,NUI),('LUTHIER',(120,72,40),JAU),('HORLOGER',NUI,JAU),('ÉCOLE DE MUSIQUE',JAU,BOR),('CABINET DU DOCTEUR',BLA,VER),('BAINS-DOUCHES',CIE,BLE),('COIFFEUR',BLA,COR),('FUNICULAIRE',BLE,JAU),('GUICHETS',BLA,NUI),('COFFRES',NUI,BLA),('ATELIER DE PEINTURE',VER,BLA))): ens(i%4*256,240+i//4*64,256,64,s,f,c)
for i,s in enumerate(('PLACE DES CENT-MARCHES','RUE DU LAVOIR','RUE HAUTE','PARVIS DE LA CLOCHE')): x=i*160;d.rounded_rectangle(e(x+1,497,x+158,542),5*K,fill=BLE+(255,),outline=BLA+(255,),width=2*K);tx(x+80,520,s,20,BLA,140,FC)
def aff(x,y,f,c,a,b,g): 
    d.rectangle(e(x+1,y+1,x+126,y+190),fill=f+(255,));g(x,y);tx(x+64,y+140,a,26,c,112,FC);tx(x+64,y+168,b,13,c,112,FC)
el=lambda x,y,r,c:d.ellipse(e(x-r,y-r,x+r,y+r),fill=c+(255,))
aff(0,544,BOR,JAU,'CE SOIR','LE BAL DES VOISINS',lambda x,y:(el(x+48,y+64,28,BLA),el(x+82,y+72,28,JAU),[el(x+40+k*18,y+58,4,NUI) for k in(0,1)],d.arc(e(x+34,y+56,x+62,y+84),20,160,fill=NUI+(255,),width=3*K)))
aff(128,544,VER,BLA,'FÊTE DES FLEURS','DIMANCHE SUR LA PLACE',lambda x,y:[(el(x+64+34*math.cos(k*1.047),y+66+34*math.sin(k*1.047),17,(COR,JAU)[k%2])) for k in range(6)]+[el(x+64,y+66,15,BLA)])
aff(256,544,CIE,NUI,'LE FUNICULAIRE','100 MARCHES EN 2 MINUTES',lambda x,y:(d.polygon(e(x+8,y+118,x+120,y+118,x+120,y+42),fill=VER+(255,)),d.polygon(e(x+40,y+84,x+88,y+52,x+88,y+18,x+40,y+50),fill=COR+(255,)),[d.polygon(e(x+46+k*14,y+62-k*9.3,x+55+k*14,y+56-k*9.3,x+55+k*14,y+44-k*9.3,x+46+k*14,y+50-k*9.3),fill=BLA+(255,)) for k in range(3)]))
aff(384,544,JAU,BOR,'CONCERT','ÉCOLE DE MUSIQUE, 20 H',lambda x,y:(el(x+48,y+92,14,BOR),el(x+90,y+82,14,BOR),d.line(e(x+60,y+92,x+60,y+36,x+102,y+26,x+102,y+82),fill=BOR+(255,),width=5*K)))
# menu board, clock (200), books, paintings, mural
d.rectangle(e(513,545,638,734),fill=(44,60,52,255),outline=(150,104,62,255),width=5*K);[tx(576,572+i*24,s,14,BLA,110,FC) for i,s in enumerate(('AUJOURD’HUI','soupe au pistou','omelette aux herbes','tarte aux figues','limonade','café 1,20'))]
cx,cy=740,644;el(cx,cy,99,NUI);el(cx,cy,92,BLA)
for i in range(60): a=i*math.pi/30;r0=78 if i%5==0 else 86;d.line([((cx+r*math.sin(a))*K,(cy-r*math.cos(a))*K) for r in(r0,90)],fill=NUI+(255,),width=(4 if i%5==0 else 1)*K)
for i,s in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')): a=i*math.pi/6;tx(cx+64*math.sin(a),cy-64*math.cos(a),s,17,NUI)
d.line(e(cx,cy,cx-34,cy-30),fill=NUI+(255,),width=7*K);d.line(e(cx,cy,cx+12,cy-72),fill=NUI+(255,),width=5*K);el(cx,cy,7,BOR)
q=random.Random(8)
for r in range(4):
    y0=740+r*48;d.rectangle(e(0,y0,1023,y0+47),fill=(92,62,40,255));x=3
    while x<1016: w=q.choice((7,9,11,14,18));hh=q.uniform(30,42);c=q.choice(((150,52,44),(44,84,128),(58,108,80),(222,196,140),(196,134,60),(110,68,48),(226,220,204),(74,74,88)));d.rectangle(e(x,y0+44-hh,x+w-1,y0+44),fill=c+(255,));d.rectangle(e(x+1.5,y0+50-hh,x+w-2.5,y0+52-hh),fill=JAU+(255,));w>10 and d.rectangle(e(x+3,y0+58-hh,x+w-4,y0+68-hh),fill=(240,230,205,255));x+=w+(q.random()<.12)*9
    d.rectangle(e(0,y0+44,1023,y0+48),fill=(138,96,60,255))
def pay(x,y,w,h,g):
    q=random.Random(g);d.rectangle(e(x,y,x+w,y+h),fill=(150,100,54,255));x+=5;y+=5;w-=10;h-=10;d.rectangle(e(x,y,x+w,y+h),fill=((170,206,226),(244,212,160),(196,220,214))[g%3]+(255,));el(x+w*.7,y+h*.28,h*.1,(252,236,180))
    for k in range(3): c=((120,150,120),(196,160,96),(84,124,92))[(k+g)%3];d.polygon([(x*K,(y+h)*K)]+[((x+w*i/12)*K,(y+h*(.45+.17*k+.07*math.sin(i*.9+k*2+g)))*K) for i in range(13)]+[((x+w)*K,(y+h)*K)],fill=c+(255,))
    for k in range(4): u=x+w*(.12+.2*k);v=y+h*(.62+.05*(k%2));d.rectangle(e(u,v,u+w*.1,v+h*.16),fill=(240,226,196,255));d.polygon(e(u-2,v,u+w*.05,v-h*.08,u+w*.1+2,v),fill=(200,104,70,255))
[pay(844+i%2*90,546+i//2*96,84,90,i) for i in range(4)]
# mural: the hill, its steps, its houses and people with baskets
y=934;d.rectangle(e(0,y,1023,y+200),fill=(248,224,170,255));el(820,y+60,38,(246,176,80));[d.polygon(e(k*170-40,y+200,k*170+90,y+70+(k*41)%50,k*170+230,y+200),fill=((176,200,160),(150,184,170))[k%2]+(255,)) for k in range(7)]
for k in range(13): c=((226,146,116),(166,200,216),(240,224,188),(230,182,104))[k%4];x=20+k*78;h=70+(k*37)%50;d.rectangle(e(x,y+190-h,x+62,y+200),fill=c+(255,));d.polygon(e(x-5,y+190-h,x+31,y+168-h,x+67,y+190-h),fill=(196,104,66,255));[d.rectangle(e(x+10+i*26,y+202-h+j*30,x+24+i*26,y+222-h+j*30),fill=(74,104,120,255)) for i in(0,1) for j in range(2)]
for k in range(16): d.rectangle(e(430-k*8,y+120+k*5,590+k*8,y+125+k*5),fill=((244,236,216),(214,200,172))[k%2]+(255,))
for k,(x,c) in enumerate(((120,BLE),(330,COR),(500,VER),(700,BOR),(900,BLE))): el(x,y+138,8,(196,140,104));d.polygon(e(x-6,y+146,x+6,y+146,x+15,y+190,x-15,y+190),fill=c+(255,));d.ellipse(e(x+8,y+160,x+26,y+172),fill=(176,120,64,255))
[ens(i*256,1136,256,64,s,f,c) for i,(s,f,c) in enumerate((("SALLE D'ATTENTE",BLA,BLE),('MAIRIE',BLE,BLA),('SORTIE',VER,BLA),('CAISSE',BOR,BLA)))]
A=np.asarray(I,'f4')/255;A=A.copy();u=np.asarray(Image.fromarray(br(320,7,90).astype('f4')).resize((1024*K,1280*K),Image.BILINEAR));A[...,:3]*=(1+.025*u)[...,None];Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'cm_signes_col.webp',quality=84,method=4,exact=True)
