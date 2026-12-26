"""bras.py : the cloth of the sleeves seen in the first person: a square of each skin's own picture (bras_<skin>.webp, 256 px)"""
import json,os,sys,numpy as np
from PIL import Image,ImageDraw
sys.argv=['x'];C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';O='/tmp/claude-0/s/676820219990/scratchpad/v25/objets/skins/'
src=open(O+'paquet_skins.py').read();src=src[src.index('import numpy as np'):src.index('def ecrit(')];exec(src)
CH={'braise2_h':'plastron_braise','braise2_f':'plastron_braise','croc_h':'chemise','croc_f':'pantalon','ermite_h':'chemise','ermite_f':'chemise'}
from scipy.ndimage import uniform_filter
sh=Image.new('RGB',(6*256,512))
for x,n in enumerate(CH):
    r=json.load(open(C+f'skins/{n}.json'));d=np.load(C+f'jeu/sortie/homme_{n}.npz');T,F=d['T'],d['F'];im=clair(Image.open(C+f'jeu/sortie/page_{n}.png'),n)
    for y,q in enumerate((CH[n],'chemise' if CH[n]!='chemise' else 'griffes' if 'croc' in n else 'robe')):
        p=[z for z in r['pieces'] if z['nom']==q][0]['place'];X0,Y0,t=int(p[0]*4096),int(p[1]*2048),p[2];uv=T[F]*[4096,2048]-[X0,Y0];k=((uv>=-1)&(uv<=t+1)).all((1,2));m=Image.new('L',(t,t));D=ImageDraw.Draw(m)
        for tri in uv[k]: D.polygon([tuple(v) for v in tri],fill=255)
        a=np.asarray(im.crop((X0,Y0,X0+t,Y0+t))).astype(float);c=np.asarray(m)>0;w=224 if t>=768 else 72;cov=uniform_filter(c.astype(float),w,mode='constant');s=a.max(2)-a.min(2);sc=uniform_filter(s,w)*1.0+np.sqrt(np.maximum(uniform_filter(a.mean(2)**2,w)-uniform_filter(a.mean(2),w)**2,0));h=w//2;sc=(-abs(uniform_filter(((a[...,2]>a[...,0]+4)).astype(float),w)-.5)*200+60 if n=='croc_f' else sc);sc[cov<cov[h:-h,h:-h].max()-(.10 if n=='croc_f' else .004)]=-1;sc[:h]=sc[-h:]=-1;sc[:,:h]=sc[:,-h:]=-1;i,j=np.unravel_index(sc.argmax(),sc.shape);z=im.crop((X0+j-h,Y0+i-h,X0+j+h,Y0+i+h)).resize((256,256),3);sh.paste(z,(256*x,256*y));z.save(O+f'log/bras_{n}_{y}.png');print(n,q,'%.2f'%cov[i,j],np.asarray(z).reshape(-1,3).mean(0).round())
    b=Image.open(O+f"log/bras_{n}_{0 if n[0] in 'bc' else 1}.png");b=b.crop((0,0,256,180)).resize((256,256),3) if n=='braise2_h' else b
    if n=='croc_f': # hers: the same torn cloth as his, brown, with teal scales
        a_=np.asarray(Image.open(O+'log/bras_croc_h_0.png').convert('RGB')).astype(float);y_=a_@[.3,.59,.11];m_=np.clip((a_[...,1]-a_[...,0]-6)/14,0,1)[...,None];b=Image.fromarray(np.clip(m_*y_[...,None]*[.55,1.25,1.12]+(1-m_)*y_[...,None]*[1.22,.98,.74],0,255).astype('u1'))
    b.save(O+f'data/bras_{n}.webp.tmp','WEBP',quality=88);os.replace(O+f'data/bras_{n}.webp.tmp',O+f'data/bras_{n}.webp')
sh.save(O+'vues/bras.png')
