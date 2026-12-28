"""prep_img.py : prépare les trois images des contrats à partir de photos du jeu (viseur, fusée, cordes effacées), puis img_ct.py les étalonne"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';I=S+'contrats/jeu/sortie/i1/'
def coupe(f,x0,y0,w): im=Image.open(f).convert('RGB');W,H=im.size;ww=w*W;hh=ww*300/560;return im.crop((x0*W,y0*H,x0*W+ww,y0*H+hh)).resize((1120,600),Image.LANCZOS)
# chasse : le soldat dans le viseur
im=coupe(I+'ct2.jpg',.10,.27,.46);fond=im.filter(ImageFilter.GaussianBlur(5));m=Image.new('L',im.size,0);cx,cy,r=905,250,175;ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255);fond=Image.blend(fond,Image.new('RGB',im.size,(20,14,8)),.32);im=Image.composite(im,fond,m.filter(ImageFilter.GaussianBlur(2)));d=ImageDraw.Draw(im);o=(255,150,50)
d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=o,width=9);[d.line((cx+a*(r-34),cy+b*(r-34),cx+a*(r+46),cy+b*(r+46)),fill=o,width=9) for a,b in((1,0),(-1,0),(0,1),(0,-1))];im.save('a.jpg',quality=95)
# cible : le soldat de face, cordes effacées, repère rouge au-dessus
im=coupe(I+'ct1.jpg',.20,.24,.56);W,H=im.size;med=im.filter(ImageFilter.MedianFilter(25)).filter(ImageFilter.GaussianBlur(4));m=Image.new('L',im.size,0);d=ImageDraw.Draw(m);d.rectangle((0,0,W,185),fill=255);d.rectangle((0,185,430,H),fill=0);d.ellipse((505,55,685,330),fill=0);im=Image.composite(med,im,m.filter(ImageFilter.GaussianBlur(10)));im.save('c0.jpg');im.save('c.jpg',quality=95)
# zone : la fusée au-dessus de la forteresse
im=coupe(S+'fort/jeu/sortie/c1/porte.jpg',.17,.06,.52);a=np.asarray(im,'f4');H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W];fx,fy=235,150;base=440
ax=fx-26*((y-fy)/(base-fy));e=np.abs(x-ax)/(10+18*np.clip((y-fy)/(base-fy),0,1));t=np.clip(1-e,0,1)**1.4*((y>fy)&(y<base));c=np.clip(1-e*2.4,0,1);col=np.stack([np.full_like(t,255),95+160*c,40+205*c],-1);a=a*(1-t[...,None]*.95)+col*t[...,None]*.95
r=np.hypot(x-fx,(y-fy));g=np.clip(1-r/400,0,1)**1.7;a=a*(1-g[...,None]*.75)+np.array([255,120,50])*g[...,None]*.75;k=np.clip(1-r/105,0,1)**.8;a=a*(1-k[...,None])+np.array([255,250,235])*k[...,None]
rng=np.random.default_rng(4)
im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
for i in range(46):
    an=rng.uniform(0,6.283);q=rng.uniform(70,250);px,py=fx+math.cos(an)*q,fy+math.sin(an)*q*.8+q*.12;s=rng.uniform(3,7);d.ellipse((px-s,py-s,px+s,py+s),fill=(255,int(rng.uniform(150,235)),110))
im.save('b.jpg',quality=95)
