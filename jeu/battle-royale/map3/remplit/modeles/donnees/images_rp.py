"""images_rp.py [noms] : mod/<n>_img.npz -> pret/rpm_<n>_col|arm|nor.webp, avec retouches (RET : teinte, textes effaces) ; ecrit mats.json"""
import sys,os,json,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles/';sys.path.insert(0,D+'donnees')
from table_rp import M,VAR
def teinte(I,c,f=1.,garde=None):
    """repeint : la lumiere de l'image est gardee, la couleur devient c ; garde(I) = pixels laisses"""
    I=I.astype(float)/255;l=I@np.array([.3,.59,.11]);m=np.percentile(l,75)+1e-6;N=np.clip(np.array(c)*(l/m)[...,None]**.8,0,1);w=np.ones(l.shape) if garde is None else 1-garde(I).astype(float);w=(w*f)[...,None];return ((I*(1-w)+N*w)*255).clip(0,255).astype('u1')
def un(n):
    z=np.load(D+'mod/%s_img.npz'%n);pos=json.load(open(D+'mod/%s.pos.json'%n));t=0
    def sauve(I,s,q): f=D+'pret/rpm_%s.webp'%s;Image.fromarray(I).save(f,quality=q,method=6);return os.path.getsize(f)
    co=z['co'];r=M[n].get('ret')
    if r: co=r(co.copy(),pos)
    t+=sauve(co,n+'_col',82);t+=sauve(z['ar'],n+'_arm',70)
    if z['no'].ndim==3: t+=sauve(z['no'],n+'_nor',78)
    for v,(src,c,g) in VAR.items():
        if src==n: t+=sauve(teinte(co,c,1.,g),v+'_col',82)
    return t
if __name__=='__main__':
    s=0
    for n in(sys.argv[1:] or M):
        if os.path.exists(D+'mod/%s_img.npz'%n): s+=un(n)
    print('images',round(s/1e6,2),'Mo')
