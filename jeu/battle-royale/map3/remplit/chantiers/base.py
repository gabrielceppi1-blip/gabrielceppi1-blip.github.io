"""base.py : occupation de toute la map a 1 m (dur, vegetation, voie, eau) et recherche du meilleur rectangle libre"""
import sys;sys.path.insert(0,'..');sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/pylib')
from outil import *
from PIL import Image,ImageDraw
VEG=('arbre','sapin','buisson','rocher','souche','ca_buisson','fleur','herbe','dt_herbe','dt_feuilles','saule')
def coins(D,n,q,m=0):
    a,b=D[n][:2];g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);e=(q[4] if len(q)>4 else 1) or 1
    return [(q[0]+i*c-j*s,q[1]+i*s+j*c) for i,j in((a[0]*e-m,a[1]*e-m),(b[0]*e+m,a[1]*e-m),(b[0]*e+m,b[1]*e+m),(a[0]*e-m,b[1]*e+m))]
def occupe(X,neuf=True):
    L=[Image.new('L',(N,N),0) for _ in range(3)];d=[ImageDraw.Draw(i) for i in L];T=lambda P:[(x+R_,R_-y) for x,y in P]
    for n,l in X.C['inst'].items():
        if n not in X.DI and not n.startswith(VEG): continue
        for q in l:
            if q[2]<-100: continue
            if n.startswith(VEG) or n not in X.DI: x,y=T([q[:2]])[0];d[1].ellipse((x-1.2,y-1.2,x+1.2,y+1.2),fill=1)
            else: d[0].polygon(T(coins(X.DI,n,q)),fill=1,outline=1)
    for b in X.C['bat']:
        if b['n'] in X.DI: d[0].polygon(T(coins(X.DI,b['n'],(b['x'],b['y'],0,b['tour']))),fill=1,outline=1)
    for w in X.W: d[2].line(T([(p[0],-p[1]) for p in w['P']]),fill=1,width=int(round(w['l']+1.5)))
    o=[np.array(i)>0 for i in L];o.append((X.E>X.H+.02)|(X.H<.5));return o
def rect(X,O,cx,cy,R,L,l,caps,n=6,veg=.0,bord=1.5,pmax=.09):
    """rectangles L x l (m) sans rien de dur ni voie ni eau, classes par (pente, vegetation, distance) ; rend [(note,x,y,cap,veg,pente,bosse,dist voie)]"""
    dur=O[0]|O[2]|O[3];S_=lambda A:np.pad(A.astype('i4').cumsum(0).cumsum(1),((1,0),(1,0)));B=[]
    for cap in caps:
        c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));u=np.arange(-L/2-bord,L/2+bord+.1,1.);v=np.arange(-l/2-bord,l/2+bord+.1,1.);U,V=np.meshgrid(u,v);dx,dy=(U*c-V*s).ravel(),(U*s+V*c).ravel();A=np.c_[dx,dy,np.ones(len(dx))];Pi=np.linalg.pinv(A)
        for x in np.arange(cx-R,cx+R+.1,3.):
            for y in np.arange(cy-R,cy+R+.1,3.):
                if math.hypot(x-JX,y-JY)>JR-max(L,l)/2: continue
                j=np.rint(x+dx+R_).astype(int);i=np.rint(R_-y-dy).astype(int)
                if dur[i,j].any(): continue
                h=X.H[i,j];p=Pi@h;b=float(np.abs(A@p-h).max());g=math.hypot(p[0],p[1])
                if g>pmax or b>1.3: continue
                ve=float(O[1][i,j].mean());B.append((round(g*300+b*25+ve*60+math.hypot(x-cx,y-cy)*.25,1),round(x,1),round(y,1),cap,round(ve,2),round(g*100,1),round(b,2),round(X.route(x,y)[0],1),X.route(x,y)[2]))
    B.sort();G=[]
    for b in B:
        if all(math.hypot(b[1]-q[1],b[2]-q[2])>min(L,l)*.6 for q in G): G.append(b)
        if len(G)>=n: break
    return G
