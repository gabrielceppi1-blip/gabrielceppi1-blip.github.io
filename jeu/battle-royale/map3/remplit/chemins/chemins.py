"""chemins.py <pret> <data> : le reseau des bots (m2_jeu.json, et m2_placements.json s'il y est) suit les objets poses. A lancer apres nuit/collisions/oter.py, AVANT donnees3. Relancable, sans hasard.
Un corps (30 cm de rayon, 1,70 m, marche de 45 cm franchie) suit chaque lien au sol ; bouche : le point est pousse (1,20 m au plus), sinon le lien fait un coude par un point neuf, sinon il part. Point couvert : pousse ou ote. Morceaux isoles : recolles par un lien libre de 12 m au plus."""
import sys,os,json,math,time,gzip,collections,numpy as np
t0=time.time();P_=sys.argv[1].rstrip('/')+'/';D_=sys.argv[2].rstrip('/')+'/';ICI=os.path.dirname(os.path.abspath(__file__))+'/';E=os.path.abspath(ICI+'../..')+'/'
os.environ.update(PRET=P_,DATA=D_,CARTE=P_);sys.path.insert(0,E+'nuit/collisions')
import monde,lire;monde.G,monde.N=1.,2600      # cases de 1 m : deux fois plus rapide ici
from monde import fait,range_,dplat,O0
G,N=monde.G,monde.N
from numba import njit
import re;from scipy import ndimage as nd
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
R,PAS,HAUT,MARCHE=.30,.25,1.7,.45
C=lire.C;_t=open(E+'beton/donnees/lieu_bf.py',encoding='utf8').read();_g={**globals(),'N':2561,'R_':1280};exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0],_g);H=np.array(_g['lis_sol'](P_+'m2_sol.bin.gz',C)[0],np.float32)
for x,y,c,s,u0,v0,u1,v1,f,j in C.get('planchers',[]):      # la ou le jeu tient les pieds au plancher (planchers29.js), la terre est baissee au plancher
    r=math.hypot(max(-u0,u1),max(-v0,v1))+1;a,b=np.meshgrid(np.arange(math.floor(x-r),math.ceil(x+r)+1),np.arange(math.floor(y-r),math.ceil(y+r)+1));X,Y=a-x,b-y;u,v=X*c+Y*s,-X*s+Y*c
    w=(u>u0-.7)&(u<u1+.7)&(v>v0-.7)&(v<v1+.7)&(abs(a)<1280)&(abs(b)<1280);i,k=1280-b[w],a[w]+1280;h=H[i,k];H[i,k]=np.where((h>f)&(h<f+(3.4 if j else 1.2)),f,h)
T,K,OB=fait({n:[q for q in O if q[2]>-100] for n,O in C['inst'].items()});L0,L1=range_(T)
print('solides',len(OB),'objets',len(T),'triangles',round(time.time()-t0,1),'s',flush=True)

@njit(cache=True)
def terre(H,x,y):
    a,b=x+1280,1280-y;i,j=int(b),int(a)
    if i<0 or j<0 or i>=2560 or j>=2560: return 0.
    u,v=b-i,a-j;return H[i,j]*(1-u)*(1-v)+H[i+1,j]*u*(1-v)+H[i,j+1]*(1-u)*v+H[i+1,j+1]*u*v
