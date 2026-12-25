"""python3 passages.py [model…] : in each furnished house, the ways between doors, stairs and rooms that leave less than one metre, and the piece that is in the way."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
from multiprocessing import Pool
bu=json.load(open(D+'butin_2.json'))
def large(s):
    """Room to walk, the frames of the doors not counted: there only the furniture matters."""
    meu=s.obst&~nd.binary_dilation(s.mur,iterations=1);Df=nd.distance_transform_edt(~meu)*PQ if meu.any() else np.full(s.D.shape,9.);y,x=np.mgrid[0:s.D.shape[0],0:s.D.shape[1]];m=np.zeros(s.D.shape,bool)
    for a,b in s.seuils:j,i=s.at(a,b);m|=(y-j)**2+(x-i)**2<(.72/PQ)**2
    return np.where(m&~s.mur,np.maximum(s.D,np.minimum(Df,.6)),s.D)
def termes(s):
    """Doorways, stairs, and the widest point of each room."""
    T=[('porte',*q) for q in s.seuils]+[('escalier',*q) for q in s.esc];R=np.where(s.va,s.pieces,0)
    for i in range(1,int(s.pieces.max())+1):
        m=R==i
        if m.sum()*PQ*PQ>1.5:j=np.where(m,s.D,0).argmax();j,k=divmod(j,s.D.shape[1]);T.append(('pièce',s.x0+k*PQ,s.y0+j*PQ))
    return T
def etroits(s,D=None):
    D=large(s) if D is None else D;T=termes(s);out=[]
    if len(T)<2:return out,T
    # widest spanning: grow r down and note at which r each pair of parts joins
    par=list(range(len(T)));tr=lambda a:a if par[a]==a else tr(par[a])
    for r in(.49,.46,.43,.40,.37,.34,.31,.28,.255):
        L,_=nd.label((D>=r)&s.pied,np.ones((3,3)));I=[]
        for t in T:j,i=s.at(t[1],t[2]);k=int(.3/PQ);w=L[max(0,j-k):j+k+1,max(0,i-k):i+k+1];I.append(set(w[w>0].tolist()))
        for a in range(len(T)):
            for b in range(a):
                if tr(a)!=tr(b) and I[a]&I[b]:
                    if r<.48:out.append((r,a,b,sorted(I[a]&I[b])[0]))
                    par[tr(a)]=tr(b)
    return out,T
def un(k):
    a=modeles()[k][0];O=[]
    if not a.get('garni') or not len(col(k)):return k,O
    try:
        for z,pts in etages(k,bu=bu):
            s=Salle(k,z,pts);D=large(s);E,T=etroits(s,D)
            for r,i,j,l in E:
                # where it is narrow: the cells of the way at this width that are lost one step wider and part the two
                L,_=nd.label((D>=r)&s.pied,np.ones((3,3)));m=(L==l)&(D<r+.04);c=[]
                G=[it for it in a['garni']['l'] if abs(it[3]-z)<1.2]
                jj,ii=np.nonzero(m);best=None
                if len(jj):
                    A_=np.array(s.at(*T[i][1:]));B_=np.array(s.at(*T[j][1:]));d=np.hypot(jj-A_[0],ii-A_[1])+np.hypot(jj-B_[0],ii-B_[1]);q=d.argmin();x,y=s.x0+ii[q]*PQ,s.y0+jj[q]*PQ
                    for n,it in enumerate(a['garni']['l']):
                        b=meuble(it) if abs(it[3]-z)<1.2 else None
                        if not b or b[2]<z+.35:continue
                        P=np.array(b[0]);e=min(np.hypot(*(P[u]+(P[(u+1)%4]-P[u])*np.clip(np.dot([x,y]-P[u],P[(u+1)%4]-P[u])/np.dot(P[(u+1)%4]-P[u],P[(u+1)%4]-P[u]),0,1)-[x,y])) for u in range(4));c.append((round(float(e),2),n,it[0]))
                    c.sort();best=(round(x,2),round(y,2))
                O.append((round(z,2),round(2*r,2),T[i][0],T[j][0],best,c[:3]))
        return k,O
    except Exception as e:return k,repr(e)
if __name__=='__main__':
    L=sys.argv[1:] or [k for k in sorted(bu) if k in modeles() and modeles()[k][0].get('garni')]
    with Pool(3) as p:R=dict(p.imap_unordered(un,L,chunksize=2))
    n=sum(len(v) for v in R.values() if isinstance(v,list));print(len(R),'maisons meublées, passages de moins de 1 m :',n,'dans',sum(1 for v in R.values() if isinstance(v,list) and v),'maisons ; erreurs',[ (k,v) for k,v in R.items() if isinstance(v,str)][:4])
    json.dump(R,open(S+'v26/caisses/tmp/passages.json','w'))
    import collections;print(collections.Counter(q[1] for v in R.values() if isinstance(v,list) for q in v))
    for k in sorted(R)[:200]:
        if isinstance(R[k],list) and R[k]:print(k,R[k][:2])
