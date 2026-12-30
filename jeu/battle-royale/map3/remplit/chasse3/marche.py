"""marche.py : des marcheurs simules sur toute la map posee (PRET, DATA, CARTE par l'environnement ; brouillons dans SORT, sinon ./tmp/).
  prepare        solides du jeu ranges par metre + points de depart (bots, coffres, butin, interieurs, tour de chaque objet)
  tour i/n       corps de 0,30 m x 1,65 m, 16 directions, pas de 25 cm, 12 m au plus, marche de 45 cm au plus
  juge i/n       chaque contact : quelque chose de visible a 35 cm ?  -> murs invisibles
  traverse i/n   chaque modele : grande face debout visible, sans solide, la ou un marcheur passe
  liens          chaque chemin de bot : porte ou escalier barre, et par quel objet
  bilan          tout reuni -> marche.json
  test           petit controle"""
import sys,os,json,math,re,time,glob;C3=os.path.dirname(os.path.abspath(__file__))+'/';S_=os.environ.get('SORT',C3+'tmp').rstrip('/')+'/';os.makedirs(S_,exist_ok=True)
sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions','/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/map3/remplit/chasse']
import monde;monde.G,monde.N,monde.O0=1.,1760,-760.                      # avant la premiere compilation de range_
from monde import *;from numba import prange;G,N,O0=1.,1760,-760.;RA,PAS,DIR,NP=.30,.25,16,48
NATUR=re.compile(r'^(arbre|sapin|buisson|souche|rocher|dt_herbe)')
MOL=re.compile(r'feuil|herbe|lierre|plante|toile|tissu|bache|rideau|filet|corde|grillage|fumee|eau|verre|vitre|lueur|lum|ombre|trace|fleur|paille|buis|haie|drapeau|camo|saule|haricot|_tom$|soleil|bandage',re.I);MOLM=re.compile(r'^(ca_linge|ca_haricots|ca_tournesols|lc_saule|dt_herbe)')      # ce qu'on a le droit de traverser
def prepare():
    T,K,OB=fait();R=np.array(json.load(open(PR+'m2_reseau.json'))['solides']);V=[]      # repere du jeu : z = -y
    for a,b,c,d,z0,z1 in R*np.array([1,-1,1,-1,1,1]): V+=[[[a,b,z0],[c,d,z0],[c,d,z1]],[[a,b,z0],[c,d,z1],[a,b,z1]]]
    T=[T,np.array(V,np.float32)];K=[K,np.full(len(V),len(OB),np.int32)];OB.append(('RESEAU',[0,0,0]))
    from voies_t import voies;v,_=voies(PR,('chaussee','bordure','ballast','dalle','platelage','maconnerie','passerelle'));T.append(v);K.append(np.full(len(v),len(OB),np.int32));OB.append(('ROUTE',[0,0,0]))      # portent, n'arretent pas
    for x,y,a,b,u0,v0,u1,v1,z,_ in C.get('souterrains') or []: e=[[x+u*a-w*b,y+u*b+w*a,z] for u,w in((u0,v0),(u1,v0),(u1,v1),(u0,v1))];T.append(np.array([[e[0],e[1],e[2]],[e[0],e[2],e[3]]],np.float32));K.append(np.full(2,len(OB)-1,np.int32))      # le jeu tient les pieds a ce niveau dans une cave
    T=np.concatenate(T);v=V=0;K=np.concatenate(K);c,L=range_(T)
    for n,o in (('T',T),('K',K),('c',c),('L',L),('H',np.load(E+'serre/sol_neuf.npz')['H'].astype('f4'))): np.save(S_+n,o)
    json.dump(OB,open(S_+'OB.json','w'));t=np.zeros(2561*2561,bool);t[np.array(C.get('trous') or [0])]=1;np.save(S_+'trou',t)
    D=[(*p[:3],0) for p in PL['bots']['points']]+[(*q[:3],1) for q in PL['coffres_fixes']]+[(*q[:3],1) for v in PL['butin_m'].values() for q in v['coffres']]+[(*q[:3],1) for v in PL['butin_m'].values() for q in v.get('butin',[])]
    for n,I in INST.items():
        if n not in KIT or NATUR.match(n): continue
        a=KIT[n][1]['assets'][n]
        for x0,y0,x1,y1,z0,z1 in a.get('dedans') or []:      # interieurs : tous les 2 m, chaque etage est trouve par le tour (depart a chaque metre de haut)
            g=np.array([(x,y,z,2) for x in np.arange(x0+.8,x1-.4,2.) for y in np.arange(y0+.8,y1-.4,2.) for z in np.arange(z0+.3,z1-.8,1.)]).reshape(-1,4)
            for q in I: w=tourne(g[:,None,:3],q)[:,0];D+=[(*p,2) for p in w]
        t=a.get('taille')
        if not t or t[5]-t[2]<.6 or not (a.get('col') or {}).get('n'): continue
        m=[(t[0]+t[3])/2,(t[1]+t[4])/2];h=[(t[3]-t[0])/2+1.1,(t[4]-t[1])/2+1.1];g=[]
        for k in range(2):
            for s in (-1,1):
                for u in np.linspace(-1,1,max(2,int(2*h[1-k]/3)+1)): p=[0,0,max(0,t[2])+.3];p[k]=m[k]+s*h[k];p[1-k]=m[1-k]+u*h[1-k];g.append(p)
        for q in I: w=tourne(np.array(g)[:,None],q)[:,0];D+=[(*p,3) for p in w]
    D=np.array(D,np.float32);np.save(S_+'D',D);print(len(T),'triangles',len(OB),'objets',len(L),'cases ; departs',np.bincount(D[:,3].astype(int)))
