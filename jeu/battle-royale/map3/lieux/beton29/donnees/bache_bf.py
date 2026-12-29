"""bache_bf.py : la bache bleue du chantier. Dans matieres_bf.py, ou seul : python3 bache_bf.py"""
import numpy as np
from PIL import Image
from scipy import ndimage as _nd
_O='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/pret/';_t=1024;_y,_x=np.mgrid[0:_t,0:_t]/_t;_r=np.random.default_rng(12)
_b=lambda sy,sx,g:(lambda a:(a-a.mean())/a.std())(_nd.gaussian_filter(np.random.default_rng(g).standard_normal((_t,_t)),(sy,sx),mode='wrap'))
_h=np.zeros((_t,_t))          # hauteur : plis verticaux inegaux, qui penchent un peu, puis petits froissements
for c,w,f,am,ph in((.09,.030,.020,1.,0),(.23,.018,.035,.6,2),(.36,.045,.025,1.2,4),(.55,.022,.03,.8,1),(.67,.035,.02,.9,3),(.86,.028,.03,1.1,5)):
    d=(_x-c-f*np.sin(_y*2*np.pi+ph)+.5)%1-.5;_h+=am*np.exp(-np.abs(d/w)**1.3)
_h+=.16*_b(40,7,1)+.10*_b(9,14,2)
_l=np.minimum(_y,1-_y);_our=np.exp(-((_l-.030)/.0035)**2);_h+=.5*_our
_gx=(np.roll(_h,-2,1)-np.roll(_h,2,1));_gy=(np.roll(_h,-2,0)-np.roll(_h,2,0));_om=np.clip(-_gx*1.6,-.30,.30)
_a=np.array([.17,.41,.66])*(1+_om+.05*np.clip(_h,-1,2))[...,None];_a*=(1+.05*np.sin(_x*_t*np.pi/3)*np.sin(_y*_t*np.pi/3))[...,None]
_po=np.clip(.10+.16*_b(60,25,3)+.55*np.clip((_y-.62)/.38,0,1)**2+.10*np.clip(_h,0,1),0,.62)[...,None];_a=_a*(1-_po)+np.array([.66,.58,.46])*_po          # poussiere claire, plus forte en bas
_a*=(1-.35*_our)[...,None];_a[_l<.022]*=.90
for k in range(6):
    for v in(.014,1-.014):
        d=np.hypot(_x-(k+.5)/6,_y-v)*2.4;_a=np.where((d<.030)[...,None],np.array([.70,.68,.62]),_a);_a=np.where((d<.014)[...,None],np.array([.10,.10,.10]),_a)
_n=np.dstack([-_gx*5.,_gy*5.,np.ones_like(_h)]);_n/=np.linalg.norm(_n,axis=2,keepdims=True);_s=lambda n,a,t,q:Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((t,t),Image.LANCZOS).save(_O+n,quality=q,method=5)
_s('bf_bache_col.webp',_a,1024,80);_s('bf_bache_nor.webp',_n*.5+.5,640,80);_s('bf_bache_arm.webp',np.dstack([np.clip(1-.25*np.abs(_om)*3,0,1),np.clip(.60+_po[...,0]*.5,0,1),_h*0]),512,70)
