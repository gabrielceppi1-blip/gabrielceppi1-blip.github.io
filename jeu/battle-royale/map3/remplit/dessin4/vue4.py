"""vue4.py : modele vu de cote avec ses vraies images, avant (final/etat) et apres (essai)  -> v3.png"""
import sys;AV='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/';AP='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/dessin4/essai/pret/';sys.argv=['x',AP,'/x']
from uv import *
from PIL import Image
BA='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/vue/img/';_J={};M=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/data/m2_modeles.json'))['mats']
def img(q):
    if q not in _J: f=AP+q if os.path.exists(AP+q) else BA+q;_J[q]=lin(np.asarray(Image.open(f).convert('RGB'))/255.) if os.path.exists(f) else np.full((2,2,3),.4)
    return _J[q]
def vue(R_,n,cote,boite,ech):      # cote : +1 regarde vers +y, -1 vers -y ; boite x0,x1,z0,z1
    f=R_+json.load(open(R_+'m2_paquets.json'))[n][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r');x0,x1,z0,z1=boite;W,H=int((x1-x0)*ech),int((z1-z0)*ech);Z=np.full(W*H,1e9);C=np.full((W*H,3),.55);r=np.random.default_rng(1)
    for k in j['assets'][n]['parts'].get('near',[]):
        d=j['mats'].get(k['m']) or M.get(k['m']) or {};I=rangs(B,k);t=place(B,k)[I];w=lire(B,k,'u')[I].astype(float);v=(t[...,0].max(1)>x0)&(t[...,0].min(1)<x1)&(t[...,2].max(1)>z0)&(t[...,2].min(1)<z1);t,w=t[v],w[v]
        if not len(t): continue
        nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ar=np.linalg.norm(nn,axis=1)/2;i=np.repeat(np.arange(len(t)),np.ceil(ar*ech*ech*3).astype(int)+3)
        if len(i)>6e6: i=i[::len(i)//6000000+1]
        a=r.random((len(i),2));q=a.sum(1)>1;a[q]=1-a[q];mel=lambda T:T[i,0]+(T[i,1]-T[i,0])*a[:,:1]+(T[i,2]-T[i,0])*a[:,1:];p=mel(t);u=mel(w)%1;px,py=((p[:,0]-x0)*ech*1.).astype(int),((z1-p[:,2])*ech).astype(int);ok=(px>=0)&(px<W)&(py>=0)&(py<H);p,u,px,py,i=p[ok],u[ok],px[ok],py[ok],i[ok]
        J=img(d['couleur']) if d.get('couleur') else np.full((2,2,3),.4);h,l=J.shape[:2];c=J[(u[:,1]*h).astype(int)%h,(u[:,0]*l).astype(int)%l]*np.array(d.get('teinte',[1,1,1]));c=c*(.55+.45*np.abs((nn[i]/np.maximum(2*ar[i],1e-9)[:,None])@np.array([.35,.6*-cote,.72])).clip(0,1))[:,None]
        s=py*W+px;D_=p[:,1]*cote;o=np.argsort(-D_);s,D_,c=s[o],D_[o],c[o];g=np.full(W*H,-1);g[s]=np.arange(len(s));g_=g[g>=0];s_=np.where(g>=0)[0];q=D_[g_]<Z[s_]+(-1e-6);Z[s_[q]]=D_[g_[q]];C[s_[q]]=c[g_[q]]
    C=C.clip(0,1);C=np.where(C<=.0031308,C*12.92,1.055*C**(1/2.4)-.055)
    im=Image.fromarray((C.reshape(H,W,3)*255).astype('u1'));return im if cote>0 else im.transpose(0)
L=eval(open('vues.txt').read());O=[]
for n,c,b,e in L: O.append([vue(R_,n,c,b,e) for R_ in(AV,AP)])
w=max(a.width+b.width+8 for a,b in O);G=Image.new('RGB',(w,sum(a.height+6 for a,_ in O)),'white');y=0
for a,b in O: G.paste(a,(0,y));G.paste(b,(a.width+8,y));y+=a.height+6
G.save('v3.png');print(G.size)