@njit(cache=True)
def pied(H,T,c,L,x,y,z,ecart):
    """le sol sous un pied venu de la hauteur z : le plus haut appui a une marche au plus ; `ecart` : on prend l'appui le plus proche de z (depart)"""
    b=terre(H,x,y);o=b if (abs(b-z)<ecart if ecart>0 else b<=z+MARCHE) else -1e9;i,j=int((x-O0)/G),int((y-O0)/G)
    if i<0 or j<0 or i>=N or j>=N: return b
    for r in range(c[i*N+j],c[i*N+j+1]):
        t=T[L[r]];d=(t[1,1]-t[2,1])*(t[0,0]-t[2,0])+(t[2,0]-t[1,0])*(t[0,1]-t[2,1])
        if abs(d)<1e-6: continue
        l1=((t[1,1]-t[2,1])*(x-t[2,0])+(t[2,0]-t[1,0])*(y-t[2,1]))/d;l2=((t[2,1]-t[0,1])*(x-t[2,0])+(t[0,0]-t[2,0])*(y-t[2,1]))/d
        if l1<-.01 or l2<-.01 or l1+l2>1.01: continue
        h=l1*t[0,2]+l2*t[1,2]+(1-l1-l2)*t[2,2]
        if ecart>0:
            if abs(h-z)<ecart and (o<-1e8 or abs(h-z)<abs(o-z)): o=h
        elif h<=z+MARCHE and h>o: o=h
    return max(o,b) if ecart<=0 and b<=z+MARCHE else o
@njit(cache=True)
def libre(T,c,L,x,y,z,r,vite):
    """distance a plat du premier solide a hauteur de corps, r au plus ; vite : le premier trouve suffit"""
    lo,hi=z+MARCHE,z+HAUT;o=r
    for i in range(max(int((x-r-O0)/G),0),min(int((x+r-O0)/G),N-1)+1):
        for j in range(max(int((y-r-O0)/G),0),min(int((y+r-O0)/G),N-1)+1):
            for k in range(c[i*N+j],c[i*N+j+1]):
                t=T[L[k]];z0=min(t[0,2],t[1,2],t[2,2])
                if z0>hi: continue
                z1=max(t[0,2],t[1,2],t[2,2])
                if z1<lo or max(t[0,0],t[1,0],t[2,0])<x-o or min(t[0,0],t[1,0],t[2,0])>x+o or max(t[0,1],t[1,1],t[2,1])<y-o or min(t[0,1],t[1,1],t[2,1])>y+o: continue
                if z0>=lo and z1<=hi:      # tout entier a hauteur de corps : pas de coupe a faire (cas courant)
                    d=1e9;p=g=0
                    for e in range(3):
                        ax,ay=t[e,0]-x,t[e,1]-y;f=(e+1)%3;bx,by=t[f,0]-x,t[f,1]-y;ux,uy=bx-ax,by-ay;q=ux*ux+uy*uy;w=0. if q<1e-12 else min(1.,max(0.,-(ax*ux+ay*uy)/q));d=min(d,(ax+ux*w)**2+(ay+uy*w)**2);cr=ax*by-ay*bx
                        if cr>1e-9: p+=1
                        elif cr<-1e-9: g+=1
                    d=0. if (p==0)!=(g==0) else math.sqrt(d)
                else: d=dplat(t,x,y,lo,hi)
                if d<o:
                    o=d
                    if vite: return o
    return o
@njit(cache=True)
def marche(H,T,c,L,a,b):
    """un corps va de a a b (x,y,z du pied) : -1 s'il passe, sinon la part du chemin ou il bute"""
    d=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,int(math.ceil(d/PAS)));z=a[2]
    for k in range(n+1):
        f=k/n;x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f;zl=a[2]+(b[2]-a[2])*f;h=pied(H,T,c,L,x,y,z,0.)
        if h<z-1.2: h=zl if abs(zl-z)<.8 else h      # pont, passerelle : le tablier n'est pas dans les solides
        elif h>z+.8: return f
        z=h
        if libre(T,c,L,x,y,z,R,True)<R: return f
    return -1. if abs(z-b[2])<1.3 else 1.
@njit(cache=True)
def tous(H,T,c,L,Q,A,B):
    o=np.zeros(len(A))
    for i in range(len(A)): o[i]=marche(H,T,c,L,Q[A[i]],Q[B[i]])
    return o
