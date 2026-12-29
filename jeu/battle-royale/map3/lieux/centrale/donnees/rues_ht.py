"""rues_vt.py : pose des rues, trottoirs, places et bordures EN MODELE dans m2_voies.json / m2_voies.bin.gz (matieres deja dans le jeu, aucun programme graphique nouveau).
 Pour un autre lieu : ecrire(PR, 'MARQUE', formes(...), bordures(...), oublie=...). Coordonnees : x est, y nord (metres). Demande shapely (vertige/pylib)."""
import sys,json,gzip,math,numpy as np
sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/pylib')
import shapely as sh
from shapely.geometry import Polygon,LineString,MultiLineString
from shapely.ops import unary_union
R_=1280
def lit(H,x,y):
    """height of the ground as the game draws it near the eye: two triangles a square metre, the diagonal turns"""
    c=np.clip(np.asarray(x,float)+R_,0,2*R_-1e-6);l=np.clip(R_-np.asarray(y,float),0,2*R_-1e-6);j=np.floor(c).astype(int);i=np.floor(l).astype(int);u=c-j;v=l-i;a,b,g,d=H[i,j],H[i,j+1],H[i+1,j],H[i+1,j+1];odd=(i+j)&1
    p=np.where(u+v<1,a+(b-a)*u+(g-a)*v,d+(g-d)*(1-u)+(b-d)*(1-v));q=np.where(v>u,a+(g-a)*v+(d-g)*u,a+(b-a)*u+(d-b)*v);return np.where(odd==1,p,q)
def tuiles(P):
    """the polygon cut along the triangles of the ground: list of (n, 3, 2)"""
    x0,y0,x1,y1=P.bounds;xx,yy=np.meshgrid(np.arange(math.floor(x0),math.ceil(x1)),np.arange(math.floor(y0),math.ceil(y1)));xx,yy=xx.ravel(),yy.ravel();sh.prepare(P);k=sh.intersects(P,sh.box(xx,yy,xx+1,yy+1));xx,yy=xx[k],yy[k]
    j,i=xx+R_,R_-yy-1;odd=((i+j)&1)==1;a=np.stack([xx,yy+1],1);b=np.stack([xx+1,yy+1],1);c=np.stack([xx,yy],1);d=np.stack([xx+1,yy],1);T=np.concatenate([np.where(odd[:,None,None],np.stack([a,c,b],1),np.stack([a,c,d],1)),np.where(odd[:,None,None],np.stack([b,c,d],1),np.stack([a,d,b],1))]).astype(float)
    g=sh.polygons(np.concatenate([T,T[:,:1]],1));de=sh.contains_properly(P,g);out=[T[de]];r=sh.intersection(P,g[~de]);q=[]
    for e in sh.get_parts(sh.constrained_delaunay_triangles(r[~sh.is_empty(r)])) if len(r) else []:
        for t in ([e] if e.geom_type=='Polygon' else sh.get_parts(e)):
            if t.geom_type!='Polygon' or t.area<2e-4: continue
            q.append(np.array(t.exterior.coords)[:3])
    q and out.append(np.array(q));T=np.concatenate(out);s=(T[:,1,0]-T[:,0,0])*(T[:,2,1]-T[:,0,1])-(T[:,1,1]-T[:,0,1])*(T[:,2,0]-T[:,0,0]);T[s<0]=T[s<0][:,::-1];return T
def _la(x,y,axes):
    """signed distance to the nearest axis, metres along it; 99 where two streets meet"""
    B=np.full(len(x),1e9);S=np.zeros(len(x));L=np.full(len(x),99.);DD=[]
    for A in axes:
        A=np.array(A,float);d=np.full(len(x),1e9);l=np.zeros(len(x));s=np.zeros(len(x));c=0
        for p,q in zip(A,A[1:]):
            e=q-p;n=np.hypot(*e);t=np.clip(((x-p[0])*e[0]+(y-p[1])*e[1])/n**2,0,1);X,Y=x-p[0]-e[0]*t,y-p[1]-e[1]*t;D=np.hypot(X,Y);k=D<d;d[k]=D[k];l[k]=((X*-e[1]+Y*e[0])/n)[k];s[k]=(c+n*t)[k];c+=n
        DD.append(d);k=d<B;B[k]=d[k];L[k]=l[k];S[k]=s[k]
    DD=np.sort(np.array(DD),0);L[(DD[1]<3.4) if len(DD)>1 else np.zeros(len(x),bool)]=99.;return L,S
