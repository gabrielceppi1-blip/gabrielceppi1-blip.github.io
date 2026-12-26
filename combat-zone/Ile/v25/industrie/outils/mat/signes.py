"""Our signs, floor marks, panels, posters: one picture of 2048 with alpha, all invented. Writes ind_signes_col.webp and signes.json (places in points). python3 -I signes.py <folder>"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, json, math, random, sys
O=sys.argv[1]; random.seed(8); rng=np.random.default_rng(8); N=2048
import glob,subprocess
def police(n):
    for l in subprocess.run(['fc-list'],capture_output=True,text=True).stdout.splitlines():
        p,_,r=l.partition(':')
        if n in r: return p
FO={k:police(v) for k,v in dict(x='Inter:style=Black',b='Inter:style=Bold',c='Carlito:style=Bold',m='Liberation Mono:style=Bold',r='Carlito:style=Regular').items()}
FO['x']=FO['x'] or '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FO['b']=FO['b'] or FO['x']
f=lambda k,s:ImageFont.truetype(FO[k],s)
im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im); Z={}; y0=0
CR,NO,BL,RO,VE,JA=(236,228,206),(30,31,32),(36,58,82),(128,34,26),(44,72,54),(206,150,32)
def montagne(d,x,y,s,c,c2):  # our mark: two peaks over a wave
    d.polygon([(x-s,y+s*.5),(x-s*.3,y-s*.6),(x+.1*s,y-s*.02),(x+s*.38,y-s*.4),(x+s,y+s*.5)],fill=c); d.polygon([(x-s*.3,y-s*.6),(x-s*.48,y-s*.28),(x-s*.28,y-s*.36),(x-s*.12,y-s*.26)],fill=c2); d.line([(x-s+i*s/10,y+s*.72+s*.09*math.sin(i*.9)) for i in range(21)],fill=c,width=max(2,int(s*.12)))
def creuset(d,x,y,s,c,c2):
    d.polygon([(x-s*.8,y-s*.5),(x+s*.8,y-s*.5),(x+s*.5,y+s*.6),(x-s*.5,y+s*.6)],fill=c); d.rectangle((x-s,y-s*.7,x+s,y-s*.45),fill=c); d.polygon([(x+s*.05,y-s*.3),(x-s*.28,y+s*.1),(x-.02*s,y+.08*s),(x-s*.12,y+s*.44),(x+s*.3,y-s*.02),(x+s*.04,y)],fill=c2)
def ancre(d,x,y,s,c,c2):
    d.ellipse((x-s*.2,y-s*.95,x+s*.2,y-s*.55),outline=c,width=int(s*.12)); d.line((x,y-s*.55,x,y+s*.8),fill=c,width=int(s*.17)); d.line((x-s*.42,y-s*.25,x+s*.42,y-s*.25),fill=c,width=int(s*.15)); d.arc((x-s*.75,y-s*.6,x+s*.75,y+s*.85),20,160,fill=c,width=int(s*.17))
def scie(d,x,y,s,c,c2):
    P=[];[P.extend([(x+math.cos(a)*s*.95,y+math.sin(a)*s*.95),(x+math.cos(a+.2)*s*.72,y+math.sin(a+.2)*s*.72)]) for a in [k*math.pi/9 for k in range(18)]]; d.polygon(P,fill=c); d.ellipse((x-s*.2,y-s*.2,x+s*.2,y+s*.2),fill=c2)
def chevron(d,x,y,s,c,c2):
    for k in (-.45,0,.45): d.line([(x-s*.7,y+s*(.35+k*.8)),(x,y-s*(.25-k*.8)),(x+s*.7,y+s*(.35+k*.8))],fill=c,width=int(s*.2))
L=[('corvanne','ACIÉRIE CORVANNE','fonderie · laminage · Val-Cendré',BL,CR,creuset),('port','PORT-MÉRAL','capitainerie · bureau des quais',(34,66,74),CR,ancre),('val','ENTREPÔTS DU VAL','stockage et transit',RO,CR,montagne),('fret','FRET CENDRÉ','messageries de montagne',VE,CR,montagne),('coop','COOPÉRATIVE DE MONTAMBRE','grains · outils · engrais',JA,NO,montagne),('lac','TRANSIT DU LAC','quais 1 à 4',CR,BL,ancre),('scierie','SCIERIE DE BOIS-DORÉ','mélèze · épicéa · sapin',(94,62,34),CR,scie),('camp','CAMP VALTOUR','3e bataillon de montagne',(58,64,44),CR,chevron),('peage','PÉAGE DU COL','allumez vos feux',(40,74,104),(240,240,236),montagne),('zone','ZONE MILITAIRE','défense d’entrer · danger',(150,30,24),(244,240,230),None)]
for i,(k,a,b,fo,le,lo) in enumerate(L):
    x,y=i%2*1024,i//2*192; Z[k]=(x,y,1024,192); d.rectangle((x,y,x+1023,y+191),fill=fo+(255,)); d.rectangle((x+9,y+9,x+1014,y+182),outline=le+(255,),width=4); x1=x+(170 if lo else 0)
    if lo: lo(d,x+100,y+98,62,le+(255,),fo+(255,))
    s=92; w=x+1000-x1-40
    while d.textlength(a,f('x',s))>w: s-=2
    c=(x1+x+1004)/2; d.text((c,y+80),a,font=f('x',s),fill=le+(255,),anchor='mm'); d.text((c,y+150),b.upper() if k=='zone' else b,font=f('b',34),fill=le+(255,),anchor='mm')
def pochoir(t,s,w,h,c=(236,234,226),k='x',cut=1):
    m=Image.new('L',(w,h),0); q=ImageDraw.Draw(m); q.text((w/2,h/2),t,font=f(k,s),fill=255,anchor='mm')
    if cut:
        l=q.textlength(t,font=f(k,s)); x=w/2-l/2
        for ch in t: e=q.textlength(ch,font=f(k,s)); (ch in 'ABDEGOPQR0689' ) and q.rectangle((x+e/2-s*.035,0,x+e/2+s*.035,h),fill=0); x+=e
    o=Image.new('RGBA',(w,h),c+(0,)); o.putalpha(m); return o
def met(k,o,x,y): im.paste(o,(x,y)); Z[k]=(x,y,o.width,o.height)
y=960
for i in range(10): met('n%d'%i,pochoir(str(i),180,128,192),i*128,y)
met('quai',pochoir('QUAI',170,512,192),1280,y); met('valcendre',pochoir('VAL-CENDRÉ',36,256,96+0),1792,y); met('lignes_s',pochoir('5 T MAXI',44,256,96),1792,y+96)
y=1152
def carre(k,x,fo,g): d.rectangle((x,y,x+255,y+255),fill=fo+(255,)); d.rectangle((x+7,y+7,x+248,y+248),outline=(NO if sum(fo)>380 else CR)+(255,),width=4); g(x,y); Z[k]=(x,y,256,256)
def tx(x,y,t,s=30,c=NO): 
    for i,l in enumerate(t.split('|')): d.text((x+128,y+i*s*1.05),l,font=f('x',s),fill=c+(255,),anchor='mm')
def fumer(x,y): d.ellipse((x+58,y+22,x+198,y+162),outline=(178,30,24,255),width=16); d.rectangle((x+84,y+86,x+160,y+100),fill=NO+(255,)); d.line([(x+168,y+88),(x+176,y+74),(x+166,y+62)],fill=NO+(255,),width=5); d.line((x+80,y+44,x+176,y+140),fill=(178,30,24,255),width=14); tx(x,y+192,'DÉFENSE|DE FUMER',28)
def casque(x,y): d.ellipse((x+48,y+18,x+208,y+178),fill=(30,78,140,255)); d.pieslice((x+82,y+52,x+174,y+144),180,360,fill=CR+(255,)); d.rounded_rectangle((x+70,y+98,x+186,y+112),6,fill=CR+(255,)); d.rectangle((x+122,y+44,x+134,y+98),fill=CR+(255,)); tx(x,y+198,'CASQUE|OBLIGATOIRE',25)
def tension(x,y): d.polygon([(x+128,y+20),(x+214,y+166),(x+42,y+166)],fill=NO+(255,)); d.polygon([(x+128,y+44),(x+194,y+154),(x+62,y+154)],fill=(232,180,30,255)); d.polygon([(x+138,y+66),(x+104,y+116),(x+126,y+114),(x+112,y+150),(x+152,y+100),(x+130,y+102)],fill=NO+(255,)); tx(x,y+198,'HAUTE|TENSION',28)
def sortie(x,y): d.rectangle((x+20,y+60,x+120,y+230),fill=CR+(255,)); d.ellipse((x+84,y+72,x+108,y+96),fill=(28,96,58,255)); d.line([(x+92,y+100),(x+76,y+146),(x+100,y+170),(x+92,y+214)],fill=(28,96,58,255),width=16); d.line([(x+76,y+146),(x+52,y+186)],fill=(28,96,58,255),width=14); d.line([(x+88,y+112),(x+114,y+130)],fill=(28,96,58,255),width=10); d.polygon([(x+140,y+130),(x+190,y+130),(x+190,y+100),(x+240,y+148),(x+190,y+196),(x+190,y+166),(x+140,y+166)],fill=CR+(255,)); tx(x,y+34,'SORTIE',34,CR)
def charge(x,y): d.polygon([(x+128,y+16),(x+218,y+170),(x+38,y+170)],fill=NO+(255,)); d.polygon([(x+128,y+42),(x+196,y+157),(x+60,y+157)],fill=(232,180,30,255)); d.line((x+128,y+56,x+128,y+90),fill=NO+(255,),width=6); d.rectangle((x+98,y+108,x+158,y+146),fill=NO+(255,)); d.line([(x+100,y+108),(x+128,y+88),(x+156,y+108)],fill=NO+(255,),width=5); tx(x,y+198,'CHARGES|SUSPENDUES',25)
def soin(x,y): d.rounded_rectangle((x+103,y+26,x+153,y+176),6,fill=CR+(255,)); d.rounded_rectangle((x+53,y+76,x+203,y+126),6,fill=CR+(255,)); tx(x,y+212,'INFIRMERIE',30,CR)
def halte(x,y): d.ellipse((x+38,y+12,x+218,y+192),fill=(168,30,24,255)); d.ellipse((x+56,y+30,x+200,y+174),fill=(240,238,230,255)); d.rectangle((x+70,y+92,x+186,y+112),fill=NO+(255,)); d.text((x+128,y+66),'HALTE',font=f('x',30),fill=NO+(255,),anchor='mm'); d.text((x+128,y+138),'CONTRÔLE',font=f('x',21),fill=NO+(255,),anchor='mm'); tx(x,y+222,'COUPEZ LE MOTEUR',20)
def ecusson(x,y): d.polygon([(x+48,y+24),(x+208,y+24),(x+208,y+140),(x+128,y+232),(x+48,y+140)],fill=(74,30,26,255)); d.polygon([(x+60,y+36),(x+196,y+36),(x+196,y+134),(x+128,y+214),(x+60,y+134)],outline=CR+(255,),width=4); montagne(d,x+128,y+96,46,CR+(255,),(74,30,26,255)); d.text((x+128,y+162),'3',font=f('x',50),fill=CR+(255,),anchor='mm')
for i,(k,fo,g) in enumerate([('fumer',(238,236,228),fumer),('casque',(238,236,228),casque),('tension',(232,180,30),tension),('sortie',(28,96,58),sortie),('charge',(232,180,30),charge),('soin',(28,96,58),soin),('halte',(240,238,230),halte),('ecusson',(66,72,50),ecusson)]): carre(k,i*256,fo,g)
y=1408                                                   # panels 512 x 256
def cadran(x,y,r,a): d.ellipse((x-r-5,y-r-5,x+r+5,y+r+5),fill=(24,24,24,255)); d.ellipse((x-r,y-r,x+r,y+r),fill=(226,222,206,255)); [d.line((x+math.cos(t)*r*.78,y+math.sin(t)*r*.78,x+math.cos(t)*r*.94,y+math.sin(t)*r*.94),fill=(20,20,20,255),width=2) for t in [math.radians(150+k*24) for k in range(11)]]; d.arc((x-r*.7,y-r*.7,x+r*.7,y+r*.7),330,30,fill=(178,40,28,255),width=4); t=math.radians(150+a*240); d.line((x,y,x+math.cos(t)*r*.8,y+math.sin(t)*r*.8),fill=(150,26,20,255),width=3); d.ellipse((x-4,y-4,x+4,y+4),fill=(20,20,20,255))
x=0; d.rectangle((x,y,x+511,y+255),fill=(98,112,104,255)); Z['pupitre']=(x,y,512,256)
for i in range(6): cadran(x+50+i*82,y+58,33,random.random()*.8+.1)
for j in range(3):
    for i in range(14): c=random.choice([(168,42,30),(56,124,66),(214,170,50),(224,222,210),(30,30,30)]); X,Y=x+30+i*35,y+130+j*36; d.ellipse((X-11,Y-11,X+11,Y+11),fill=(26,28,28,255)); d.ellipse((X-8,Y-8,X+8,Y+8),fill=c+(255,)); d.rectangle((X-10,Y+13,X+10,Y+17),fill=(222,220,208,255))
x=512; d.rectangle((x,y,x+511,y+255),fill=(84,92,94,255)); Z['armoire']=(x,y,512,256)
for i in range(4):
    X=x+12+i*125; d.rectangle((X,y+12,X+112,y+244),fill=(120,128,126,255),outline=(50,54,54,255),width=3); d.rectangle((X+16,y+26,X+96,y+48),fill=(226,222,206,255)); d.text((X+56,y+37),['LIGNE 1','POMPES','PONT 5 T','ÉCLAIRAGE'][i],font=f('b',14),fill=NO+(255,),anchor='mm'); cadran(X+56,y+86,24,random.random()); d.rounded_rectangle((X+42,y+126,X+70,y+186),5,fill=(30,30,32,255)); d.rounded_rectangle((X+47,y+(132 if i%2 else 156),X+65,y+(152 if i%2 else 180)),4,fill=(168,40,30,255)); d.ellipse((X+22,y+204,X+38,y+220),fill=((70,170,80) if i%2 else (190,50,36))+(255,)); d.ellipse((X+74,y+204,X+90,y+220),fill=(220,180,60,255))
x=1024; d.rectangle((x,y,x+511,y+255),fill=(150,112,70,255)); d.rectangle((x+4,y+4,x+507,y+251),outline=(86,58,34,255),width=9); Z['tableau']=(x,y,512,256)
for (a,b,w,h,t) in [(24,24,110,150,'CONSIGNES'),(150,30,150,96,'PLANNING'),(318,22,82,112,'AVIS'),(414,34,76,104,'GARDE'),(146,142,96,92,'MENU'),(258,146,120,86,'PLAN'),(394,154,96,80,'PERDU'),(30,184,90,54,'TÉL.')]:
    q=Image.new('RGBA',(w+20,h+20),(0,0,0,0)); e=ImageDraw.Draw(q); c=random.choice([(240,236,222),(232,226,200),(222,230,232)]); e.rectangle((10,10,10+w,10+h),fill=c+(255,)); e.text((10+w/2,22),t,font=f('x',13),fill=NO+(255,),anchor='mm'); [e.line((18,36+k*9,10+w-10-random.randint(0,w//2),36+k*9),fill=(70,72,78,255),width=2) for k in range((h-34)//9)]; e.ellipse((8+w/2,8,14+w/2,14),fill=(170,40,30,255)); q=q.rotate(random.uniform(-4,4),Image.BICUBIC); im.alpha_composite(q,(x+a-10,y+b-10))
x=1536; Z['carte']=(x,y,512,256); g=np.zeros((256,512)); X,Y=np.meshgrid(np.arange(512),np.arange(256))
for _ in range(16): cx,cy,s,h=rng.uniform(0,512),rng.uniform(0,256),rng.uniform(30,90),rng.uniform(.2,1); g+=h*np.exp(-((X-cx)**2+(Y-cy)**2)/(2*s*s))
g/=g.max(); c=np.stack([214-60*g,206-40*g,170-70*g],2); c[(np.abs((g*14)%1-.5)>.44)]=(134,96,60); ea=np.abs(Y-(128+50*np.sin(X/70)+18*np.sin(X/23)))<5; c[ea]=(92,132,160); r=np.abs(Y-(90+60*np.sin(X/120+1)+10*np.sin(X/31)))<2.2; c[r]=(168,44,30); im.paste(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).convert('RGBA'),(x,y)); d=ImageDraw.Draw(im); [d.line((x+k*64,y,x+k*64,y+255),fill=(90,90,90,120)) for k in range(1,8)]; [d.line((x,y+k*64,x+511,y+k*64),fill=(90,90,90,120)) for k in range(1,4)]
for a,b,t in [(70,60,'Val-Cendré'),(230,170,'Port-Méral'),(350,70,'Corvanne'),(430,190,'Camp Valtour')]: d.ellipse((x+a-4,y+b-4,x+a+4,y+b+4),fill=(20,20,20,255)); d.text((x+a+8,y+b-9),t,font=f('b',15),fill=(20,20,20,255))
d.ellipse((x+318,y+38,x+388,y+108),outline=(170,30,24,255),width=4); d.line([(x+120,y+200),(x+220,y+130),(x+312,y+92)],fill=(170,30,24,255),width=4)
y=1664                                                   # marks with alpha
def bande(w,h,c): return Image.new('RGBA',(w,h),c+(255,))
o=Image.new('RGBA',(512,64),(28,28,28,255)); q=ImageDraw.Draw(o); [q.polygon([(k*64-64,64),(k*64-32,64),(k*64+32,0),(k*64,0)],fill=(222,164,24,255)) for k in range(0,10)]; met('raies',o,0,y)
met('blanc',bande(512,40,(224,222,212)),0,y+72); met('jaune',bande(512,40,(214,160,30)),0,y+120)
o=Image.new('RGBA',(160,192),(224,222,212,0)); q=ImageDraw.Draw(o); q.polygon([(80,4),(150,84),(102,84),(102,188),(58,188),(58,84),(10,84)],fill=(224,222,212,255)); met('fleche',o,512,y)
def tache(w,h,c,n,s,al):
    a=np.zeros((h,w)); X,Y=np.meshgrid(np.arange(w),np.arange(h))
    for _ in range(n): cx,cy,r=rng.normal(w/2,w*.13),rng.normal(h/2,h*.13),rng.uniform(.06,.20)*min(w,h); a+=np.exp(-((X-cx)**2+(Y-cy)**2)/(2*r*r))
    b=np.asarray(Image.fromarray((rng.random((h//6,w//6))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC))/255.; a=np.clip((a/a.max()*1.5-.25+(b-.5)*s),0,1)*al; e=np.minimum(np.minimum(X,w-1-X)/10,np.minimum(Y,h-1-Y)/10).clip(0,1); o=np.zeros((h,w,4),np.uint8); o[...,:3]=c; o[...,3]=a*e*255; return Image.fromarray(o)
met('huile1',tache(192,192,(14,12,10),9,.35,.82),680,y); met('huile2',tache(192,192,(20,17,14),14,.5,.7),872,y)
def coulure(w,h,c):
    o=np.zeros((h,w)); 
    for _ in range(26): cx,wd,l=rng.uniform(8,w-8),rng.uniform(1.2,5),rng.uniform(.25,1)*h; X,Y=np.meshgrid(np.arange(w),np.arange(h)); o=np.maximum(o,np.exp(-((X-cx-2*np.sin(Y/17+cx))**2)/(2*wd*wd))*np.clip(1-Y/l,0,1)**.7*rng.uniform(.4,1))
    o*=np.clip(np.arange(h)/6,0,1)[:,None]; q=np.zeros((h,w,4),np.uint8); q[...,:3]=c; q[...,3]=o*225; return Image.fromarray(q)
met('rouille1',coulure(192,192,(92,44,20)),1064,y); met('rouille2',coulure(128,192,(74,38,20)),1256,y); met('noir',coulure(192,192,(26,24,22)),1384,y)
def fissure(w,h):
    o=Image.new('RGBA',(w*2,h*2),(16,14,12,0)); q=ImageDraw.Draw(o)
    def b(x,y,a,l,e,g):
        a0=a
        for _ in range(int(l/9)):
            n=(x+math.cos(a)*9,y+math.sin(a)*9); q.line([(x,y),n],fill=(16,14,12,235),width=max(1,round(e))); x,y=n; a=a0+(a-a0)*.7+random.uniform(-.6,.6); e=max(1.2,e*.988)
            if g and random.random()<.10: b(x,y,a+random.choice([-1,1])*random.uniform(.5,1.3),l*.35,e*.6,g-1)
    b(4,h*(.9+.2*random.random()),0,w*1.95,7,2); return o.resize((w,h),Image.LANCZOS)
met('fissure',fissure(256,192),1576,y); met('fissure2',fissure(192,192),1832,y)
y=1856                                                   # tyres, posters, white marks of the containers, glow
X,Y=np.meshgrid(np.arange(512),np.arange(96)); a=(np.clip(1-np.abs(Y-48)/40,0,1)**.4)*(.55+.45*(((X+np.abs(Y-48)*.7)%22)<14))*np.clip(np.minimum(X,511-X)/90,0,1); b=np.asarray(Image.fromarray((rng.random((12,64))*255).astype(np.uint8)).resize((512,96),Image.BICUBIC))/255.; o=np.zeros((96,512,4),np.uint8); o[...,:3]=(18,16,15); o[...,3]=a*(.35+.65*b)*150; met('pneus',Image.fromarray(o),0,y)
X,Y=np.meshgrid(np.arange(96),np.arange(96)); a=np.clip(1-np.hypot(X-47.5,Y-47.5)/47,0,1)**2; o=np.zeros((96,96,4),np.uint8); o[...,:3]=(255,214,150); o[...,3]=a*255; met('halo',Image.fromarray(o),0,y+96)
o=Image.new('RGBA',(416,96),(224,222,212,0)); q=ImageDraw.Draw(o); [q.polygon([(k*52-60,96),(k*52-34,96),(k*52+22,0),(k*52-4,0)],fill=(214,160,30,255)) for k in range(0,11)]; met('hachures',o,96,y+96)
P=[('TOUS AU|TRAVAIL','sécurité','(',(176,58,34),(240,226,196),creuset),('PORTEZ|VOS GANTS','','',(38,74,96),(236,228,206),scie),('FÊTE|DU PORT','12 juillet','',(206,150,40),(40,36,30),ancre),('SERVIR|LÀ-HAUT','3e bataillon','',(66,76,50),(236,228,206),chevron)]
for i,(t,u,_,fo,le,lo) in enumerate(P):
    x=512+i*136; d.rectangle((x,y,x+127,y+183),fill=le+(255,)); d.rectangle((x+6,y+6,x+121,y+177),fill=fo+(255,)); lo(d,x+64,y+72,38,le+(255,),fo+(255,)); [d.text((x+64,y+128+j*20),l,font=f('x',16),fill=le+(255,),anchor='mm') for j,l in enumerate(t.split('|'))]; d.text((x+64,y+22),u,font=f('b',12),fill=le+(255,),anchor='mm'); Z['affiche%d'%(i+1)]=(x,y,128,184)
def lisse(t,s,w,h,lo=None):
    o=Image.new('RGBA',(w,h),(238,236,228,0)); q=ImageDraw.Draw(o); x=h*.5
    if lo: lo(q,x+8,h/2,h*.36,(238,236,228,255),(238,236,228,0))
    q.text((h*1.05 if lo else 6,h/2),t,font=f('x',s),fill=(238,236,228,255),anchor='lm'); return o
met('c_lignes',lisse('LIGNES DE MONTAMBRE',58,960-0,96,montagne),1072,y); met('c_fret',lisse('FRET CENDRÉ',62,600,96,chevron),1072,y+96); met('c_mera',lisse('MÉRAL 40',56,376,96,None),1672,y+96)
A=np.asarray(im).astype(np.float32)                     # wear: chips, dust, bleached patches
def bru(k): return np.asarray(Image.fromarray((rng.random((k,k))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC)).astype(np.float32)/255
b=bru(56)*.45+bru(230)*.35+bru(620)*.3; e=np.clip((b-.70)*10,0,1); fin=bru(1024); A[...,:3]*=(.86+.20*bru(40))[...,None]*(.94+.10*fin)[...,None]; pl=np.zeros((N,N)); pl[0:1408]=1; pl[960:1152]=0
A[...,:3]=np.where((pl>0)[...,None],A[...,:3]*(1-e[...,None])+np.array([96,66,46])*(.6+.6*fin[...,None])*e[...,None],A[...,:3])
u=np.zeros((N,N)); u[960:1152]=1; u[1736:1856,0:680]=1; u[1952:2048,96:512]=1; u[1856:2048,1072:]=1; A[...,3]*=1-u*np.clip((b-.60)*7,0,1)*.92
Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(O+'/sortie/ind_signes_col.webp',quality=90,method=5,alpha_quality=92,exact=True); json.dump(Z,open(O+'/outils/signes.json','w')); print(len(Z))
Image.alpha_composite(Image.new('RGBA',(N,N),(90,96,90,255)),Image.fromarray(np.clip(A,0,255).astype(np.uint8))).convert('RGB').resize((1300,1300),Image.LANCZOS).save(O+'/dl/vig/signes.jpg',quality=85)
# gratings and nets, that repeat
g=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(g); [q.rectangle((k*128-9,0,k*128+9,1023),fill=255) for k in range(9)]; [q.rectangle((0,k*32*2-4,1023,k*32*2+4),fill=255) for k in range(17)]; m=np.asarray(g)/255.; b2=np.asarray(Image.fromarray((rng.random((64,64))*255).astype(np.uint8)).resize((1024,1024),Image.BICUBIC))/255.; o=np.zeros((1024,1024,4),np.uint8); c=np.array([78,80,80])[None,None]*(1-b2[...,None]*.5)+np.array([92,54,32])[None,None]*b2[...,None]*.5; o[...,:3]=c; o[...,3]=m*255; Image.fromarray(o).resize((512,512),Image.LANCZOS).save(O+'/sortie/ind_grille_col.webp',quality=88,alpha_quality=100,exact=True)
w=1024; n=Image.new('RGBA',(w,w),(60,62,44,0)); q=ImageDraw.Draw(n)
for k in range(17): q.line((k*64,0,k*64,w),fill=(58,54,40,255),width=3); q.line((0,k*64,w,k*64),fill=(58,54,40,255),width=3)
for _ in range(900):
    x,y=random.uniform(0,w),random.uniform(0,w); c=random.choice([(74,82,46),(92,92,54),(58,66,40),(108,92,58),(66,58,40)]); a=random.uniform(0,6.28); r=random.uniform(16,34); P=[(x+math.cos(a+t)*r*(1 if i%2 else .45),y+math.sin(a+t)*r*(1 if i%2 else .45)) for i,t in enumerate([j*math.pi/4 for j in range(8)])]
    for dx in(-w,0,w):
        for dy in(-w,0,w):
            if -40<x+dx<w+40 and -40<y+dy<w+40: q.polygon([(p+dx,s+dy) for p,s in P],fill=c+(255,))
n.save(O+'/sortie/ind_filet_col.webp',quality=86,alpha_quality=100,exact=True)
