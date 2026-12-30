"""trous.py [kit.json] : lancer de rayons sur les VRAIS triangles dessines, a la bonne finesse selon la distance, faces avant seulement. Tout rayon doit toucher le metro, sauf ceux qui sortent par l'ouverture d'un escalier."""
import json,math,sys,numpy as np
from numba import njit
import plan_mt as P,pose_metro as PM
K=(sys.argv[1] if len(sys.argv)>1 else 'kit')+'/pret/mt_kit';j=json.load(open(K+'.json'))['assets'];b=open(K+'.bin','rb').read();NOM=['near','moyen','far']
def tri(n,l):
    o=[]
    for k in j[n]['parts'].get(l,[]): N=k['n'];v=np.frombuffer(b,'<u2',N*4,k['p']).reshape(-1,4)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']);o.append(v[np.frombuffer(b,'<u2' if not k['w'] else '<u4',k['i'],k['x']).reshape(-1,3).astype(int)])
    return np.concatenate(o)
M=[q for q in PM.places()[0] if q[0] in j and q[0].startswith('mt_') and 'rame' not in q[0] and 'sieges' not in q[0]];B={}
def monte(n,l,x,y,z,a):
    if (n,l,x,y) not in B: c,s=math.cos(math.radians(a)),math.sin(math.radians(a));t=tri(n,l);B[n,l,x,y]=np.stack([t[...,0]*c-t[...,1]*s+x,t[...,0]*s+t[...,1]*c+y,t[...,2]+z],-1)
    return B[n,l,x,y]
def scene(o):
    L=[]
    for n,x,y,z,a in M:
        t=j[n]['taille'];g=max(1,min(3.2,.55*max(t[3]-t[0],t[4]-t[1])/2));d=math.dist(o,(x,y,z));d<130*g and L.append(monte(n,NOM[(d>16*g)+(d>48*g)],x,y,z,a))
    return np.concatenate(L)
@njit(parallel=False,fastmath=True)
def lance(T,o,D):
    n=len(D);R=np.full(n,1e9);A=T[:,0]-o;U=T[:,1]-T[:,0];V=T[:,2]-T[:,0]
    for i in range(n):
        d=D[i]
        for t in range(len(T)):
            u=U[t];v=V[t];a=A[t];nx=u[1]*v[2]-u[2]*v[1];ny=u[2]*v[0]-u[0]*v[2];nz=u[0]*v[1]-u[1]*v[0];e=d[0]*nx+d[1]*ny+d[2]*nz
            if e>=-1e-12: continue
            k=(a[0]*nx+a[1]*ny+a[2]*nz)/e
            if k<=0 or k>=R[i]: continue
            px=d[0]*k-a[0];py=d[1]*k-a[1];pz=d[2]*k-a[2];uu=u@u;uv=u@v;vv=v@v;wu=px*u[0]+py*u[1]+pz*u[2];wv=px*v[0]+py*v[1]+pz*v[2];q=uv*uv-uu*vv
            if q==0: continue
            s=(uv*wv-vv*wu)/q;r=(uv*wu-uu*wv)/q
            if s>-1e-5 and r>-1e-5 and s+r<1.00002: R[i]=k
    return R
W=lambda c,u,v,z:(*P.monde(c,P.AX,u,v),P.ZR+z);PT=[]
for i,c in enumerate((P.A,P.Bc)):
    for u in(-18.,-9.,0.,9.,18.): PT+=[('quai',W(c,u,s*5.6,2.5)) for s in(1,-1)]
    PT+=[('voie',W(c,u,-1.8,1.6)) for u in(-14.,14.)]
PT+=[('tunnel',W(P.A,u,v,1.6)) for u in np.linspace(24,136,14) for v in(-1.5,)]+[('niche',W(P.A,27.5+15*k+3,4.1,1.5)) for k in(0,3,7)]
PT+=[('rame',W(P.A,u,1.85,2.7)) for u in(-13.,-4.,4.,12.)]
for n in P.BOU:
    q=P.bouche(n)
    if n!='sec': PT+=[('hall '+n,(*P.monde(q['o'],q['cap'],x,y),P.ZR+2.5)) for x,y in((-3.,1.2),(3.,6.2),(0.,3.7))]
    PT+=[('couloir '+n,(*q['P'](l,0.),P.ZR+q['z0']+max(0,(l-q['h'])/P.TR*q['r'])*.86+1.5)) for l in(q['h']+1.5,(q['h']+q['lo'])/2,q['lo']-.6)]
rng=np.random.default_rng(1);G=(1+5**.5)/2;tot=0;F=[]
if __name__=='__main__':
    for nom,o in PT:
        k=np.arange(1500)+.5;f=np.arccos(1-2*k/1500);t=2*math.pi*k/G;D=np.stack([np.cos(t)*np.sin(f),np.sin(t)*np.sin(f),np.cos(f)],1)
        a=rng.uniform(0,2*math.pi,900);D=np.concatenate([D,np.stack([np.cos(a),np.sin(a),rng.uniform(-.12,.35,900)],1)])                      # plus serre pres de l'horizon
        a=np.radians(P.AX)+rng.choice([0,math.pi],500)+rng.normal(0,.12,500);D=np.concatenate([D,np.stack([np.cos(a),np.sin(a),rng.normal(.03,.06,500)],1)]);D/=np.linalg.norm(D,axis=1)[:,None]      # le long de la ligne
        o=np.array(o);R=lance(scene(o),o,D);tot+=len(D)
        for d in D[R>1e8]:
            ok=False
            for n in P.BOU:                                                  # sort-il par l'ouverture d'un escalier ?
                q=P.bouche(n);cap=math.radians(q['cap']+q['E'][1]);e=P.monde(q['o'],q['cap'],*q['E'][0])
                for l in np.arange(q['lo']-.35,q['L']+.1,.1):                         # plan vertical a la distance l
                    h=d[0]*math.cos(cap)+d[1]*math.sin(cap)
                    if abs(h)<1e-6: continue
                    s=(l-((o[0]-e[0])*math.cos(cap)+(o[1]-e[1])*math.sin(cap)))/h
                    if s<0: continue
                    p=o+d*s;tr=-(p[0]-e[0])*math.sin(cap)+(p[1]-e[1])*math.cos(cap)
                    if abs(tr)<q['lg']+.35 and p[2]>P.ZR+q['ztop']-1.: ok=True;break
                if ok: break
            if not ok: F.append((nom,*[round(float(v),2) for v in P.monde((0,0),-P.AX,o[0]-P.A[0],o[1]-P.A[1])],round(float(o[2]-P.ZR),1),*[round(float(v),2) for v in(*P.monde((0,0),-P.AX,d[0],d[1]),d[2])]))
    print(len(PT),'points',tot,'rayons',len(F),'trous');import collections;print(collections.Counter(f[0] for f in F));[print(f) for f in F[::max(1,len(F)//14)]]
