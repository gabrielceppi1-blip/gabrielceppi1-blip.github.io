"""matieres_vd.py : la feuille de panneaux, d'affiches, de marques de piste et d'immatriculations de VENT-DEBOUT (tout dessine ici, noms inventes) -> pret/vd_signes_col.webp"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/pret/';T='/usr/share/fonts/truetype/dejavu/DejaVu';K=3
F=lambda s,k='Sans-Bold':ImageFont.truetype(T+k+'.ttf',int(s*K));I=Image.new('RGBA',(1024*K,1024*K),(0,0,0,0));d=ImageDraw.Draw(I);e=lambda *q:[v*K for v in q];k=lambda q:tuple(q)+(255,)
BLE,CR,RO,JA,VE,OR,CI,BL,NO=(30,92,150),(252,244,222),(214,62,44),(250,196,52),(44,140,104),(240,128,44),(134,196,226),(255,255,255),(36,42,50)
def ens(x,y,w,h,t,fo,en,f='Sans-Bold',cad=1):
    d.rectangle(e(x+1,y+1,x+w-2,y+h-2),fill=k(fo));cad and d.rectangle(e(x+5,y+5,x+w-6,y+h-6),outline=k(en),width=2*K);s=h*.62
    while d.textlength(t,font=F(s,f))>(w-28)*K: s-=1
    d.text(e(x+w/2,y+h/2),t,font=F(s,f),fill=k(en),anchor='mm')
ens(0,0,1024,128,'VENT-DEBOUT',BLE,CR);[d.polygon(e(*[v for a,b in Q for v in(x+s*a,64+b)]),fill=k(JA)) for x,s in((82,1),(942,-1)) for Q in([(-46,-8),(30,-26),(30,-14),(-46,4)],[(-30,10),(30,0),(30,12),(-30,22)])]
for i,(t,a,b) in enumerate((('TOUR DE CONTRÔLE',BLE,CR),('AÉROCLUB',JA,NO),('POMPIERS',RO,CR),('HÔTEL DES PILOTES',CR,BLE),('MÉTÉO',CI,NO),('ÉCOLE DE PILOTAGE',VE,CR),('PIÈCES ET HÉLICES',OR,NO),('FRET',BLE,JA),('BANC MOTEURS',RO,CR),('RADAR',CR,RO),('ARRIVÉES',JA,NO),('EMBARQUEMENT',JA,NO),('BAR DE LA PISTE',RO,CR),('CARBURANT',CR,RO),('ATELIERS',CR,BLE),('SOUFFLERIE',VE,CR))): ens(i%4*256,128+i//4*62,256,60,t,a,b)
def avion(x,y,s,c,a=0.):
    P=[(0,-1),(.12,-.7),(.14,-.25),(1,.15),(1,.32),(.14,.12),(.1,.62),(.4,.82),(.4,.95),(0,.85)];P=P+[(-p,q) for p,q in P[::-1]];ca,sa=np.cos(a),np.sin(a);d.polygon(e(*[v for p,q in P for v in(x+s*(p*ca-q*sa),y+s*(p*sa+q*ca))]),fill=k(c))
for i,(fo,ti,so,f) in enumerate(((CI,'GRAND MEETING','DIMANCHE 14 H',0),(BLE,'BAPTÊME DE L AIR','DIX MINUTES DE CIEL',1),((250,214,140),'LIGNE DU SUD','VERS LE SOLEIL',2),((90,170,130),'APPRENDS A VOLER','ÉCOLE DE PILOTAGE',3),((238,120,80),'SAUT EN GROUPE','PARACHUTE POUR TOUS',4),((220,232,236),'VOLTIGE','LES TROIS HIRONDELLES',5))):
    x,Y=i*170+2,376;d.rectangle(e(x,Y,x+165,Y+236),fill=k(fo));c=(x+82,Y+92)
    if f in(0,5): [avion(c[0]+a,c[1]+b,24,q,.5) for a,b,q in((-30,30,RO),(10,-10,BL),(44,-52,JA))];[d.line(e(c[0]+a-10,c[1]+b+22,c[0]+a-62,c[1]+b+112),fill=k(BL),width=5*K) for a,b in((-30,30),(10,-10),(44,-52))]
    if f==1: [d.ellipse(e(x+20+j*42,Y+120+j%2*14,x+72+j*42,Y+158+j%2*14),fill=k(BL)) for j in range(3)];avion(c[0],c[1]-20,46,JA,.9)
    if f==2: d.ellipse(e(x+44,Y+30,x+122,Y+108),fill=k(OR));d.polygon(e(x,Y+186,x+50,Y+110,x+96,Y+150,x+130,Y+104,x+165,Y+186),fill=k(VE));avion(c[0]+10,c[1]-22,30,BL,1.2)
    if f==3: avion(c[0],c[1],62,CR,0);d.ellipse(e(c[0]-11,c[1]-12,c[0]+11,c[1]+10),fill=k(RO))
    if f==4: [(d.pieslice(e(x+18+j*52,Y+26+j*24,x+70+j*52,Y+78+j*24),180,360,fill=k(q)),d.line(e(x+18+j*52,Y+52+j*24,x+44+j*52,Y+92+j*24,x+70+j*52,Y+52+j*24),fill=k(NO),width=K),d.ellipse(e(x+39+j*52,Y+88+j*24,x+49+j*52,Y+104+j*24),fill=k(NO))) for j,q in enumerate((JA,BL,CI))]
    d.rectangle(e(x,Y+186,x+165,Y+236),fill=k(CR));s=22
    while d.textlength(ti,font=F(s))>150*K: s-=1
    d.text(e(x+82,Y+203),ti,font=F(s),fill=k(NO),anchor='mm');d.text(e(x+82,Y+224),so,font=F(11),fill=k(RO),anchor='mm')
for x,t in((0,'09'),(164,'27')): d.text(e(x+80,716),t,font=F(128),fill=k((240,240,234)),anchor='mm')
d.ellipse(e(328,616,448,736),fill=k(BLE));d.ellipse(e(346,634,430,718),fill=k(CR));d.ellipse(e(366,654,410,698),fill=k(OR))
for x,t,a,b in((452,'A',JA,NO),(576,'B',NO,JA)): d.rectangle(e(x+1,617,x+118,735),fill=k(a));d.text(e(x+60,676),t,font=F(86),fill=k(b),anchor='mm')
d.rectangle(e(700,616,819,735),fill=k(JA));d.polygon(e(760,630,808,720,712,720),fill=k(NO));d.polygon(e(760,648,794,712,726,712),fill=k(JA));d.rectangle(e(756,664,764,692),fill=k(NO));d.rectangle(e(756,698,764,706),fill=k(NO))
d.rectangle(e(824,616,1019,815),fill=k((240,240,234)));d.rectangle(e(328,740,817,815),fill=k(BL));[d.polygon(e(328+j*70,815,363+j*70,815,363+j*70+40,740,328+j*70+40,740),fill=k(RO)) for j in range(7)]
for i,t in enumerate(('VD·404','VD·17','VD·A28','VD·62')): d.text(e(i*256+127,852),t,font=F(50),fill=k((NO,BLE,RO,CR)[i]),anchor='mm')
d.rectangle(e(512,884,1017,1019),fill=k((28,36,46)));[d.text(e(X,898+i*21),s,font=F(15,'SansMono-Bold'),fill=k(c),anchor='lm') for i,q in enumerate((('VOL','DESTINATION','PORTE'),('404','LE LARGE','1'),('017','LES HAUTS','2'),('A28','LIGNE DU SUD','1'),('062','GRAND MEETING','3'),('118','MONTAMBRE NORD','2'))) for X,s,c in((524,q[0],JA),(612,q[1],BL),(940,q[2],(120,220,170)))]
d.rectangle(e(0,884,249,1019),fill=k(CR));[d.line(e(*[v for a in range(0,250,10) for v in(a,952+j*18+10*np.sin(a*.03+j))]),fill=k((130,180,205)),width=2*K) for j in range(-3,4)];d.line(e(20,1000,90,940,170,960,230,900),fill=k(RO),width=4*K);[d.ellipse(e(a-6,b-6,a+6,b+6),fill=k(BLE)) for a,b in((20,1000),(90,940),(170,960),(230,900))]
d.ellipse(e(257,885,391,1019),fill=k(BL),outline=k(NO),width=7*K);[d.line(e(324+54*np.sin(a),952-54*np.cos(a),324+60*np.sin(a),952-60*np.cos(a)),fill=k(NO),width=3*K) for a in np.arange(12)*np.pi/6];[d.line(e(324,952,324+r*np.sin(a),952-r*np.cos(a)),fill=k(NO),width=w*K) for a,r,w in((.9,34,7),(4.4,48,4))]
A=np.asarray(I,'f4').copy()/255;rg=np.random.default_rng(3);b=lambda l,g:(lambda z:(z-z.mean())/z.std())(nd.gaussian_filter(np.random.default_rng(g).standard_normal((3072,3072)).astype('f4'),l*K));A[...,:3]*=np.clip(.97+.03*b(9,1)+.012*b(1.2,2),.8,1.06)[...,None]
M=np.zeros((3072,3072),bool);M[616*K:816*K,0:326*K]=1;M[616*K:816*K,824*K:1020*K]=1;us=(b(1.6,5)+.8*b(7,6))>1.05;A[...,3]=np.where(M&us,0,A[...,3]);A[...,:3]=np.where((A[...,3:]<.02),.7,A[...,:3]);Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'vd_signes_col.webp',quality=80,method=5,exact=True);print('feuille faite')
