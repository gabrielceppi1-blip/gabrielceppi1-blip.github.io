"""voir.py : avant / apres vus du ciel (relief, routes, lieux) -> avap.png"""
import json,gzip,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0])
def im(P,J,cer):
    C=json.load(open(P+'m2_carte.json'));H,K=lis_sol(P+'m2_sol.bin.gz',C);K=K.astype('f4')/255
    o=np.zeros((N,N,3),'f4')+[88,112,62];o=o*(1-K[0][...,None])+np.array([120,95,66])*K[0][...,None];o=o*(1-K[1][...,None])+np.array([214,196,150])*K[1][...,None];o=o*(1-K[2][...,None])+np.array([128,126,120])*K[2][...,None];o=o*(1-.45*K[5][...,None]);v=K[7][...,None];o=o*(1-v)+(np.array([205,196,176])*(1-K[3][...,None])+np.array([92,92,96])*K[3][...,None])*v
    gy,gx=np.gradient(H);o*=np.clip(1+(-gx*.7+gy*.7)*.75,.45,1.5)[...,None];w=np.clip(-H/6,0,1)[...,None];o=np.where(H[...,None]<0,np.array([110,185,190])*(1-w)+np.array([38,92,140])*w,o)
    I=Image.fromarray(o.clip(0,255).astype('u1'));d=ImageDraw.Draw(I);p=lambda a:(a[0]+R_,R_-a[1])
    for n,L in C['inst'].items():
        if n.startswith(('arbre','sapin')):
            for q in L: x,y=p(q);r=2.4*(q[4] if len(q)>4 else 1);d.ellipse((x-r,y-r,x+r,y+r),fill=(44,74,36) if n[0]=='s' else (62,94,42))
        elif not n.startswith(('buisson','rocher','souche')):
            for q in L: x,y=p(q);d.rectangle((x-1.3,y-1.3,x+1.3,y+1.3),fill=(190,150,110))
    for b in C['bat']: x,y=p((b['x'],b['y']));d.rectangle((x-7,y-7,x+7,y+7),fill=(178,82,58))
    r=C['riviere'];d.line([p(a) for a in r],fill=(86,160,180),width=16,joint='curve')
    for l in C['lacs']: d.polygon([p(a) for a in l['contour']],fill=(86,160,180))
    G=json.load(open(J));d.line([p(a) for a in G['rail']['voie']],fill=(60,40,40),width=4)
    x,y=p(cer);d.ellipse((x-cer[2],y-cer[2],x+cer[2],y+cer[2]),outline=(255,255,255),width=5);return I
a=im(S+'serre/etat_31/pret/',S+'serre/etat_31/pret/m2_jeu.json',(120,50,1000));b=im(sys.argv[1]+'/',sys.argv[1]+'/m2_jeu.json',(165,70,822));bo=(300,130,2500,2330)
o=Image.new('RGB',(2220,1100));o.paste(a.crop(bo).resize((1100,1100),Image.LANCZOS),(0,0));o.paste(b.crop(bo).resize((1100,1100),Image.LANCZOS),(1120,0));o.save('avap.png');b.save('apres_plein.png')
