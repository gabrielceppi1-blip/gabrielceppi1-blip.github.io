"""python3 repare.py [ids] : the eight places repaired → brut/<id>, then scintille.cjs, then neuf_f/ (light files of the game)"""
import sys,subprocess;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v2/esc/outils')
from forme import *
from manque import cherche,semis,cKDTree,lieux
def tetes(F,sans=(),avec=(),R=1.2):
    """beams, roofs and vaults the head went through: they stop it now"""
    V,M,C,q,I,j=cherche(F.i);ok=np.array([m.startswith('gros') and m[5:] not in sans or m.startswith('menu') and m[5:] in avec for m in M]);k=ok[I];
    if not k.any(): return
    n=0
    for m in sorted({M[t] for t in I[k]}):
        T=V[M==m];P,J=semis(T,.10);A=cKDTree(semis(F.T,.10)[0]);loin=A.query(P)[0]>.09;pr=cKDTree(q[k&(M[I]==m)]).query(P)[0]<R;t=np.unique(J[loin&pr]);F.plus.append(T[t]);n+=len(t);F.dit.append(f'{m[5:]} {len(t)}')
    F.dit.append(f'têtes : {n} triangles')
def ponts(F,haut=2.8,dit=True):
    """a thing that reaches the edge of the place: the gap behind it is filled, so that nobody is squeezed into it"""
    C=lieux(F.i);L=np.array(F.J['carte']['lim'],float);Q=np.concatenate([F.T[~F.hors],*F.plus]);mi=np.minimum(abs(abs(Q[:,:,0]).max(1)-0),99);Q=Q[(abs(Q[:,:,0]).max(1)>abs(L[:,0]).max()-3.2)|(abs(Q[:,:,1]).max(1)>abs(L[:,1]).min()-3.4)];A=cKDTree(semis(Q,.06)[0]);n=len(L);ce=L.mean(0)
    for e in range(n):
        a,b=L[e],L[(e+1)%n];l=np.linalg.norm(b-a);u=(b-a)/l;w=np.array([-u[1],u[0]]);w=w if (ce-a)@w>0 else -w;s=np.arange(.3,l-.3,.05);X=a+u*s[:,None]+w*.55
        near=C[abs((C[:,:2]-a)@w-.55)<.7];
        for niv in np.unique(np.round(near[:,2]/.5)*.5):
            c=near[abs(near[:,2]-niv)<.3]
            if len(c)<3: continue
            sc=(c[:,:2]-a)@u;z=float(np.median(c[:,2]));la=np.array([(abs(sc-q)<1.1).any() for q in s])
            pris=np.zeros(len(s),bool)
            for h in np.arange(.55,1.6,.12): pris|=A.query(np.c_[X,np.full(len(s),z+h)])[0]<.27
            i=0
            while i<len(s):
                if not pris[i]: i+=1;continue
                j=i
                while j+1<len(s) and pris[j+1]: j+=1
                s0,s1=s[i],s[j];libre=(i>0 and la[max(0,i-6):i].any()) or (j<len(s)-1 and la[j+1:j+7].any());i=j+1
                if not libre or s1-s0>9: continue
                q0,q1=s0+(.26 if s0>.35 else -.6),s1-(.26 if s1<l-.35 else -.6)
                if q1-q0<.04: m=(q0+q1)/2;q0,q1=m-.03,m+.03
                p=[a+u*q0+w*.60,a+u*q1+w*.60,a+u*q1-w*.9,a+u*q0-w*.9]
                d1,d2=p[1]-p[0],p[2]-p[0]
                if d1[0]*d2[1]-d1[1]*d2[0]<0: p=p[::-1]
                g=lambda v,h:(v[0],v[1],h);z0,z1=z-.5,z+haut
                for k in range(4): F.quad(g(p[k],z0),g(p[(k+1)%4],z0),g(p[(k+1)%4],z1),g(p[k],z1))
                F.quad(*[g(v,z1) for v in p]);F.dit.append('pont (%.1f %.1f → %.1f %.1f, %.1f)'%(*(a+u*q0+w*.55),*(a+u*q1+w*.55),z))