@njit(cache=True)
def place(H,T,c,L,M,Q,D,V,W,av,ref):
    """pour le point Q : le meilleur des decalages D (x,y) ; V : ses voisins, W : ceux dont le lien passe deja (ranges devant) ; av : le voisin part le premier. Rang de D, ou -1"""
    b=-1;bs=ref;z0=terre(H,Q[0],Q[1])
    for i in range(len(D)):
        x,y=Q[0]+D[i,0],Q[1]+D[i,1];z=round(pied(H,T,c,L,x,y,Q[2],.9)*100)/100
        if z<-1e8 or terre(H,x,y)<z0-.9: continue
        if libre(T,c,L,x,y,z,R+.05,True)<R+.05: continue
        q=np.array([x,y,z]);n=0.;mal=False
        for k in range(len(V)):
            if (marche(H,T,c,L,V[k],q) if av[k] else marche(H,T,c,L,q,V[k]))<0: n+=1
            elif W[k]: mal=True;break
        if mal or n==0 or n+2.<=bs: continue
        g=libre(T,c,L,x,y,z,1.,False);s=n+.4*g-.15*math.hypot(D[i,0],D[i,1])+(1.5 if M[int((1280-y)/2),int((x+1280)/2)] else 0.)
        if s>bs: bs=s;b=i
        if n==len(V) and g>.7 and M[int((1280-y)/2),int((x+1280)/2)]: break
    return b
@njit(cache=True)
def coude(H,T,c,L,M,a,b,f,De,long_):
    """un point neuf a cote de l'obstacle (a la part f du lien) : x,y,z, ou z=-1e9"""
    d=math.hypot(b[0]-a[0],b[1]-a[1]);ux,uy=((b[0]-a[0])/d,(b[1]-a[1])/d) if d>1e-6 else (1.,0.);m=1e9;o=np.array([0.,0.,-1e9]);veut=M[int((1280-a[1])/2),int((a[0]+1280)/2)] and M[int((1280-b[1])/2),int((b[0]+1280)/2)]      # deux bouts dont le jeu se sert : le coude aussi
    for i in range(len(De)):
        x=a[0]+ux*(f*d+De[i,0])-uy*De[i,1];y=a[1]+uy*(f*d+De[i,0])+ux*De[i,1];x,y=round(x*100)/100,round(y*100)/100;l=math.hypot(x-a[0],y-a[1])+math.hypot(x-b[0],y-b[1])
        if l>d*long_+2.5 or l>=m or veut and not M[int((1280-y)/2),int((x+1280)/2)]: continue
        zl=a[2]+(b[2]-a[2])*min(1.,max(0.,f+De[i,0]/max(d,.1)));z=round(pied(H,T,c,L,x,y,zl,1.6)*100)/100
        if z<-1e8 or terre(H,x,y)<min(terre(H,a[0],a[1]),terre(H,b[0],b[1]))-.9: continue
        if libre(T,c,L,x,y,z,R+.1,True)<R+.1: continue
        q=np.array([x,y,z])
        if marche(H,T,c,L,a,q)<0 and marche(H,T,c,L,b,q)<0: m=l;o=q
    return o

