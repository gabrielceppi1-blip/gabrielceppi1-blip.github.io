"""voirb.py [plus] : le terrain neuf vu du ciel, avec le reseau s'il existe -> base.png"""
import sys,json,numpy as np,os
from PIL import Image,ImageDraw
z=np.load('base.npz');H,K=z['H'],z['K'].astype('f4')/255;N,R_=2561,1280
if len(sys.argv)>1 and sys.argv[1]=='H1': H=np.fromfile('t/H1.f32','<f4').reshape(N,N)
o=np.zeros((N,N,3),'f4')+[88,112,62];o=o*(1-K[0][...,None])+np.array([120,95,66])*K[0][...,None];o=o*(1-K[1][...,None])+np.array([214,196,150])*K[1][...,None];o=o*(1-K[2][...,None])+np.array([128,126,120])*K[2][...,None];v=K[7][...,None];o=o*(1-v)+(np.array([205,196,176])*(1-K[3][...,None])+np.array([92,92,96])*K[3][...,None])*v
gy,gx=np.gradient(H);o*=np.clip(1+(-gx*.7+gy*.7)*.75,.45,1.5)[...,None];w=np.clip(-H/6,0,1)[...,None];o=np.where(H[...,None]<0,np.array([110,185,190])*(1-w)+np.array([38,92,140])*w,o);o=np.where((z['eau']>H+.05)[...,None],np.array([86,160,180]),o)
I=Image.fromarray(o.clip(0,255).astype('u1'));d=ImageDraw.Draw(I)
if os.path.exists('neuf.json'):
    for w in (json.load(open('neuf.json')) if len(sys.argv)>1 else []):
        p=[(x+R_,R_-y) for x,y,*_ in w['pts']];g=w['genre'];d.line(p,fill=(40,20,20) if g=='rail' else (235,225,190) if g=='chemin' else (255,205,90) if w['l']>9 else (250,250,240),width=4 if g=='rail' else int(w['l']),joint='curve')
        if len(sys.argv)>2: d.text(p[len(p)//2],w['nom'],fill=(255,0,0))
I.crop((530,360,2320,2160)).save('base.png')