@njit
def appui(x,y,z,T,c,L,H,tr):
    """le dessus le plus haut sous z"""
    o=-1e9;i,j=int((x-O0)/G),int((y-O0)/G)
    if i<0 or j<0 or i>=N or j>=N: return o
    u,v=x+1280,1280-y;a,b=int(v),int(u);f,g=v-a,u-b;h=(H[a,b]*(1-g)+H[a,b+1]*g)*(1-f)+(H[a+1,b]*(1-g)+H[a+1,b+1]*g)*f
    if h<=z and not tr[a*2561+b]: o=h
    for r in range(c[i*N+j],c[i*N+j+1]):
        t=T[L[r]];ax,ay=t[0,0],t[0,1];bx,by=t[1,0],t[1,1];cx,cy=t[2,0],t[2,1];d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
        if abs(d)<1e-7: continue
        l1=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d;l2=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d;l3=1-l1-l2
        if l1<-.01 or l2<-.01 or l3<-.01: continue
        h=l1*t[0,2]+l2*t[1,2]+l3*t[2,2]
        if h<=z and h>o: o=h
    return o
@njit
def terre(x,y,H): u,v=x+1280,1280-y;a,b=int(v),int(u);return max(H[a,b],H[a,b+1],H[a+1,b],H[a+1,b+1])
@njit
def point(t,x,y,lo,hi):
    """le point du triangle le plus pres de (x,y) dans la tranche lo..hi : x, y, et de quelle hauteur a quelle hauteur il y a du solide la"""
    best=1e9;px,py=x,y;z0,z1=9e9,-9e9
    for s in range(25):      # 25 tranches horizontales : chacune coupe le triangle en un segment
        h=lo+(hi-lo)*s/24;n=0;ax=ay=bx=by=0.
        for e in range(3):
            p,q=t[e],t[(e+1)%3]
            if (p[2]>h)!=(q[2]>h):
                f=(h-p[2])/(q[2]-p[2]);u,v=p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f
                if n==0: ax,ay=u,v
                else: bx,by=u,v
                n+=1
        if n<2: continue
        ux,uy=bx-ax,by-ay;w=ux*ux+uy*uy;f=0. if w<1e-12 else min(1.,max(0.,((x-ax)*ux+(y-ay)*uy)/w));m=math.sqrt((ax+ux*f-x)**2+(ay+uy*f-y)**2)
        if m<best-.02: best=m;px,py=ax+ux*f,ay+uy*f;z0=z1=h
        elif m<best+.02: z0=min(z0,h);z1=max(z1,h)
    if z0>8e9:      # a plat, plus mince qu'une tranche
        z0=z1=(max(lo,min(t[0,2],t[1,2],t[2,2]))+min(hi,max(t[0,2],t[1,2],t[2,2])))/2;b=1e9
        for e in range(3):
            ax,ay=t[e,0],t[e,1];ux,uy=t[(e+1)%3,0]-ax,t[(e+1)%3,1]-ay;w=ux*ux+uy*uy;f=0. if w<1e-12 else min(1.,max(0.,((x-ax)*ux+(y-ay)*uy)/w));m=(ax+ux*f-x)**2+(ay+uy*f-y)**2
            if m<b: b=m;px,py=ax+ux*f,ay+uy*f
    return px,py,z0,z1