@njit(cache=True)
def chemin(H,T,c,L,a,b):
    """de a a b par ou un corps passe vraiment (portes, escaliers) : cases de 40 cm, 5 m autour des deux bouts. Points du trajet, b exclu ; vide si rien"""
    p=.4;m=5.;x0,y0=min(a[0],b[0])-m,min(a[1],b[1])-m;nx,ny=int((max(a[0],b[0])+m-x0)/p)+1,int((max(a[1],b[1])+m-y0)/p)+1;z0=min(a[2],b[2])-5;nz=int((max(a[2],b[2])+5-z0)/1.2)+1
    vu=np.zeros(nx*ny*nz,np.uint8);M=3000;X=np.zeros((M,3));pe=np.full(M,-1,np.int64);X[0]=a;n=1;k=0;fin=-1
    while k<n and fin<0:
        q=X[k]
        for u in range(-1,2):
            for v in range(-1,2):
                if u==0 and v==0: continue
                x,y=q[0]+u*p,q[1]+v*p;i,j=int((x-x0)/p),int((y-y0)/p)
                if i<0 or j<0 or i>=nx or j>=ny or n>=M: continue
                z=pied(H,T,c,L,x,y,q[2],0.);e=int((z-z0)/1.2)
                if z<q[2]-MARCHE or e<0 or e>=nz or vu[(i*ny+j)*nz+e]: continue
                if libre(T,c,L,x,y,z,R+.02,True)<R+.02 or libre(T,c,L,q[0]+u*p/2,q[1]+v*p/2,max(z,q[2])-.1,R,True)<R: continue
                vu[(i*ny+j)*nz+e]=1;X[n,0],X[n,1],X[n,2]=x,y,z;pe[n]=k;n+=1
                if math.hypot(x-b[0],y-b[1])<.45 and abs(z-b[2])<.8: fin=n-1;break
            if fin>=0: break
        k+=1
    O=np.zeros((M if fin>=0 else 0,3));n=0;k=fin
    while k>=0: O[n]=X[k];n+=1;k=pe[k]
    return O[:n][::-1]

# les cases de 2 m du jeu (ia.js, ile) : boite de chaque objet + 75 cm ; un point sur une case prise est ignore en partie
@njit(cache=True)
def cases(H,T,c,L,F):
    M=np.zeros((1280,1280),np.uint8)
    for i in range(1280):
        for j in range(1280):
            x,y=j*2-1279.,1279.-i*2
            if terre(H,x,y)<-.7 or math.hypot(terre(H,x+1,y)-terre(H,x-1,y),terre(H,x,y+1)-terre(H,x,y-1))>2.5: M[i,j]=1
    for q in range(len(F)):
        ex,ey,co,si,k,x0,y0,x1,y1,lo,hi,m,de=F[q];ra=max(math.hypot(x0,y0),math.hypot(x1,y1),math.hypot(x0,y1),math.hypot(x1,y0))*k+1.5;x=ex-ra
        while x<=ex+ra:
            y=ey-ra
            while y<=ey+ra:
                a,b=x-ex,y-ey;u,v=(a*co+b*si)/k,(-a*si+b*co)/k
                if u>=x0-m and u<=x1+m and v>=y0-m and v<=y1+m:
                    h=terre(H,x,y);i,j=int((1280-y)/2),int((x+1280)/2)
                    if 0<=i<1280 and 0<=j<1280 and (libre(T,c,L,x,y,h,.32,True)<.32 if de else hi>h+.55 and lo<h+1.5): M[i,j]=1
                y+=1.
            x+=1.
    return M
def jeu_cases():
    F=[];PASSE=re.compile(r'(digue|barrage_m|viaduc|halle_peage|grue_quai|jetee|tuyaux_haut|pylone|mat_tyro|quai|heliport|perron|pile|cargo|navire|cone|chalutier|balise|buisson|carton|sac|jerrican|pneu)')
    for n,O in C['inst'].items():
        if PASSE.match(n) or not(n in lire.KIT or n.startswith(('arbre','sapin'))): continue
        if n.startswith(('arbre','sapin')): b=[-.22,-.22,-.3,.22,.22,2.8]
        else:
            t=lire.col(n).reshape(-1,3)
            if not len(t): continue
            b=[*t.min(0),*t.max(0)]
            if b[5]<.4 and b[2]>-.15 and min(b[3]-b[0],b[4]-b[1])<1: continue
        m=.5 if n.startswith(('sapin','arbre','poteau','lampadaire','parapet')) else .75;de=n in lire.KIT and lire.KIT[n][1]['assets'][n].get('decor') and math.hypot(b[3],b[4])>2.2
        for q in O:
            if q[2]<-100: continue
            g=math.radians(q[3] if len(q)>3 else 0);k=q[4] if len(q)>4 and q[4] else 1;F.append((q[0],q[1],math.cos(g),math.sin(g),k,b[0],b[1],b[3],b[4],q[2]+b[2]*k,q[2]+b[5]*k,m,1. if de else 0.))
    M=cases(H,T,L0,L1,np.array(F));l,_=nd.label(M==0);g=np.bincount(l.ravel());g[0]=0;return (l==g.argmax()).astype(np.uint8)
