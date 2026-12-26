import sys
from lire import *
from scipy import ndimage as nd
import heapq
def analyse(H,verb=1):
    W=H<0; lab,n=nd.label(W,np.ones((3,3))); out=[]
    for i,sl in enumerate(nd.find_objects(lab),1):
        m=lab[sl]==i; r=np.argwhere(m); c=r.mean(0); out.append((m.sum(),round(c[1]+sl[1].start-448),round(c[0]+sl[0].start-448),H[sl][m].min().round(2)))
    print('eau (H<0):',n,'morceaux'); [print('  aire',a,'x',x,'z',z,'fond',f) for a,x,z,f in sorted(out,reverse=1)[:20]]
    # priority flood: depth of each closed basin (water may leave by the border)
    N=H.shape[0]; F=np.full((N,N),np.inf); q=[]; seen=np.zeros((N,N),bool)
    for i in range(N):
        for a,b in((i,0),(i,N-1),(0,i),(N-1,i)):
            if not seen[a,b]: seen[a,b]=1; F[a,b]=H[a,b]; heapq.heappush(q,(H[a,b],a,b))
    HL=H.tolist()
    while q:
        h,a,b=heapq.heappop(q)
        for da in(-1,0,1):
            for db in(-1,0,1):
                c,d=a+da,b+db
                if 0<=c<N and 0<=d<N and not seen[c,d]:
                    seen[c,d]=1; f=max(h,HL[c][d]); F[c,d]=f; heapq.heappush(q,(f,c,d))
    D=F-H; lab,n=nd.label(D>.05,np.ones((3,3))); L=[]
    for i,sl in enumerate(nd.find_objects(lab),1):
        m=lab[sl]==i; k=D[sl]*m; j=np.unravel_index(k.argmax(),k.shape); L.append((k.max(),m.sum(),j[1]+sl[1].start-448,j[0]+sl[0].start-448,H[sl][j],F[sl][j]))
    L.sort(reverse=1); print('cuvettes >5cm:',n,' >0.5 m:',sum(l[0]>.5 for l in L),' >1.5 m:',sum(l[0]>1.5 for l in L))
    for l in L[:45]: print('  prof %.2f aire %d  x %d z %d  fond %.2f  bord %.2f'%l)
    return F,D
if __name__=='__main__': F,D=analyse(H0()); np.save('/tmp/claude-0/s/676820219990/scratchpad/v191/eau/py/F.npy',F)
