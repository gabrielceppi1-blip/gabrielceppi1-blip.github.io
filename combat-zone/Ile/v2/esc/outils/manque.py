"""what one sees and the head goes through: visible pieces without collision met by the head of the places reached"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v2/esc/outils')
from coupe import *
from scipy.spatial import cKDTree
def semis(T,pas):
    """points spread on triangles, every pas metres"""
    P=[];I=[];e=np.linalg.norm(T[:,[1,2,0]]-T,axis=2).max(1);n=np.clip(np.ceil(e/pas),1,60).astype(int)
    for k in np.unique(n):
        j=np.where(n==k)[0];u,v=np.meshgrid(np.arange(k+1),np.arange(k+1));m=u+v<=k;u=(u[m]/k)[None,:,None];v=(v[m]/k)[None,:,None];t=T[j];q=t[:,0][:,None]*(1-u-v)+t[:,1][:,None]*u+t[:,2][:,None]*v;P.append(q.reshape(-1,3));I.append(np.repeat(j,q.shape[1]))
    return np.concatenate(P),np.concatenate(I)
def lieux(i,places=None):
    L=[]
    for f in([places] if places else[S+f'v2/esc/log/avant/places_{i}.json',S+f'v2/esc/log/places_{i}.json']):
        try: L+=[c[:4] for c in json.load(open(f))]
        except Exception: pass
    return np.unique(np.array(L,float),axis=0)
def cherche(i,places=None,src=None):
    J,b,T,B=lit(i,src);V,M=vue(i,src);C=lieux(i,places);lim=np.array(J['carte']['lim'])
    c=V.mean(1);k=(abs(c[:,0])<abs(lim[:,0]).max()+1)&(abs(c[:,1])<abs(lim[:,1]).max()+1)&~np.array([m.startswith(('verre','feuil')) for m in M]);V=V[k];M=M[k];p,_=semis(T,.10);A=cKDTree(p);q,I=semis(V,.10);h=np.where(C[:,3]>0,.95,1.62)
    K=cKDTree(C[:,:3]+np.stack([0*h,0*h,h],1));d,j=K.query(q,distance_upper_bound=.21);ok=np.isfinite(d);q=q[ok];I=I[ok];j=j[ok];d2,_=A.query(q);f=d2>.09;return V,M,C,q[f],I[f],j[f]
if __name__=='__main__':
    for i in sys.argv[1:]:
        V,M,C,q,I,j=cherche(i);R={}
        for x,t,c in zip(q,I,j): r=R.setdefault(M[t],[set(),[]]);r[0].add(int(c));r[1].append(x)
        print(i,'cases',len({int(c) for c in j}),'sur',len(C));
        for m,(s,x) in sorted(R.items(),key=lambda a:-len(a[1][0]))[:16]: x=np.array(x);u=C[sorted(s)];print('  %-22s %4d cases  z %.1f…%.1f  sol %.1f…%.1f  ex'%(m,len(s),x[:,2].min(),x[:,2].max(),u[:,2].min(),u[:,2].max()),' '.join('(%.1f %.1f %.1f)'%tuple(v[:3]) for v in u[::max(1,len(u)//4)][:4]))
