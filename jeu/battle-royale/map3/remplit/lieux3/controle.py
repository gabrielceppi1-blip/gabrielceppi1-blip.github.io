"""controle.py : apres essai.sh. Relit la map posee et compte, parmi NOS objets : sur une voie ou dans l'eau, devant une porte, dans un mur, l'un dans l'autre ou dans un ancien, sur un coffre ; puis les passages : un joueur de 1,2 m de large atteint-il encore les memes points de bots, coffres et portes qu'avant ? et aucune poche fermee."""
import sys;sys.path[:0]=['..','.','/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/pylib']
from outil import *
from plan_lieux3 import LX
from pose_lieux3 import MOU,AIR,PLAT
from collections import Counter
import shapely as sh
from shapely.geometry import Polygon,Point
from scipy import ndimage as nd
from PIL import Image,ImageDraw
A=json.load(open('avant/pret/m2_carte.json'))['inst'];X=Map('essai/pret','essai/data');B=X.C['inst'];M=np.load('murs.npz');tot=Counter();AX=Map('avant/pret','avant/data')
assert all(B[n][:len(l)]==l for n,l in A.items()),'un ancien objet a bouge'
def boite(n,q,m=0):
    a,b=X.DI[n][:2];e=(q[4] if len(q)>4 else 1) or 1;g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);return Polygon([(q[0]+i*e*c-j*e*s,q[1]+i*e*s+j*e*c) for i,j in((a[0]-m,a[1]-m),(b[0]+m,a[1]-m),(b[0]+m,b[1]+m),(a[0]-m,b[1]+m))])
