"""controle_g4.py : 0 probleme attendu. Gabarit du train, marche a pied (vrais triangles solides + terrain), rien qui flotte, rien l'un dans l'autre."""
import sys,json,math,numpy as np;sys.path[:0]=['..','.']
from outil import *;from terrasses4 import *;import pose_gares4 as G,shapely as sh
X=Map('essai/pret','essai/data');X.H=np.load('essai/H.npy').astype(float);M=json.load(open('essai/mis.json'));P=M['P'];K=json.load(open('kit/pret/g4_kit.json'))['assets'];BI=open('kit/pret/g4_kit.bin','rb').read();PB={}
def pb(k,*a): PB.setdefault(k,[]).append(a)
def obb(n,x,y,a,e=0.): d=X.DI[n] if n!='gm_lampe' else [[-.2,-.2,0],[.2,.2,3.8]];q=np.array([(d[0][0]+e,d[0][1]+e),(d[1][0]-e,d[0][1]+e),(d[1][0]-e,d[1][1]-e),(d[0][0]+e,d[1][1]-e)]);c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return sh.Polygon(q@np.array([[c,s],[-s,c]])+(x,y))
R_=[(p,obb(p[0],p[1],p[2],p[4],.04),p[3]+X.DI[p[0]][0][2],p[3]+X.DI[p[0]][1][2]) for p in P]
# 1. gabarit : 1,95 m de l'axe, de rail + 0,40 a rail + 5,1 (loco 3,4 x 4,7)
VO=sh.LineString(V[:,:2]).buffer(1.9,cap_style='flat')
for p,o,z0,z1 in R_:
    if p[0] in('g4_tete_tunnel','g4_anneau','g4_planche'): continue
    if o.intersects(VO) and p[5]!='voie':
        zr=pt(mv(p[1:3])[0][0])[2]
        if z1>zr+.4 and z0<zr+5.1: pb('gabarit',p[0],round(o.intersection(VO).area,2))
T_=lambda n,p:(lambda t,c,s:np.stack([t[...,0]*c-t[...,1]*s+p[1],t[...,0]*s+t[...,1]*c+p[2],t[...,2]+p[3]],-1))(np.frombuffer(BI,'<f4',K[n]['col']['n']*9,K[n]['col']['p']).reshape(-1,3,3).astype(float),math.cos(math.radians(p[4])),math.sin(math.radians(p[4])))
for a,b in((780,938),(2140,2258)):
    t=np.concatenate([T_(p[0],p) for p in P if p[0] in('g4_tete_tunnel','g4_anneau') and a-3<mv(p[1:3])[0][0]<b+3]);c=t.mean(1);m,v=mv(t.reshape(-1,3)[:,:2]);zr=np.array([pt(w)[2] for w in m]);h=t.reshape(-1,3)[:,2]-zr;q=(h>.4)&(h<3.4);print('tunnel',a,'libre',round(2*float(np.abs(v[q]).min()),2),'m de large jusqu a 3,4 m ; cle a',round(float(h[(np.abs(v)<.3)&(h>4)].min()),2));np.abs(v[q]).min()<2.5 and pb('tunnel etroit',a)
# 2. marche a pied : pas de 10 cm, marche de 45 cm au plus, 1,75 m de haut, corps de 25 cm
TR=np.concatenate([T_(p[0],p) for p in P if p[0].startswith('g4_') and K[p[0]]['col']['n']]);BX=np.c_[TR.min(1),TR.max(1)]
def haut(t,x,y):
    """hauteurs des triangles a la verticale du point"""
    a,b,c=t[:,0],t[:,1],t[:,2];d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]);k=np.abs(d)>1e-6;a,b,c,d=a[k],b[k],c[k],d[k];u=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(y-c[:,1]))/d;v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/d;w=1-u-v;q=(u>-1e-3)&(v>-1e-3)&(w>-1e-3);return u[q]*a[q,2]+v[q]*b[q,2]+w[q]*c[q,2]
def marche(L,z):
    l=sh.LineString(L);x0,y0,x1,y1=l.bounds;t=TR[(BX[:,0]<x1+1)&(BX[:,3]>x0-1)&(BX[:,1]<y1+1)&(BX[:,4]>y0-1)]
    for s in np.arange(0,l.length,.1):
        x,y=l.interpolate(s).coords[0];h=haut(t,x,y);h=np.r_[h,X.sol(x,y)];z2=h[h<=z+.45].max(initial=-99)
        if z2<z-1.2: return 'chute',round(s,1),round(z-z2,1)
        z=z2;b_=h[(h>z+.45)&(h<z+1.75)]
        if len(b_): return 'mur ou plafond',round(s,1),round(float(b_.min()-z),2)
        q=t[(t[...,2].max(1)>z+.5)&(t[...,2].min(1)<z+1.6)];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
        if len(q):
            w=np.abs(((np.array([x,y,z+1.])-q[:,0])*n).sum(1));k=(np.abs(n[:,2])<.5)&(w<.22)
            for a,e in zip(q[k],n[k]):
                f=np.array([x,y,z+1.]);f=f-e*((f-a[0])@e);g=[np.cross(a[(i+1)%3]-a[i],f-a[i])@e for i in range(3)]
                if min(g)>=0 or max(g)<=0: return 'mur',round(s,1),round(z,1)
    return z
