"""sol_bf.py : dessus des dalles : la photo du beton du chantier, sans joints forces, avec de la poussiere claire et chaude (contre le bleu du ciel a l'ombre)"""
import numpy as np
from PIL import Image
from scipy import ndimage as _nd
_p='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/pret/';_a=np.asarray(Image.open(_p+'bf_banche_col.webp').convert('RGB').resize((1024,1024))).astype(float)/255
_f=lambda s,g:(lambda b:(b-b.mean())/b.std())(_nd.gaussian_filter(np.random.default_rng(g).standard_normal((1024,1024)),s,mode='wrap'))
_d=np.clip(.42+.20*_f(60,1)+.12*_f(14,2),.08,.85)[...,None];_g=_a.mean(2,keepdims=True);_a=(_a*.55+_g*.45*np.array([1.06,1.,.90]));_a=_a*(1-_d)+np.array([.80,.69,.53])*(.90+.10*_f(1.2,3))[...,None]*_d;_a*=np.array([1.08,1.,.84])
Image.fromarray((np.clip(_a,0,1)*255).astype('u1')).save(_p+'bf_sol_col.webp',quality=74,method=5)