@njit
def touche(x,y,lo,hi,r,T,K,c,L,route,moi):
    """le solide le plus proche a moins de r : (distance, x, y, bas, haut, objet)"""
    B=np.full(6,0.);B[0]=9.;B[5]=-1
    for i in range(max(int((x-r-O0)/G),0),min(int((x+r-O0)/G),N-1)+1):
        for j in range(max(int((y-r-O0)/G),0),min(int((y+r-O0)/G),N-1)+1):
            for q in range(c[i*N+j],c[i*N+j+1]):
                k=L[q]
                if K[k]==route or K[k]==moi: continue
                t=T[k]
                if max(t[0,2],t[1,2],t[2,2])<lo or min(t[0,2],t[1,2],t[2,2])>hi or min(t[0,0],t[1,0],t[2,0])>x+r or max(t[0,0],t[1,0],t[2,0])<x-r or min(t[0,1],t[1,1],t[2,1])>y+r or max(t[0,1],t[1,1],t[2,1])<y-r: continue
                d=dplat(t,x,y,lo,hi)
                if d<r and d<B[0]:
                    px,py,z0,z1=point(t,x,y,lo,hi);B[0]=d;B[1]=px;B[2]=py;B[3]=z0;B[4]=z1;B[5]=K[k]
    return B
@njit(parallel=True)
def tours(D,T,K,c,L,H,tr,route,Z1,Z2):
    """par depart : etat (0 bon, 1 pas de sol, 2 dans un solide) ; par rayon : metres faits, contact, plus grande chute"""
    n=len(D);et=np.zeros(n,np.int8);lg=np.zeros((n,DIR),np.float32);ct=np.zeros((n,DIR,5),np.float32);ch=np.zeros((n,DIR,4),np.float32);ct[:,:,4]=-1
    for s in prange(n):
        x0,y0=D[s,0],D[s,1];f0=appui(x0,y0,D[s,2]+.5,T,c,L,H,tr)
        if f0<D[s,2]-1.3: et[s]=1;continue
        if touche(x0,y0,f0+.5,f0+1.65,RA,T,K,c,L,route,-1)[0]<RA: et[s]=2;continue
        for a in range(DIR):
            dx,dy=math.cos(a*2*math.pi/DIR)*PAS,math.sin(a*2*math.pi/DIR)*PAS;z=f0
            for p in range(1,NP+1):
                x,y=x0+dx*p,y0+dy*p;f=appui(x,y,z+.45,T,c,L,H,tr)
                if f<-1e8:
                    if terre(x,y,H)>=z: break      # un talus raide, ou la terre au bout d'une cave
                    ch[s,a,0]=99;ch[s,a,1]=x;ch[s,a,2]=y;ch[s,a,3]=z;break
                if z-f>ch[s,a,0]: ch[s,a,0]=z-f;ch[s,a,1]=x;ch[s,a,2]=y;ch[s,a,3]=z
                B=touche(x,y,max(f,z-1.)+.5,max(f,z-1.)+1.65,RA,T,K,c,L,route,-1)
                if B[0]<RA:
                    for k in range(5): ct[s,a,k]=B[k+1]
                    break
                z=f;lg[s,a]=p*PAS;i,j=int((x-O0)*2),int((y-O0)*2)
                if 0<=i<2*N and 0<=j<2*N:
                    if z<Z1[i,j]: Z1[i,j]=z
                    if z>Z2[i,j]: Z2[i,j]=z
    return et,lg,ct,ch
