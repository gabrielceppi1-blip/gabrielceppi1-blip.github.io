"""matieres_im.py : images des facades (photos CC0 de Poly Haven : brick_wall_09, exterior_wall_cladding, beige_wall_002, recolorees par nous) -> pret/im_*.webp"""
import numpy as np,os
from PIL import Image
from scipy import ndimage as nd
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/ph/';O=P+'../pret/'
L=lambda n:np.asarray(Image.open(P+n+'.jpg').convert('RGB'),np.float32)/255
s01=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def plat(c,s=170,f=.75):
    """takes away the large light and dark patches, that would show the repeat"""
    m=np.stack([nd.gaussian_filter(c[...,i],s,mode='wrap') for i in range(3)],-1);return np.clip(c*(1-f+f*m.mean((0,1))/np.maximum(m,.02)),0,1)
def sauve(c,n,q=84): Image.fromarray((np.clip(c,0,1)*255+.5).astype('u1')).save(O+n,quality=q,method=5);print(n,os.path.getsize(O+n)//1024,'Ko',(c.reshape(-1,3).mean(0)*255).round())
def arm(n,o,ru=1.):
    a=L(n+'_arm');h=(np.clip((a[...,0]-.35)/.65,0,1)*.75+.25);a[...,1]=np.clip(a[...,1]*ru,0,1);a[...,2]=0;Image.fromarray((np.dstack([a,h])*255).astype('u1'),'RGBA').save(O+o,quality=80,method=5);print(o,os.path.getsize(O+o)//1024,'Ko')
def nor(n,o,k=1.):
    a=L(n+'_nor_gl')*2-1;a[...,:2]*=k;a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-6;Image.fromarray(((a*.5+.5)*255+.5).astype('u1')).save(O+o,quality=86,method=5);print(o,os.path.getsize(O+o)//1024,'Ko')
# ---- brick: the bricks and the mortar are coloured apart
c=plat(L('brick_wall_09_diff'));l=c@np.array([.3,.59,.11],np.float32);G=nd.gaussian_filter(L('brick_wall_09_arm')[...,1],1.6);lo,hi=np.percentile(G,4),np.percentile(G,60);j=1-s01(G,lo+.30*(hi-lo),lo+.72*(hi-lo));print('joint',float(j.mean()));J=j[...,None]
mb=(c*(1-J)).sum((0,1))/(1-J).sum();mj=(c*J).sum((0,1))/J.sum();gris=lambda x:x@np.array([.3,.59,.11],np.float32)
def brique(base,joint,n_,ecart=1.,sat=1.):
    """every brick keeps its own shade and its marks; only the mean colour is ours. ecart: how much the bricks differ"""
    r=c/mb;g=gris(r)[...,None];r=g+(r-g)*sat;b=np.array(base,np.float32)*np.maximum(r,.02)**ecart;m=np.array(joint,np.float32)*(c/mj)**.8;sauve(b*(1-J)+m*J,n_)
brique((.435,.255,.190),(.52,.48,.41),'im_rouge_col.webp',1.0,.85)
brique((.335,.225,.180),(.40,.365,.32),'im_brun_col.webp',.95,.8)
brique((.62,.485,.325),(.56,.505,.42),'im_chamois_col.webp',.75,.6)
brique((.70,.675,.62),(.63,.605,.555),'im_blanc_col.webp',.42,.45)
nor('brick_wall_09','im_brique_nor.webp',1.15);arm('brick_wall_09','im_brique_arm.webp')
# ---- cut stone, plain and warm
p=plat(L('beige_wall_002_diff'),120,.8);g=p.mean(2);g=g/g.mean();q=nd.gaussian_filter(np.random.default_rng(3).standard_normal(g.shape),90,mode='wrap');q/=q.std();st=np.array([.69,.645,.56])*(.35+.65*g[...,None])*(1+.035*q[...,None]);Z=lambda a:a[::2,::2]
sauve(Z(st),'im_pierre_col.webp',86);gr=np.array([.40,.285,.225])*(.35+.65*g[...,None])*(1+.05*q[...,None]);sauve(Z(gr),'im_gres_col.webp',86)
a=L('beige_wall_002_nor_gl')*2-1;Image.fromarray(((a[::2,::2]*.5+.5)*255+.5).astype('u1')).save(O+'im_pierre_nor.webp',quality=86,method=5);a=L('beige_wall_002_arm')[::2,::2];a[...,2]=0;Image.fromarray((np.dstack([a,np.ones(a.shape[:2])*.8])*255).astype('u1'),'RGBA').save(O+'im_pierre_arm.webp',quality=80)
A=Image.new('RGB',(2400,600))
for i,n_ in enumerate(('rouge','brun','chamois','blanc','pierre','gres')): A.paste(Image.open(O+'im_%s_col.webp'%n_).crop((0,0,600,600)).resize((400,400)),(i*400,0))
A.crop((0,0,2400,400)).save(P+'../sorties/mat.jpg',quality=88)