@njit(cache=True)
def en_jeu(M,Q,A,B):
    """chaque lien vu par le jeu : 0 point pris, 1 bouche, 2 detour, 3 droit (m2j_chemins.js, vise)"""
    o=np.zeros(len(A),np.int64);vu=np.zeros((1280,1280),np.int32);X=np.zeros((4000,2),np.int64)
    for e in range(len(A)):
        i0,j0,i1,j1=int((1280-Q[A[e],1])/2),int((Q[A[e],0]+1280)/2),int((1280-Q[B[e],1])/2),int((Q[B[e],0]+1280)/2)
        if not(M[i0,j0] and M[i1,j1]): continue
        n=max(abs(i1-i0),abs(j1-j0))*2;ok=True
        for k in range(1,n+1):
            if not M[int(i0+(i1-i0)*k/n+.5),int(j0+(j1-j0)*k/n+.5)]: ok=False;break
        if ok: o[e]=3;continue
        X[0]=(i0,j0);vu[i0,j0]=e+1;k=0;n=1;o[e]=1
        while k<n and n<1500:
            i,j=X[k];k+=1
            if i==i1 and j==j1: o[e]=2;break
            for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
                if M[i+a,j+b] and vu[i+a,j+b]!=e+1: vu[i+a,j+b]=e+1;X[n]=(i+a,j+b);n+=1
    return o
lit=lambda f:json.load(open(f,encoding='utf8'));J=lit(P_+'m2_jeu.json');B=J['bots'];TY=[p[3] for p in B['points']];Q=np.array([p[:3] for p in B['points']],float)
LI=sorted({(min(a,b),max(a,b)) for a,b in B['liens'] if a!=b});S=(H,T,L0,L1)
def morceaux(n,LI,vif): E_=np.array(sorted(LI)).reshape(-1,2);l=connected_components(coo_matrix((np.ones(len(E_)),(E_[:,0],E_[:,1])),shape=(n,n)))[1];return l,np.bincount(l[vif])
def longueur(Q,LI): E_=np.array(LI);return np.linalg.norm(Q[E_[:,0]]-Q[E_[:,1]],axis=1).sum()/1000
LX={q['nom']:q['centre'][:2] for q in J['quartiers']+J['petits']}
def bilan(nom,Q,LI,vif):
    E_=np.array(LI);bt=tous(*S,Q,E_[:,0],E_[:,1]);l,t=morceaux(len(Q),LI,vif);g=t.argmax();loin=[]
    for n,(x,y) in LX.items():
        w=vif&(np.hypot(Q[:,0]-x,Q[:,1]-y)<60);loin+=[n] if w.any() and (l[w]==g).mean()<.5 else []
    print(nom,': points',int(vif.sum()),'liens',len(LI),'genes',int((bt>=0).sum()),'morceaux',int((t>0).sum()),'le grand',round(t.max()/vif.sum()*100,1),'%, km',round(longueur(Q,LI),1),'; lieux coupes',loin,round(time.time()-t0,1),'s',flush=True)
    g=en_jeu(CJ,Q,E_[:,0],E_[:,1]);k=np.zeros(len(Q),bool);k[E_[g>1].ravel()]=True;l2,t2=morceaux(len(Q),E_[g>1].tolist(),k);print('   vu par le jeu : points servis',int(k.sum()),'liens pris',int((g==0).sum()),'bouches',int((g==1).sum()),'en detour',int((g==2).sum()),'droits',int((g==3).sum()),'dont genes',int((bt[g>1]>=0).sum()),'; le grand',int(t2.max()),'morceaux',int((t2>0).sum()),flush=True);return bt,l
for i in range(len(Q)):
    z=pied(*S,*Q[i],1.2);Q[i]=np.round([*Q[i,:2],z if z>-1e8 else Q[i,2]],2)