@njit
def inonde(x0,y0,z0,T,K,c,L,H,tr,route,saut,maxi):
    """cases de 25 cm atteintes (en sautant « saut » m) : (nombre, plus loin)"""
    W=65;vu=np.zeros((W,W,3),np.bool_);qx=np.zeros(maxi*4+9,np.int32);qy=qx.copy();qz=np.zeros(maxi*4+9);qx[0]=qy[0]=32;qz[0]=z0;a,b=0,1;loin=0.
    while a<b and a<maxi:
        i,j,z=qx[a],qy[a],qz[a];a+=1
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            k,l=i+u,j+v
            if k<0 or l<0 or k>=W or l>=W: return a,9.
            x,y=x0+(k-32)*PAS,y0+(l-32)*PAS;f=appui(x,y,z+saut,T,c,L,H,tr)
            if f<-1e8: continue
            e=min(2,max(0,int((f-z0)/2.5+1)))
            if vu[k,l,e]: continue
            vu[k,l,e]=True
            if touche(x,y,f+.5,f+1.65,RA-.03,T,K,c,L,route,-1)[0]<RA-.03: continue
            loin=max(loin,math.hypot(k-32,l-32)*PAS,abs(f-z0)*1.6)
            if b<len(qx): qx[b]=k;qy[b]=l;qz[b]=f;b+=1
    return a,loin
def charge(): return [np.load(S_+n+'.npy',mmap_mode='c') for n in 'TKcLH']+[np.load(S_+'trou.npy')]
def tour(i,n):
    A=charge();D=np.load(S_+'D.npy')[i::n];OB=json.load(open(S_+'OB.json'));ro=len(OB)-1;Z1=np.full((2*N,2*N),9e3,np.float32);Z2=-Z1;b=D[:,3]==2;D=np.concatenate([D[~b],D[b]]);b=int((~b).sum());R1=tours(D[:b],*A,ro,Z1,Z2);z1,z2=Z1.astype('f2'),Z2.astype('f2');R2=tours(D[b:],*A,ro,Z1,Z2);et,lg,ct,ch=[np.concatenate(q) for q in zip(R1,R2)];co=[]
    for s in np.where((et==0)&(D[:,3]<3)&((lg>=3).sum(1)<3))[0]:      # serre : peut-on en sortir ?
        z=appui(D[s,0],D[s,1],D[s,2]+.5,A[0],A[2],A[3],A[4],A[5]);k,l=inonde(D[s,0],D[s,1],z,*A,ro,1.1,3000)
        if l<4: co.append([*map(float,D[s]),int(k),round(float(l),2)])
    np.savez_compressed(S_+f'tour_{i}',D=D,z1=z1,z2=z2,et=et,lg=lg,ct=ct,ch=ch,Z1=Z1.astype('f2'),Z2=Z2.astype('f2'),co=np.array(co).reshape(-1,6));print(i,len(D),'departs ; sans sol, dans un solide',np.bincount(et,minlength=3)[1:],'metres',int(lg.sum()),'contacts',int((ct[:,:,4]>=0).sum()),'sans sortie',len(co),'vide',int((ch[:,:,0]>90).sum()))
def contacts():
    """contacts uniques (25 cm, meme objet) : x,y,bas,haut,objet"""
    f=S_+'contacts.npy'
    if not os.path.exists(f):
        P=np.concatenate([(lambda c:c[c[:,4]>=0])(np.load(g)['ct'].reshape(-1,5)) for g in sorted(glob.glob(S_+'tour_*.npz'))]);_,k=np.unique(np.c_[np.round(P[:,:3]/.25),P[:,4]].astype(np.int32),axis=0,return_index=True);np.save(f,P[k])
    return np.load(f)
