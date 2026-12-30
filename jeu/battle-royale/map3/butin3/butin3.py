"""butin3.py <pret> <data> [i/n] [regex] : LES CAISSES ET LES ARMES A LEUR PLACE (ordre du joueur, 30 dec.). Remplace butin_lieux.py.
Batiment par batiment : on inonde ce qu'on atteint a pied depuis dehors (portes, escaliers, mezzanines, toits), puis on garde les places dos a un vrai mur, face libre.
1 a 3 caisses par batiment et par partie, tirees dans une reserve plus grande (jamais au meme endroit) : l'etage, la mezzanine et le fond d'abord ; tour : une en haut dedans, une sur le toit, une en bas, un sniper en haut.
Dehors : quelques-unes par lieu, dans une niche (dos ET cote contre un camion, un conteneur, un mur), loin des portes.
i/n : une part (ecrit part_i.json) ; sans part : assemble les parts dans data/m2_placements.json « butin_m »."""
import sys,os,json,math,time,re,glob,gzip
MOI=os.path.dirname(os.path.abspath(__file__))+'/';PR,DA=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def lieux(PL): return [(q['nom'],*q['centre'][:2],128) for q in PL['quartiers']]+[(q['nom'],*q['centre'][:2],70) for q in PL['petits']]
def assemble():
    PL=json.load(open(DA+'m2_placements.json'));L=lieux(PL);G=sum([json.load(open(f)) for f in sorted(glob.glob(MOI+'part_*.json'))],[]);
    CLOS=[(78,794),(81,796),(82,798),(117,818),(180,789),(359,-263),(360,-264),(362,-271),(-77,-435),(-125,-461),(-125,-463)];clos=lambda q:any(math.hypot(q[0]-x,q[1]-y)<2.2 for x,y in CLOS);n0=sum(len(g['c'])+len(g['a']) for g in G)      # endroits fermes trouves par chasse5 : murs creux, conteneurs pleins
    for g in G: g['c']=[q for q in g['c'] if not clos(q)];g['a']=[q for q in g['a'] if not clos(q)];g['n']=min(g['n'],len(g['c']));g['m']=min(g['m'],len(g['a']))
    print('places en lieu clos retirees',n0-sum(len(g['c'])+len(g['a']) for g in G));O={}
    vus={}      # deux modeles qui se couvrent (le fort, la centrale) : la meme piece ne compte qu'une fois
    for i,g in enumerate(G):
        k=lambda c:(int(c[0]//3),int(c[1]//3),int(c[2]//2.4));c=[c for c in g['c'] if vus.setdefault(k(c),i)==i];g['n']=min(g['n'],(len(c)+1)//2 if len(c)<len(g['c']) else len(c));g['c']=c
        a=[a for a in g['a'] if vus.setdefault((9,)+k(a),i)==i];g['m']=min(g['m'],len(a));g['a']=a
    for g in G:
        x,y=g['ou'];n=min(L,key=lambda q:math.hypot(q[1]-x,q[2]-y)/q[3]);k=g.get('lieu') or (n[0] if math.hypot(n[1]-x,n[2]-y)<n[3]*1.35 else 'CAMPAGNE');o=O.setdefault(k,dict(coffres=[],butin=[],groupes=[]))
        o['groupes'].append(dict(n=g['n'],c=list(range(len(o['coffres']),len(o['coffres'])+len(g['c']))),m=g['m'],a=list(range(len(o['butin']),len(o['butin'])+len(g['a'])))));o['coffres']+=g['c'];o['butin']+=g['a']
    for k,o in O.items(): o['max']=20 if any(k==q['nom'] for q in PL['quartiers']) else 6 if k!='CAMPAGNE' else 12      # par partie : le jeu tire les batiments qui en ont
    PL['butin_m']=O;PL['coffres_m']={k:v for k,v in PL.get('coffres_m',{}).items() if not k.startswith('entrepot_')}
    json.dump(PL,open(DA+'m2_placements.json','w'),ensure_ascii=False,separators=(',',':'))
    for g in G: assert g['n']<=(4 if g.get('lieu') else 3) and g['n']<=len(g['c']),g
    print('caisses par partie',sum(min(o['max'],sum(g['n'] for g in o['groupes'])) for o in O.values()),'dont dehors',sum(g['n'] for g in G if g.get('lieu')),'; places',sum(len(g['c']) for g in G),'; objets par partie',sum(g['m'] for g in G),'; batiments',sum(not g.get('lieu') for g in G),'; lieux',{k:sum(g['n'] for g in o['groupes']) for k,o in O.items()})
if len(sys.argv)<4: assemble();sys.exit()
os.environ.update(PRET=PR,DATA=DA,CARTE=PR);sys.path.insert(0,E_+'nuit/collisions')
from lire import *;from numba import njit
VOIR=os.environ.get('VOIR');i_,n_=map(int,sys.argv[3].split('/'));RX=re.compile(sys.argv[4]) if len(sys.argv)>4 else None
N,R_=2561,1280;exec('def lis_sol'+open(E_+'beton/donnees/lieu_bf.py',encoding='utf8').read().split('def lis_sol')[1].split('\ndef ')[0]);H,_=lis_sol(PR+'m2_sol.bin.gz',C)
from scipy import ndimage as nd
sol=lambda x,y:nd.map_coordinates(H,[1280-np.asarray(y,float),np.asarray(x,float)+1280],order=1)
G=.2;B_=1.
exec('@njit\n'+open(E_+'final/butin_lieux.py').read().split('@njit(cache=True)\n')[1])      # dtri : distance d'un point a un triangle
@njit
def bacs(T,ox,oy,nx,ny):
    c=np.zeros(nx*ny+1,np.int64);E=np.zeros((len(T),4),np.int64)
    BB=np.zeros((len(T),6))
    for t in range(len(T)):
        for k in range(3): BB[t,k]=min(T[t,0,k],T[t,1,k],T[t,2,k]);BB[t,k+3]=max(T[t,0,k],T[t,1,k],T[t,2,k])
        E[t]=(max(0,int((T[t,:,0].min()-ox)//1)),min(nx-1,int((T[t,:,0].max()-ox)//1)),max(0,int((T[t,:,1].min()-oy)//1)),min(ny-1,int((T[t,:,1].max()-oy)//1)))
        for i in range(E[t,0],E[t,1]+1):
            for j in range(E[t,2],E[t,3]+1): c[i*ny+j+1]+=1
    q=np.cumsum(c);d=q.copy();L=np.zeros(q[-1],np.int64)
    for t in range(len(T)):
        for i in range(E[t,0],E[t,1]+1):
            for j in range(E[t,2],E[t,3]+1): L[d[i*ny+j]]=t;d[i*ny+j]+=1
    return q,L,BB
@njit
def dist(Q,hz,T,q,L,BB,ox,oy,nx,ny,mx):      # plus petite distance d'un corps (hauteurs hz) aux triangles, mx au plus
    o=np.full(len(Q),mx)
    for k in range(len(Q)):
        x,y,z=Q[k,0],Q[k,1],Q[k,2]
        for i in range(max(0,int((x-mx-ox)//1)),min(nx-1,int((x+mx-ox)//1))+1):
            for j in range(max(0,int((y-mx-oy)//1)),min(ny-1,int((y+mx-oy)//1))+1):
                c=i*ny+j
                for u in range(q[c],q[c+1]):
                    w=L[u]
                    if BB[w,2]>z+hz[-1]+mx or BB[w,5]<z+hz[0]-mx or BB[w,0]>x+mx or BB[w,3]<x-mx or BB[w,1]>y+mx or BB[w,4]<y-mx: continue
                    t=T[w]
                    for h in hz:
                        if BB[w,2]>z+h+o[k] or BB[w,5]<z+h-o[k]: continue
                        d=dtri(x,y,z+h,t[0],t[1],t[2])
                        if d<o[k]: o[k]=d
    return o
@njit
def rayon(ox_,oy_,oz,dx,dy,dz,mx,T,q,L,BB,ox,oy,nx,ny):
    b=mx;x1,y1=ox_+dx*mx,oy_+dy*mx;z0,z1=min(oz,oz+dz*mx),max(oz,oz+dz*mx);xa,xb,ya,yb=min(ox_,x1),max(ox_,x1),min(oy_,y1),max(oy_,y1)
    for i in range(max(0,int((min(ox_,x1)-ox)//1)),min(nx-1,int((max(ox_,x1)-ox)//1))+1):
        for j in range(max(0,int((min(oy_,y1)-oy)//1)),min(ny-1,int((max(oy_,y1)-oy)//1))+1):
            c=i*ny+j
            for u in range(q[c],q[c+1]):
                w=L[u]
                if BB[w,2]>z1 or BB[w,5]<z0 or BB[w,0]>xb or BB[w,3]<xa or BB[w,1]>yb or BB[w,4]<ya: continue
                t=T[w];a=t[0];e1=t[1]-a;e2=t[2]-a;hx=dy*e2[2]-dz*e2[1];hy=dz*e2[0]-dx*e2[2];hz=dx*e2[1]-dy*e2[0];D=e1[0]*hx+e1[1]*hy+e1[2]*hz
                if abs(D)<1e-9: continue
                f=1/D;s0=ox_-a[0];s1=oy_-a[1];s2=oz-a[2];U=f*(s0*hx+s1*hy+s2*hz)
                if U<0 or U>1: continue
                k0=s1*e1[2]-s2*e1[1];k1=s2*e1[0]-s0*e1[2];k2=s0*e1[1]-s1*e1[0];V_=f*(dx*k0+dy*k1+dz*k2)
                if V_<0 or U+V_>1: continue
                K=f*(e2[0]*k0+e2[1]*k1+e2[2]*k2)
                if K>1e-3 and K<b: b=K
    return b
@njit
def etages(T,up,ox,oy,N,M,HS,ML):      # hauteurs de sol de chaque case, triees, une tous les 12 cm au plus
    Z=np.full((N,M,ML),np.nan);n=np.zeros((N,M),np.int64)
    for i in range(N):
        for j in range(M): Z[i,j,0]=HS[i,j];n[i,j]=1
    for t in up:
        a,b,c=T[t,0],T[t,1],T[t,2];D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9: continue
        for i in range(max(0,int((T[t,:,0].min()-ox)/G)),min(N-1,int((T[t,:,0].max()-ox)/G))+1):
            for j in range(max(0,int((T[t,:,1].min()-oy)/G)),min(M-1,int((T[t,:,1].max()-oy)/G))+1):
                x,y=ox+(i+.5)*G,oy+(j+.5)*G;u=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/D;v=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/D
                if u<-1e-6 or v<-1e-6 or u+v>1+1e-6: continue
                z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]);ok=True
                for k in range(n[i,j]):
                    if abs(Z[i,j,k]-z)<.12:
                        if z>Z[i,j,k]: Z[i,j,k]=z
                        ok=False;break
                if ok and n[i,j]<ML: Z[i,j,n[i,j]]=z;n[i,j]+=1
    return Z,n
@njit
def inonde(Z,n,libre,dep):
    N,M,ML=Z.shape;D=np.full((N,M,ML),-1.);P=np.zeros((N*M*ML,3),np.int64);a=b=0
    for i in range(N):
        for j in range(M):
            for k in range(n[i,j]):
                if dep[i,j,k] and libre[i,j,k]: D[i,j,k]=0;P[b]=(i,j,k);b+=1
    while a<b:
        i,j,k=P[a];a+=1
        for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
            u,v=i+di,j+dj
            if u<0 or v<0 or u>=N or v>=M: continue
            for w in range(n[u,v]):
                if libre[u,v,w] and D[u,v,w]<0 and -.75<Z[u,v,w]-Z[i,j,k]<.42: D[u,v,w]=D[i,j,k]+G;P[b]=(u,v,w);b+=1
    return D
@njit
def marche(C,Z,D,x0,y0,R):      # un escalier a moins de R : pas de caisse sur un palier
    o=np.zeros(len(C),np.bool_);w=int(R/G)
    for k in range(len(C)):
        a,b=int((C[k,0]-x0)/G),int((C[k,1]-y0)/G)
        for i in range(max(0,a-w),min(Z.shape[0],a+w+1)):
            for j in range(max(0,b-w),min(Z.shape[1],b+w+1)):
                for l in range(Z.shape[2]):
                    if D[i,j,l]>=0 and .09<abs(Z[i,j,l]-C[k,2])<.6: o[k]=True
    return o
@njit
def adosse(Q,DR,T,q,L,BB,ox,oy,nx,ny):
    """pour chaque place et direction : (recul, pente) d'un mur plat derriere une caisse de 62 cm, sinon -1 ; et le vide devant, a gauche, a droite"""
    R=np.full((len(Q),len(DR),6),-1.)
    for k in range(len(Q)):
        x,y,z=Q[k,0],Q[k,1],Q[k,2]
        for a in range(len(DR)):
            dx,dy=DR[a,0],DR[a,1];m0,m1=9.,0.;g=d=0.
            for l in(-.26,0.,.26):
                for h in(.2,.5):
                    t=rayon(x-dy*l,y+dx*l,z+h,dx,dy,0.,1.3,T,q,L,BB,ox,oy,nx,ny);m0=min(m0,t);m1=max(m1,t)
                    if h==.5 and l<0: g=t
                    if h==.5 and l>0: d=t
            if m1>1.25 or m1-m0>.16 or m0<.34: continue
            s=(d-g)/.52;n=math.sqrt(1+s*s);ux,uy=(dx+dy*s)/n,(dy-dx*s)/n      # la normale du mur, vers le mur
            t0=rayon(x,y,z+.5,ux,uy,0.,1.4,T,q,L,BB,ox,oy,nx,ny);cx,cy=x+ux*(t0-.35),y+uy*(t0-.35)
            R[k,a,0]=cx;R[k,a,1]=cy;R[k,a,2]=math.atan2(ux,uy)
            R[k,a,3]=rayon(cx,cy,z+.5,-ux,-uy,0.,4.,T,q,L,BB,ox,oy,nx,ny);R[k,a,4]=rayon(cx,cy,z+.5,-uy,ux,0.,3.,T,q,L,BB,ox,oy,nx,ny);R[k,a,5]=rayon(cx,cy,z+.5,uy,-ux,0.,3.,T,q,L,BB,ox,oy,nx,ny)
    return R
@njit
def mur(c,u,V,q,L,BB,ox,oy,nx,ny):      # ce qui se voit derriere la caisse : six regards (deux cotes, trois hauteurs jusqu'a 90 cm)
    o=np.zeros(len(c),np.int64)
    for k in range(len(c)):
        for l in(-.2,.2):
            for h in(.3,.55,.9): o[k]+=rayon(c[k,0]-u[k,1]*l,c[k,1]+u[k,0]*l,c[k,2]+h,u[k,0],u[k,1],0.,.75,V,q,L,BB,ox,oy,nx,ny)<.62
    return o
PORTE=re.compile(r'porte|battant|vantail|grille_ouv');MOLLE=re.compile(r'^(arbre|sapin|buisson|souche|dt_herbe|dt_feuilles)')
dim=lambda n:KIT[n][1]['assets'][n].get('taille') or [-8,-8,0,8,8,8]
TOUT=[(n,q,math.hypot(max(abs(dim(n)[0]),abs(dim(n)[3])),max(abs(dim(n)[1]),abs(dim(n)[4])))*(q[4] if len(q)>4 and q[4] else 1)) for n,O in INST.items() if n in KIT for q in O];XY=np.array([(q[0],q[1],r) for n,q,r in TOUT])
_c={};_v={}
def monde(x0,y0,x1,y1,vu=False):
    cx,cy=(x0+x1)/2,(y0+y1)/2;R=math.hypot(x1-x0,y1-y0)/2;L=[]
    for w in np.where(np.hypot(XY[:,0]-cx,XY[:,1]-cy)<XY[:,2]+R)[0]:
        n,q,r=TOUT[w]
        if PORTE.search(n) or not vu and MOLLE.match(n): continue
        S=_v if vu else _c
        if n not in S:
            if len(S)>90: S.clear()
            S[n]=vis(n)[0] if vu else col(n)
        t=S[n]
        if len(t): t=tourne(t,q);L.append(t[(t[...,0].max(1)>x0)&(t[...,0].min(1)<x1)&(t[...,1].max(1)>y0)&(t[...,1].min(1)<y1)])
    T=np.concatenate(L) if L else np.zeros((0,3,3));e=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);T=T[e>1e-7].copy();nx,ny=int(x1-x0)+2,int(y1-y0)+2;return T,(*bacs(T,x0,y0,nx,ny),x0,y0,nx,ny)
DR=np.array([(math.cos(a),math.sin(a)) for a in np.arange(16)*math.pi/8]);HM=np.array([.55,.95,1.35,1.65])
def places(Q,F,T,ar,V,av):
    """caisses possibles autour des points Q : (x,y,z,r,devant,gauche,droite,rang)"""
    R=adosse(Q,DR,T,*ar);k,a=np.where(R[:,:,3]>1.35);r=R[k,a];c=np.c_[r[:,0],r[:,1],Q[k,2]]
    if not len(c): return np.zeros((0,8))
    e=[dist(c,np.array([.36,.5,.62]),T,*ar,.32)>.27,dist(c,np.array([.95]),T,*ar,.2)>.15,dist(c,np.array([.3,.45,.6]),V,*av,.3)>.2];ok=e[0]&e[1]&e[2];u=np.c_[np.sin(r[:,2]),np.cos(r[:,2])]      # u : vers le mur
    for f in(.7,1.15): e.append(F(c[:,0]-u[:,0]*f,c[:,1]-u[:,1]*f,c[:,2]));ok&=e[-1]
    e.append(mur(c,u,V,*av)>=5);VOIR and print('  murs plats',len(c),'gardes par',[int(x.sum()) for x in e]);ok&=e[-1]      # le mur se voit : jamais contre un mur invisible
    return np.c_[c,np.arctan2(-u[:,0],u[:,1])%6.2832,r[:,3:],k][ok]
def tire(P,s,n,e,deja=()):
    O=[]
    for i in np.argsort(-s):
        p=P[i]
        if all(math.hypot(p[0]-o[0],p[1]-o[1])+2*abs(p[2]-o[2])>e for o in[*O,*deja]): O.append(p)
        if len(O)>=n: break
    return O
arr=lambda v:round(float(v),2)
FIX=PL.get('coffres_fixes',[])
def batiment(n,q):
    t1=time.time();TI=[]
    def tic(m): TI.append((m,round(time.time()-t1,1)))
    t=dim(n);g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);K=np.array([(q[0]+x*c-y*s,q[1]+x*s+y*c) for x in(t[0],t[3]) for y in(t[1],t[4])]);x0,y0=np.floor(K.min(0)-2.6);x1,y1=np.ceil(K.max(0)+2.6)
    if x1-x0>120 or y1-y0>120: return []
    T,ar=monde(x0,y0,x1,y1);N,M=int((x1-x0)/G),int((y1-y0)/G);X=x0+(np.arange(N)+.5)*G;Y=y0+(np.arange(M)+.5)*G;HS=sol(*np.meshgrid(X,Y,indexing='ij'));no=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);up=np.where(no[:,2]>.72*np.linalg.norm(no,axis=1))[0]
    Z,nz=etages(T,up,x0,y0,N,M,HS,int(min(110,16+1.4*t[5])));I=np.argwhere(np.isfinite(Z));P=np.c_[X[I[:,0]],Y[I[:,1]],Z[I[:,0],I[:,1],I[:,2]]];lb=np.zeros(Z.shape,bool);lb[tuple(I.T)]=(dist(P,HM,T,*ar,.3)>.23)&(P[:,2]>=HS[I[:,0],I[:,1]]-.03);dz=Z[I[:,0],I[:,1]]-P[:,2:];lb[tuple(I.T)]&=~((dz>.02)&(dz<.5)).any(1)      # un autre sol juste au-dessus (dalle sur la terre) : c'est lui qui porte
    a,b=(P[:,0]-q[0])*c+(P[:,1]-q[1])*s,-(P[:,0]-q[0])*s+(P[:,1]-q[1])*c;hors=(a<t[0]-.6)|(a>t[3]+.6)|(b<t[1]-.6)|(b>t[4]+.6);dep=np.zeros(Z.shape,bool);dep[tuple(I.T)]=hors&(abs(P[:,2]-HS[I[:,0],I[:,1]])<.6)
    D=inonde(Z,nz,lb,dep);d=D[tuple(I.T)];ok=(d>=0)&~hors
    toit=np.array([rayon(p[0],p[1],p[2]+1.7,0.,0.,1.,14.,T,*ar) if o else 99. for p,o in zip(P,ok)]);ici=ok&((toit<13.9)|(P[:,2]>HS[I[:,0],I[:,1]]+2.2))
    aire=(ici&(toit<13.9)).sum()*G*G;tic('sols');VOIR and print(n,'noeuds',len(P),'atteints',int((d>=0).sum()),'aire',round(float(aire)),'z',P[ici][:,2].min() if ici.any() else '',P[ici][:,2].max() if ici.any() else '',TI)
    if aire<5: return []
    A=set(map(tuple,np.c_[I[ok][:,:2],np.round(P[ok][:,2]*4).astype(int)]))
    def F(x,y,z): return np.array([any((int((u-x0)/G),int((v-y0)/G),int(round(w*4))+e) in A for e in(-1,0,1)) for u,v,w in zip(x,y,z)])
    J=np.where(ici)[0];J=J[(I[J][:,0]+I[J][:,1]*2)%3==0];V,av=monde(x0,y0,x1,y1,True);C_=places(P[J],F,T,ar,V,av);C_=C_[~marche(C_,Z,D,x0,y0,1.)] if len(C_) else C_
    tic('places');VOIR and print('  caisses possibles',len(C_),TI)
    bas=np.median(P[ici&(P[:,2]<P[ici][:,2].min()+1.2)][:,2]);haut=P[ici][:,2].max();O=[]
    # les entrees : la ou le dedans touche le dehors
    en=P[ok&(toit<13.9)&(d<np.where(toit<13.9,3.2,0))&(P[:,2]<bas+.6)][:,:2]
    if len(C_):
        kk=J[C_[:,7].astype(int)];niv=C_[:,2]-bas;coin=np.minimum(C_[:,5],C_[:,6])<.95;pe=np.array([np.hypot(en[:,0]-p[0],en[:,1]-p[1]).min() if len(en) else 9 for p in C_]);dd=d[kk]/max(1,d[ici].max());S_=np.random.default_rng(int(abs(q[0]*31+q[1]*17))%9999).random(len(C_))*.8+2.2*(niv>2.1)+1.4*coin+1.2*dd-3.*(pe<1.3)-1.8*(toit[kk]>13.9)+.3*np.minimum(C_[:,4],3)/3;dedans=toit[kk]<13.9
        fx=sum(abs((f[0]-q[0])*c+(f[1]-q[1])*s-(t[0]+t[3])/2)<(t[3]-t[0])/2 and abs(-(f[0]-q[0])*s+(f[1]-q[1])*c-(t[1]+t[4])/2)<(t[4]-t[1])/2 for f in FIX)
        ob=lambda n_,L,Q_=0:[[arr(p[0]),arr(p[1]),arr(p[2]),arr(p[3]),Q_ if Q_ else 1 if p[2]-bas>2.1 else 0] for p in L]
        # butin : le long des murs, a 45 cm, jamais devant une caisse
        def objets(w,m,L,k=''):
            W=np.where(w)[0];rng=np.random.default_rng(len(W)+7);B=[]
            for i in W[rng.permutation(len(W))]:
                p=C_[i]
                if all(math.hypot(p[0]-o[0],p[1]-o[1])+2*abs(p[2]-o[2])>1.7 for o in[*B,*L]): B.append(p)
                if len(B)>=m*2+2: break
            return [[arr(p[0]),arr(p[1]),arr(p[2])] for p in B]
        ou=[arr(q[0]),arr(q[1])]
        if haut-bas>24 and aire>80:      # une tour : en haut dedans, sur le toit, en bas
            for nom,w,b_ in(('haut',dedans&(niv>haut-bas-14),2),('toit',~dedans&(niv>haut-bas-14),2),('bas',niv<4,0)):
                W=np.where(w)[0]
                if not len(W): continue
                L=tire(C_[W],S_[W],6,2.6);a_=objets(w,4 if b_ else 3,L)
                if nom!='bas' and a_: a_[0]=a_[0]+['s']      # un sniper en haut, toujours
                O.append(dict(ou=ou,n=1,c=ob(1,L,b_),m=min(len(a_),4 if b_ else 3),a=a_,b=n,t=nom))
        else:
            k=(1 if aire<70 or not KIT[n][1]['assets'][n].get('dedans') else 2 if aire<400 else 3);k=max(0,k-fx);L=tire(C_,S_,3*k,max(2.6,math.sqrt(aire)/5)) if k else [];k=min(k,len(L));m=int(min(7,max(2,aire/32)));a_=objets(np.ones(len(C_),bool),m,L);O.append(dict(ou=ou,n=k,c=ob(1,L),m=min(m,len(a_)),a=a_,b=n,aire=round(float(aire)),fixes=fx))
    return O
def dehors(nom,x,y,R):
    """quelques caisses dehors : dos ET cote contre quelque chose de grand, loin des batiments"""
    B=np.array([p[:3] for p in PL['bots']['points']],float);B=B[np.hypot(B[:,0]-x,B[:,1]-y)<R]
    if len(B)<20: return []
    W=[]
    x0,y0,x1,y1=x-R-3,y-R-3,x+R+3,y+R+3;x0,y0=math.floor(x0),math.floor(y0);T,ar=monde(x0,y0,x1,y1);V,av=monde(x0,y0,x1,y1,True)
    Q=np.concatenate([B+[u*r,v*r,0] for u,v in DR[::2] for r in(.6,1.5,2.4)]);Q[:,2]=sol(Q[:,0],Q[:,1]);Q=Q[dist(Q,HM,T,*ar,.35)>.3];F=lambda a,b,c:(dist(np.c_[a,b,c],HM,T,*ar,.35)>.28)&(abs(sol(a,b)-c)<.12)
    C_=places(Q,F,T,ar,V,av)
    if not len(C_): return []
    cote=np.minimum(C_[:,5],C_[:,6]);ciel=np.array([rayon(p[0],p[1],p[2]+1.7,0.,0.,1.,14.,T,*ar) for p in C_]);dos=np.array([rayon(p[0],p[1],p[2]+1.,-math.sin(p[3]),math.cos(p[3]),0.,.75,T,*ar) for p in C_])
    ba=[(q[0],q[1],math.radians(q[3]),dim(n)) for n,q,r in TOUT if KIT[n][1]['assets'][n].get('dedans') and math.hypot(q[0]-x,q[1]-y)<R+40]
    def loin(p):
        for a,b,g,t in ba:
            u,v=(p[0]-a)*math.cos(g)+(p[1]-b)*math.sin(g),-(p[0]-a)*math.sin(g)+(p[1]-b)*math.cos(g)
            if max(t[0]-u,u-t[3],t[1]-v,v-t[4])<3.5: return False
        return all(math.hypot(p[0]-f[0],p[1]-f[1])>12 for f in FIX)
    ok=(cote<1.4)&(ciel>13)&(dos<.74);ok&=np.array([o and loin(p) for o,p in zip(ok,C_)]);C_,cote=C_[ok],cote[ok]
    if not len(C_): return []
    n=4 if R>100 else 2;L=tire(C_,1.5-cote+np.random.default_rng(5).random(len(C_))*.6,n*3,17 if R>100 else 11);n=min(n,max(1,len(L)//2));a=[]
    for p in L:      # une arme ou une plaque posee a cote de la caisse, contre le meme mur
        for s in(1.05,-1.05):
            u,v=p[0]+math.cos(p[3])*s,p[1]+math.sin(p[3])*s
            if dist(np.array([[u,v,p[2]]]),np.array([.2,.5]),T,*ar,.3)[0]>.22: a.append([arr(u),arr(v),arr(p[2])]);break
    return [dict(ou=[x,y],lieu=nom,n=n,c=[[arr(p[0]),arr(p[1]),arr(p[2]),arr(p[3]),1] for p in L],m=min(len(a),n+2),a=a)]
t0=time.time();S=[];BA=[(n,q) for n,q,r in TOUT if (KIT[n][1]['assets'][n].get('dedans') or n.startswith('entrepot_') and min(dim(n)[3]-dim(n)[0],dim(n)[4]-dim(n)[1])>5 and dim(n)[5]>2.6) and (not RX or RX.search(n))];BA.sort(key=lambda b:(b[1][0],b[1][1]));vide=[]
for n,q in BA[i_::n_]:
    o=batiment(n,q);S+=o
    if not any(g['n'] or g.get('fixes') for g in o): vide.append((n,round(q[0]),round(q[1])))
LX=lieux(PL)
if not RX:
    for l in LX[i_::n_]: S+=dehors(*l)
json.dump(S,open(MOI+f'part_{i_}.json','w'),ensure_ascii=False);print(i_,'batiments',len(BA[i_::n_]),'groupes',len(S),'caisses par partie',sum(g['n'] for g in S),'sans place',len(vide),vide[:12],round(time.time()-t0),'s')
