# Four small paintings of our own (oil on canvas), made of strokes: roofs under snow, bottles, a woman seen from the back, the river. -> esct_toits_toiles_d.webp
import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
R=random.Random(12); N=512
def scene(k):
    i=Image.new('RGB',(N,N)); d=ImageDraw.Draw(i)
    def g(a,b):
        for y in range(N): t=y/N; d.line([(0,y),(N,y)],fill=tuple(int(a[c]+(b[c]-a[c])*t) for c in range(3)))
    if k==0:
        g((52,70,112),(196,150,118))
        for j in range(16):
            x=R.randint(-60,N-40); y=R.randint(190,430); w=R.randint(70,170); h=R.randint(40,95); d.polygon([(x,y),(x+w//2,y-h),(x+w,y)],fill=(206+R.randint(-26,26),214+R.randint(-20,20),230)); d.rectangle([x+8,y,x+w-8,N],fill=(74+R.randint(-20,30),62+R.randint(-14,20),70)); [d.rectangle([x+18+q*26,y+16,x+30+q*26,y+36],fill=(246,190,86)) for q in range(w//36)]
        d.polygon([(330,300),(352,90),(374,300)],fill=(58,64,86))
    if k==1:
        g((70,48,34),(40,30,26)); d.rectangle([0,360,N,N],fill=(124,82,44))
        for x,w,h,c in((110,60,230,(38,74,52)),(200,74,170,(120,42,30)),(300,56,250,(58,60,74)),(390,84,120,(190,150,84))): d.rounded_rectangle([x,400-h,x+w,404],18,fill=c); d.rectangle([x+w*.33,400-h-50,x+w*.66,400-h+8],fill=c); d.rectangle([x+8,410-h,x+15,380],fill=tuple(min(255,v+90) for v in c))
        [d.ellipse([x,392,x+48,440],fill=(196,96,34)) for x in(60,240,350)]
    if k==2:
        g((120,112,98),(70,62,58)); d.ellipse([200,96,312,226],fill=(64,38,26)); d.ellipse([226,70,286,124],fill=(56,32,22)); d.polygon([(236,214),(276,214),(290,262),(222,262)],fill=(206,160,132)); d.polygon([(222,250),(290,250),(372,330),(402,N),(110,N),(140,330)],fill=(150,34,32)); d.polygon([(232,252),(280,252),(262,330),(250,330)],fill=(206,160,132))
    if k==3:
        g((150,176,190),(96,120,126)); d.polygon([(0,250),(130,170),(290,240),(400,180),(N,240),(N,300),(0,300)],fill=(82,100,96)); d.polygon([(0,300),(N,280),(N,N),(0,N)],fill=(108,136,146)); d.polygon([(0,N),(0,360),(170,330),(250,N)],fill=(120,108,64)); [d.line([(x,330),(x+R.randint(-12,12),190+R.randint(-20,30))],fill=(58,48,38),width=7) for x in(40,90,150)]; [d.ellipse([x-46,120,x+50,236],fill=(168,112+R.randint(-20,30),40)) for x in(40,96,150)]
    s=np.asarray(i.filter(ImageFilter.GaussianBlur(3))); o=i.copy(); q=ImageDraw.Draw(o)
    for n,l,w in((2600,34,13),(5200,20,7),(5200,11,4)):
        for _ in range(n):
            x,y=R.randrange(N),R.randrange(N); c=s[y,x]; a=R.uniform(-.6,.6)+(math.pi/2 if R.random()<.35 else 0); v=R.uniform(.82,1.18); q.line([(x-math.cos(a)*l/2,y-math.sin(a)*l/2),(x+math.cos(a)*l/2,y+math.sin(a)*l/2)],fill=tuple(int(max(0,min(255,t*v+R.randint(-7,7)))) for t in c),width=w)
    return o.filter(ImageFilter.GaussianBlur(.6))
A=Image.new('RGB',(1024,1024)); [A.paste(scene(k),((k%2)*N,(k//2)*N)) for k in range(4)]
A.save('/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/esct_toits_toiles_d.webp','WEBP',quality=74); A.resize((512,512)).save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/toits/toiles_apercu.jpg')