for m,(nom,(cx,cy,cap,R)) in enumerate(LX.items()):
    N,O=[],[];c0,s0=math.cos(math.radians(cap)),math.sin(math.radians(cap));loc=lambda x,y:((x-cx)*c0+(y-cy)*s0,-(x-cx)*s0+(y-cy)*c0);pb=[]
    for n,l in B.items():
        if n.startswith('entrepot') or n not in X.DI or n.startswith(MOU) or any(k in n for k in AIR): continue
        for i,q in enumerate(l):
            neuf=i>=len(A.get(n,[]))
            if q[2]<-100 or math.hypot(q[0]-cx,q[1]-cy)>R*1.45+(0 if neuf else 15) or not neuf and q[2]+X.DI[n][0][2]>X.sol(*q[:2])+2.2: continue
            (N if neuf else O).append((n,q,Point(q[:2]).buffer(.5) if n.startswith(('arbre','sapin')) else boite(n,q),i))
    P=[]      # portes : [x,y,dehors]
    for n,L in X.PL['portes_m'].items():
        for q in B.get(n,[])+[(b['x'],b['y'],0,b['tour']) for b in X.C['bat'] if b['n']==n]:
            if math.hypot(q[0]-cx,q[1]-cy)<R*1.45:
                g=math.radians(q[3]);r=lambda a,b:(q[0]+a*math.cos(g)-b*math.sin(g),q[1]+a*math.sin(g)+b*math.cos(g))
                for a,b,o,*_ in L: w={'n':(0,1),'s':(0,-1),'e':(1,0),'w':(-1,0)}[o];P.append((sh.LineString([r(a,b),r(a+w[0]*1.4,b+w[1]*1.4)]),r(a+w[0]*1.4,b+w[1]*1.4)))
    CO=[c[:2] for c in X.C['coffres']+X.PL['coffres_fixes']+X.PL['butin_m'].get(nom,{}).get('coffres',[]) if isinstance(c,(list,tuple)) and math.hypot(c[0]-cx,c[1]-cy)<R]
    TO=sh.STRtree([o[2] for o in O]);W=2*R*5
    def lire(I,x,y):
        u,v=loc(x,y);i,j=int((R-v)*5),int((u+R)*5);return bool(0<=i<W and 0<=j<W and I[i,j])
    for k,(n,q,p,i) in enumerate(N):
        G=[(x,y) for x,y in np.concatenate([np.linspace(p.exterior.coords[a],p.exterior.coords[a+1],8) for a in range(4)])]
        if any(X.route(*g)[0]<0 or X.eau(*g) for g in G): pb.append(('voie',n,q[:2]))
        if any(p.distance(d)<.6 for d,_ in P): pb.append(('porte',n,q[:2]))
        if any(lire(M['m%d'%m],*g) for g in G): pb.append(('mur',n,q[:2]))
        if any(p.distance(Point(c))<.9 for c in CO): pb.append(('coffre',n,q[:2]))
        z=min(X.sol(*g) for g in G)
        if q[2]+X.DI[n][0][2]>z+.5: pb.append(('flotte',n,q[:2]))
        for t in TO.query(p,'intersects'): pb.append(('dans '+O[t][0],n,q[:2]))
        for n2,q2,p2,_ in N[:k]:
            if p.intersection(p2).area>.12*min(p.area,p2.area): pb.append(('dans le notre '+n2,n,[round(v) for v in loc(*q[:2])]))
    def grille(L):
        I=Image.fromarray((M['m%d'%m]*255).astype('u1'));d=ImageDraw.Draw(I)
        for n,q,p,_ in L:
            if X.DI[n][1][2]>.42 and not n.startswith(PLAT): d.polygon([((u+R)*5,(R-v)*5) for u,v in(loc(*g) for g in p.exterior.coords)],fill=255)
        return nd.distance_transform_edt(np.array(I)==0)/5
    def voit(D,r):
        L,k=nd.label(D>r);t=np.bincount(L.ravel());t[0]=0;return L==t.argmax()
    D0,D1=grille(O),grille(O+N);V0,V1=voit(D0,.6),voit(D1,.6);E0,E1=(nd.distance_transform_edt(~V)/5 for V in(V0,V1))
    C=[('bot',p[0],p[1]) for p in X.PL['bots']['points'] if math.hypot(p[0]-cx,p[1]-cy)<R-2]+[('coffre',*c) for c in CO]+[('porte',*p[1]) for p in P];perdu=0
    for t,x,y in C:
        u,v=loc(x,y);i,j=int((R-v)*5),int((u+R)*5)
        if 0<=i<W and 0<=j<W and E0[i,j]<=1.2 and E1[i,j]>1.2: perdu+=1;pb.append((t+' isole','',[round(u),round(v)]))
    f=lambda D:((D>.35)&~voit(D,.35)&(nd.distance_transform_edt(~voit(D,.35))>0));po=max(0,int((f(D1).sum()-f(D0).sum())/25))
    r=min(R,50);Y,Z=np.mgrid[0:W,0:W];di=np.hypot(Y-W/2,Z-W/2)<r*5;ab=lambda L:np.array([loc(*q[:2]) for n,q,*_ in L if n.startswith(('arbre','sapin')) or X.DI[n][1][2]>=.9 and max(X.DI[n][1][0]-X.DI[n][0][0],X.DI[n][1][1]-X.DI[n][0][1])>=1.1]+[(j/5-R,R-i/5) for i,j in np.argwhere(M['m%d'%m][::4,::4])*4]);gr=np.array([(a,b) for a in range(-40,41,3) for b in range(-40,41,3) if a*a+b*b<1600]);ds=[(cKDTree(ab(L)).query(gr)[0]>10).mean()*100 for L in(O,O+N)]
    px,py=next((q[1],q[2]) for q in X.PL['noms'] if q[0]==nom);nb=lambda C_:sum(math.hypot(q[0]-px,q[1]-py)<70 for n,l in C_.items() if not n.startswith(('arbre','sapin','buisson','ca_buisson','rocher','souche','entrepot','dt_','bo_ble')) for q in l if q[2]>-100);nv=lambda C_:sum(math.hypot(q[0]-px,q[1]-py)<70 for l in C_.values() for q in l if q[2]>-100)
    tot.update(p[0].split(' ')[0] for p in pb);tot['poches m2']+=po
    print('%-17s neufs %3d | a 70 m du nom : tout %d -> %d, sans verdure ni murets %d -> %d | a plus de 10 m d un abri %d -> %d %% | poches +%d m2 | problemes %d'%(nom,len(N),nv(A),nv(B),nb(A),nb(B),*ds,po,len(pb)));[print('   ',*p) for p in pb[:7]]
print('TOTAL',sum(tot.values()),dict(tot))
