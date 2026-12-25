"""Rooms, doorways, stairs and passages of one floor; where a chest can stand with its back to a wall."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from piece import *
Q=2;PQ=P_*Q  # maps of passages: 4 cm
red=lambda M:np.maximum.reduceat(np.maximum.reduceat(M,np.arange(0,M.shape[0],Q),0),np.arange(0,M.shape[1],Q),1)
class Salle(Etage):
    def __init__(s,k,z,points,**o):
        super().__init__(k,z,**o);s.F=s.sol();b=s.O[.4]|s.O[.55]|s.O[.7]|s.O[.9]|s.O[1.1]|s.O[1.35]|s.O[1.6]
        s.obst=red(b);s.plat=red(np.abs(s.F-z)>.10)==0;s.pied=red((s.F<z-.5))==0  # flat ground, ground at all
        s.D=nd.distance_transform_edt(~s.obst)*PQ
        s.pas=(s.D>=.26)&s.pied
        # what can be reached from the places of loot of this floor
        L,n=nd.label(s.pas);s.at=lambda x,y:(int(round((y-s.y0)/PQ)),int(round((x-s.x0)/PQ)));V=set()
        for p in points:
            j,i=s.at(*p[:2]);w=L[max(0,j-4):j+5,max(0,i-4):i+5];V|=set(w[w>0].tolist())
        s.va=np.isin(L,list(V)) if V else np.zeros_like(s.pas)
        # doorways: narrow places between two rooms, seen at 2.1 m where the furniture is no longer in the way
        w=red(s.trace(tranche(s.T,z+1.95)));s.mur=w;d=nd.distance_transform_edt(~w)*PQ;s.Dm=d;ok=s.va
        R,n=nd.label((d>.66)&nd.binary_dilation(ok,iterations=3));s.pieces=R;s.seuils=[]
        G=R.copy();zone=nd.binary_dilation(ok,iterations=4)&~w
        for _ in range(int(2.2/PQ)):
            m=nd.maximum_filter(G,footprint=[[0,1,0],[1,1,1],[0,1,0]]);G2=np.where((G==0)&zone,m,G)
            if (G2==G).all():break
            G=G2
        a=np.zeros_like(w)
        for ax in(0,1):
            u,v=np.take(G,range(1,G.shape[ax]),ax),np.take(G,range(0,G.shape[ax]-1),ax);t=(u>0)&(v>0)&(u!=v)
            if ax==0:a[1:]|=t
            else:a[:,1:]|=t
        a&=d<.72;N,n=nd.label(nd.binary_dilation(a,iterations=2))
        for q in nd.find_objects(N) if n else []:s.seuils.append((s.x0+(q[1].start+q[1].stop)/2*PQ,s.y0+(q[0].start+q[0].stop)/2*PQ))
        at=modeles()[k][0]
        for b_ in at.get('battants') or []:
            if abs(b_['z']-z)<.9:s.seuils.append(tuple(b_['d']))
        # stairs: ground reached from here that climbs or goes down
        s.pente=s.va&~s.plat;s.esc=[]
        N,n=nd.label(s.pente)
        for i,q in enumerate(nd.find_objects(N) if n else []):
            m=N[q]==i+1
            if m.sum()*PQ*PQ<.12:continue
            t=nd.binary_dilation(N==i+1,iterations=2)&s.va&s.plat;T,c=nd.label(t)
            for y,x in nd.center_of_mass(t,T,range(1,c+1)) if c else []:s.esc.append((s.x0+x*PQ,s.y0+y*PQ))
    def liens(s,D,termes,seuils=(.49,.44,.39,.34,.28)):
        """For each pair of doorways/stairs, the widest passage between them (radius), among the thresholds."""
        n=len(termes);W=np.zeros((n,n))
        for r in seuils:
            L,_=nd.label((D>=r)&s.pied);T=[]
            for x,y in termes:
                j,i=s.at(x,y);k=int(.45/PQ);w=L[max(0,j-k):j+k+1,max(0,i-k):i+k+1];T.append(set(w[w>0].tolist()))
            for a in range(n):
                for b in range(a):
                    if not W[a,b] and T[a]&T[b]:W[a,b]=W[b,a]=r
        return W
if __name__=='__main__':
    import time;k=sys.argv[1];bu=json.load(open(D+'butin_2.json'))[k];zs=sorted({round(q[2],1) for q in bu if len(q)<4 or not q[3]})
    for z in zs:
        pts=[q for q in bu if abs(q[2]-z)<.11];z0=float(np.median([q[2] for q in pts]))
        if len(pts)<3:continue
        t=time.time();s=Salle(k,z0,pts);te=s.seuils+s.esc;W=s.liens(s.D,te);print(k,z0,len(pts),'places, seuils',[(round(a,1),round(b,1)) for a,b in s.seuils],'escaliers',[(round(a,1),round(b,1)) for a,b in s.esc],round(time.time()-t,2),'s');print(W)
        im=np.zeros((*s.obst.shape,3),np.uint8)+30;im[s.pied]=(90,90,90);im[s.va]=(130,130,130);im[s.va&(s.D>=.49)]=(170,190,170);im[s.obst]=(255,140,60);im[s.mur]=(255,255,255);im[s.pente]=(90,90,220)
        for x,y in s.seuils:j,i=s.at(x,y);im[max(0,j-3):j+4,max(0,i-3):i+4]=(255,0,255)
        for x,y in s.esc:j,i=s.at(x,y);im[max(0,j-3):j+4,max(0,i-3):i+4]=(0,255,255)
        Image.fromarray(im[::-1]).resize((im.shape[1]*2,im.shape[0]*2),0).save(f'{S}v26/caisses/tmp/s_{z0:.1f}.png')
