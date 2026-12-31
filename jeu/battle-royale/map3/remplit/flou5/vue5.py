"""vue5.py : trois modeles vus a environ 3 m (300 points d'ecran par metre), avant / apres : le calcul de FINIR et GRAIN (murs2.js) refait en numpy -> v5.png"""
import sys,os;AP='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/';MOI=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[MOI+'/../dessin4'];sys.argv=['x',AP,'/x']
from uv import *
from PIL import Image
ls=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
Q=np.asarray(Image.open('/home/user/gabrielceppi1-blip.github.io/fichiers/photos/objets/usure_b.webp').convert('RGB')).astype('f4')[...,0]/255;n=1024;US=np.stack([Q[:n,:n],Q[:n,n:],Q[n:,:n]],-1)
def bil(J,u,l=0):
    if l: J=np.asarray(J).reshape(J.shape[0]//(1<<l),1<<l,J.shape[1]//(1<<l),1<<l,3).mean((1,3))
    h,w=J.shape[:2];x,y=u[:,0]*w-.5,u[:,1]*h-.5;i,j=np.floor(x).astype(int),np.floor(y).astype(int);f,g=(x-i)[:,None],(y-j)[:,None];q=lambda a,b:J[b%h,a%w]
    return (q(i,j)*(1-f)+q(i+1,j)*f)*(1-g)+(q(i,j+1)*(1-f)+q(i+1,j+1)*f)*g
def vue(n_,cote,boite,ech,fin):
    f=AP+pq[n_][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r');x0,x1,z0,z1=boite;W,H=int((x1-x0)*ech),int((z1-z0)*ech);Z=np.full(W*H,1e9);C=np.full((W*H,3),.5);r=np.random.default_rng(1);mm=lambda t:t
    for k in j['assets'][n_]['parts']['near']:
        d=j['mats'].get(k['m']) or {}
        if not d.get('couleur') or not os.path.exists(AP+d['couleur']): continue
        J=lin(np.asarray(Image.open(AP+d['couleur']).convert('RGB'))/255.).astype('f4');sz=np.array(J.shape[1::-1]);I=rangs(B,k);t=place(B,k)[I];w=lire(B,k,'u')[I].astype(float);v=(t[...,0].max(1)>x0)&(t[...,0].min(1)<x1)&(t[...,2].max(1)>z0)&(t[...,2].min(1)<z1);t,w=t[v],w[v]
        if not len(t): continue
        nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ar=np.linalg.norm(nn,axis=1)/2;nn/=np.maximum(2*ar,1e-9)[:,None];o=w*sz;au=np.abs((o[:,1,0]-o[:,0,0])*(o[:,2,1]-o[:,0,1])-(o[:,2,0]-o[:,0,0])*(o[:,1,1]-o[:,0,1]))/2;pts=np.sqrt(au/np.maximum(ar,1e-9))
        for a0 in range(0,len(t),400):
            T_,U_=t[a0:a0+400],w[a0:a0+400];lo=np.minimum(np.ceil(ar[a0:a0+400]*ech*ech*4).astype(int)+3,4000000);i=np.repeat(np.arange(len(T_)),lo);a=r.random((len(i),2));q=a.sum(1)>1;a[q]=1-a[q];mel=lambda T:T[i,0]+(T[i,1]-T[i,0])*a[:,:1]+(T[i,2]-T[i,0])*a[:,1:];p=mel(T_);px,py=((p[:,0]-x0)*ech).astype(int),((z1-p[:,2])*ech).astype(int);s=py*W+px;ok=(px>=0)&(px<W)&(py>=0)&(py<H);dz=p[:,1]*cote;ok[ok]&=dz[ok]<Z[s[ok]]-1e-6
            if not ok.any(): continue
            p,s,dz,i,u=p[ok],s[ok],dz[ok],i[ok],mel(U_)[ok];o=np.argsort(-dz);g=np.full(W*H,-1);g[s[o]]=o;g=g[g>=0];p,s,dz,i,u=p[g],s[g],dz[g],i[g]+a0,u[g];N=nn[i]*np.where(nn[i][:,1:2]*cote>0,-1,1)
            if fin:   # memes nombres que FINIR ; repere du jeu : x, z, -y
                L=np.stack([p[:,0],p[:,2],-p[:,1]],-1);A=np.abs(np.stack([N[:,0],N[:,2],-N[:,1]],-1));y_=A[:,1]>np.maximum(A[:,0],A[:,2]);x_=~y_&(A[:,0]>A[:,2]);w2=np.where(y_[:,None],L[:,[0,2]],np.where(x_[:,None],L[:,[2,1]],L[:,[0,1]]))
                l1=max(0,int(round(np.log2(1341/ech))));l2=max(0,int(round(np.log2(7885/ech))));dd=bil(US,w2*1.31,l1)-.5;e=bil(US,w2*7.7+.21,l2)-.5;G=dd*[1,1,.45]+e*[.8,.8,.9];kf=(1-ls(100,220,pts[i]))[:,None]
                uu=u+(dd[:,:2]*1.4+e[:,:2])*1.5/sz;n0,fl=bil(J,uu),bil(J,uu,2);c=bil(J,u)*(1-kf)+np.clip(n0+(n0-fl)*.8,n0*.55,n0*1.5+.01)*(1+(dd[:,2:]*.9+e[:,2:]*.35)*(1-ls(18,42,pts[i]))[:,None])*kf;c=c*(1+np.clip(G[:,2:],-.6,.6)*.55*kf);T1=np.where(y_[:,None],[1,0,0],np.where(x_[:,None],[0,-1,0],[1,0,0]));B1=np.where(y_[:,None],[0,-1,0],[0,0,1]);N=N+(T1*G[:,:1]+B1*G[:,1:2])*.35*kf;N/=np.linalg.norm(N,axis=1)[:,None]
            else: c=bil(J,u)
            so=np.array([.45,-cote*.6,.66]);so/=np.linalg.norm(so);C[s]=c*d_t(d)*(.42+.95*np.clip(N@so,0,1))[:,None];Z[s]=dz
    C=C.clip(0,1);C=np.where(C<=.0031308,C*12.92,1.055*C**(1/2.4)-.055);im=Image.fromarray((C.reshape(H,W,3)*255).astype('u1'));return im if cote>0 else im.transpose(0)
d_t=lambda d:np.array(d.get('teinte',[1,1,1]))
pq=json.load(open(AP+'m2_paquets.json'));O=[]
for n_,c,b,e in eval(open(MOI+'/vues.txt').read()): O.append([vue(n_,c,b,e,f) for f in(0,1)])
w=max(a.width+b.width+8 for a,b in O);G=Image.new('RGB',(w,sum(a.height+6 for a,_ in O)),'white');y=0
for a,b in O: G.paste(a,(0,y));G.paste(b,(a.width+8,y));y+=a.height+6
G.save(MOI+'/v5.png');print(G.size)