def prisme(F,x,y,r,z0,z1,n=16):
    t=np.arange(n+1)/n*2*np.pi;P=[(x+np.cos(k)*r,y+np.sin(k)*r) for k in t]
    for a,b in zip(P,P[1:]): F.quad((*a,z0),(*b,z0),(*b,z1),(*a,z1));F.tri([(x,y,z1),(*a,z1),(*b,z1)])
def jupes(F,mini=.10,maxi=1.2):
    """under a table, a cart, a flight of stairs: where nobody can stand, not even low, nobody enters (the body was pushed down through the ground)"""
    T=np.concatenate([F.T[~F.hors],*F.plus]);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1);nz=n[:,2]/np.maximum(a,1e-9);L=np.array(F.J['carte']['lim']);X,Y=abs(L[:,0]).max()+.6,abs(L[:,1]).max()+.6
    c=T.mean(1);b=np.where((nz<-.5)&(a>.003)&(abs(c[:,0])<X)&(abs(c[:,1])<Y))[0];up=T[(nz>.5)&(a>1e-4)];lo,hi=up[:,:,:2].min(1),up[:,:,:2].max(1);A={};nb=0
    def sol(x,y,z):
        k=np.where((lo[:,0]<=x)&(hi[:,0]>=x)&(lo[:,1]<=y)&(hi[:,1]>=y))[0]
        h=[v for v,s in hauteurs(up[k],x+.0007,y+.0004) if v<z-.02] if len(k) else [];return max(h) if h else None
    for j in b:
        t=T[j];q=t.mean(0);f=sol(q[0],q[1],q[2])
        if f is None: k=t[np.argmin(t[:,2])]*.9+q*.1;f=sol(k[0],k[1],k[2]+.05)
        if f is None or t[:,2].min()-f>=maxi or t[:,2].max()-f<=mini: continue
        P=[]
        for i in range(3):
            u,v=t[i],t[(i+1)%3];du,dv=u[2]-f-maxi,v[2]-f-maxi
            if du<=0: P.append((u,0))
            if du*dv<0: P.append((u+(v-u)*du/(du-dv),1))
        if len(P)<3: continue
        nb+=1
        for i in range(len(P)):
            u,v=P[i][0],P[(i+1)%len(P)][0]
            if np.hypot(*(u-v)[:2])<.02: continue
            k=tuple(sorted((tuple(np.round(u,2)),tuple(np.round(v,2)))));A.setdefault(k,[]).append((u,v,f))
    m=0
    for k,l in A.items():
        if len(l)!=1: continue
        u,v,f=l[0]
        if max(u[2],v[2])-f<mini: continue
        F.quad((u[0],u[1],f-.02),(v[0],v[1],f-.02),(v[0],v[1],max(v[2],f)),(u[0],u[1],max(u[2],f)));m+=1
    F.dit.append(f'jupes : {nb} dessous, {m} pans')
def trappe(F,pts,x0,x1):
    """two end walls: the outline (north, up) at x0 and x1"""
    for x in(x0,x1):
        P=[(x,y,z) for y,z in pts]
        for i in range(1,len(P)-1): F.tri([P[0],P[i],P[i+1]])
def r_rotonde(F):
    F.boite(-18.9,6.9,6.25,18.9,7.5,9.2)   # between the top of the front wall and the roof: nobody climbs out on the roof
    for s in(-1,1): prisme(F,s*10.6,-10.6,1.03,-.1,5.3);trappe(F,[(7.45,0),(8.08,0),(7.62,4.08),(7.45,4.08)],s*4.3,s*5.9)
def r_chai(F):
    for x,y in((-17,10.2),(17,10.2)): prisme(F,x,y,1.72,.3,5.7,24)
    # a bare wall thick enough to hold a man: a core of its own; and nobody stands among the beams of the roof
    for s in(-1,1): F.quad((s*9.7,-9.1,-.05),(s*9.7,-7.1,-.05),(s*9.7,-7.1,2.3),(s*9.7,-9.1,2.3))
    F.quad((-7.7,5.3,6),(7.7,5.3,6),(7.7,-5.3,6),(-7.7,-5.3,6))
