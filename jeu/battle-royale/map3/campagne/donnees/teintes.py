"""teintes.py : couleurs des cabanons (peinture passee sur la vraie image) et panneau « a vendre » sans telephone -> pret/ca_*_col.webp"""
import json,numpy as np
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';rng=np.random.default_rng(6)
def lis(n): z=np.load(D+'mod/%s_img.npz'%n);return z['co'].astype(float)/255,json.load(open(D+'mod/%s.pos.json'%n))
def ecris(C,n,q=80): Image.fromarray((C.clip(0,1)*255).astype('u1')).save(D+'pret/ca_%s_col.webp'%n,quality=q,method=6)
def bruit(s,f):
    o=np.zeros((s,s));k=1.
    for i in range(5): n=f*2**i;o+=np.asarray(Image.fromarray(rng.random((n,n)).astype('f4')).resize((s,s),Image.BICUBIC))*k;k*=.6
    return (o-o.min())/np.ptp(o)
def peint(C,p,noms,rgb,use=.30):
    """old paint: the grain of the wood stays, the paint is gone here and there"""
    for n,(x,y,s) in p.items():
        if n not in noms: continue
        T=C[y:y+s,x:x+s];l=T.mean(2,keepdims=True);l=l/(l.mean()+1e-3);m=np.clip((bruit(s,8)-use)*6,0,1)[...,None]*.88;T[:]=T*(1-m)+np.array(rgb)*(.45+.55*l)*m
for nom,rgb,po in(('vert',(.33,.47,.36),(.86,.82,.70)),('rouge',(.58,.25,.19),(.86,.82,.70))):
    C,p=lis('cabanon4');peint(C,p,('dinding',),rgb);peint(C,p,('pintu','frame_jendela','frame_pintu','tiang_kayu'),po,.2);ecris(C,'cabanon4_'+nom)
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
for n,k in(('bh',(.60,.53,.46)),('bv',(.56,.50,.44)),('pou',(.58,.51,.45))): a=np.asarray(Image.open(S+'petits3/pret/pv_%s_col.webp'%n).convert('RGB').resize((512,512)),float)/255;g=a.mean(2,keepdims=True);ecris((a*.45+g*.55)*np.array(k)*1.12,n,78)
C,p=lis('abribus');y=(C[...,0]>.55)&(C[...,1]>.5)&(C[...,2]<.45)&(C[...,0]-C[...,2]>.25);l_,n_=nd.label(nd.binary_closing(y,iterations=6))      # the sample advertisement (« your image ») becomes a plain green board, the black pane a grey one
for i,q in enumerate(nd.find_objects(l_)):
    if (l_[q]==i+1).sum()>.006*l_.size: C[q]=np.array([.20,.33,.25])*(.85+.3*bruit(C.shape[0],12)[q][...,None]);print('panneau vert',[(s.start,s.stop) for s in q])
no=nd.binary_opening(C.max(2)<.12,iterations=5);C[no]=np.array([.27,.32,.30]);ecris(C,'abribus')
C,p=lis('vendre');ecris(np.stack([nd.gaussian_filter(C[...,k],3.2) for k in range(3)],-1),'vendre')      # telephone unreadable
C,p=lis('cabanon1');r,g,b=C[...,0],C[...,1],C[...,2];m=(np.clip((b-r-.02)*14,0,1))[...,None];l=C.mean(2,keepdims=True);print('bleu',round(float(m.mean()),2));l=l/(l[m[...,0]>.5].mean() if (m>.5).any() else 1);C=C*(1-m)+np.array([.70,.47,.24])*(.4+.6*l)*m;ecris(C,'cabanon1_ocre')