def rayon(n): t=KIT[n][1]['assets'][n].get('taille') or [-30,-30,0,30,30,60];return math.hypot(max(abs(t[0]),abs(t[3])),max(abs(t[1]),abs(t[4])))
def local(P,q):      # l'inverse de tourne
    g=math.radians(q[3] if len(q)>3 else 0);s=q[4] if len(q)>4 and q[4] else 1;c,d=math.cos(g)/s,math.sin(g)/s;x,y=P[:,0]-q[0],P[:,1]-q[1];return np.c_[x*c+y*d,-x*d+y*c,(P[:,2]-q[2])/s],s
from scipy.spatial import cKDTree
def juge(i,n):
    """pour chaque part de modeles : quels contacts ont du visible a 35 cm (au bas, au milieu ou en haut du contact)"""
    P=contacts();ok=np.zeros(len(P),bool);TP=cKDTree(P[:,:2]);M=sorted(m for m in INST if m in KIT)[i::n];h=P[:,2:4]
    for m in M:
        r=rayon(m);TR=None
        for q in INST[m]:
            k=np.array(TP.query_ball_point(q[:2],r*(q[4] if len(q)>4 and q[4] else 1)+.4),int);k=k[~ok[k]] if len(k) else k
            if not len(k): continue
            if TR is None: v=vis(m)[0];TR=cKDTree(seme(v,.12)[0]) if len(v) else 0
            if TR==0: break
            for z in (h[k,0],h[k].mean(1),h[k,1]): p,s=local(np.c_[P[k,:2],z],q);ok[k]|=TR.query(p,distance_upper_bound=.36/s)[0]*s<=.35
    if i==0:      # ponts, bordures, murs de voie ; murs de soutien dessines ; troncs
        from voies_t import voies;v=voies(PR,('mur','couronne','taille','maconnerie','acier','passerelle','platelage','socle','pylone','bordure','dalle'))[0].astype(float)
        for a,b,c,d,z,f1,f2,*_ in C.get('soutiens') or []: v=np.concatenate([v,[[[a,b,f1],[c,d,f2],[c,d,z]],[[a,b,f1],[c,d,z],[a,b,z]]]])
        TR=cKDTree(seme(v,.15)[0])
        for z in (h[:,0],h.mean(1),h[:,1]): ok|=TR.query(np.c_[P[:,:2],z],distance_upper_bound=.36)[0]<=.35
        OB=json.load(open(S_+'OB.json'));t=np.array([o[0].startswith(('arbre','sapin')) for o in OB]);ok|=t[P[:,4].astype(int)]
        H=np.load(S_+'H.npy',mmap_mode='r');e=np.full(len(P),-99.)
        for a in range(8): x,y=P[:,0]+.5*math.cos(a*math.pi/4)+1280,1280-P[:,1]-.5*math.sin(a*math.pi/4);e=np.maximum(e,H[y.astype(int),x.astype(int)])
        ok|=e>=h[:,0]+.1      # un mur dont on voit la terre derriere
    np.save(S_+f'vu_{i}',ok);print(i,len(M),'modeles ;',len(P),'contacts, vus',int(ok.sum()))
def amas(p,d=.6):
    from scipy.sparse.csgraph import connected_components;from scipy.sparse import coo_matrix;pr=cKDTree(p).query_pairs(d,output_type='ndarray')
    return connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(len(p),)*2),directed=False) if len(pr) else (len(p),np.arange(len(p)))
