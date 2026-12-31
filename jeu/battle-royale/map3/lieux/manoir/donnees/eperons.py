"""eperons.py : cherche les bouts de haie ou de mur, accroches a ce qui existe, qui coupent le plus de longues vues. -> eperons.json"""
import json,math,sys,numpy as np,plan_ml as P
from scipy import ndimage as nd
try: E=json.load(open(P.D+'donnees/eperons.json'))
except Exception: E=[]
if 'neuf' in sys.argv: E=[];P.HAIES=[h for h in P.HAIES if 1];
U,V=P.grille();z=P.dedans(P.ENCEINTE,U,V);eau=P.dedans(P.BASSIN,U,V)&(P.dpoly(U,V,P.BASSIN)<-1.6)&(np.hypot(U-62.5,V-4)>4.3)
ij=lambda p:(int(round((p[1]+84)/P.PAS)),int(round((p[0]+90)/P.PAS)))
import numba
@numba.njit
def rayons(o,lib,I,J,nd_,pas,portee):
    out=[(0,0,0,0)]
    for q in range(len(I)):
        for d in range(nd_):
            c,s=np.cos(2*np.pi*d/nd_),np.sin(2*np.pi*d/nd_);b=0
            for t in range(1,300):
                i=int(round(I[q]+s*t));j=int(round(J[q]+c*t))
                if i<0 or j<0 or i>=o.shape[0] or j>=o.shape[1] or o[i,j]: break
                if lib[i,j]: b=t
            if b*pas>=portee: out.append((I[q],J[q],d,b))
    return np.array(out[1:]) if len(out)>1 else np.zeros((0,4),np.int64)
RG=np.random.default_rng(4)
for tour in range(40):
    o=P.occupe(U,V);lib=~P.occupe(U,V,.3)&z&~eau;I,J=np.nonzero(lib&(np.indices(o.shape)[0]%2==0)&(np.indices(o.shape)[1]%2==0));R=rayons(o,lib,I,J,64,P.PAS,45.);places=len(set(map(tuple,R[:,:2].tolist())));part=places/len(I)
    if tour%4==0: print(tour,len(E),'%.3f'%part,len(R),flush=True)
    if part<.092: break
    # chaque place compte 1, partagee entre ses rayons
    k=R[:,0]*10000+R[:,1];_,inv,cnt=np.unique(k,return_inverse=True,return_counts=True);w=1/cnt[inv];th=2*np.pi*R[:,2]/64;x0,y0=R[:,1]*P.PAS-90,R[:,0]*P.PAS-84;dx,dy=np.cos(th),np.sin(th);T=R[:,3]*P.PAS
    dist=nd.distance_transform_edt(~(o|eau))*P.PAS;SEG=[('h',a,b) for a,b in P.HAIES]+[('m',a,b) for a,b in P.MURS+P.seg_enceinte()]
    for n in P.BAT: C=P.contour_b(n);SEG+=[('h' if n in('orangerie','lavoir') else 'm',a,b) for a,b in zip(C,C[1:]+C[:1])] if n!='gloriette' else []
    TR=[M for a in range(1) for M in ()];best=(0,)
    for kd,a,b in SEG:
        l=math.dist(a,b)
        if l<2.2: continue
        e=((b[0]-a[0])/l,(b[1]-a[1])/l)
        for s in np.linspace(.25,l-.25,max(2,int(l/1.6))):
            p=(a[0]+e[0]*s,a[1]+e[1]*s)
            for sg in(1,-1):
                for inc in(0,-.3,.3):
                    g=math.atan2(e[0]*sg,-e[1]*sg)+inc;d=(math.cos(g),math.sin(g))
                    for lo in(6.2,5.,3.8,2.8):
                        q=(p[0]+d[0]*lo,p[1]+d[1]*lo);m=[ij((p[0]+d[0]*f,p[1]+d[1]*f)) for f in(1.6,2.2,2.8,lo*.75,lo) if f<=lo]
                        if any(not(0<=i<o.shape[0] and 0<=j<o.shape[1]) or not z[i,j] or eau[i,j] for i,j in m): continue
                        if min(dist[i,j] for i,j in m[1:-1] or m[:1])<1.45 or dist[m[-1]]<2.0: continue
                        # coupe-t-il un rayon ?
                        det=dx*d[1]-dy*d[0];ok=abs(det)>.05;t=np.where(ok,((p[0]-x0)*d[1]-(p[1]-y0)*d[0])/np.where(ok,det,1),-1);r=np.where(ok,((p[0]-x0)*dy-(p[1]-y0)*dx)/np.where(ok,det,1),-1);v=(w*((t>3)&(t<T)&(T-np.minimum(T-t,t)<T-2)&(np.maximum(t,T-t)<T-4)&(r>0)&(r<lo))).sum()
                        if v/(lo+5)>best[0]: best=(v/(lo+5),kd,[round(c,2) for c in p],[round(c,2) for c in q])
                        break
    if len(best)<2: print('plus rien');break
    E.append(best[1:]);(P.HAIES if best[1]=='h' else P.MURS).append((tuple(best[2]),tuple(best[3])))
json.dump(E,open(P.D+'donnees/eperons.json','w'));print('eperons',len(E),'%.3f'%part)
