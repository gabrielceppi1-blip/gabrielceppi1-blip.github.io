"""Matieres du dedans : dessinees par nous (platre, papiers, carreaux, faience) ou photos CC0 de Poly Haven ramenees a une couleur de bois naturel."""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/';q=np.random.default_rng(7);N=512
def sauve(a,n,ql=86): im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));im.save(S+'images/%s.webp'%n,quality=ql,method=6);print(n,im.size,np.asarray(im).mean((0,1)).round())
def bruit(r,n=N):   # bruit doux qui se repete
    f=np.fft.fft2(q.normal(size=(n,n)));k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n));z=np.fft.ifft2(f*np.exp(-(k/r)**2)).real;return z/z.std()
sauve(np.stack([244+bruit(60)*1.6+bruit(9)*1.2]*3,-1)*[1,.992,.972],'dd_platre')
def motif(f,n,base=(247,243,234)):   # dessine 4x plus grand, sur 3x3 pour la couture
    M=N*2;im=Image.new('RGB',(M,M),base);d=ImageDraw.Draw(im)
    for ox in(-M,0,M):
        for oy in(-M,0,M): f(d,ox,oy,M)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(1)).resize((N,N),Image.LANCZOS)).astype(float)+(bruit(120)*1.1)[...,None];sauve(a,n)
def fleurs(d,ox,oy,M):
    r=np.random.default_rng(3)
    for i in range(4):
        for j in range(4):
            x=ox+(i+.5+(j%2)*.5)*M/4;y=oy+(j+.5)*M/4;R=M/24*(1 if (i+j)%2 else .78);t=(i*2+j)*.7;tg=(205,214,196)
            d.line([(x,y),(x+math.sin(t)*R*1.3,y+R*2.5)],fill=tg,width=7)
            for s in(-1,1): u,v=x+math.sin(t)*R*.8+s*R*.55,y+R*(1.6+s*.2);d.ellipse([u-R*.5,v-R*.22,u+R*.5,v+R*.22],fill=tg)
            for k in range(6): a=t+k*math.pi/3;u,v=x+math.cos(a)*R*.62,y+math.sin(a)*R*.62;d.ellipse([u-R*.44,v-R*.44,u+R*.44,v+R*.44],fill=(226,212,206))
            d.ellipse([x-R*.3,y-R*.3,x+R*.3,y+R*.3],fill=(236,216,170))
def raies(d,ox,oy,M):
    if ox or oy: return
    for i in range(8): x=i*M/8;d.rectangle([x,0,x+M/16,M],fill=(232,226,213));d.line([(x+M/16+10,0),(x+M/16+10,M)],fill=(222,214,198),width=3);d.line([(x-10,0),(x-10,M)],fill=(222,214,198),width=3)
def losanges(d,ox,oy,M):
    n=6;p=M/n
    for i in range(n):
        for j in range(n):
            x,y=ox+i*p,oy+j*p;d.line([(x,y+p/2),(x+p/2,y),(x+p,y+p/2),(x+p/2,y+p),(x,y+p/2)],fill=(224,217,203),width=6);r=p*.10;d.polygon([(x+p/2,y+p/2-r),(x+p/2+r,y+p/2),(x+p/2,y+p/2+r),(x+p/2-r,y+p/2)],fill=(230,205,160))
def feuilles(d,ox,oy,M):
    for i in range(3):
        for j in range(4):
            x=ox+(i+.5+(j%2)*.5)*M/3;y=oy+(j+.9)*M/4;g=(j%2*2-1)*.35
            P=[(x+math.sin(g*k/6)*k*M/34,y-k*M/30) for k in range(8)];d.line(P,fill=(200,212,196),width=6)
            for k,(u,v) in enumerate(P[1:]):
                for s in(-1,1):
                    w=M/26*(1-k*.09);a=-math.pi/2+s*.95+g*.6;c=[(u,v)]+[(u+math.cos(a+e)*w*f,v+math.sin(a+e)*w*f) for e,f in((-.35,.55),(-.12,.9),(0,1.05),(.12,.9),(.35,.55))];d.polygon(c,fill=(212,222,205) if s>0 else (205,216,200))
for f,n in((fleurs,'dd_papier_fleurs'),(raies,'dd_papier_raies'),(losanges,'dd_papier_losanges'),(feuilles,'dd_papier_feuilles')): motif(f,n)
def carreau(n,c,joint,fond,dec=None,bri=5):
    M=N*2;im=Image.new('RGB',(M,M),joint);d=ImageDraw.Draw(im);p=M/c
    for i in range(c):
        for j in range(c):
            t=q.normal()*bri;co=tuple(int(max(0,min(255,v+t))) for v in fond);x,y=i*p,j*p;d.rounded_rectangle([x+4,y+4,x+p-5,y+p-5],6,fill=co)
            if dec: dec(d,x,y,p,i,j)
    sauve(np.asarray(im.resize((N,N),Image.LANCZOS)).astype(float)+(bruit(40)*1.4)[...,None],n)
def ciment(d,x,y,p,i,j):
    b,o=(142,170,182),(222,190,128);c=(x+p/2,y+p/2);r=p*.30
    for u,v in((0,0),(1,0),(0,1),(1,1)): X,Y=x+4+u*(p-9),y+4+v*(p-9);d.pieslice([X-r,Y-r,X+r,Y+r],[0,90,270,180][u+2*v],[90,180,360,270][u+2*v],fill=b);R=r*.55;d.pieslice([X-R,Y-R,X+R,Y+R],[0,90,270,180][u+2*v],[90,180,360,270][u+2*v],fill=(240,234,220))
    for k in range(4): a=k*math.pi/2+math.pi/4;u,v=c[0]+math.cos(a)*p*.13,c[1]+math.sin(a)*p*.13;d.ellipse([u-p*.075,v-p*.075,u+p*.075,v+p*.075],fill=b)
    d.ellipse([c[0]-p*.055,c[1]-p*.055,c[0]+p*.055,c[1]+p*.055],fill=o)
carreau('dd_carreau_motif',4,(205,198,184),(240,234,220),ciment,3);carreau('dd_carreau_uni',4,(196,188,174),(226,216,198));carreau('dd_faience',8,(222,218,210),(246,244,238),None,3)
for a,n,cible in(('laminate_floor_02','dd_parquet',(182,146,107)),('herringbone_parquet','dd_chevron',(176,139,98)),('hinoki_planks','dd_plancher',(196,160,118))):
    z=np.asarray(Image.open(S+'telecharge/%s/d.jpg'%a).convert('RGB')).astype(float);m=z.mean((0,1));L=z@[.3,.6,.1];z=z*.6+(L[...,None]/L.mean()*m)*.4;z=z/z.mean((0,1))*np.array(cible);sauve(z,n,80)
