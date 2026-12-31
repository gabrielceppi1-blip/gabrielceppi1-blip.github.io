"""toits.py : cherche les toits plats ou l'on va deja a pied (un point de bot dessus) avec la place d'un panneau pres du bord, face a une rue -> toits.json"""
import sys;A=sys.argv[:];sys.path[:0]=['..','.'];from outil import *;from PIL import Image,ImageDraw;from scipy.ndimage import distance_transform_edt as edt
SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];sys.argv=['f','avant/pret','126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
X=Map('avant/pret','avant/data');D=json.load(open('kit/dims_r3.json'))['r3_pub_t0'];BP=np.array([p[:3] for p in X.PL['bots']['points']]);K=4;R=[];vus=0
haut=BP[[p[2]-X.sol(p[0],p[1])>4.5 for p in BP]];print('points de bots en hauteur',len(haut));OB=np.array([(q[0],q[1],q[2],X.rayon(n)) for n,l in X.C['inst'].items() if not n.startswith(('entrepot','immeuble')) for q in l if q[2]>-100])
for n,l in [*X.C['inst'].items()]+[(b['n'],[(b['x'],b['y'],b.get('z',0),b['tour'])]) for b in X.C['bat']]:
    if n not in g['KIT'] or not n.startswith(('entrepot','immeuble')): continue
    for q in l:
        if q[2]<-100 or math.hypot(q[0]-JX,q[1]-JY)>JR-20: continue
        H=haut[np.hypot(haut[:,0]-q[0],haut[:,1]-q[1])<min(30,X.rayon(n))]
        if not len(H): continue
        t=g['tourne'](g['col'](n),q);no=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);pl=no[:,2]>.98*np.linalg.norm(no,axis=1)
        if not len(t): continue
        for z in sorted(set(np.round(H[:,2],1)))[-1:]:
            vus+=1;m=pl&(np.abs(t[:,:,2]-z)<.35).all(1);hh=H[np.abs(H[:,2]-z)<.35]
            if not m.any(): continue
            zz=float(np.median(t[m][:,:,2]));x0,y0=t[m][:,:,:2].reshape(-1,2).min(0)-1;x1,y1=t[m][:,:,:2].reshape(-1,2).max(0)+1;w,h=int((x1-x0)*K),int((y1-y0)*K);I=Image.new('1',(w,h));J=Image.new('1',(w,h))
            f=lambda T,i:[ImageDraw.Draw(i).polygon([((a-x0)*K,(b-y0)*K) for a,b in e[:,:2]],fill=1,outline=1) for e in T]
            f(t[m],I);f(t[(t[:,:,2].max(1)>zz+.15)&(t[:,:,2].min(1)<zz+4.4)],J);d=ImageDraw.Draw(J)
            for o in OB[(np.abs(OB[:,2]-zz)<3)&(np.hypot(OB[:,0]-q[0],OB[:,1]-q[1])<45)]: r=min(o[3],3)+.3;d.ellipse([(o[0]-r-x0)*K,(o[1]-r-y0)*K,(o[0]+r-x0)*K,(o[1]+r-y0)*K],fill=1)
            for p in hh: d.ellipse([(p[0]-.6-x0)*K,(p[1]-.6-y0)*K,(p[0]+.6-x0)*K,(p[1]+.6-y0)*K],fill=1)
            I,J=np.array(I),np.array(J);L=I&~J;bord=edt(I)/K;best=None
            for tour in [(q[3]+a)%360 for a in range(0,360,90)]:
                c,s_=math.cos(math.radians(tour)),math.sin(math.radians(tour));u,v=(e.ravel() for e in np.meshgrid(np.arange(D[0][0]-.2,D[1][0]+1.3,.25),np.arange(-.5,D[1][1]+.3,.25)))
                for y,x in np.argwhere(L)[::3]:
                    X_,Y_=x/K+x0,y/K+y0;i=((Y_+u*s_+v*c-y0)*K).astype(int);j=((X_+u*c-v*s_-x0)*K).astype(int)
                    if i.min()<0 or j.min()<0 or i.max()>=L.shape[0] or j.max()>=L.shape[1] or not L[i,j].all(): continue
                    de=(s_,-c);r=min((X.route(X_+de[0]*e,Y_+de[1]*e)[0]-0,e) for e in(8,16,24,32));k=bord[y,x]*1.+max(0,r[0])*.15
                    if best is None or k<best[0]: best=(k,X_,Y_,tour,bord[y,x],r[0])
            if best and best[4]<6: R.append((best[0],n,q[0],q[1],zz,*best[1:4],round(zz-X.sol(*best[1:3]),1)))
R.sort();O=[]
for k,n,bx,by,z,x,y,t,h in R:
    print(n,'toit a',h,'m',round(x),round(y),round(k,1))
    if len(O)<3 and h>4.5 and all(math.dist((x,y),o[1:3])>150 for o in O): O.append(['r3_pub_t%d'%(len(O)%2),round(x,2),round(y,2),round(z,3),round(t,1),n,bx,by])
json.dump(O,open('toits.json','w'));print('vus',vus,'gardes',O)
