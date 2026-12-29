"""facades.py -> facades.json : bouts de facade PLATS (ni porte, ni fenetre, ni relief : vrais triangles visibles) pres d'une rue, ou l'on peut ouvrir un trou. [x,y,z,cap de la normale,batiment,large?]. A refaire si un batiment bouge."""
import sys;sys.path.insert(0,'..')
from outil import *
from numba import njit
SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];sys.argv=['f',S+'final/etat/pret','126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
@njit(cache=True)
def fond(T,n,m,p):
    """image de profondeur : T en (u,z,d), pixel p ; le plus proche gagne"""
    G=np.full((n,m),1e9)
    for t in range(len(T)):
        a,b,c=T[t,0],T[t,1],T[t,2];D=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(D)<1e-9: continue
        i0,i1=max(0,int(np.floor(min(a[0],b[0],c[0])/p))),min(n-1,int(max(a[0],b[0],c[0])/p));j0,j1=max(0,int(np.floor(min(a[1],b[1],c[1])/p))),min(m-1,int(max(a[1],b[1],c[1])/p))
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                x,y=(i+.5)*p,(j+.5)*p;v=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/D;w=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D
                if v<-1e-6 or w<-1e-6 or v+w>1.000001: continue
                d=a[2]+v*(b[2]-a[2])+w*(c[2]-a[2])
                if d<G[i,j]: G[i,j]=d
    return G
X=Map('avant/pret','avant/data');O=[];p=.15
NON=('gt_','_sol','metro','grille','clot','pont','quai','tunnel','rail','bunker','eolienne')
for n,l in X.C['inst'].items():
    if not n.startswith('entrepot') or n not in g['KIT'] or any(k in n for k in NON): continue
    l=[q for q in l if q[2]>-100]
    if not l: continue
    T=g['vis'](n);a,b=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0)
    if b[2]<3 or min(b[0]-a[0],b[1]-a[1])<4: continue
    for k,(nx,ny) in enumerate(((1,0),(0,1),(-1,0),(0,-1))):
        ux,uy=-ny,nx;U=T[...,0]*ux+T[...,1]*uy;u0,u1=U.min(),U.max();d=-(T[...,0]*nx+T[...,1]*ny);G=fond(np.stack([U-u0,T[...,2],d],-1),int((u1-u0)/p)+1,int(4.95/p),p)
        for w,h,gr in((3.7,2.95,0),(5.,4.8,1)):
            K,J=int(w/p),int(h/p)
            for i in range(0,len(G)-K,3):
                q=G[i:i+K,2:J]
                if q.max()>1e8 or q.max()-q.min()>.13: continue
                u=u0+(i+K/2)*p;D=float(q.min())
                for r in l:
                    e=(r[4] if len(r)>4 else 1) or 1
                    if e!=1: continue
                    x0,y0=u*ux-D*nx,u*uy-D*ny;t=math.radians(r[3]);c,s=math.cos(t),math.sin(t);x,y=x0*c-y0*s+r[0],x0*s+y0*c+r[1];N=math.radians(r[3])+math.atan2(ny,nx);fx,fy=x+math.cos(N),y+math.sin(N)
                    if math.hypot(x-JX,y-JY)>JR-15: continue
                    ro=X.route(x+6*math.cos(N),y+6*math.sin(N))[0]
                    if ro>26 or abs(X.sol(fx,fy)-r[2])>.35: continue
                    O.append([round(x,2),round(y,2),round(r[2],2),round(math.degrees(N)%360,1),n,gr,round(ro,1)])
json.dump(O,open('facades.json','w'));import collections;print(len(O),'places',sum(o[5] for o in O),'grandes');print(collections.Counter(o[4] for o in O).most_common(40))