CJ=jeu_cases();print('cases du jeu',int(CJ.sum()),'libres',round(time.time()-t0,1),'s',flush=True)
vif=np.ones(len(Q),bool);bt,_=bilan('AVANT',Q,LI,vif)
if os.environ.get('MESURE'): sys.exit()

# 1. les points couverts et ceux dont un lien bute sont pousses, le plus gene d'abord
DEC=np.array([(round(r*math.cos(a),2),round(r*math.sin(a),2)) for r in(.4,.8,1.2) for a in np.arange(0,2*math.pi-.01,math.pi/6)])
VO=collections.defaultdict(set)
for a,b in LI: VO[a].add(b);VO[b].add(a)
etat=dict(zip(LI,bt));cle=lambda a,b:(min(a,b),max(a,b));cv=np.array([libre(T,L0,L1,*q,1.,False) for q in Q]);couv=cv<R;pousses=otes=0
gene=lambda i:sum(etat[cle(i,j)]>=0 for j in VO[i])
ca=lambda x,y:CJ[((1280-y)/2).astype(int),((x+1280)/2).astype(int)]
pris=(ca(Q[:,0],Q[:,1])==0)&(ca(Q[:,None,0]+DEC[None,:,0],Q[:,None,1]+DEC[None,:,1]).any(1));pris&=np.array([abs(q[2]-terre(H,q[0],q[1]))<1 for q in Q]);print('points sur une case prise, une libre a cote',int(pris.sum()))
for i in sorted((i for i in range(len(Q)) if couv[i] or pris[i] or gene(i)),key=lambda i:(-gene(i),i)):
    v=sorted(VO[i],key=lambda j:(etat[cle(i,j)]>=0,j));ok=np.array([etat[cle(i,j)]<0 for j in v],bool)
    if not v or ok.all() and not couv[i] and not pris[i]: continue
    k=place(*S,CJ,Q[i],DEC,Q[v],ok,np.array(v)<i,-1e9 if couv[i] else ok.sum()+.4*cv[i]+.5+1.5*(pris[i]==0))
    if k<0:
        if couv[i]: vif[i]=False;otes+=1      # aucun endroit libre a 1,20 m : le point part, ses liens aussi
        continue
    q=Q[i,:2]+DEC[k];Q[i]=np.round([*q,pied(*S,*q,Q[i,2],.9)],2);cv[i]=1;couv[i]=False;pousses+=1
    for j in v: etat[cle(i,j)]=marche(*S,Q[min(i,j)],Q[max(i,j)])
print('points pousses',pousses,'otes',otes,round(time.time()-t0,1),'s',flush=True)
# 2. les liens encore bouches font un coude ; sinon ils partent. Un point ote : ses voisins sont relies entre eux s'ils le peuvent
DET=np.array([(u,s*v) for v in(.6,.9,1.3,1.8,2.5,3.5,5.) for u in(0.,1.,-1.) for s in(1,-1)]);neuf=[];NL=set();coupes=0
def relie(a,b,long_=1.35):
    """a-b libre, tout droit ou par un coude ; ajoute le lien"""
    f=marche(*S,Q_(a),Q_(b))
    if f<0: NL.add(cle(a,b));return 1
    q=coude(*S,CJ,Q_(a),Q_(b),min(.95,max(.05,f)),DET,long_)
    if q[2]<-1e8: return 0
    neuf.append(q);TY.append(TY[a] if a<len(TY) else 2);k=len(Q)+len(neuf)-1;NL.update((cle(a,k),cle(k,b)));return 2