def nappe(n,m,P,z,axes=None,doux=None,net=1.3):
    """n: 'chaussee rue' | 'dalle paves' | 'dalle paves_place'; m: picture; z(x, y); doux: the lines where the edge melts into the grass (None: clean edges everywhere)"""
    F=[]
    for p in ([P] if P.geom_type=='Polygon' else [q for q in P.geoms if q.geom_type=='Polygon' and q.area>.05]):
        T=tuiles(p);x,y=T[...,0].ravel(),T[...,1].ravel();u,i=np.unique(np.round(np.stack([x,y],1),3),axis=0,return_inverse=True);i=i.ravel();x,y=u[:,0],u[:,1];Z=z(x,y);pt=sh.points(x,y)
        if doux is None: d=sh.distance(p.boundary,pt)+net
        else: d=np.minimum(sh.distance(doux,pt),9.) if not doux.is_empty else np.full(len(x),9.)
        la,s=_la(x,y,axes) if axes else (np.full(len(x),99.),np.zeros(len(x)));X=i.reshape(-1,3);V=np.stack([x,Z,-y],1);N=np.zeros((len(x),3));a,b,c=V[X[:,0]],V[X[:,1]],V[X[:,2]];w=np.cross(b-a,c-a);[np.add.at(N,X[:,k],w) for k in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
        F.append(dict(n=n,m=m,p=V,q=N,u=np.stack([x,y],1)/2.,b=np.stack([d,np.ones(len(x)),la,s],1),x=X))
    return F
def bordures(lignes,zh,zb,l=.17,pas=1.):
    """kerb stones along lines whose LEFT hand is the pavement: top l wide, face down to the road; zh, zb: heights of the pavement and of the road"""
    F=[]
    for L in lignes:
        L=sh.segmentize(L,pas);c=np.array(L.coords)
        if len(c)<2: continue
        e=np.gradient(c,axis=0);e/=np.hypot(e[:,0],e[:,1])[:,None]+1e-12;g=np.stack([-e[:,1],e[:,0]],1);s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];h=zh(*(c+g*.25).T)+.022;b=zb(*(c-g*.05).T)-.05;h=np.maximum(h,b+.07);k=len(c);A=c-g*.02;B=c+g*l
        R=[(A,b,-g,0*s),(A,h-.018,-g,0*s+.14),(A+g*.02,h,None,0*s+.17),(B,h,None,0*s+.17+l),(B,h-.06,g,0*s+.24+l)];V=[];N=[];U=[];D=[];X=[]
        for r0,r1,nn in((0,1,-g),(1,2,-g*.7),(2,3,None),(3,4,g)):
            o=sum(map(len,V))
            for q in(r0,r1): V.append(np.stack([R[q][0][:,0],R[q][1],-R[q][0][:,1]],1));N.append(np.tile([0.,1.,0.],(k,1)) if nn is None else np.stack([nn[:,0],np.full(k,.0 if abs(nn).max()>.95 or 1 else .7),-nn[:,1]],1));U.append(np.stack([s,R[q][3]],1));D.append(np.stack([np.full(k,.3),np.full(k,.8 if q==0 else .1),np.full(k,99.),np.ones(k)],1))
            for t in range(k-1): X+=[(o+t,o+t+1,o+k+t+1),(o+t,o+k+t+1,o+k+t)]
        V=np.concatenate(V);X=np.array(X);N=np.concatenate(N);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;w=np.cross(V[X[:,1]]-V[X[:,0]],V[X[:,2]]-V[X[:,0]]);f=(w*N[X[:,0]]).sum(1)<0;X[f]=X[f][:,::-1]
        F.append(dict(n='bordure',m='sol_bordure',p=V,q=N,u=np.concatenate(U),b=np.concatenate(D),x=X))
    return F
def ecrire(PR,marque,F,oublie=None):
    """adds the shapes to the file of the ways; what the same mark had laid before goes first. oublie(name, x, y): triangles of the file to take away (a pylon…)"""
    J=json.load(open(PR+'m2_voies.json'));B=gzip.open(PR+'m2_voies.bin.gz').read();OUT=[];L=[];o=0;ot=0
    def met(b):
        nonlocal o
        r=o;OUT.append(b);o+=len(b);e=(4-o%4)%4
        if e: OUT.append(b'\0'*e);o+=e
        return r
    for f in J:
        if f.get('lieu')==marque: continue
        nv,ni=f['nv'],f['ni'];w=4 if nv>65535 else 2;ta=dict(p=nv*6,q=nv*4,u=nv*8,b=nv*(8 if f['m'].startswith('sol_') else 4),x=ni*w);c={k:B[f[k]:f[k]+v] for k,v in ta.items()}
        if oublie and f['n'] in('pylone','cable','socle'):
            p=np.frombuffer(c['p'],'<u2').reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);x=np.frombuffer(c['x'],'<u4' if w==4 else '<u2').reshape(-1,3);m=p[x].mean(1);k=~oublie(f['n'],m[:,0],-m[:,2]);ot+=int((~k).sum())
            if not k.any(): continue
            x=x[k];c['x']=x.tobytes();f=dict(f,ni=x.size)
        L.append({**f,**{k:met(v) for k,v in c.items()}})
    G={}
    for f in F:     # one drawing for each kind and each square of 128 m, as the file already does
        m=f['p'][f['x']].mean(1);key=np.floor((m[:,0]+R_)/128).astype(int)*100+np.floor((m[:,2]+R_)/128).astype(int)
        for k in np.unique(key): G.setdefault((f['n'],f['m'],int(k)),[]).append((f,f['x'][key==k]))
    tri=0
    for (n,m,k),Q in G.items():
        V={c:[] for c in'pqub'};X=[];o_=0
        for f,x in Q: u,i=np.unique(x,return_inverse=True);[V[c].append(f[c][u]) for c in'pqub'];X.append(i.reshape(-1,3)+o_);o_+=len(u)
        p,q,u,b=[np.concatenate(V[c]) for c in'pqub'];x=np.concatenate(X);mn=p.min(0);sz=np.maximum(p.max(0)-mn,1e-3);tri+=len(x);bb=np.round(np.clip(b*np.array([100,100,100,25]),-32000,32000)).astype('<i2')
        L.append(dict(n=n,m=m,k=k,nv=len(p),ni=int(x.size),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((p-mn)/sz*65535).astype('<u2').tobytes()),q=met(np.concatenate([np.round(np.clip(q,-1,1)*127),np.zeros((len(q),1))],1).astype('i1').tobytes()),u=met(u.astype('<f4').tobytes()),b=met(bb.tobytes()),x=met(x.astype('<u4' if len(p)>65535 else '<u2').tobytes()),lieu=marque))
    z=gzip.compress(b''.join(OUT),9);open(PR+'m2_voies.bin.gz','wb').write(z);json.dump(L,open(PR+'m2_voies.json','w'),separators=(',',':'));print('voies : %d formes, %d triangles ajoutes, %d ote, %.2f Mo'%(len(L),tri,ot,len(z)/1e6))
