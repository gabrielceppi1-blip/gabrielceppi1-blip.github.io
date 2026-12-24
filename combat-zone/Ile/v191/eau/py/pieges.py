import sys
from lire import *
from scipy import ndimage as nd
from collections import deque
def pieges(H,pente=1.32,hub=(24,-60+0),bord=434,verb=1):
    """cells from which a walker (slope <= pente, swims at -.46) never gets back to the middle of the map"""
    N=H.shape[0]; S=np.maximum(H,-1.05); B=np.arange(N)-448; ok=(abs(B)[:,None]<=bord)&(abs(B)[None]<=bord)
    R=np.zeros((N,N),bool); i,j=hub[1]+448,hub[0]+448; R[i,j]=1; q=deque([(i,j)]); SL=S.tolist(); O=ok.tolist(); T=R.tolist()
    nb=[(-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,-1,1.4142),(-1,1,1.4142),(1,-1,1.4142),(1,1,1.4142)]
    while q:
        a,b=q.popleft(); h=SL[a][b]
        for da,db,l in nb:   # c -> (a,b) is possible if climbing from c to a is gentle enough
            c,d=a+da,b+db
            if 0<=c<N and 0<=d<N and O[c][d] and not T[c][d] and h-SL[c][d]<=pente*l: T[c][d]=True; q.append((c,d))
    T=np.array(T); P=ok&~T; lab,n=nd.label(P,np.ones((3,3))); L=[]
    for k,sl in enumerate(nd.find_objects(lab),1):
        m=lab[sl]==k; r=np.argwhere(m).mean(0); L.append((int(m.sum()),round(r[1]+sl[1].start-448),round(r[0]+sl[0].start-448),H[sl][m].min().round(1),H[sl][m].max().round(1)))
    L.sort(reverse=1)
    if verb: print('pieges (on n en sort pas a pied): %d morceaux, %d m2'%(n,P.sum())); [print('  aire %d x %d z %d de %.1f a %.1f'%l) for l in L[:25]]
    return P,L
if __name__=='__main__':
    H=H0(); P,L=pieges(H,hub=(150,-84)); gy,gx=np.gradient(H); s=np.hypot(gx,gy); B=abs(np.arange(897)-448); ok=(B[:,None]<=434)&(B[None]<=434)
    print('pente > 1.32 dans la carte: %d m2'%((s>1.32)&ok).sum(), ' >2:',((s>2)&ok).sum())
    lab,n=nd.label((s>1.32)&ok,np.ones((3,3))); o=nd.find_objects(lab); L=[]
    for k,sl in enumerate(o,1):
        m=lab[sl]==k; r=np.argwhere(m).mean(0); L.append((int(m.sum()),round(r[1]+sl[1].start-448),round(r[0]+sl[0].start-448),H[sl][m].min().round(1),H[sl][m].max().round(1),s[sl][m].max().round(1)))
    L.sort(reverse=1); print(n,'pans raides'); [print('  aire %d x %d z %d de %.1f a %.1f pente max %.1f'%l) for l in L[:40]]
    c=np.clip((H+16)/160*255,0,255); c=np.stack([c]*3,-1); c[(s>1.32)]=[255,120,0]; c[(s>2.5)]=[255,0,0]; c[H<0]=[60,120,220]; c[P]=c[P]*.4+np.array([150,0,150]); Image.fromarray(c.astype(np.uint8)).save('../vues/pentes.png')
