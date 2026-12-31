"""percees.py : la terre ne perce aucune chaussee, aucun trottoir, aucun quai. Mesure exacte (vrais triangles du sol du jeu, terrain27.js : la diagonale tourne) et correction.
lis_formes(dossier) -> formes ; surfaces(formes) -> S ; mesure(H,S) ; corrige(H,S,C). `python percees.py [pret]` mesure une map posee."""
import json,gzip,math,os,sys,time,numpy as np
from numba import njit
from scipy.ndimage import label,binary_dilation,maximum_filter
N,R_=2561,1280;JX,JY,JR=165.,70.,822.;E=.25;X0,Y0=JX-JR-4,JY+JR+4;M=int(2*(JR+4)/E)+1      # trame : x=X0+j*E, y=Y0-i*E ; un point sur 4 est un point du sol
@njit(cache=True)
def sol(H,x,y,p):
    """hauteur du sol DESSINE, points tous les p metres (1, 2, 4… : terrain27.js, indices)"""
    a=(R_-y)/p;b=(x+R_)/p;i=int(a);j=int(b);m=(H.shape[0]-1)//p;i=min(max(i,0),m-1);j=min(max(j,0),m-1);t=a-i;s=b-j;h00=H[i*p,j*p];h01=H[i*p,j*p+p];h10=H[i*p+p,j*p];h11=H[i*p+p,j*p+p]
    if (i+j)&1: return h00+s*(h01-h00)+t*(h10-h00) if s+t<=1 else h11+(1-s)*(h10-h11)+(1-t)*(h01-h11)
    return h00+t*(h10-h00)+s*(h11-h10) if t>=s else h00+s*(h01-h00)+t*(h11-h01)
def lis_formes(d):
    """[(nom, points (x,y,h), triangles, metres depuis le bord ou None)]"""
    J=json.load(open(d+'m2_voies.json'));B=gzip.open(d+'m2_voies.bin.gz').read();return [decode(f,B) for f in J if genre(f['n'])]
def genre(n): return {'chaussee':1,'dalle':2,'bordure':2,'platelage':2,'passerelle':2,'ballast':3}.get(n.split()[0],0)
def decode(f,B):
    w=4 if f['nv']>65535 else 2;P=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);b=np.frombuffer(B,'<i2',f['nv']*4,f['b']).reshape(-1,4)[:,0]/100. if f['m'].startswith('sol_') else np.full(f['nv'],9.)
    return f['n'],np.stack([P[:,0],-P[:,2],P[:,1]],1),np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3).astype('i4'),b
