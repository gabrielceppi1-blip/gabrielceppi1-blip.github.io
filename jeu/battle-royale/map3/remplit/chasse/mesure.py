"""mesure.py SORTIE : une fiche par objet pose (hors nature) de essai/ -> SORTIE.json
[modele,x,y,z,tour,ech, L,l,h, ecart mini, ecart 90 %, part en l'air, enfonce (part de h), mur (part du demi-corps, 1 = au bord, 0 = au coeur), objet du mur, sol nu, dessous]"""
import re,sys,time;from monde import *
t0=time.time();_t=open(E+'beton/donnees/lieu_bf.py',encoding='utf8').read();R_=1280;_N=N;exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0],{**globals(),'N':2561,'gzip':__import__('gzip')},_l:={});H,_=_l['lis_sol'](PR+'m2_sol.bin.gz',C)
NAT=re.compile(r'^(arbre|sapin|buisson|rocher|souche)')
@njit
def dessous(P,moi,T,K,c,L,tol):
    o=np.full(len(P),-1e9);w=np.full(len(P),-1,np.int32)
    for q in range(len(P)):
        x,y,z=P[q];i,j=int((x-O0)/G),int((y-O0)/G)
        if i<0 or j<0 or i>=N or j>=N: continue
        for u in range(c[i*N+j],c[i*N+j+1]):
            t=L[u]
            if K[t]==moi: continue
            ax,ay,az=T[t,0];bx,by,bz=T[t,1];cx,cy,cz=T[t,2];d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(d)<1e-9: continue
            l1=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d;l2=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d;l3=1-l1-l2
            if l1<-.01 or l2<-.01 or l3<-.01: continue
            h=l1*az+l2*bz+l3*cz
            if h<=z+tol and h>o[q]: o[q]=h;w[q]=K[t]
    return o,w
@njit
def rayons(A,B,moi,T,K,c,L,gros):
    """premier mur coupe par chaque segment A->B (a plat) : part du chemin, objet"""
    f=np.full(len(A),9.);w=np.full(len(A),-1,np.int32)
    for q in range(len(A)):
        ax,ay,az=A[q];dx,dy=B[q,0]-ax,B[q,1]-ay
        i0,i1=int((min(ax,B[q,0])-O0)/G),int((max(ax,B[q,0])-O0)/G);j0,j1=int((min(ay,B[q,1])-O0)/G),int((max(ay,B[q,1])-O0)/G)
        for i in range(max(i0,0),min(i1,N-1)+1):
            for j in range(max(j0,0),min(j1,N-1)+1):
                for u in range(c[i*N+j],c[i*N+j+1]):
                    t=L[u];k=K[t]
                    if k==moi or not gros[k]: continue
                    e1x,e1y,e1z=T[t,1,0]-T[t,0,0],T[t,1,1]-T[t,0,1],T[t,1,2]-T[t,0,2];e2x,e2y,e2z=T[t,2,0]-T[t,0,0],T[t,2,1]-T[t,0,1],T[t,2,2]-T[t,0,2]
                    nx,ny,nz=e1y*e2z-e1z*e2y,e1z*e2x-e1x*e2z,e1x*e2y-e1y*e2x;ln=math.sqrt(nx*nx+ny*ny+nz*nz)
                    if ln<1e-9 or abs(nz)>.6*ln: continue
                    d=nx*dx+ny*dy
                    if abs(d)<1e-9: continue
                    s=(nx*(T[t,0,0]-ax)+ny*(T[t,0,1]-ay)+nz*(T[t,0,2]-az))/d
                    if s<0 or s>1 or s>=f[q]: continue
                    px,py,pz=ax+dx*s-T[t,0,0],ay+dy*s-T[t,0,1],az-T[t,0,2]
                    d00=e1x*e1x+e1y*e1y+e1z*e1z;d01=e1x*e2x+e1y*e2y+e1z*e2z;d11=e2x*e2x+e2y*e2y+e2z*e2z;d20=px*e1x+py*e1y+pz*e1z;d21=px*e2x+py*e2y+pz*e2z;de=d00*d11-d01*d01
                    if de<1e-12: continue
                    v=(d11*d20-d01*d21)/de;u_=(d00*d21-d01*d20)/de
                    if v<-1e-3 or u_<-1e-3 or v+u_>1.001: continue
                    f[q]=s;w[q]=k
    return f,w
