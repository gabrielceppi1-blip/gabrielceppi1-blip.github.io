"""marche_bd.py batiment [x,y,z] : ou va-t-on a pied ? Grille de 25 cm sur les vraies collisions, marches de 50 cm au plus, passage libre de 1,8 m ; dit pour chaque piece si on y arrive depuis dehors"""
import sys,json,numpy as np,collections
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/scierie/';n=sys.argv[1];f='entrepot_bd_'+n;a=json.load(open(D+'pret/'+f+'.json'))['assets'][f]['col'];C=np.frombuffer(open(D+'pret/'+f+'.bin','rb').read(),'<f4',a['n']*9,a['p']).reshape(-1,3,3).astype('f8');p=.25
PI=dict(principal=[('hall',0,8,.45),('classe 1',-21,-18,.45),('classe 2',-21,-6,.45),('classe 3',-21,6,.45),('classe 4',21,-18,.45),('bibliotheque',21,3,.45),('direction',-8,5,.45),('bureau est',8,5,.45),('classe 5',-21,-18,4.65),('classe 6',-21,-6,4.65),('classe 7',-21,6,4.65),('etage est',21,-6,4.65),('salle du milieu',0,8,4.65),('terrasse ouest',-9,-2,4.65),('terrasse est',9,-2,4.65),('combles ouest',-20,-15,8.65),('combles milieu',2,8,8.65),('combles est',20,-15,8.65)],gymnase=[('salle',0,0,.13),('tribune',2,12.5,3.35),('vestiaire 1',-12,6,.13),('vestiaire 2',-12,0,.13),('vestiaire 3',-12,-8,.13)],cantine=[('refectoire',0,-7,.13),('cuisine',-3,7,.13),('verriere',-7.5,0,.10)],internat=[('DEDANS (ferme, ne doit pas etre atteint)',0,0,0.)],gardien=[('DEDANS (ferme, ne doit pas etre atteint)',0,1,0.)])[n]
lo=C.reshape(-1,3).min(0)-2;hi=C.reshape(-1,3).max(0)+2;X=np.arange(lo[0],hi[0],p)+.013;Y=np.arange(lo[1],hi[1],p)+.017;S=[[[] for _ in Y] for _ in X]
for t in C:
    N=np.cross(t[1]-t[0],t[2]-t[0]);l=np.linalg.norm(N)
    if l<1e-9 or abs(N[2])/l<.03: continue
    i0,i1=np.searchsorted(X,[t[:,0].min(),t[:,0].max()]);j0,j1=np.searchsorted(Y,[t[:,1].min(),t[:,1].max()])
    if i0==i1 or j0==j1: continue
    gx,gy=np.meshgrid(X[i0:i1],Y[j0:j1],indexing='ij');e=[(t[(k+1)%3,0]-t[k,0])*(gy-t[k,1])-(t[(k+1)%3,1]-t[k,1])*(gx-t[k,0]) for k in range(3)];s=np.sign(N[2]);ok=(e[0]*s>=-1e-6)&(e[1]*s>=-1e-6)&(e[2]*s>=-1e-6);z=t[0,2]-((gx-t[0,0])*N[0]+(gy-t[0,1])*N[1])/N[2]
    for i,j in np.argwhere(ok): S[i0+i][j0+j].append((z[i,j],abs(N[2])/l))
H=.15;BL={}
def coupe(k):
    if k in BL: return BL[k]
    h=k*H+.007;q=C[(C[:,:,2].min(1)<h)&(C[:,:,2].max(1)>h)];bx,by=set(),set()
    for t in q:
        P=[]
        for u,v in((0,1),(1,2),(2,0)):
            if (t[u,2]-h)*(t[v,2]-h)<0: w=(h-t[u,2])/(t[v,2]-t[u,2]);P.append(t[u,:2]+w*(t[v,:2]-t[u,:2]))
        if len(P)<2: continue
        A,B=P[:2]
        for ax,G,O,o in((0,X,Y,bx),(1,Y,X,by)):
            if abs(A[ax]-B[ax])<1e-9: continue
            i0,i1=np.searchsorted(G,sorted((A[ax],B[ax])))
            for i in range(i0,i1): c=A[1-ax]+(G[i]-A[ax])/(B[ax]-A[ax])*(B[1-ax]-A[1-ax]);o.add((i,int(np.searchsorted(O,c))))
    BL[k]=(bx,by);return BL[k]
def niv(i,j):
    z=sorted(S[i][j]);o=[]
    for k,(h,nz) in enumerate([(0.,1.)]+z):
        if nz>.6 and not any(h+.12<q<h+1.8 for q,_ in z): o.append(h)
    return o
memo={};nv=lambda i,j:memo.setdefault((i,j),niv(i,j))
s=[float(v) for v in(sys.argv[2] if len(sys.argv)>2 else dict(principal='0,-14,0',gymnase='0,-18.5,0',cantine='-10,0,0',internat='0,-7.5,0',gardien='0,-6.5,0')[n]).split(',')];st=(int(np.searchsorted(X,s[0])),int(np.searchsorted(Y,s[1])));Q=collections.deque([(*st,0.)]);vu={(*st,0)}
while Q:
    i,j,z=Q.popleft()
    for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
        a_,b=i+di,j+dj
        if not(0<=a_<len(X) and 0<=b<len(Y)): continue
        for h in nv(a_,b):
            c=(a_,b,round(h*20))
            if c in vu or abs(h-z)>.5: continue
            m=max(h,z);mur=False
            for e in(.62,1.4): bx,by=coupe(int((m+e)/H));mur|=((max(i,a_) if 0 else i,max(j,b)) in bx) if dj else ((j,max(i,a_)) in by)
            if not mur: vu.add(c);Q.append((a_,b,h))
V=collections.defaultdict(list);[V[(i,j)].append(k/20) for i,j,k in vu];r=[]
for nom,x,y,z in PI:
    i,j=int(np.searchsorted(X,x)),int(np.searchsorted(Y,y));ok=any(abs(h-z)<.2 for u in range(-3,4) for w in range(-3,4) for h in V.get((i+u,j+w),[]));r.append((nom,ok))
print(n,'atteint :',', '.join(a for a,o in r if o),'| PAS ATTEINT :',', '.join(a for a,o in r if not o) or 'rien')