@njit(cache=True)
def _pose(P,I,b,g,HA,LO,KI,passe,X0,Y0,E):
    n,m=HA.shape
    for q in range(len(I)):
        a,c,d=I[q];ax,ay,ah=P[a];bx,by,bh=P[c];cx,cy,ch=P[d];D=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if abs(D)<1e-7: continue
        gx=((bh-ah)*(cy-ay)-(ch-ah)*(by-ay))/D;gy=((ch-ah)*(bx-ax)-(bh-ah)*(cx-ax))/D;pe=gx*gx+gy*gy;k=g
        if pe>1.5: continue
        if g==3 and pe>.09: k=4       # le flanc du ballast descend dans la terre : normal
        j0=max(0,int(math.ceil((min(ax,bx,cx)-X0)/E-1e-6)));j1=min(m-1,int((max(ax,bx,cx)-X0)/E+1e-6));i0=max(0,int(math.ceil((Y0-max(ay,by,cy))/E-1e-6)));i1=min(n-1,int((Y0-min(ay,by,cy))/E+1e-6))
        for i in range(i0,i1+1):
            y=Y0-i*E
            for j in range(j0,j1+1):
                x=X0+j*E;w1=((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/D;w2=((bx-ax)*(y-ay)-(x-ax)*(by-ay))/D
                if w1<-1e-4 or w2<-1e-4 or w1+w2>1.0001: continue
                if g==1 and b[a]+w1*(b[c]-b[a])+w2*(b[d]-b[a])<-.05: continue      # la frange fondue du bord
                h=ah+gx*(x-ax)+gy*(y-ay)
                if passe==0:
                    if h>HA[i,j]: HA[i,j]=h;KI[i,j]=k
                elif h<HA[i,j]-1.5 and h>LO[i,j]: LO[i,j]=h
def surfaces(F,quais=()):
    """HA = dessus de ce qui couvre le sol, LO = la chaussee qui passe dessous (sous un pont), KI = genre du dessus"""
    HA=np.full((M,M),-999.,'f4');LO=np.full((M,M),-999.,'f4');KI=np.zeros((M,M),'u1');F=list(F)+[('quai',P,I,np.full(len(P),9.)) for P,I in quais]
    for p in(0,1):
        for n,P,I,b in F: _pose(P,I,b,genre(n) or 5,HA,LO,KI,p,X0,Y0,E)
    return HA,LO,KI
@njit(cache=True)
def _mesure(H,HA,LO,KI,BM,PO,p,X0,Y0,E,JX,JY,JR,OUT,seuil,air):
    """OUT : 1 = la terre perce, 2 = bord en l'air ; rend (points de chaussee, points perces, pire)"""
    n,m=HA.shape;nb=0;c=0;pire=0.
    for i in range(1,n-1):
        y=Y0-i*E
        for j in range(1,m-1):
            if HA[i,j]<-900: continue
            x=X0+j*E
            if (x-JX)**2+(y-JY)**2>JR*JR: continue
            g=sol(H,x,y,p);nb+=1;e=-9.
            if KI[i,j]!=4: e=g-HA[i,j]
            if LO[i,j]>-900: e=g-LO[i,j] if g<HA[i,j]-.6 else e
            if e>seuil: OUT[i,j]=1;c+=1;pire=max(pire,e)
            elif air>0 and LO[i,j]<-900 and not PO[i,j] and HA[i,j]-g>air and BM[i,j]>g+.1 and (HA[i-1,j]<-900 or HA[i+1,j]<-900 or HA[i,j-1]<-900 or HA[i,j+1]<-900): OUT[i,j]=2
    return nb,c,pire
@njit(cache=True)
def _murs(P,I,BM,X0,Y0,E):
    n,m=BM.shape
    for q in range(len(I)):
        a,b,c=I[q];u=P[b]-P[a];v=P[c]-P[a];z=u[0]*v[1]-u[1]*v[0];l=math.sqrt((u[1]*v[2]-u[2]*v[1])**2+(u[2]*v[0]-u[0]*v[2])**2+z*z)
        if l<1e-9 or abs(z)>.5*l: continue
        bas=min(P[a,2],P[b,2],P[c,2])
        for r,s in((a,b),(b,c),(c,a)):
            k=int(math.hypot(P[r,0]-P[s,0],P[r,1]-P[s,1])/E*2)+1
            for w in range(k+1):
                x=P[r,0]+(P[s,0]-P[r,0])*w/k;y=P[r,1]+(P[s,1]-P[r,1])*w/k;i=int(round((Y0-y)/E));j=int(round((x-X0)/E))
                for d in range(-2,3):
                    for e in range(-2,3):
                        if 0<=i+d<n and 0<=j+e<m and bas<BM[i+d,j+e]: BM[i+d,j+e]=bas
def murs(d):
    """trame : pied le plus bas d'un mur, d'une bordure ou d'un socle a moins de 50 cm (999 = rien)"""
    BM=np.full((M,M),999.,'f4');J=json.load(open(d+'m2_voies.json'));B=gzip.open(d+'m2_voies.bin.gz').read()
    for f in J:
        if f['n'].split()[0] in('bordure','socle','mur','taille','maconnerie','voute','couronne','acier'): _,P,I,_b=decode(f,B);_murs(P,I,BM,X0,Y0,E)
    return BM
def ponts(W,marge=1.6):
    """trame : sur ou juste au bout d'un pont, d'un tunnel (rien n'y est « en l'air »)"""
    O=np.zeros((M,M),bool)
    for w in W:
        r=w['l']/2+marge;q=int(r/E)+1;d=np.hypot(*np.mgrid[-q:q+1,-q:q+1])*E<=r;f=np.array([c!='0' for c in w['f']]);f|=np.convolve(f,np.ones(5),'same')>0
        for (x,z),u in zip(w['P'],f):
            i,j=int(round((Y0+z)/E)),int(round((x-X0)/E))
            if u and q<i<M-q-1 and q<j<M-q-1: O[i-q:i+q+1,j-q:j+q+1]|=d
    return O
def amas(m,H,S,p=1,mini=1,noms=None):
    """regroupe a 2 m pres : [(m2, pire, x, y)]"""
    HA,LO,_=S;I=np.argwhere(m)
    if not len(I): return []
    pe=np.zeros((M//8+3,M//8+3),bool);pe[I[:,0]//8+1,I[:,1]//8+1]=1;l,_=label(pe,np.ones((3,3)));g=l[I[:,0]//8+1,I[:,1]//8+1];r=np.argsort(g,kind='stable');I,g=I[r],g[r];c=np.r_[0,np.flatnonzero(np.diff(g))+1,len(g)];o=[]
    for a,b in zip(c,c[1:]):
        if b-a<mini: continue
        v=[]
        for i,j in I[a:b]:
            s=sol(H,X0+j*E,Y0-i*E,p);v.append(s-(LO[i,j] if LO[i,j]>-900 and s<HA[i,j]-.6 else HA[i,j]))
        k=int(np.argmax(np.abs(v)));o.append((round((b-a)*E*E,2),round(float(v[k]),2),round(float(X0+I[a+k][1]*E),1),round(float(Y0-I[a+k][0]*E),1)))
    return sorted(o,key=lambda a:-abs(a[1]))
def falaises(H,S,BM,PO,nom=None,mots='',detail=6):
    from apres_sol import pas,edt
    c=S[0]>-900;so=au_metre(c);s=pas(H);i,j=int(R_-Y0),int(X0+R_);mur=np.zeros((N,N),bool);b=BM[::4,::4];mur[i:i+b.shape[0],j:j+b.shape[1]]=b<900;y=(R_-np.arange(N))[:,None];x=(np.arange(N)-R_)[None]
    m=(s>1.6)&(edt(~so)<=4)&~so&~binary_dilation(mur,iterations=2)&~binary_dilation(au_metre(PO),iterations=2)&(np.hypot(x-JX,y-JY)<JR)&(H>.3);l,n=label(binary_dilation(m,iterations=2));I=np.argwhere(m);g=l[m];o=[]
    for k in range(1,n+1): q=I[g==k];v=s[q[:,0],q[:,1]];a=int(np.argmax(v));o.append((len(q),round(float(v[a]),2),int(q[a][1]-R_),int(R_-q[a][0])))
    o.sort(key=lambda a:-a[0]*a[1]);print(mots,'falaise nue a moins de 4 m d une route (> 1,6 m sur 2 m) :',len(o),'endroits,',int(m.sum()),'m2 ; plus de 2,5 m :',sum(a[1]>2.5 for a in o))
    for a in o[:detail]: print('     ',*a,nom(a[2],a[3]) if nom else '')
    return o
def mesure(H,S,BM,PO,mots='',detail=6,air=.15,nom=None,seuil=0.,D=None,L=None):
    h_=H.astype('f4');D=h_ if D is None else D.astype('f4');L=h_ if L is None else L.astype('f4');O={}      # D, L : ce qui est dessine de pres et de loin (dessous, tranchees)
    for p in(1,2,4,8):
        H=h_ if p==1 else D if p==2 else L
        OUT=np.zeros((M,M),'u1');nb,c,pire=_mesure(H,*S,BM,PO,p,X0,Y0,E,JX,JY,JR,OUT,seuil,air if p==1 else 0.);A=amas(OUT==1,H,S,p);O[p]=A
        print(mots,'terre qui perce, grain %d m :'%p,len(A),'endroits, %.1f m2 sur %d (%.2f %%), pire %.2f m'%(c*E*E,nb*E*E,100*c/nb,pire),'; plus de 5 cm :',sum(a[1]>.05 for a in A))
        if p==1:
            B=amas(OUT==2,H,S,1);O['air']=B;print(mots,'bord en l air (> %d cm) :'%(air*100),len(B),'endroits,',round((OUT==2).sum()*E),'m ; plus de 35 cm :',sum(a[1]<-.35 for a in B),'; plus de 1 m :',sum(a[1]<-1 for a in B))
            for t,l_ in(('perce',A),('air',B)):
                for a in l_[:detail]: print('     ',t,*a,nom(a[2],a[3]) if nom else '')
    return O
@njit(cache=True)
def _abaisse(H,X,h,Q,p,it,X0,Y0,E):
    """chaque point X (ligne, colonne de la trame) passe a h au plus ; ce sont les points du sol les plus libres (Q) qui descendent"""
    m=(H.shape[0]-1)//p;w=np.zeros(4);nb=0
    for t in range(it):
        nb=0
        for q in range(len(X)):
            x=X0+X[q,1]*E;y=Y0-X[q,0]*E;a=(R_-y)/p;b=(x+R_)/p;i=min(max(int(a),0),m-1);j=min(max(int(b),0),m-1);u=a-i;s=b-j
            poids(i,j,u,s,w);g=w[0]*H[i*p,j*p]+w[1]*H[i*p,j*p+p]+w[2]*H[i*p+p,j*p]+w[3]*H[i*p+p,j*p+p];e=g-h[q]
            if e<=1e-4: continue
            d=w[0]**2*Q[i*p,j*p]+w[1]**2*Q[i*p,j*p+p]+w[2]**2*Q[i*p+p,j*p]+w[3]**2*Q[i*p+p,j*p+p]
            l=(w[0]**2 if Q[i*p,j*p]>0 else 0.)+(w[1]**2 if Q[i*p,j*p+p]>0 else 0.)+(w[2]**2 if Q[i*p+p,j*p]>0 else 0.)+(w[3]**2 if Q[i*p+p,j*p+p]>0 else 0.)
            if l<.12: continue      # un point presque sans poids ne porte pas la correction tout seul
            nb+=1;e*=1.02/d;H[i*p,j*p]-=e*w[0]*Q[i*p,j*p];H[i*p,j*p+p]-=e*w[1]*Q[i*p,j*p+p];H[i*p+p,j*p]-=e*w[2]*Q[i*p+p,j*p];H[i*p+p,j*p+p]-=e*w[3]*Q[i*p+p,j*p+p]
        if not nb: break
    return nb
@njit(cache=True)
def poids(i,j,u,s,w):
    """la part des 4 points (i,j) (i,j+1) (i+1,j) (i+1,j+1) dans le triangle ou tombe (u,s)"""
    if (i+j)&1:
        if s+u<=1: w[0]=1-s-u;w[1]=s;w[2]=u;w[3]=0
        else: w[0]=0;w[1]=1-u;w[2]=1-s;w[3]=s+u-1
    elif u>=s: w[0]=1-u;w[1]=0;w[2]=u-s;w[3]=s
    else: w[0]=1-s;w[1]=s-u;w[2]=0;w[3]=u
def au_metre(m,f=np.any):
    """trame -> points du sol : vrai si un point de la trame l'est a moins de 50 cm (np.any) ou si tous le sont a moins de 1 m (np.all)"""
    r=2 if f is np.any else 4;P=np.pad(m,r,constant_values=False);o=None
    for a in range(-r,r+1,1 if r==2 else 2):
        for b in range(-r,r+1,1 if r==2 else 2): v=P[r+a:r+a+M:4,r+b:r+b+M:4];o=v.copy() if o is None else (o|v if f is np.any else o&v)
    G=np.zeros((N,N),bool);i,j=int(R_-Y0),int(X0+R_);G[i:i+o.shape[0],j:j+o.shape[1]]=o;return G
MARGE,BORD=.04,.12
def corrige(H,S,BM,PO,tenu,lit,parle=True):
    """change H sur place. tenu = points que le sol ne doit pas quitter (batiments, gros objets) ; lit = riviere, lac, mer. Rend (dessous, tranchees) : ce qui se dessine plus bas, de pres et de loin."""
    from apres_sol import _relache,edt,pas
    t0=time.time();HA,LO,KI=S;av=H.copy();c=HA>-900;w=c&(KI!=4);X=np.argwhere(w|(LO>-900)).astype('i4');a,b=X[:,0],X[:,1];h=np.where(LO[a,b]>-900,LO[a,b],HA[a,b]).astype('f8')-MARGE;so=au_metre(c);dedans=au_metre(c,np.all)
    ce=np.zeros((N,N),bool);y=(R_-np.arange(N))[:,None];x=(np.arange(N)-R_)[None];ce[:]=np.hypot(x-JX,y-JY)<JR+3;Q=np.where(tenu|lit,.05,1.)*ce
    v=c&~PO&(LO<-900)&~(np.roll(c,1,0)&np.roll(c,-1,0)&np.roll(c,1,1)&np.roll(c,-1,1));Y=np.argwhere(v).astype('i4');g=np.array([sol(H,X0+j*E,Y0-i*E,1) for i,j in Y]);k=BM[Y[:,0],Y[:,1]]>g+.1;Y=Y[k];hy=HA[Y[:,0],Y[:,1]].astype('f8');Qr=(ce&~tenu&~lit).astype('f8')
    pont=au_metre(PO);libre=ce&~so&~binary_dilation(tenu)&~lit&~pont
    for tour,(p,it) in enumerate(((.70,300),(.75,200),(.80,150),(0,0))):
        for q in range(12):
            n=_abaisse(H,X,h,Q,1,40,X0,Y0,E);G=-H;r=_abaisse(G,Y,-(hy-BORD+.03),Qr,1,1,X0,Y0,E);H[:]=-G
        n=_abaisse(H,X,h,Q,1,400,X0,Y0,E)
        if p:
            s=pas(H);dro=edt(~so);d=(s>1.6)&(dro<5)&libre;r=np.zeros((N,N),'f4')
            z=np.where(d,s,0)
            for q in(4,8,14,20): r=np.maximum(r,(maximum_filter(z,2*q+1)*2.4+2>q)*maximum_filter(d,2*q+1)*q)
            m=(edt(~d)<=r)&libre;m[:2]=m[-2:]=0;m[:,:2]=m[:,-2:]=0;I,J=np.nonzero(m);_relache(H,I,J,np.full(len(I),p),it)
        if parle: print('   tour',tour,'reste a percer',n,'a relever',r if np.isscalar(r) else '','marches',int(d.sum()),'terrain repris',len(I),round(time.time()-t0,1),'s')
    e=H-av;print('   sol change : %d m2, descendu de plus de 50 cm : %d, monte : %d, au plus %.1f / %.1f m'%((abs(e)>.02).sum(),(e<-.5).sum(),(e>.5).sum(),e.min(),e.max()),'; sous un objet tenu :',int(((abs(e)>.1)&tenu).sum()))
    # de loin le jeu saute des points : ceux qui sont sous la route se dessinent plus bas, on ne marche pas dessus
    k4=np.arange(N)%64==0;couture=(k4[:,None]|k4[None])&~dedans;Q2=1.*(dedans&ce);D=H.copy();_abaisse(D,X,h-.0,Q2,2,200,X0,Y0,E)
    L=H.copy();Q4=np.where(so,1.,.35)*ce*~couture
    for p in(8,4): _abaisse(L,X,h,Q4,p,200,X0,Y0,E)
    li=lambda A,pa,s_:[u for k in np.flatnonzero((H-A>s_).ravel()) for u in(int(k),round(float(A.ravel()[k]),2))]
    return D,L,li(D,2,.01),li(L,4,.02)
@njit(cache=True)
def _pieds(T,H,G,X0,Y0,E):
    """trame : la ou un modele touche le sol (entre 1,2 m dessous et 60 cm dessus)"""
    n,m=G.shape
    for q in range(len(T)):
        A=T[q,0];u=T[q,1]-A;v=T[q,2]-A;l=max(math.hypot(u[0],u[1]),math.hypot(v[0],v[1]),math.hypot(u[0]-v[0],u[1]-v[1]));k=min(400,int(l/.35)+1)
        for a in range(k+1):
            for b in range(k+1-a):
                x=A[0]+(u[0]*a+v[0]*b)/k;y=A[1]+(u[1]*a+v[1]*b)/k;z=A[2]+(u[2]*a+v[2]*b)/k;i=int(round((Y0-y)/E));j=int(round((x-X0)/E))
                if 0<=i<n and 0<=j<m and not G[i,j] and -1.2<z-sol(H,x,y,1)<.6: G[i,j]=1
TENU='/tmp/claude-0/s/676820219990/scratchpad/equipes/voies/tenu_exact.npz'
def tenu(d,H):
    """les vrais triangles des batiments, murs et gros objets de la map posee (final/flotte.py les lit) -> TENU : pieds (au metre), murs (pied le plus bas, trame)"""
    F='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/flotte.py';av=sys.argv;sys.argv=['flotte',d,'165,70','830'];g={'__name__':'x'};exec(compile(open(F).read().split("\n# les triangles presque verticaux")[0],F,'exec'),g);sys.argv=av
    petit=('gu_','ca_panneau','ca_affiche','ca_tournesols','barriere','feu_','mo_','auto','rp_','break','camion');T=[]
    for n,q in g['IN']:
        c=g['CO'][n]
        if len(c) and (n.startswith('entrepot') or 'mur' in n or not n.startswith(petit) and np.ptp(c[...,0])>2.2 and np.ptp(c[...,1])>2.2): T.append(g['tourne'](c,q))
    T=np.concatenate(T);G=np.zeros((M,M),bool);H=H.astype('f8');_pieds(T,H,G,X0,Y0,E);BM=np.full((M,M),999.,'f4');_murs(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),BM,X0,Y0,E);np.savez_compressed(TENU,pieds=au_metre(G),murs=BM);print('tenu :',len(T),'triangles,',int(au_metre(G).sum()),'m2 de pieds')

def nommeur(W):
    from scipy.spatial import cKDTree
    A=np.concatenate([np.array(w['P'])*[1,-1] for w in W]);K=np.concatenate([np.full(len(w['P']),i) for i,w in enumerate(W)]);T=cKDTree(A);return lambda x,y:W[K[T.query((x,y))[1]]]['nom']
def charge(d,dc=None):
    C=json.load(open(d+'m2_carte.json'));t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/beton/donnees/lieu_bf.py',encoding='utf8').read();g=dict(np=np,gzip=gzip,N=N);exec('def lis_sol'+t.split('def lis_sol')[1].split('PIED=')[0],g);H,K=g['lis_sol'](d+'m2_sol.bin.gz',C);return C,H,K
if __name__=='__main__':
    t0=time.time();d=(sys.argv[1].rstrip('/')+'/') if len(sys.argv)>1 and '/' in sys.argv[1] else '/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/'
    C,H,_=charge(d);W=json.load(open(d+'m2_reseau.json'))['W'];S=surfaces(lis_formes(d));print('surfaces',round(time.time()-t0,1),'s');'tenu' in sys.argv and tenu(d,H);BM,PO=murs(d),ponts(W);z=np.load(TENU);BM=np.minimum(BM,z['murs']);NO=nommeur(W);mesure(H,S,BM,PO,'AVANT',0);falaises(H,S,BM,PO,NO,'AVANT',0)
    if 'corrige' in sys.argv:
        V='/tmp/claude-0/s/676820219990/scratchpad/equipes/voies/';z=z['pieds'];b=np.load(V+'base.npz');lit=(b['dr']<5)|((b['eau']>0)&(b['dr']>16.5)&(H<b['eau']+.1))|(H<0);H=H.astype('f8');D,L,a,c=corrige(H,S,BM,PO,z,lit);print('dessous',len(a)//2,len(json.dumps(a))//1000,'ko ; tranchees',len(c)//2,len(json.dumps(c))//1000,'ko');np.savez(V+'../nuit/sols/essai.npz',H=H.astype('f4'),D=D.astype('f4'),L=L.astype('f4'));mesure(H,S,BM,PO,'APRES sol',24,nom=NO);falaises(H,S,BM,PO,NO,'APRES',24);mesure(D,S,BM,PO,'APRES dessous',0);mesure(L,S,BM,PO,'APRES tranchees',0);sys.exit()
    mesure(H,S,BM,PO,detail=int(os.environ.get('DETAIL','14')),nom=NO);print(round(time.time()-t0,1),'s')
