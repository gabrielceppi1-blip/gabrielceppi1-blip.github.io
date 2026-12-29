import json,math,numpy as np,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';H=np.load(E+'evasion/essai/H.npy');C=json.load(open(E+'final/vite/tout32/pret/m2_carte.json'));G=json.load(open(E+'final/vite/tout32/pret/m2_jeu.json'));R=1280
P=[(-528,-174),(-436,-192),(286,-608),(434,-538),(404,814),(-285,-288),(634,164),(566,566)]
o=Image.new('RGB',(4*400,2*400));riv=C['riviere']
for k,(x,y) in enumerate(P):
    m=48;h=H[R-y-m:R-y+m,x+R-m:x+R+m];gx,gy=np.gradient(h);sh=np.clip(.75+(gx-gy)*.6,.2,1.2);c=np.stack([sh*(120+h*0),sh*150,sh*90],-1);c[h<0]=[70,110,170];lv=np.floor(h*2)/2;e=(lv!=np.roll(lv,1,0))|(lv!=np.roll(lv,1,1));c[e]*=.75;e=(np.floor(h/2)!=np.floor(np.roll(h,1,0)/2))|(np.floor(h/2)!=np.floor(np.roll(h,1,1)/2));c[e]*=.6
    im=Image.fromarray(np.clip(c,0,255).astype('u1')).resize((396,396),0);d=ImageDraw.Draw(im);f=lambda a,b:((a-x+m)*396/96,(y+m-b)*396/96);cn={}
    for q in G['routes']: p=[f(*v[:2]) for v in(q['pts'] if isinstance(q,dict) else q)];d.line(p,fill=(240,230,200),width=8)
    d.line([f(*v[:2]) for v in riv],fill=(40,90,220),width=5)
    for n,L in C['inst'].items():
        for q in L:
            if abs(q[0]-x)<m and abs(q[1]-y)<m:
                cn[n]=cn.get(n,0)+1;a,b=f(*q[:2]);t=n.startswith(('arbre','sapin','pin'));r=6 if t else 2;d.ellipse([a-r,b-r,a+r,b+r],fill=(20,80,20) if t else (90,160,60) if 'buisson' in n else (150,150,150) if 'rocher' in n else (230,60,40))
    d.text((4,4),str((x,y)),fill=(255,255,255));o.paste(im,(k%4*400,k//4*400))
    r=lambda a,b:round(float(H[R-b,a+R]),1);print((x,y),cn);print('   croix pas 6 m  x:',[r(x+i,y) for i in range(-36,37,6)],' y:',[r(x,y+i) for i in range(-36,37,6)])
o.save(E+'evasion/essai/places.png')