def traverse(i,n):
    A=charge();OB=json.load(open(S_+'OB.json'));ro=len(OB)-1;Z=[np.load(g) for g in sorted(glob.glob(S_+'tour_*.npz'))];Z1=np.min([z['Z1'] for z in Z],0);Z2=np.max([z['Z2'] for z in Z],0);R=[]
    for m in sorted(m for m in INST if m in KIT and not NATUR.match(m) and not MOLM.match(m))[i::n]:
        v,M=vis(m);g=np.array([not MOL.search(x) for x in M],bool);v=v[g] if len(v) else v
        if not len(v): continue
        nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(nn,axis=1)+1e-12;v=v[abs(nn[:,2]/l)<.5];M=M[g][abs(nn[:,2]/l)<.5]
        if not len(v): continue
        p,k,a=seme(v,.15);s=col(m)
        if len(s): b=cKDTree(seme(s,.1)[0]).query(p,distance_upper_bound=.3)[0]>.29;p,k,a=p[b],k[b],a[b]
        if a.sum()<.3: continue
        if len(p)>60000: b=np.random.default_rng(1).choice(len(p),60000,False);a=a[b]*len(p)/60000;p,k=p[b],k[b]
        for r,q in enumerate(INST[m]):
            w=tourne(p[:,None],q)[:,0];x,y=((w[:,0]-O0)*2).astype(int),((w[:,1]-O0)*2).astype(int);b=(x>=0)&(y>=0)&(x<2*N)&(y<2*N);x,y=x.clip(0,2*N-1),y.clip(0,2*N-1);z=w[:,2];b&=((z>Z1[x,y]+.45)&(z<Z1[x,y]+1.7))|((z>Z2[x,y]+.45)&(z<Z2[x,y]+1.7))
            if a[b].sum()<.3: continue
            w=w[b];ab,kb=a[b],k[b];d=libres(w.astype(np.float32),*A[:4],ro);w,ab,kb=w[d],ab[d],kb[d]
            if ab.sum()<.3: continue
            nb,lab=amas(w,.35)
            for c in range(nb):
                j=lab==c;e=np.ptp(w[j],0)
                if e[2]>=.6 and math.hypot(e[0],e[1])>=.5 and ab[j].sum()>=.3: R.append([round(float(ab[j].sum()),2),m,r,*[round(float(u),2) for u in w[j].mean(0)],round(math.hypot(e[0],e[1]),2),round(float(e[2]),2),str(M[np.bincount(kb[j]).argmax()])])
    json.dump(R,open(S_+f'trav_{i}.json','w'));print(i,len(R),'faces traversees',len({r[1] for r in R}),'modeles')
@njit(parallel=True)
def libres(P,T,K,c,L,ro):
    o=np.zeros(len(P),np.bool_)
    for q in prange(len(P)): o[q]=touche(P[q,0],P[q,1],P[q,2]-.12,P[q,2]+.12,.3,T,K,c,L,ro,-1)[0]>=.3
    return o
@njit(parallel=True)
def suit(P,Q,T,K,c,L,H,tr,ro):
    """un corps va de P a Q tout droit, puis en s'ecartant de 30 cm : 0 passe ; sinon l'objet qui barre et ou"""
    o=np.zeros((len(P),4),np.float32);o[:,0]=-1
    for q in prange(len(P)):
        dx,dy=Q[q,0]-P[q,0],Q[q,1]-P[q,1];l=math.hypot(dx,dy)
        if l<.1: continue
        for e in (0.,.3,-.3):
            m=int(l/.2)+1;z=P[q,2];bon=True
            for i in range(m+1):
                g=min(1.,min(i,m-i)*.4);x=P[q,0]+dx*i/m-dy/l*e*g;y=P[q,1]+dy*i/m+dx/l*e*g;f=appui(x,y,z+.5,T,c,L,H,tr)
                if f>-1e8 and f>z-1.5: z=f
                B=touche(x,y,z+.5,z+1.65,.27,T,K,c,L,ro,-1)
                if B[0]<.27:
                    if e==0.: o[q,0]=B[5];o[q,1]=x;o[q,2]=y;o[q,3]=z
                    bon=False;break
            if bon: o[q,0]=-1;break
    return o
def liens():
    A=charge();OB=json.load(open(S_+'OB.json'));B=PL['bots'];Q=np.array([p[:3] for p in B['points']],np.float32);L_=np.array([l[:2] for l in B['liens']],int);o=suit(Q[L_[:,0]],Q[L_[:,1]],*A,len(OB)-1);k=o[:,0]>=0
    R=[[OB[int(a[0])][0],*[round(float(v),2) for v in a[1:]],[round(v,2) for v in OB[int(a[0])][1][:3]],int(i)] for i,a in zip(np.where(k)[0],o[k])];json.dump(R,open(S_+'liens.json','w'));import collections;print(len(L_),'chemins, barres',len(R),collections.Counter(r[0] for r in R).most_common(25))
