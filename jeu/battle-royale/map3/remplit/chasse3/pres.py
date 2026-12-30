"""pres.py modele x y z sortie.jpg : tire des rayons depuis 5 m de chaque cote du mur trouve, image 12 x 6 m : visible en couleur, solide invisible en rouge."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions')
from lire import *;from PIL import Image,ImageDraw;import zlib
L=[a.split(',') for a in sys.argv[2:]];R=.05;TU=[]
for m,x,y,z in L:
    c=np.array([float(x),float(y),float(z)]);T0=lambda n:KIT[n][1]['assets'][n].get('taille') or [-30,-30,0,30,30,60]
    v=[];s=[];mm=[]
    for n,I in INST.items():
        if n not in KIT: continue
        t=T0(n);r=math.hypot(max(abs(t[0]),abs(t[3])),max(abs(t[1]),abs(t[4])))
        for q in I:
            if math.hypot(q[0]-c[0],q[1]-c[1])<r*(q[4] if len(q)>4 and q[4] else 1)+9:
                a,M=vis(n);a=tourne(a,q);k=(abs(a-c).min(1)<[9,9,5]).all(1);v.append(a[k]);mm+=list(M[k])
                if n==m: b=tourne(col(n),q);s.append(b[(abs(b-c).min(1)<[9,9,5]).all(1)]);
    v=np.concatenate(v);s=np.concatenate(s);mm=np.array(mm);
    # la normale du mur invisible le plus proche
    nn=np.cross(s[:,1]-s[:,0],s[:,2]-s[:,0]);l=np.linalg.norm(nn,axis=1)+1e-9;nn/=l[:,None];h=(abs(nn[:,2])<.3)&(l>.3);j=np.argmin(np.where(h,np.min(np.linalg.norm(s-c,axis=2),axis=1),1e9));g=nn[j];im=[]
    for sg in(1,-1):
        d=np.array([-g[0]*sg,-g[1]*sg,0]);d/=np.linalg.norm(d);u=np.array([d[1],-d[0],0]);W,H=240,120
        def proj(t):
            p,i,_=seme(t,.035);e=(p-c)@d;a=((p-c)@u/R+W/2).astype(int);b=((p[:,2]-c[2]+1.6)/R).astype(int);k=(a>=0)&(a<W)&(b>=0)&(b<H)&(e>-3);a,b,e,i=a[k],b[k],e[k],i[k];r=np.argsort(-e);D=np.full((H,W),1e9);I=np.full((H,W),-1);D[b[r],a[r]]=e[r];I[b[r],a[r]]=i[r];return D,I
        D,I=proj(v);S,_=proj(s);nv=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);nv/=np.linalg.norm(nv,axis=1)[:,None]+1e-9;C=np.array([[ (zlib.crc32(w.encode())>>b&127)+90 for b in(0,8,16)] for w in mm]);A=np.zeros((H,W,3),np.uint8)+25;k=I>=0;A[k]=(C[I[k]]*(.5+.5*abs(nv[I[k]]@np.array([.3,.6,.74])))[:,None]);r=(S<D-.4)&(S<1e8);A[r]=A[r]*.45+np.array([255,0,0])*.55;im.append(A[::-1])
    i=Image.fromarray(np.concatenate(im,1));ImageDraw.Draw(i).text((3,2),f'{m} {x} {y} {z}',fill='white');TU.append(i)
w=2;h=(len(TU)+1)//2;O=Image.new('RGB',(w*484,h*124));[O.paste(t,(i%2*484,i//2*124)) for i,t in enumerate(TU)];O.save(sys.argv[1],quality=85)
