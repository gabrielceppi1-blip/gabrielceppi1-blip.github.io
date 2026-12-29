"""carte.py x y R sortie : vue du ciel dessinee d'un lieu (voies, batiments, boites des objets, bots, coffres), 1 grille 10 m"""
import sys;sys.path.insert(0,'..')
from outil import *
from PIL import Image,ImageDraw,ImageFont
def dessine(X,cx,cy,R,f,px=1100,neuf=0):
    k=px/(2*R);im=Image.new('RGB',(px,px),(120,150,95));d=ImageDraw.Draw(im);T=lambda x,y:((x-cx+R)*k,(R-y+cy)*k)
    for w in X.W:
        p=[T(q[0],-q[1]) for q in w['P']];d.line(p,fill=(70,70,75) if not w.get('rail') else (110,70,40),width=max(2,int(w['l']*k)))
    for i in range(px//10):
        for j in range(px//10):
            x,y=cx-R+(i*10+5)/k,cy+R-(j*10+5)/k
            if X.eau(x,y): d.rectangle((i*10,j*10,i*10+9,j*10+9),fill=(70,120,190))
    def B(n,q,col):
        a,b=X.DI[n][:2];g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);e=(q[4] if len(q)>4 else 1) or 1
        d.polygon([T(q[0]+e*(i*c-j*s),q[1]+e*(i*s+j*c)) for i,j in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],outline=(20,20,20),fill=col)
    L=[(n,q) for n,l in X.C['inst'].items() if n in X.DI for q in l if q[2]>-100 and abs(q[0]-cx)<R+40 and abs(q[1]-cy)<R+40]+[(b['n'],(b['x'],b['y'],0,b['tour'])) for b in X.C['bat'] if b['n'] in X.DI and abs(b['x']-cx)<R+40 and abs(b['y']-cy)<R+40]
    L.sort(key=lambda o:-X.rayon(o[0]))
    for n,q in L: B(n,q,(205,200,185) if 'sol' in n.split('_')[1:2]+n.split('_')[2:3] else (150,90,80) if n.startswith('entrepot') else (60,120,50) if n.startswith(('arbre','sapin','buisson','rocher')) else (235,205,90))
    for x,y in [p[:2] for p in X.PL['bots']['points']]:
        u,v=T(x,y);d.ellipse((u-2,v-2,u+2,v+2),fill=(230,40,40))
    ne=[(n,X.C['inst'][n][-0]) for _ in () for n in ()]
    for x,y,r,n in X.neufs:
        u,v=T(x,y);d.ellipse((u-3,v-3,u+3,v+3),fill=(20,60,255))
    fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
    for i in range(int((cx-R)//10)*10,int(cx+R)+10,10):
        a=T(i,cy);d.line((a[0],0,a[0],px),fill=(0,0,0) if i%50==0 else (100,125,80))
        if i%20==0: d.text((a[0]+2,2),str(i),fill=(255,255,255),font=fo)
    for j in range(int((cy-R)//10)*10,int(cy+R)+10,10):
        a=T(cx,j);d.line((0,a[1],px,a[1]),fill=(0,0,0) if j%50==0 else (100,125,80))
        if j%20==0: d.text((2,a[1]+1),str(j),fill=(255,255,255),font=fo)
    im.save(f)
if __name__=='__main__':
    X=Map('essai/pret','essai/data');dessine(X,*map(float,sys.argv[1:4]),sys.argv[4])
