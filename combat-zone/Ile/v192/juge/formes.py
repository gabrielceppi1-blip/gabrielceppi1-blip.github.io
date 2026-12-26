# formes.py: reads a map (sortie), gives its triangles by material, adds small boxes (class menu, no collision) with the light of the nearest corners
import json,os,numpy as np
V='/tmp/claude-0/s/676820219990/scratchpad/v192/'
class Carte:
    def __init__(s,i,src=None):
        s.i=i;s.O=V+f'cartes/{i}/sortie/';s.J=json.load(open((src or s.O)+f'plus_esc_{i}.json') if src is None else open(s.O+f'plus_esc_{i}.json'));s.b=bytearray(open((src or s.O)+f'plus_esc_{i}.bin','rb').read());s.M=s.J['carte']['lum']['max'];s.neuf={}
        P,L,N=[],[],[]
        for p in s.J['parts']:
            if p['c']=='menu' and 'k' in p:
                q,_=s.tri(p);P.append(q);L.append((np.frombuffer(bytes(s.b[p['k']:p['k']+p['n']*4]),np.uint8).reshape(-1,4)[:,:3]/255.)**2*s.M)
        s.P=np.concatenate(P);s.L=np.concatenate(L)
    def tri(s,p):
        P=np.frombuffer(bytes(s.b[p['p']:p['p']+p['n']*8]),np.uint16).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);X=np.frombuffer(bytes(s.b[p['x']:p['x']+p['i']*(4 if p['w'] else 2)]),np.uint32 if p['w'] else np.uint16).reshape(-1,3).copy();return P,X
    def faces(s,mat,c='gros'):
        T=[]
        for p in s.J['parts']:
            if p['m']==mat and p['c']==c: P,X=s.tri(p);T.append(P[X])
        T=np.concatenate(T);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1);return T,n/np.maximum(a,1e-9)[:,None],a/2
    def lumiere(s,p,k=24): d=((s.P-p)**2).sum(1);j=np.argpartition(d,k)[:k];return np.median(s.L[j],0)
    def quad(s,mat,a,b,c,d,L=None):       # counterclockwise seen from outside
        a,b,c,d=[np.array(v,float) for v in(a,b,c,d)];s.neuf.setdefault(mat,[]).append((np.array([[a,b,c],[a,c,d]]),s.lumiere((a+c)/2) if L is None else np.array(L)))
    def boite(s,mat,x0,y0,z0,x1,y1,z1,L=None,sauf=''):
        if L is None: L=s.lumiere(np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]))
        A=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        for n,(i,j,k,l),f in(('h',(4,5,6,7),1.08),('b',(3,2,1,0),.55),('s',(0,1,5,4),.92),('e',(1,2,6,5),.92),('n',(2,3,7,6),.92),('o',(3,0,4,7),.92)):
            if n not in sauf: s.quad(mat,A[i],A[j],A[k],A[l],np.array(L)*f)
    def ecrit(s):
        def aj(a):
            while len(s.b)%4: s.b.append(0)
            p=len(s.b);s.b.extend(a.tobytes());return p
        for m,l in s.neuf.items():
            T=np.concatenate([t for t,_ in l]);L=np.concatenate([np.repeat(np.array(x)[None],6,0) for _,x in l]);q=T.reshape(-1,3);n=len(q);nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);nv=np.repeat(nn,3,0);N=np.zeros((n,4),np.int8);N[:,:3]=np.round(nv*127)
            mn,mx=q.min(0),q.max(0);sz=np.maximum(mx-mn,1e-5);ps=np.zeros((n,4),np.uint16);ps[:,:3]=np.round((q-mn)/sz*65535);d=s.J['mats'][m]['m'];ax=np.abs(nv);uv=np.where((ax[:,2]>.7)[:,None],q[:,:2],np.where((ax[:,0]>.7)[:,None],q[:,1:],q[:,[0,2]]))/d;uo=uv.min(0);us=np.maximum(uv.max(0)-uo,1e-5);u=np.round((uv-uo)/us*65535).astype(np.uint16)
            k=np.zeros((n,4),np.uint8);k[:,:3]=np.round(np.sqrt(np.clip(L/s.M,0,1))*255);f=lambda v:[round(float(x),5) for x in v]
            s.J['parts'].append(dict(c='menu',m=m,n=n,i=n,w=0,p=aj(ps),r=aj(N),u=aj(u),x=aj(np.arange(n,dtype=np.uint16)),mn=f(mn),sz=f(sz),uo=f(uo),us=f(us),k=aj(k)));print(s.i,m,n//3,'triangles')
        for e,w in(('json',json.dumps(s.J,separators=(',',':')).encode()),('bin',bytes(s.b))): open(s.O+f'plus_esc_{s.i}.{e}.n','wb').write(w)
        os.rename(s.O+f'plus_esc_{s.i}.bin.n',s.O+f'plus_esc_{s.i}.bin');os.rename(s.O+f'plus_esc_{s.i}.json.n',s.O+f'plus_esc_{s.i}.json')
