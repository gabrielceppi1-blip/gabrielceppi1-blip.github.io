"""facade.py modele rang cote(s|n|e|w) sortie.jpg : la facade vue de face (par points) ; en rouge le solide qui passe devant sans rien de visible."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions')
from lire import *;from PIL import Image;import zlib
m,k,c,o=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4];T=KIT[m][1]['assets'][m]['taille'];t,M=vis(m);s=col(m)
ax,sg={'s':(1,1),'n':(1,-1),'e':(0,-1),'w':(0,1)}[c];h=1-ax;L=(T[3]-T[0],T[4]-T[1])[h];R=.05
def image(tr,mat):
    nn=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0]);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9;p,i,_=seme(tr,.03);d=p[:,ax]*sg
    x=((p[:,h]-T[h])/R).astype(int);z=((p[:,2]-T[2])/R).astype(int);W,H=int(L/R)+2,int((T[5]-T[2])/R)+2;g=(x>=0)&(x<W)&(z>=0)&(z<H);x,z,d,i=x[g],z[g],d[g],i[g];r=np.argsort(-d);D=np.full((H,W),1e9);I=np.full((H,W),-1);D[z[r],x[r]]=d[r];I[z[r],x[r]]=i[r];return D,I,nn
D,I,nn=image(t,M);Ds,_,_=image(s,None);col_={u:np.array([zlib.crc32(u.encode())>>q&127 for q in(0,8,16)])+90 for u in set(M)};A=np.zeros(D.shape+(3,),np.uint8)+30;g=I>=0
A[g]=(np.array([col_[u] for u in M])[I[g]]*(.55+.45*abs(nn[I[g]]@np.array([.3,.6,.74])))[:,None]).astype(np.uint8);r=(Ds<D-.35)&(Ds<1e8);A[r]=(A[r]*.4+np.array([255,0,0])*.6).astype(np.uint8)
A=A[::-1];A=A if (c in 'sw')==(c=='s') else A[:,::-1];Image.fromarray(A).save(o,quality=85);print(o,A.shape)
