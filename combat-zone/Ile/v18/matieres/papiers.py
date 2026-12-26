# Wallpapers drawn here: stripes, small flowers, damask; old and a little dirty.
import numpy as np,random,math,os
from PIL import Image,ImageDraw,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/';N=1024
def vieux(i,k=.10,s=3):
    g=np.random.default_rng(s);a=np.asarray(i).astype(np.float32);n=np.zeros((N,N),np.float32)
    for q,w in((8,.5),(32,.3),(128,.2)):
        r=g.random((q,q)).astype(np.float32);r=np.tile(r,(3,3));m=np.asarray(Image.fromarray((r*255).astype(np.uint8)).resize((3*N,3*N),Image.BICUBIC)).astype(np.float32)/255;n+=w*m[N:2*N,N:2*N]
    f=g.normal(0,1,(N,N));a=a*(1-k+2*k*n[...,None])+f[...,None]*2.4;return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def wrap(draw):
    """Draws so that the picture repeats without a seam."""
    i=Image.new('RGB',(N*2,N*2),BASE);d=ImageDraw.Draw(i,'RGBA');draw(d);return i.resize((N,N),Image.LANCZOS)
M=2*N
BASE=(226,221,206)
def raye(d):
    w=M//8
    for k in range(8):
        x=k*w
        if k%2==0: d.rectangle((x,0,x+w,M),fill=(196,190,172))
        for o,c in((6,(150,142,120)),(14,(236,232,220)),(w-14,(236,232,220)),(w-6,(150,142,120))): d.line((x+o,0,x+o,M),fill=c,width=3)
        if k%2==0:
            for y in range(0,M,M//8):
                cx,cy=x+w//2,y+M//16
                for r in range(6): a=r*math.pi/3;d.ellipse((cx+math.cos(a)*22-13,cy+math.sin(a)*22-13,cx+math.cos(a)*22+13,cy+math.sin(a)*22+13),fill=(168,158,134))
                d.ellipse((cx-10,cy-10,cx+10,cy+10),fill=(222,214,194))
wrap_=wrap;vieux(wrap(raye)).save(D+'plus_dedans_papier_raye.webp',quality=82)
BASE=(232,226,212)
def fleurs(d):
    R=random.Random(5);P=[]
    for gy in range(6):
        for gx in range(6): P.append(((gx+.5+(gy%2)*.5)*M/6%M,(gy+.5)*M/6,R.random()*6.28,R.choice([0,1,2])))
    for x,y,a,k in P:
        for dx in(-M,0,M):
            for dy in(-M,0,M):
                X,Y=x+dx,y+dy
                if not(-200<X<M+200 and -200<Y<M+200): continue
                for s in(-1,1): 
                    pts=[(X+math.cos(a+s*t*.9)*t*95,Y+math.sin(a+s*t*.9)*t*95+t*30) for t in [j/10 for j in range(11)]];d.line(pts,fill=(126,140,104),width=6)
                    for t in(.45,.8): q=pts[int(t*10)];d.ellipse((q[0]-15,q[1]-8,q[0]+15,q[1]+8),fill=(142,156,116))
                c=[(178,96,92),(108,124,160),(196,150,84)][k]
                for r in range(6): b=a+r*math.pi/3;d.ellipse((X+math.cos(b)*26-19,Y+math.sin(b)*26-19,X+math.cos(b)*26+19,Y+math.sin(b)*26+19),fill=c)
                d.ellipse((X-13,Y-13,X+13,Y+13),fill=(224,196,120))
vieux(wrap(fleurs),.10,7).save(D+'plus_dedans_papier_fleurs.webp',quality=82)
BASE=(214,208,196)
def damas(d):
    def motif(cx,cy,s,c):
        for k in(-1,1):
            for i in range(5):
                t=i/4;w=s*(.42*math.sin(math.pi*(.15+.8*t)));y=cy-s*.9+t*s*1.8;d.ellipse((cx+k*w-s*.17,y-s*.13,cx+k*w+s*.17,y+s*.13),fill=c)
            d.arc((cx+k*s*.30-s*.32,cy-s*.75,cx+k*s*.30+s*.32,cy-s*.05),0,360,fill=c,width=int(s*.08));d.arc((cx+k*s*.26-s*.26,cy+s*.08,cx+k*s*.26+s*.26,cy+s*.66),0,360,fill=c,width=int(s*.08))
        d.polygon([(cx,cy-s*1.12),(cx+s*.16,cy-s*.5),(cx,cy),(cx-s*.16,cy-s*.5)],fill=c);d.polygon([(cx,cy+s*1.05),(cx+s*.14,cy+s*.5),(cx,cy+s*.05),(cx-s*.14,cy+s*.5)],fill=c);d.ellipse((cx-s*.12,cy-s*.12,cx+s*.12,cy+s*.12),fill=c)
    n=4
    for gy in range(-1,n+1):
        for gx in range(-1,n+1): motif((gx+.5)*M/n+(gy%2)*M/n/2,(gy+.5)*M/n,M/n*.40,(176,168,152))
vieux(wrap(damas),.08,9).save(D+'plus_dedans_papier_damas.webp',quality=82)