for g,(c,a,b,mb,v,dy,ra,rb) in GARES.items():
    L,t,zr=G.Pose(X).loc(g);p=next(q for q in P if q[0]=='g4_gare_'+v and math.dist(q[1:3],L(0,3.5))<1);yb=(np.array(p[1:3])-L(0,0))@(np.array(L(0,1))-L(0,0));W=G.LB[v];x0=-W/2;ET=G.ET[v];zq=zr+.9
    pe=next(q for q in P if q[0]=='g4_perron' and math.dist(q[1:3],L(0,3.5))<15);u=(np.array(pe[1:3])-L(0,0))@(np.array(L(1,0))-L(0,0));k=a if ra else b;s=-1 if k==a else 1;q=lambda m,y:pt(m,c*(2+y))[:2];ch=M['ch'].get(g)
    Rt={'dedans':([L(0,17.4),L(0,2.)],None,zq),'perron':([L(u,9.8),L(u,2.)],None,zq),'rampe':([q(k+s*13.6,1.6),q(k+s*6,1.4),q(k-s*2,1.1)],None,zq),'etage':([L(0,yb+3.6),L(-1.5,yb+3.4),L(x0+2.2,yb+.75),L(x0+.86,yb+.75),L(x0+.86,yb+6.5),L(x0+2.6,yb+6.4),L(x0+5,yb+3.6)],zq,zq+ET),'guichet':([L(0,yb+4.),L(W/2-5.,yb+5.96),L(W/2-3.,yb+5.96),L(W/2-3.,yb+4)],zq,zq)}
    if ch: Rt['chemin']=(ch[::-1],None,None)
    else: pb('sans chemin',g)
    for n,(l,z,fin) in Rt.items():
        r=marche(l,X.sol(*l[0])+.5 if z is None else z)
        if isinstance(r,tuple) or (fin is not None and abs(r-fin)>.1): pb('marche',g,n,r)
        zz=zq if n in('dedans','etage','guichet') else None;lb=sh.LineString(l).buffer(.28)
        for p,o,z0,z1 in R_:
            if p[0].startswith('g4_') or not o.intersects(lb): continue
            zi=max(r if not isinstance(r,tuple) else 0,0);h=(zq,zq+1.7) if n!='chemin' else (X.sol(p[1],p[2]),X.sol(p[1],p[2])+1.7)
            if n=='etage':
                bas=p[3]<zq+1;h=(zq,zq+1.7) if bas else (zq+ET,zq+ET+1.7)
                if not o.intersects(sh.LineString(l[:4] if bas else l[4:]).buffer(.28)): continue
            if z1>h[0]+.3 and z0<h[1]: pb('objet sur le passage',g,n,p[0])
# 3. rien ne flotte ; 4. rien l'un dans l'autre ; 5. rien dans un objet ou une route d'avant
QP=sh.union_all([o for p,o,*_ in R_ if p[0].startswith('g4_quai')]).buffer(.35);BA=[o for p,o,*_ in R_ if p[0].startswith('g4_gare')]
for p,o,z0,z1 in R_:
    if p[5]=='sol':
        h=[X.sol(*q)-z0 for q in list(o.exterior.coords)[:4]];(min(h)<-.45 or p[3]-X.sol(p[1],p[2])>.06) and pb('flotte',p[0],round(min(h),2),(round(p[1]),round(p[2])));X.route(p[1],p[2])[0]<.4 and pb('sur la route',p[0],(round(p[1]),round(p[2])))
    if p[5] in('quai','lampe') and not QP.contains(sh.Point(p[1:3])) and not math.dist(p[1:3],V[1700,:2])<60: pb('hors du quai',p[0])
    if p[5]=='piece' and not any(b.contains(o) for b in BA): pb('hors de la piece',p[0])
D=[r for r in R_ if r[0][5] in('sol','quai','piece','lampe') or r[0][0] in('g4_perron','g4_abri')];tr=sh.STRtree([r[1] for r in D])
for i,j in zip(*tr.query([r[1] for r in D],'intersects')):
    if i<j and min(D[i][3],D[j][3])-max(D[i][2],D[j][2])>.05 and D[i][1].intersection(D[j][1]).area>.02 and not ({D[i][0][0],D[j][0][0]}<={'g4_abri','gm_banc','dt_valise'}): pb('l un dans l autre',D[i][0][0],D[j][0][0],(round(D[i][0][1]),round(D[i][0][2])))
nous={(p[0],round(p[1],3),round(p[2],3)) for p in P};B=[];Bn=[]
for n,l in X.C['inst'].items():
    if n in X.DI and not n.startswith(('g4_','gm_quai','entrepot_gm','gm_voie')):
        for q in l:
            if q[2]>-100 and (n,q[0],q[1]) not in nous and abs(mv(q[:2])[1][0])>4 if len(l)<900 else q[2]>-100: B.append(obb(n,q[0],q[1],q[3] if len(q)>3 else 0,.1) if not n.startswith(('arbre','sapin')) else sh.Point(q[:2]).buffer(.5));Bn.append((n,q[2]))
tr=sh.STRtree(B)
for i,j in zip(*tr.query([r[1] for r in R_],'intersects')):
    p=R_[i][0]
    if p[5]!='herbe' and not p[0].startswith(('g4_tete','g4_anneau','g4_mur')) and Bn[j][1]+X.DI[Bn[j][0]][1][2]>R_[i][2]+.1 and Bn[j][1]<R_[i][3]-.1: pb('dans un objet d avant',p[0],Bn[j][0],(round(p[1]),round(p[2])))
print('PROBLEMES',sum(map(len,PB.values())));[print(' ',k,len(v),v[:7]) for k,v in PB.items()]
