"""Which triangles of the collision belong to which piece of furniture."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
LEGER=re.compile(r'^d_(lampe|plafonnier|lustre|lanterne|livres|tapis|cadre|bougeoir|vase|bol|horloge_mur|portemanteau|rideaux|mag)')
def capture(k,T=None):
    """owner of each triangle (-1: the house), quads of the pieces"""
    a=modeles()[k][0];T=col(k) if T is None else T;L=a['garni']['l'];own=np.full(len(T),-1);best=np.full(len(T),1e9);Qd=[]
    for n,it in enumerate(L):
        q=meuble(it);Qd.append(q)
        if not q or q[2]-q[1]<.12 or not len(T):continue
        P=np.array(q[0]);u=(P[1]-P[0]);lu=np.linalg.norm(u);v=P[3]-P[0];lv=np.linalg.norm(v)
        if lu<.02 or lv<.02:continue
        u/=lu;v/=lv;r=T[:,:,:2]-P[0];a_,b_=r@u,r@v;m=(a_>-.05).all(1)&(a_<lu+.05).all(1)&(b_>-.05).all(1)&(b_<lv+.05).all(1)&(T[:,:,2]>q[1]-.08).all(1)&(T[:,:,2]<q[2]+.12).all(1);ar=lu*lv;w=m&(ar<best);own[w]=n;best[w]=ar
    return own,Qd,T
if __name__=='__main__':
    import collections;c=collections.Counter();det=collections.Counter();R=[]
    for k,(a,f) in modeles().items():
        if not a.get('garni') or not (a.get('col') or {}).get('n'):continue
        own,Qd,T=capture(k);n=0;s=0
        for i,(it,q) in enumerate(zip(a['garni']['l'],Qd)):
            if q and q[2]-q[1]>.42 and not LEGER.match(it[0]) and it[3]<8 and max(math.dist(q[0][0],q[0][1]),math.dist(q[0][1],q[0][2]))>.3:
                n+=1;h=(own==i).sum();s+=h>0
                if not h:det[it[0]]+=1
        c[(a.get('plein'),'tout' if s==n else 'en partie' if s else 'rien')]+=1;R.append((k,a.get('plein'),n,s,int((own>=0).sum()),len(T)))
    print(c);print(det.most_common(30));print([r for r in R if r[3]<r[2]*.8][:40])