def trace(a,b):
    """a-b par un vrai trajet (8 points neufs au plus)"""
    W=chemin(*S,Q_(a),Q_(b))
    if not len(W): return 0
    W=np.round(W,2);O=[];k=0;p=Q_(a)
    while True:
        if len(O)==9: return 0
        if marche(*S,Q_(b),p)<0 and (O or marche(*S,p,Q_(b))<0): break
        j=next((j for j in range(len(W)-1,k,-1) if marche(*S,p,W[j])<0 and marche(*S,W[j],p)<0),0)
        if not j: return 0
        O.append(W[j]);p=W[j];k=j
    I=[a,*range(len(Q)+len(neuf),len(Q)+len(neuf)+len(O)),b];neuf.extend(O);TY.extend([TY[a]]*len(O));NL.update(cle(i,j) for i,j in zip(I,I[1:]));return 1
Q_=lambda i:Q[i] if i<len(Q) else neuf[i-len(Q)]
nb=collections.Counter()
for a,b in LI:
    if vif[a] and vif[b]: nb['droit' if etat[a,b]<0 else ('ote','redresse','coude')[relie(a,b)]]+=1;etat[a,b]<0 and NL.add((a,b))
print('coudes',dict(nb),round(time.time()-t0,1),'s',flush=True)
for i in np.nonzero(~vif)[0]:
    v=[j for j in sorted(VO[i]) if vif[j]]
    for a,b in zip(v,v[1:]):
        if cle(a,b) not in NL and math.dist(Q[a][:2],Q[b][:2])<16: nb['pont']+=relie(a,b)>0
# 3. ce qui s'est detache est recolle : par des liens neufs de 12 m au plus (tout droit, puis un coude), puis par un vrai trajet entre les bouts des liens otes
def ra(i):
    while pere[i]!=i: i=pere[i]
    return i
for tour in range(4):
    X=np.array([*Q,*neuf]);vv=np.r_[vif,np.ones(len(neuf),bool)];l,t=morceaux(len(X),NL,vv);g=t.argmax();hors=np.nonzero(vv&(l!=g))[0];ici=np.nonzero(vv)[0];pere=list(range(len(X)));es=collections.Counter()
    if not len(hors): break
    if tour==2: PA=[(0,a,b) for a,b in LI if vif[a] and vif[b] and etat[a,b]>=0]
    else: dd,kk=cKDTree(X[ici]).query(X[hors],k=min(40,len(ici)),distance_upper_bound=12);PA=sorted({(round(float(d),3),*cle(int(i),int(ici[k]))) for i,D,Kk in zip(hors,dd,kk) for d,k in zip(D,Kk) if d<12 and l[i]!=l[ici[k]]})
    fait_=(lambda a,b:marche(*S,Q_(a),Q_(b))<0 and (NL.add((a,b)) or 1),relie,trace,trace)[tour];most=(400,6,3,2)[tour]
    print('  tour',tour,'hors du grand morceau',len(hors),'essais',len(PA),round(time.time()-t0,1),'s',flush=True)
    for d,a,b in PA:
        u,w=ra(l[a]),ra(l[b])
        if u==w or es[u,w]>=most: continue
        es[u,w]+=1
        if fait_(a,b): pere[u]=w;nb['colle%d'%tour]+=1
print('liens',dict(nb),'points neufs',len(neuf),round(time.time()-t0,1),'s',flush=True)
# 4. ecrit ; un point sans aucun lien part
X=np.array([*Q,*neuf]);u=np.zeros(len(X),bool);u[np.array(sorted(NL)).ravel()]=True;re=np.cumsum(u)-1;LI=[(int(re[a]),int(re[b])) for a,b in sorted(NL)];X=X[u];TY=[t for t,k in zip(TY,u) if k];bilan('APRES',X,LI,np.ones(len(X),bool))
o={'points':[[*map(float,q),t] for q,t in zip(X,TY)],'liens':LI}
for f in(P_+'m2_jeu.json',D_+'m2_placements.json'):
    if os.path.exists(f):
        j=lit(f);j['bots']={**j.get('bots',{}),**o}
        with open(f+'.tmp','w',encoding='utf8') as h: json.dump(j,h,ensure_ascii=False,separators=(',',':'))
        os.replace(f+'.tmp',f)
