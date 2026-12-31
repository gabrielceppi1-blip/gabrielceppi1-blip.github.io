"""cuire.py <pret> <data> : murs.npz, par lieu et dans son repere : murs a hauteur d'homme et epaisseur des dalles (entrepot_*), 5 cases par metre. A refaire si un batiment d'un des six lieux bouge."""
import sys;sys.path.insert(0,'..');A=sys.argv[:]
from outil import *
from plan_lieux2 import LX
from PIL import Image,ImageDraw
SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];sys.argv=['f',A[1],'126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
X=Map(A[1],A[2]);O={}
for m,(nom,(cx,cy,cap,R)) in enumerate(LX.items()):
    k=5;w=2*R*k;c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));mu=Image.new('L',(w,w),0);ap=Image.new('F',(w,w),0);dm,da=ImageDraw.Draw(mu),ImageDraw.Draw(ap);B=[]
    for n,l in X.C['inst'].items():
        if not n.startswith('entrepot') or n not in g['KIT']: continue
        for q in l:
            if q[2]<-100 or math.hypot(q[0]-cx,q[1]-cy)>R*1.5+30: continue
            t=g['tourne'](g['col'](n),q);e=t.mean(1);z=X.H[np.clip(np.rint(R_-e[:,1]),0,2560).astype(int),np.clip(np.rint(e[:,0]+R_),0,2560).astype(int)];x,y=t[:,:,0]-cx,t[:,:,1]-cy;p=np.stack([(x*c+y*s+R)*k,(R+x*s-y*c)*k],-1)
            no=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);pl=np.abs(no[:,2])>.7*np.linalg.norm(no,axis=1)
            B+=[(h,b,f,[tuple(i) for i in v]) for h,b,f,v in zip(t[:,:,2].max(1)-z,t[:,:,2].min(1)-z,pl,p)]
    B.sort(key=lambda e:e[0])
    for h,b,f,p in B:
        if f and -.1<h<.45: da.polygon(p,fill=float(max(0,(h+b)/2)))
        elif h>=.35 and b<=2.3: dm.polygon(p,fill=255);dm.line(p+p[:1],fill=255)
    O['m%d'%m]=np.array(mu)>0;O['a%d'%m]=np.array(ap,'f2');print(nom,'murs',int(O['m%d'%m].sum()/25),'m2, dalles',int((O['a%d'%m]>0).sum()/25),'m2, epaisseur',np.round(np.percentile(O['a%d'%m][O['a%d'%m]>0],[5,50,95]),2) if (O['a%d'%m]>0).any() else '')
np.savez_compressed('murs.npz',**O)
D=X.PL['portes_m'];print([n for n in D if n.startswith('entrepot')][:60])
for n in('ba_etal_fruit','ba_etal_pain','ba_etal_fleur','ba_etal_broc','gf_camion_pizza','gf_popcorn'): print(n,[[round(v) for v in q[:4]] for q in X.C['inst'][n]])
V=g['vis']
for n in('ba_etal_pain','gf_camion_pizza','cl_chaise','gf_popcorn','fs_canon','ca_etabli'):
    v=V(n).reshape(-1,3);h=v[:,2].max();r=v[(v[:,2]>.55*h)&(v[:,2]<.99*h)];b=v[(v[:,2]<.45*h)];print(n,'haut y',np.round([r[:,1].min(),r[:,1].mean(),r[:,1].max()],2),'bas y',np.round([b[:,1].min(),b[:,1].mean(),b[:,1].max()],2),'haut x',np.round([r[:,0].min(),r[:,0].mean(),r[:,0].max()],2))
