# Our own scenery: a night garden on two flats, and four posters of our shows (names of our own). -> esct_theatre_toiles_d.webp (1024 x 1024: top = the garden in two halves, bottom = four posters)
import numpy as np, math, random, glob
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R=random.Random(7); W,H=1024,512
i=Image.new('RGB',(W,H)); d=ImageDraw.Draw(i)
for y in range(H): t=y/H; d.line([(0,y),(W,y)],fill=(int(30+66*t),int(48+84*t),int(104+76*t)))
for _ in range(260): x,y=R.randrange(W),R.randrange(int(H*.55)); r=R.choice((1,1,1,2)); d.ellipse([x-r,y-r,x+r,y+r],fill=(226,214,170))
d.ellipse([700,40,800,140],fill=(238,226,180)); d.ellipse([736,28,826,124],fill=(44,66,122))
for x,h in((0,190),(120,150),(260,210),(420,140),(560,200),(690,150),(840,220),(960,170)): d.ellipse([x-120,300-h//2,x+150,470],fill=(26+R.randint(-4,10),56+R.randint(-8,12),62))
def cypres(x,b,h,w,c): d.polygon([(x,b-h),(x+w*.55,b-h*.45),(x+w*.42,b),(x-w*.42,b),(x-w*.55,b-h*.45)],fill=c)
for x in(60,180,330,470,590,760,890,990): cypres(x,430,R.randint(230,330),R.randint(44,66),(16+R.randint(0,10),40+R.randint(0,14),44))
d.rectangle([0,430,W,H],fill=(92,98,120)); d.rectangle([0,356,W,370],fill=(196,190,176)); d.rectangle([0,424,W,440],fill=(196,190,176))
for x in range(10,W,30): d.polygon([(x-5,370),(x+5,370),(x+9,398),(x+5,424),(x-5,424),(x-9,398)],fill=(182,176,162))
for x in range(0,W,256): d.rectangle([x-16,336,x+16,440],fill=(206,198,182)); d.ellipse([x-20,300,x+20,340],fill=(206,198,182))
d.rectangle([486,250,538,440],fill=(196,190,176)); d.ellipse([430,232,594,266],fill=(206,200,186)); d.ellipse([474,170,550,200],fill=(206,200,186)); [d.line([(512,160),(512+int(k*46),250)],fill=(190,214,232),width=4) for k in(-1.4,-.9,-.4,.4,.9,1.4)]
s=np.asarray(i.filter(ImageFilter.GaussianBlur(2.2))); o=i.copy(); q=ImageDraw.Draw(o)
for n,l,w in((3600,30,11),(8200,17,6),(7600,9,3)):
    for _ in range(n): x,y=R.randrange(W),R.randrange(H); c=s[y,x]; a=R.uniform(-.5,.5)+(math.pi/2 if R.random()<.4 else 0); v=R.uniform(.84,1.16); q.line([(x-math.cos(a)*l/2,y-math.sin(a)*l/2),(x+math.cos(a)*l/2,y+math.sin(a)*l/2)],fill=tuple(int(max(0,min(255,t*v+R.randint(-6,6)))) for t in c),width=w)
A=Image.new('RGB',(1024,1024)); A.paste(o.filter(ImageFilter.GaussianBlur(.5)),(0,0))
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)]; ser=next((f for f in F if 'Serif' in f and 'Bold' in f and 'Italic' not in f),F[0] if F else None); fo=lambda t: ImageFont.truetype(ser,t) if ser else ImageFont.load_default()
def affiche(k,fond,enc,t1,t2,des):
    p=Image.new('RGB',(256,512),fond); e=ImageDraw.Draw(p); e.rectangle([10,10,245,501],outline=enc,width=3); e.rectangle([16,16,239,495],outline=enc,width=1); des(e,enc)
    y=300
    for t in t1.split('|'):
        z=46
        while e.textlength(t,font=fo(z))>206: z-=2
        e.text((128,y),t,font=fo(z),fill=enc,anchor='mm'); y+=z+4
    for t in t2.split('|'): e.text((128,y+16),t,font=fo(15),fill=enc,anchor='mm'); y+=22
    n=np.asarray(p,np.float32); g=np.random.RandomState(k).rand(64,32).astype(np.float32); g=np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((256,512),Image.BICUBIC),np.float32)/255; A.paste(Image.fromarray(np.clip(n*(.80+.3*g[...,None]),0,255).astype(np.uint8)),(256*k,512))
affiche(0,(112,24,24),(238,212,150),'DERNIER|ACTE','Drame en cinq tableaux|Théâtre de Sainte-Orle',lambda e,c:(e.polygon([(60,70),(196,70),(180,240),(76,240)],outline=c,width=4),[e.line([(60+i*17,70),(76+i*13,240)],fill=c,width=2) for i in range(9)]))
affiche(1,(24,40,74),(226,214,190),'LE BAL|DES OMBRES','Grande soirée|le 24 décembre',lambda e,c:(e.ellipse([58,60,198,200],outline=c,width=4),e.ellipse([84,108,118,134],fill=c),e.ellipse([138,108,172,134],fill=c),e.arc([92,120,164,186],20,160,fill=c,width=4),e.line([(198,130),(214,250)],fill=c,width=4)))
affiche(2,(226,206,164),(44,36,34),'LE LUSTRE|D’ARGENT','Féerie en musique',lambda e,c:([e.line([(128,54),(128+math.cos(a)*92,150+math.sin(a)*40)],fill=c,width=2) for a in np.arange(0,6.28,.35)],e.ellipse([36,110,220,190],outline=c,width=4),[e.ellipse([128+math.cos(a)*92-5,150+math.sin(a)*40-5,128+math.cos(a)*92+5,150+math.sin(a)*40+5],fill=(170,60,40)) for a in np.arange(0,6.28,.5)]))
affiche(3,(34,60,48),(232,208,140),'MONSIEUR|FANTÔME','Comédie|deux représentations',lambda e,c:(e.rectangle([92,56,164,150],fill=c),e.rectangle([66,146,190,160],fill=c),e.ellipse([92,176,164,248],outline=c,width=4),e.ellipse([128,196,158,226],outline=c,width=4)))
A.save('/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/.toiles.n','WEBP',quality=78); import os; os.rename('/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/.toiles.n','/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/esct_theatre_toiles_d.webp'); A.resize((700,700)).save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/theatre/toiles_apercu.jpg')