def bilan():
    P=contacts();ok=np.any([np.load(g) for g in glob.glob(S_+'vu_*.npy')],0);OB=json.load(open(S_+'OB.json'));I=[];MV=[];Z=[np.load(g) for g in sorted(glob.glob(S_+'tour_*.npz'))]
    for o in np.unique(P[~ok,4]):
        p=P[(~ok)&(P[:,4]==o)];nb,lab=amas(p[:,:3])
        for c in range(nb): q=p[lab==c];(MV if OB[int(o)][0] in KIT and KIT[OB[int(o)][0]][1]['assets'][OB[int(o)][0]].get('vie') else I).append([len(q),OB[int(o)][0],*[round(float(v),2) for v in [*q[:,:2].mean(0),q[:,2:4].mean()]],round(float(np.hypot(*np.ptp(q[:,:2],0))),2),OB[int(o)][1][:5]])
    co=np.concatenate([z['co'] for z in Z]);a,b=((co[:,:2]-O0)*2).astype(int).T;z1=np.min([z['z1'] for z in Z],0)[a,b];z2=np.max([z['z2'] for z in Z],0)[a,b];co=co[(co[:,3]<2)|(abs(co[:,2]-z1)<1.)|(abs(co[:,2]-z2)<1.)];vi=np.concatenate([z['ch'].reshape(-1,4) for z in Z]);vi=vi[vi[:,0]>90];et=sum(np.bincount(z['et'],minlength=3) for z in Z);k=np.concatenate([z['D'][z['et']==2] for z in Z]);kk=k[k[:,3]<2]
    TR=sorted(sum([json.load(open(g)) for g in glob.glob(S_+'trav_*.json')],[]),reverse=True);LI=json.load(open(S_+'liens.json')) if os.path.exists(S_+'liens.json') else []
    J={'marcheurs':int(et.sum()),'metres':int(sum(z['lg'].sum() for z in Z)),'contacts':len(P),'invisibles':sorted(I,reverse=True),'mouvants':MV,'traverses':TR,'sans_sortie':co.tolist(),'vide':np.unique(np.round(vi[:,1:]),axis=0).tolist(),'depart_dans_solide':kk.tolist(),'liens_barres':LI};json.dump(J,open(S_+'marche.json','w'));print({a:(b if isinstance(b,int) else len(b)) for a,b in J.items()})
def test():      # un sol, un mur a 2 m a l'est, une marche de 40 cm a 1 m au nord, un trou a l'ouest
    def m(a,b,z0,z1): return [[[*a,z0],[*b,z0],[*b,z1]],[[*a,z0],[*b,z1],[*a,z1]]]
    d=lambda x0,y0,x1,y1,z:[[[x0,y0,z],[x1,y0,z],[x1,y1,z]],[[x0,y0,z],[x1,y1,z],[x0,y1,z]]]
    T=np.array(m((2,-3),(2,3),50,53)+d(-1,-20,20,1,50)+d(-1,1,20,20,50.4),np.float32);K=np.zeros(len(T),np.int32);c,L=range_(T);H=np.full((2561,2561),0.,np.float32);tr=np.ones(2561*2561,bool);Z=np.zeros((2*N,2*N),np.float32)
    et,lg,ct,ch=tours(np.array([[0,0,50,0]],np.float32),T,K,c,L,H,tr,9,Z,Z.copy());assert et[0]==0 and abs(lg[0,0]-1.5)<.3 and abs(ct[0,0,0]-2)<.01 and lg[0,4]==12 and ch[0,8,0]==99 and ct[0,8,4]==-1,(lg,ct);print('controle bon')
if __name__=='__main__':
    a=sys.argv[1];t0=time.time();globals()[a](*(map(int,sys.argv[2].split('/')) if len(sys.argv)>2 else ()));import resource;print(a,round(time.time()-t0),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo')