def r_toits(F):
    F.J['carte']['vide']=-3.6
    F.quad((0,8.8,1.2),(0,11.5,1.2),(0,11.5,4.2),(0,8.8,4.2))   # the hollow dormer over the winter garden
    for x,y in((14.0,-.2),(-2.0,.1)): l=retire(F,'J Meubles b',x,y,.5,-.1,1.0);greffe(F,'chai',{'douves':'tonneau_b','fonte':'tonneau_f'},-16.6,-8.6,.42,-.05,1.,(x,y,.015),l)
    F.tab=[(x,y,z,retire(F,'J Meubles b',x,y,.31,z-.05,z+.5)) for x,y,z in((-1.1,1.6,.02),(12.5,-8.0,.02),(-1.35,-6.1,-2.6))]
def r_palace(F):
    # the clothes rails: nobody walks through the coats
    for s in(-1,1):
        for x in(8.2,9.3,10.4): F.quad((s*x,8.4,0),(s*x,11.0,0),(s*x,11.0,1.86),(s*x,8.4,1.86));F.quad((s*x-.02,8.4,0),(s*x-.02,8.4,1.86),(s*x-.02,11.0,1.86),(s*x-.02,11.0,0))
AVEC={'rotonde':('acier_noir','vert_sombre','lambris','planches','brique_v'),'chai':('bois','taille'),'cloitre':(),'serre':('bois_s',),'toits':('bois',),'train':('bois_f','planches_v','creme','acier')}
SANS={'cloitre':()}
def parts(J,b,mats):
    for p in J['parts']:
        if p['c']=='menu' and p['m'] in mats:
            P=np.frombuffer(bytes(b[p['p']:p['p']+p['n']*8]),np.uint16).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);w=4 if p['w'] else 2;X=np.frombuffer(bytes(b[p['x']:p['x']+p['i']*w]),np.uint32 if p['w'] else np.uint16).reshape(-1,3);yield p,P,X
def retire(F,mat,x,y,r,z0,z1):
    """takes an object out of what one sees; gives back its light"""
    F.b=bytearray(F.b);n=0;K=[]
    for p,P,X in parts(F.J,F.b,(mat,)):
        c=P[X].mean(1);k=(np.hypot(c[:,0]-x,c[:,1]-y)<r)&(c[:,2]>z0)&(c[:,2]<z1)
        if not k.any(): continue
        n+=int(k.sum());K.append(np.frombuffer(bytes(F.b[p['k']:p['k']+p['n']*4]),np.uint8).reshape(-1,4)[np.unique(X[k])][:,:3]);Y=X[~k];p['i']=Y.size;F.b[p['x']:p['x']+Y.nbytes]=Y.tobytes()
    F.dit.append(f'{mat} retiré {n}');return np.concatenate(K).mean(0) if K else np.array([120,120,120.])
