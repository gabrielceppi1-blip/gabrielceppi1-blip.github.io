"""signes_nets.py [K] : redessine la planche d'enseignes et d'affiches de VERTIGE K fois plus fine (memes places, memes dessins : rien d'autre a refaire). Ecrit pret/vt_signes_col.webp. Joueur, 28 dec. : affiches floues en ville."""
import re,sys,math,random,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter
K=int(sys.argv[1]) if len(sys.argv)>1 else 2;D='/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/'
_new,_tt,_ac=Image.new,ImageFont.truetype,Image.Image.alpha_composite
def KK(*a): return tuple(int(round(v*K)) for v in a)
class Img:
    def __getattr__(s,n): return getattr(Image,n)
    @staticmethod
    def new(m,t,c=0): return _new(m,KK(*t),c)
class Police:
    @staticmethod
    def truetype(p,s): f=_tt(p,max(1,int(round(s*K))));return f
def pts(q): return [tuple(v*K for v in p) if isinstance(p,(tuple,list,np.ndarray)) else p*K for p in q]
class Trait:
    def __init__(s,im): s.d=ImageDraw.Draw(im)
    def __getattr__(s,n):
        g=getattr(s.d,n)
        def h(xy,*a,**k):
            for w in('width','stroke_width'):
                if w in k: k[w]=max(1,int(round(k[w]*K)))
            return g(pts(xy),*a,**k)
        return h
    def text(s,xy,*a,**k):
        if 'stroke_width' in k: k['stroke_width']*=K
        s.d.text((xy[0]*K,xy[1]*K),*a,**k)
    def textbbox(s,xy,*a,**k): return [v/K for v in s.d.textbbox((xy[0]*K,xy[1]*K),*a,**k)]
class Dessin: Draw=Trait
def compose(self,im,dest=(0,0)): _ac(self,im,KK(*dest))
def monte(t):
    t=re.sub(r'\.resize\(\(([^()]+)\)',r'.resize(KK(\1)',t);t=t.replace('.crop((','.crop(KK(').replace('.paste(H,(0,0))','.paste(H,(0,0))').replace('.paste(B,(0,1024))','.paste(B,KK(0,1024))').replace('.alpha_composite(','._compose(')
    return t.replace('np.linspace(0,1.9,460)','np.linspace(0,1.9,460*K)').replace('np.full((460,460)','np.full((460*K,460*K)').replace("[(a*255).astype('u1')])),(612+i*204,756))","[(a*255).astype('u1')])).resize(KK(200,260),3),(612+i*204,756))")
Image.Image._compose=compose
g=dict(np=np,math=math,random=random,Image=Img(),ImageDraw=Dessin,ImageFont=Police,ImageFilter=ImageFilter,KK=KK,K=K,__name__='signes',D=D)
a=open(D+'donnees/matieres_vt.py',encoding='utf8').read();a=a[a.index('# ---- our signs'):a.index("A=np.asarray(I,'f4')/255;u=bruit(1024,6,420)")];a=a.replace('fill=(c3 if i%3==1 else (255,250,235))','fill=(c3 if i%3==1 else (60,90,70) if i in(2,5) else (255,250,235))');exec(monte(a),g);H=g['I']
def bruit(l,s): b=gaussian_filter(np.random.default_rng(s).standard_normal((1024,1024)).astype('f4'),l,mode='wrap');b-=b.min();b/=b.max();return np.asarray(Image.fromarray(b,'F').resize((1024*K,1024*K),3))
A=np.asarray(H,'f4')/255;u=np.clip((bruit(7,420)-.66)*5,0,.22)[...,None];C=A[...,:3]*(.92+.13*bruit(4,421))[...,None];A=np.dstack([C*(1-u)+np.array([.72,.70,.66],'f4')*u,A[...,3]]);H=Image.fromarray((np.clip(A,0,1)*255).astype('u1'));del A,C,u
b=open(D+'donnees/signes2_vt.py',encoding='utf8').read();b=b[b.index('I=Image.new('):b.index('I.save(f,')];b=b.replace("fill=b+(255,),width=26)","fill=b+(255,),width=26,joint='curve')").replace('MARCHE AUX FLEURS','MARCHÉ AUX FLEURS');g['H']=H;exec(monte(b),g);I=g['I']
print(I.size);f=D+'pret/vt_signes_col.webp';I.save(f,quality=88,method=4,exact=True);I.convert('RGB').resize((1024,2048),3).save(D+'signes_nets.jpg',quality=88);I.crop((0,int(511*K)+1024*K,1024*K,int(750*K)+1024*K)).convert('RGB').save(D+'affiches_nettes.jpg',quality=90)
import os;print(os.path.getsize(f)//1000,'Ko')
