"""tole_vd.py : tole ondulee peinte, vert bouteille et creme, un peu rouillee -> pret/vd_tole_verte_col.webp, vd_tole_creme_col.webp (tirees de tf_tole)"""
import numpy as np;from PIL import Image;from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';a=np.asarray(Image.open(S+'vertige/essai/pret/tf_tole_col.webp').convert('RGB')).astype('f4');n=a.shape[0]
L=a.mean(2);s=(a[...,0]-a[...,2])/np.maximum(a.max(2),1);r=np.clip((s-.22)/.22,0,1);z=nd.gaussian_filter(np.random.default_rng(2).standard_normal((n,n)),n/26,mode='wrap');z/=z.std();r=r*np.clip(.15+z*.6,0,.8);r=nd.gaussian_filter(r,.8,mode='wrap')
g=L/np.median(L);g=1+(g-1)*.55;g=np.where(s>.22,np.clip(g,.86,1.08),g);t2=nd.gaussian_filter(np.random.default_rng(5).standard_normal((n,n)),n/60,mode='wrap');t2/=t2.std()
for nom,c in(('verte',(58,92,72)),('creme',(208,196,162))): o=np.array(c)[None,None]*g[...,None]*(1+.045*t2)[...,None];o=o*(1-r[...,None])+a*r[...,None];Image.fromarray(np.clip(o,0,255).astype('u1')).save(S+'aerodrome/pret/vd_tole_%s_col.webp'%nom,quality=88,method=5)
print('toles',n)