def greffe(F,src,noms,x,y,r,z0,z1,vers,lum):
    """the same object, well made, taken from another place"""
    J,b,_,_=lit(src);F.b=bytearray(F.b)
    def aj(a):
        while len(F.b)%4: F.b.append(0)
        p=len(F.b);F.b.extend(a.tobytes());return p
    L=[]
    for p,P,X in parts(J,b,tuple(noms)):
        c=P[X].mean(1);k=(np.hypot(c[:,0]-x,c[:,1]-y)<r)&(c[:,2]>z0)&(c[:,2]<z1)
        if k.any(): u,i=np.unique(X[k],return_inverse=True);L.append((p,P[u],i.ravel(),u))
    base=np.concatenate([np.frombuffer(b[p['k']:p['k']+p['n']*4],np.uint8).reshape(-1,4)[u][:,:3] for p,_,_,u in L]).astype(float);f=lum/base.mean(0);bas=min(Q[:,2].min() for _,Q,_,_ in L)
    for p,Q,i,u in L:
        Q=Q+np.array([vers[0]-x,vers[1]-y,vers[2]-bas]);mn,mx=Q.min(0),Q.max(0);sz=np.maximum(mx-mn,1e-4);n=len(Q);g=np.zeros((n,4),np.uint16);g[:,:3]=np.round((Q-mn)/sz*65535);N=lambda o,t,m:np.frombuffer(b[p[o]:p[o]+p['n']*4],t).reshape(-1,m)[u].copy();kk=N("k",np.uint8,4);kk[:,:3]=np.clip(kk[:,:3]*f*1.45,0,255);fl=lambda v:[round(float(q),5) for q in v];nom=noms[p['m']];F.J['mats'][nom]=J['mats'][p['m']]
        F.J['parts'].append(dict(c='menu',m=nom,n=n,i=len(i),w=0,p=aj(g),r=aj(N('r',np.int8,4)),u=aj(N('u',np.uint16,2)),x=aj(i.astype(np.uint16)),mn=fl(mn),sz=fl(sz),uo=p['uo'],us=p['us'],k=aj(kk)))
    F.dit.append('greffe '+str(sum(len(i)//3 for _,_,i,_ in L)))
def tabouret(C,x,y,z,mat='bois',L=None):
    """a plain stool: a round seat, three legs, a ring"""
    n=14;t=np.arange(n+1)/n*2*np.pi;c=lambda a,r,h:(x+np.cos(a)*r,y+np.sin(a)*r,z+h);L=C.lumiere(np.array([x,y,z+.45])) if L is None else L
    for a,b in zip(t,t[1:]):
        m=(a+b)/2;C.quad(mat,c(a,.175,.415),c(b,.175,.415),c(b,.18,.45),c(a,.18,.45),L*.8);C.quad(mat,c(a,.18,.45),c(b,.18,.45),c(m,.001,.452),c(m,.001,.452),L);C.quad(mat,c(b,.175,.415),c(a,.175,.415),c(m,.001,.415),c(m,.001,.415),L*.4)
    for i in range(3):
        g=.5+i*2*np.pi/3;h=np.array([np.cos(g),np.sin(g),0]);s=np.array([-h[1],h[0],0]);o=np.array([x,y,z]);A=lambda r,k,u,v:o+h*(r+u)+s*v+np.array([0,0,k])
        for (u0,v0),(u1,v1) in (((-.016,-.016),(.016,-.016)),((.016,-.016),(.016,.016)),((.016,.016),(-.016,.016)),((-.016,.016),(-.016,-.016))): C.quad(mat,A(.19,0,u0,v0),A(.19,0,u1,v1),A(.11,.416,u1,v1),A(.11,.416,u0,v0),L*.7)
def pose_tabourets(F):
    sys.path.insert(0,S+'v192/juge');from formes import Carte
    C=Carte.__new__(Carte);C.i=F.i;C.O=BR+F.i+'/';C.J=json.load(open(C.O+f'plus_esc_{F.i}.json'));C.b=bytearray(open(C.O+f'plus_esc_{F.i}.bin','rb').read());C.M=C.J['carte']['lum']['max'];C.neuf={};P,L=[],[]
    for p in C.J['parts']:
        if p['c']=='menu' and 'k' in p: q,_=C.tri(p);P.append(q);L.append((np.frombuffer(bytes(C.b[p['k']:p['k']+p['n']*4]),np.uint8).reshape(-1,4)[:,:3]/255.)**2*C.M)
    C.P=np.concatenate(P);C.L=np.concatenate(L)
    for x,y,z,l in F.tab: tabouret(C,x,y,z,'bois',(l/255.)**2*C.M)
    C.ecrit()
def fini(F):
    F.ecrit();getattr(F,'tab',None) and pose_tabourets(F);r=subprocess.run(['node',S+'v2/esc/outils/scintille.cjs',F.i],capture_output=True,text=True).stdout.strip().split('\n');print('  '+r[0][:110]);print('  '+r[-1][:120]);emballe(F.i)
def emballe(i):
    d=BR+i+'/';J=json.load(open(d+f'plus_esc_{i}.json'));b=open(d+f'plus_esc_{i}.bin','rb').read();z=serre(J,b)
    for n,w in((f'plus_esc_{i}.json',json.dumps(J,separators=(',',':')).encode()),(f'plus_esc_{i}.bin',z)): open(D+n+'.n','wb').write(w);os.replace(D+n+'.n',D+n)
    print('  fichier du jeu',i,os.path.getsize(S+f'plusv2/plus_esc_{i}.bin'),'→',len(z))
import time
if __name__=='__main__':
    for i in sys.argv[1:] or 'cloitre rotonde serre toits chai train palace theatre'.split():
        F=Forme(i);getattr(sys.modules[__name__],'r_'+i,lambda F:0)(F);t0=time.time();tetes(F,SANS.get(i,()),AVEC.get(i,()));t1=time.time();ponts(F);t2=time.time();jupes(F);t3=time.time();print(i,'temps %.0f %.0f %.0f'%(t1-t0,t2-t1,t3-t2),flush=True);fini(F)
