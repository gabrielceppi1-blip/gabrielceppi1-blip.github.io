"""garrigue.py : Garrigue gets his own colours (sand cloth, chestnut vest) on the body and the relief of the green guard: only the colour pictures are new. Into objets/skins/data/"""
import json,os,numpy as np
from PIL import Image
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/jeu/data/';O='/tmp/claude-0/s/676820219990/scratchpad/v25/objets/skins/data/'
def sauve(im,f,q): im.save(O+f+'.tmp','WEBP',quality=q,method=4);os.replace(O+f+'.tmp',O+f)
SABLE=np.array([1.22,.98,.66],'f4');BRUN=np.array([1.24,.90,.64],'f4')
def teint(im,x0): # x0: where this picture starts in the whole page (4096 x 2048)
    a=np.asarray(im.convert('RGB')).astype('f4')/255;h,w,_=a.shape;y=(a@np.array([.3,.59,.11],'f4'))[...,None];X=np.arange(w)[None,:]+x0;Y=np.arange(h)[:,None];r=lambda px,py,t:(X>=px)&(X<px+t)&(Y>=py)&(Y<py+t)
    tissu=r(0,0,1024)|r(0,1024,1024)|r(1792,1280,256)|r(1792,1536,256)|r(3840,0,256)|r(3840,256,256)|r(2048,1024,768);gilet=r(1024,0,1024)|r(1024,1024,768)|r(3072,1024,768)|r(1792,1024,256)
    c=np.clip(y**.86*1.02,0,1)*SABLE*1.02;b=np.clip(y**.98*.80,0,1)*BRUN
    o=a.copy();o[tissu]=(c*.88+a*.12)[tissu];o[gilet]=(b*.85+a*.15)[gilet];return Image.fromarray(np.clip(o*255+.5,0,255).astype('u1'))
sauve(teint(Image.open(C+'p_garde_vert.webp'),0),'p_garde_sable.webp',88)
for g,p in enumerate('ab'): sauve(teint(Image.open(C+f'heros_garde_vert_{p}_c.webp'),2048*g),f'heros_garde_sable_{p}_c.webp',90)
j=json.load(open(C+'heros_garde_vert.json'));j['de']='garde_vert';j['relief']={'a':'garde_vert','b':'garde_vert'};open(O+'heros_garde_sable.json.tmp','w').write(json.dumps(j,separators=(',',':')));os.replace(O+'heros_garde_sable.json.tmp',O+'heros_garde_sable.json')
