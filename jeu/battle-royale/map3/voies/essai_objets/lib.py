import json,math,gzip,sys,os,time,collections,numpy as np
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280;JX,JY,JR=165.,70.,822.
exec('def lis_sol'+open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read().split('def lis_sol')[1].split('\ndef ')[0])
class Map:
    def __init__(s,A):
        s.A=A;s.C=json.load(open(A+'m2_carte.json'));s.I=s.C['inst'];s.D=json.load(open(S+'plein/dims.json'));s.H=lis_sol(A+'m2_sol.bin.gz',s.C)[0].astype('f4')
        z=np.load(S+'voies/essai_objets/lieux.npz');s.LIEU=np.unpackbits(z['L'])[:N*N].reshape(N,N).astype(bool);s.DL=z['DL']
        nn=s.nn={w['nom'] for w in json.load(open(S+'voies/neuf.json'))};s.W=json.load(open(A+'m2_reseau.json'))['W'];s.NW=[w for w in s.W if w['nom'] in nn];s.VW=[w for w in s.W if w['nom'] not in nn]
        f=lambda W:(np.concatenate([np.array(w['P'],float)*[1,-1] for w in W]),np.concatenate([np.array(w['h'],float) for w in W]),np.concatenate([np.full(len(w['P']),w['l']/2) for w in W]),np.concatenate([[int(c) for c in w['f']] for w in W]),np.concatenate([np.full(len(w['P']),i) for i,w in enumerate(W)]),np.concatenate([np.gradient(np.array(w['P'],float)*[1,-1],axis=0) for w in W]))
        s.X,s.Z,s.L,s.F,s.Q,s.T=f(s.NW);s.T/=np.linalg.norm(s.T,axis=1)[:,None]+1e-9;s.RA=np.array([bool(w['rail']) for w in s.NW]);s.K=cKDTree(s.X);s.vX,s.vZ,s.vL,s.vF,s.vQ,s.vT=f(s.VW);s.vK=cKDTree(s.vX)
    def at(s,F,x,y): return F[np.clip(np.round(R_-np.asarray(y)).astype(int),0,N-1),np.clip(np.round(np.asarray(x)+R_).astype(int),0,N-1)]
    def sol(s,x,y):
        a=np.clip(R_-np.asarray(y,float),0,N-1.001);b=np.clip(np.asarray(x,float)+R_,0,N-1.001);i=a.astype(int);j=b.astype(int);u=a-i;v=b-j;H=s.H
        return (H[i,j]*(1-v)+H[i,j+1]*v)*(1-u)+(H[i+1,j]*(1-v)+H[i+1,j+1]*v)*u
_K={};_B={}
def formes(A):
    import glob
    for f in glob.glob(A+'*.json')+glob.glob(S+'../plus26/plus_nature_*.json'):
        if not os.path.exists(f[:-5]+'.bin'): continue
        j=json.load(open(f))
        if isinstance(j,dict) and 'assets' in j:
            for n in j['assets']: _K.setdefault(n,(f,j['assets'][n]))
def lire(f,p,n):
    with open(f[:-5]+'.bin','rb') as h: h.seek(p);return h.read(n)
_V={}
def pts(n,pas=.35):       # points de surface d'un modele (forme moyenne ou de pres)
    if n in _V: return _V[n]
    if n not in _K: return None
    f,a=_K[n];P=a['parts'];P=P.get('near') or P.get('pres') or next(iter(P.values()));O=[]
    for k in P:
        lg=(k['r']-k['p'])//k['n'];q=np.frombuffer(lire(f,k['p'],k['n']*lg),'<f4' if lg==12 else '<u2').reshape(k['n'],-1)[:,:3];v=q.astype(float) if lg==12 else q/65535.*np.array(k['sz'])+np.array(k['mn'])
        i=np.frombuffer(lire(f,k['x'],k['i']*(4 if k['w'] else 2)),'<u4' if k['w'] else '<u2').reshape(-1,3);t=v[i];O.append(t)
    t=np.concatenate(O);e=np.maximum(np.linalg.norm(t[:,1]-t[:,0],axis=1),np.maximum(np.linalg.norm(t[:,2]-t[:,0],axis=1),np.linalg.norm(t[:,2]-t[:,1],axis=1)));g=np.clip(np.ceil(e/pas),1,60).astype(int);o=[t.reshape(-1,3)[::2] if len(t)>4000 else t.reshape(-1,3)]
    for m in np.unique(g):
        if m<2: continue
        q=t[g==m];u=[(a_/m,b_/m) for a_ in range(m+1) for b_ in range(m+1-a_)];u=np.array(u)
        if len(q)*len(u)>400000: u=u[::int(np.ceil(len(q)*len(u)/400000))]
        o.append((q[:,None,0]+(q[:,1]-q[:,0])[:,None]*u[None,:,0,None]+(q[:,2]-q[:,0])[:,None]*u[None,:,1,None]).reshape(-1,3))
    p=np.concatenate(o);k=np.unique(np.round(p/.12).astype(np.int32),axis=0,return_index=True)[1];_V[n]=p[k].astype('f4');return _V[n]
def pose(p,q):
    e=q[4] if len(q)>4 else 1;g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);p=np.asarray(p,float)*e;return np.stack([p[:,0]*c-p[:,1]*s+q[0],p[:,0]*s+p[:,1]*c+q[1],p[:,2]+q[2]],1)
def boite(d,q,pas=.4):    # points du dessous de la boite
    (a,b,_),(c,e,_)=d[0],d[1];nx=min(60,max(2,int((c-a)*(q[4] if len(q)>4 else 1)/pas)+2));ny=min(60,max(2,int((e-b)*(q[4] if len(q)>4 else 1)/pas)+2));u,v=np.meshgrid(np.linspace(a,c,nx),np.linspace(b,e,ny));return pose(np.stack([u.ravel(),v.ravel(),np.zeros(u.size)],1),q)[:,:2]
