"""sols_br.py <dossier pret> : les vrais sols de BRAISE-NOIRE (python3, shapely de vertige).
 1. dessine les formes (dalles de beton, rues, voie ferree) -> sols_br.npz (masques lus par lieu_br.refait) ; 2. refait le terrain ; 3. triangles des dalles et profil des rails -> dalles_br.npz (lus par bat_br.py).
 pose.py appelle rues(H, PR) pour poser l'asphalte dans m2_voies."""
import sys,os,json,math,numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path[:0]=[D+'donnees','/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees','/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pylib']
import shapely as sh
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,substring
import rues_vt as RV,plan_br as PB
W=PB.W;Z_DAL=.05
def rect(u,v,a,hu,hv): g=math.radians(a);c,s=math.cos(g),math.sin(g);return Polygon([(u+x*c-y*s,v+x*s+y*c) for x,y in((-hu,-hv),(hu,-hv),(hu,hv),(-hu,hv))])
bat=lambda n,mu=0,mv=0:(lambda b:rect(b[1],b[2],b[3],b[4]+mu,b[5]+mv))(next(b for b in PB.BAT if b[0].endswith('br_'+n)))
def rond(L,n=3):     # corners cut, so that a street bends
    for _ in range(n): L=[L[0]]+[q for a,b in zip(L,L[1:]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]+[L[-1]]
    return L
def formes():
    r=np.random.default_rng(3);AX=[rond(l) for l,_ in PB.RUES];rue=unary_union([LineString(a).buffer(w/2,cap_style=2) for a,(_,w) in zip(AX,PB.RUES)]);large=rue.buffer(.12)
    Q=dict(a=unary_union([bat('halle',5.2,5.8),bat('quai',4.5,7.5),rect(-64,6,0,24,9)]),b=unary_union([Polygon(PB.BACS[k]) for k in PB.BACS]).buffer(.5),c=unary_union([bat('tour',4.,4.),bat('pompes',4.,4.),rect(82,-42,-28,9,5)]),d=unary_union([bat('chaufferie',5.,5.),rect(-49,91,0,14,5.5),rect(-66,64,0,8,6)]),e=unary_union([bat('bureaux',6.,4.5),rect(-20,65,0,16,6)]),f=unary_union([rect(-33,-17,5,12,13)]))
    creux=unary_union([bat('halle',-1.2,-1.2),bat('bureaux',-1,-1),bat('chaufferie',-1,-1),bat('pompes',-.8,-.8),bat('tour',-.2,-.2)]+[Point(u,v).buffer(R-.4) for u,v,R,_ in PB.CUVES.values()]+[Point(20,60).buffer(11.3)]);casse=[];herbe=[]
    for q in [g for q in Q.values() for g in getattr(q,'geoms',[q])]:
        L=q.exterior.length
        for s in np.arange(1,L,2.3):    # broken edges
            if r.random()<.62: p=q.exterior.interpolate(s+r.uniform(-1,1));casse.append(rect(p.x,p.y,r.uniform(0,90),r.uniform(.35,1.5),r.uniform(.3,1.1)))
        x0,y0,x1,y1=q.bounds
        for _ in range(int(q.area/85)):      # holes where the grass comes up
            p=Point(r.uniform(x0,x1),r.uniform(y0,y1))
            if q.contains(p): h=Polygon([(p.x+math.cos(t)*l,p.y+math.sin(t)*l*.7) for t,l in zip(np.sort(r.uniform(0,6.283,7)),r.uniform(.4,1.7,7))]).buffer(.05);casse.append(h);herbe.append(h)
    casse=unary_union(casse);out={};vu=large
    for k,q in Q.items(): p=q.difference(unary_union([creux,casse,vu])).buffer(-.08,join_style=2).buffer(.08,join_style=2).simplify(.07);out[k]=unary_union([g for g in getattr(p,'geoms',[p]) if g.area>3]);vu=vu.union(q)
    return out,rue,AX,unary_union(herbe),LineString(PB.RAIL)
def masque(P,U,V): return sh.contains(P,sh.points(U,V)) if not P.is_empty else np.zeros(U.shape,bool)
def monde(P): return sh.transform(P,lambda q:np.stack(W(q[:,0],q[:,1]),1))
def rues(H,PR,ecrit=True):
    """asphalt laid over the ground, its edge melting in the earth"""
    _,rue,AX,_,_=formes();P=monde(rue);z=lambda x,y:RV.lit(H,x,y)+.018;F=RV.nappe('chaussee rue','sol_asphalte',P,z,None,P.boundary,1.3);ecrit and RV.ecrire(PR,PB.NOM,F,None);return F
if __name__=='__main__':
    import lieu_br as LB
    PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);DA,rue,AX,he,rail=formes();to=unary_union(list(DA.values()))
    np.savez_compressed(D+'donnees/sols_br.npz',dalle=masque(to,LB.U,LB.V),large=masque(to.buffer(1.5),LB.U,LB.V),rue=masque(rue.buffer(.3),LB.U,LB.V),herbe=masque(he,LB.U,LB.V),rail=masque(rail.buffer(2.6),LB.U,LB.V))
    LB.SOLS=np.load(D+'donnees/sols_br.npz');ZL=LB.refait(H,S,G);O={};t=0
    for k,P in DA.items():
        c=P.centroid;T=RV.tuiles(monde(P));x,y=T[...,0].ravel(),T[...,1].ravel();z=RV.lit(H,x,y)-ZL+Z_DAL;u,v=PB.L(x,y);O['T_'+k]=np.stack([u-c.x,v-c.y,z],1).reshape(-1,3,3);O['C_'+k]=np.array([c.x,c.y]);B=[]
        for g in getattr(P,'geoms',[P]):
            for l in(g.exterior,*g.interiors):
                q=np.array(sh.segmentize(LineString(l.coords),1.5).coords);x,y=W(q[:,0],q[:,1]);z=RV.lit(H,x,y)-ZL+Z_DAL;s=1 if l.is_ccw==(l is g.exterior) else -1;p=np.stack([q[:,0]-c.x,q[:,1]-c.y,z],1)[::1 if l.is_ccw==(l is g.exterior) else -1]
                B+=[(a,b) for a,b in zip(p,p[1:])]
        O['B_'+k]=np.array(B);t+=len(T);print('dalle',k,'%.0f m2'%P.area,len(T),'triangles, bords',len(B))
    n=int(rail.length);s=np.linspace(0,1,n+1);p=np.array([rail.interpolate(q,normalized=True).coords[0] for q in s]);x,y=W(p[:,0],p[:,1]);O['rail']=np.column_stack([p,RV.lit(H,x,y)-ZL]);print('rail',n,'m, z de %.2f a %.2f'%(O['rail'][:,2].min(),O['rail'][:,2].max()),'pente max %.3f'%np.abs(np.diff(O['rail'][:,2])).max())
    O['ZL']=ZL;np.savez_compressed(D+'donnees/dalles_br.npz',**O);print('rue %.0f m2'%rue.area,'dalles %.0f m2'%to.area,t,'triangles')