_F={}
def forme(n):
    """(points bas visibles, boite) du modele de pres"""
    if n not in _F:
        t=vis(n)[0]
        if not len(t): _F[n]=None;return
        a=[t.reshape(-1,3)];bb=(a[0].min(0),a[0].max(0));z0=a[0][:,2].min()
        for t_ in t[(t[...,2].min(1)<z0+.3)][:20000]:
            m=int(max(np.ptp(t_[:,0]),np.ptp(t_[:,1]))/.25)
            if m>1: m=min(m,40);i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;a.append(t_[0]+i[:,None]*(t_[1]-t_[0])+j[:,None]*(t_[2]-t_[0]))
        P=np.concatenate(a);P=P[np.argsort(P[:,2])];_,k=np.unique(np.round(P[:,:2]/.2).astype(int),axis=0,return_index=True);P=P[k];z=P[:,2].min();z=max(z,0.) if z>-.9 else z;P=P[P[:,2]<z+.12].copy()
        if len(P)>400: P=P[np.linspace(0,len(P)-1,400).astype(int)]
        m=(bb[0]+bb[1])[:2]/2;v=P[:,:2]-m;l=np.hypot(*v.T);P[:,:2]=m+v*(1-np.minimum(.18,l*.5)/np.maximum(l,1e-6))[:,None];_F[n]=(P,*bb)
    return _F[n]
def sol(x,y): return nd.map_coordinates(H,[R_-np.atleast_1d(y),np.atleast_1d(x)+R_],order=1)
PORTE=('chaussee','bordure','ballast','dalle','platelage','maconnerie','passerelle')
def complete(T,K,OB):
    """ce qu'on voit porter : routes et trottoirs poses, tables et meubles sans solide"""
    from voies_t import voies
    V,_=voies(PR,PORTE);T=[T,V];K=[K,np.full(len(V),len(OB),np.int32)];OB=OB+[('ROUTE',[0,0,0])];vu={n for n,_ in OB}
    for n,L in INST.items():
        if n in vu or NAT.match(n) or n not in KIT: continue
        t=vis(n)[0]
        if not len(t) or np.ptp(t[...,2])<.25: continue
        if len(t)>4000: t=t[np.argsort(-np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1))[:4000]]
        for q in L: OB.append((n,q));T.append(tourne(t,q).astype(np.float32));K.append(np.full(len(t),len(OB)-1,np.int32))
    return np.concatenate(T),np.concatenate(K),OB
from scipy import ndimage as nd
if __name__=='__main__':
    T,K,OB=complete(*fait());c,L=range_(T);print(len(T),'triangles',len(OB),'objets',round(time.time()-t0),'s',flush=True)
    rang={(n,id(q)):i for i,(n,q) in enumerate(OB)};GR={}
    def gros_(n):
        if n not in GR:
            if NAT.match(n) or n not in KIT: GR[n]=False
            else: t=col(n).reshape(-1,3);d=np.ptp(t,0) if len(t) else (0,0,0);GR[n]=bool(max(d[:2])>4 and d[2]>1.6)
        return GR[n]
    gros=np.array([gros_(n) for n,_ in OB]);O=[]
    for n,Q in INST.items():
        if NAT.match(n) or n not in KIT: continue
        F=forme(n)
        if F is None: continue
        P0,b0,b1=F
        for q in Q:
            s=q[4] if len(q)>4 and q[4] else 1;moi=rang.get((n,id(q)),-1);P=tourne(P0,q);hs=sol(P[:,0],P[:,1]);su,wu=dessous(P,moi,T,K,c,L,.35);e=P[:,2]-np.maximum(np.where(hs<P[:,2]+3,hs,-1e9),su);e=np.minimum(e,99)
            d=(b1-b0)*s;h=float(d[2]);m=(b0+b1)/2;ct=[];bt=[]
            if max(d[:2])<9 and h>.25:
                for fz in(.3,.65):
                    for a in range(8): u=np.array([math.cos(a*math.pi/4),math.sin(a*math.pi/4)]);r=min((b1-b0)[0]/2/max(abs(u[0]),1e-6),(b1-b0)[1]/2/max(abs(u[1]),1e-6));z=b0[2]+(b1-b0)[2]*fz;ct.append([m[0],m[1],z]);bt.append([m[0]+u[0]*r,m[1]+u[1]*r,z])
                f,w=rayons(tourne(np.array(ct),q),tourne(np.array(bt),q),moi,T,K,c,L,gros);k=int(f.argmin());mu=float(f[k]);qm=OB[w[k]][0] if w[k]>=0 else ''
            else: mu,qm=9.,''
            sb=float(np.median(P[:,2]));ds=wu[su>hs-.02];dq=OB[int(np.bincount(ds[ds>=0]).argmax())][0] if (ds>=0).any() else ''
            O.append([n,*[round(float(v),3) for v in q[:3]],q[3] if len(q)>3 else 0,s,*[round(float(v),2) for v in d],round(float(e.min()),3),round(float(np.quantile(e,.9)),3),round(float((e>.12).mean()),2),round(float(np.median(hs-P[:,2])/max(h,.01)),2),round(mu,2),qm,round(float(np.median(hs)),3),dq])
    json.dump(O,open(sys.argv[1]+'.json','w'));print(len(O),'objets mesures',round(time.time()-t0),'s')
