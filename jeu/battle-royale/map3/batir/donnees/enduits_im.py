"""enduits_im.py : murs et plafonds de dedans, lisses et un peu patines (photo CC0 Poly Haven « plastered_wall ») -> pret/im_{enduit,sauge,bleu,ocre,plafond}_col.webp + nor, arm"""
import numpy as np,os
from PIL import Image
from scipy import ndimage as nd
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/ph/';O=P+'../pret/';L=lambda n:np.asarray(Image.open(P+n+'.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS),np.float32)/255
c=L('plastered_wall_diff').mean(2);c/=nd.gaussian_filter(c,90,mode='wrap')
def nz(s,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(c.shape),s,mode='wrap');return b/b.std()
pa=.6*nz(60,1)+.4*nz(18,2);us=np.clip((.7*nz(9,3)+.5*nz(30,4)-1.35)*1.6,0,1)[...,None]
for n,t,f in(('enduit',(.735,.695,.61),.045),('sauge',(.47,.535,.445),.05),('bleu',(.44,.515,.55),.05),('ocre',(.70,.56,.38),.05),('plafond',(.80,.785,.74),.02)):
    t=np.array(t);a=t*(.45+.55*c[...,None])*(1+f*pa[...,None]);a=a*(1-us*.5*(n!='plafond'))+np.array([.66,.63,.57])*us*.5*(n!='plafond');Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(O+'im_%s_col.webp'%n,quality=86,method=5)
a=L('plastered_wall_nor_gl')*2-1;a[...,:2]*=.7;a/=np.linalg.norm(a,axis=2,keepdims=True);Image.fromarray(((a*.5+.5)*255+.5).astype('u1')).save(O+'im_enduit_nor.webp',quality=86,method=5);a=L('plastered_wall_arm');a[...,2]=0;a[...,1]=np.clip(a[...,1]*.92,0,1);Image.fromarray((np.dstack([a,np.ones(c.shape)*.8])*255).astype('u1'),'RGBA').save(O+'im_enduit_arm.webp',quality=80);print([(f,os.path.getsize(O+f)//1024) for f in os.listdir(O) if any(k in f for k in('enduit','sauge','plafond'))])
