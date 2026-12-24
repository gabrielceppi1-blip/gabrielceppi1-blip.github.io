"""The common format of the bodies of the 1.9.1: 29 bones, four bones for each point, 24 bytes. See S/v191/CORPS.md.
W=torsion(P,W22); PK=Paquet4(); L.append(PK.met(P,N,UV_or_colour,W,F,ao,mat,couleur=False)); ecrit(name,base,L,PK)"""
import sys,os,json; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from base6 import *
CO=os.environ.get('CORPS_OU','/tmp/claude-0/s/676820219990/scratchpad/v191/corps/'); OS=B+['Arme','L Tors1','L Tors2','R Tors1','R Tors2','L Bras','R Bras','L Coude','R Coude','L Genou','R Genou']; NO=len(OS); J4={n:i for i,n in enumerate(OS)}
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def torsion(P,W):
    """22 weights at the common rest -> 33: the bend of an elbow and of a knee gets a bone of its own, the turn of the hand is shared along the forearm, the one of the arm along the upper arm."""
    P=np.asarray(P,float); O=np.zeros((len(P),NO)); O[:,:22]=W[:,:22]
    for s in 'LR':
        for u,v,n in((f'{s} UpperArm',f'{s} Forearm',f'{s} Coude'),(f'{s} Thigh',f'{s} Calf',f'{s} Genou')):
            a,b=O[:,J4[u]].copy(),O[:,J4[v]].copy(); t=a+b; k=b/np.maximum(1e-9,t); O[:,J4[u]]=t*np.clip(1-2*k,0,1); O[:,J4[v]]=t*np.clip(2*k-1,0,1); O[:,J4[n]]=t*(1-abs(2*k-1))
    for s in 'LR':
        a,b,c=(RP[I[f'{s} {n}']] for n in('UpperArm','Forearm','Hand')); t=((P-b)@(c-b))/((c-b)@(c-b)); u=np.clip((t-.10)/.82,0,1); w=O[:,J4[f'{s} Forearm']].copy()
        O[:,J4[f'{s} Forearm']]=w*np.clip(1-2*u,0,1); O[:,J4[f'{s} Tors1']]=w*(1-abs(2*u-1)); O[:,J4[f'{s} Tors2']]=w*np.clip(2*u-1,0,1)
        t=((P-a)@(b-a))/((b-a)@(b-a)); u=sm(t,.10,.70); w=O[:,J4[f'{s} UpperArm']].copy(); O[:,J4[f'{s} UpperArm']]=w*u; O[:,J4[f'{s} Bras']]=w*(1-u)
    return O
def quatre(W):
    """The four biggest, as bytes that make 255."""
    o=np.argsort(-W,axis=1,kind='stable')[:,:4]; w=np.take_along_axis(W,o,1); w[w<.012]=0; w/=np.maximum(1e-9,w.sum(1,keepdims=True)); q=np.floor(w*255).astype(int); r=255-q.sum(1); q[:,0]+=r; o=np.where(q>0,o,o[:,:1]); return o.astype('u1'),q.astype('u1')
DT4=np.dtype([('p','<i2',3),('u','u1'),('o','u1'),('n','i1',4),('t','u1',4),('b','u1',4),('w','u1',4)])
class Paquet4:
    def __init__(s): s.b=bytearray()
    def met(s,P,N,T,W,F,ao,mat,couleur=False):
        n=len(P); a=np.zeros(n,dtype=DT4); assert W.shape[1]==NO,'torsion() first'; a['b'],a['w']=quatre(W); H=np.zeros(NO,bool); H[:22]=UPPER; H[23:]=True
        a['p']=np.round(np.clip(P/2.5,-1,1)*32767); a['n'][:,:3]=np.round(N*127); a['n'][:,3]=np.round(np.clip(mat,0,1)*127); a['u']=np.round(np.clip(W[:,H].sum(1),0,1)*255); a['o']=np.round(np.clip(ao,0,1)*255); a['t']=np.round(np.clip(T,0,255)) if couleur else np.round(np.clip(T,0,1)*65535).astype('<u2').view('u1').reshape(-1,4)
        while len(s.b)%4: s.b+=b'\0'
        r={'v':len(s.b),'nv':n,'i':0,'ni':int(F.size),'S':24}; s.b+=a.tobytes(); r['i']=len(s.b); big=n>65535
        if big: r['big']=1
        s.b+=F.astype('<u4' if big else '<u2').tobytes()
        if couleur: r['teint']=1
        return r
def ecrit(nom,base,L,PK,trou=0,tard=0,ou=None,relief=None):
    ou=ou or CO+'sortie/'; d={'base':base,'lod':L}
    if trou: d['trou']=1
    if tard: d['tard']=1
    if relief: d['relief']=relief
    for n,b in((f'corps_{nom}.bin',bytes(PK.b)),(f'corps_{nom}.json',json.dumps(d,separators=(',',':')).encode())): open(ou+n+'.x','wb').write(b); os.replace(ou+n+'.x',ou+n)
    print('ECRIT',nom,base,'%.0f ko'%(len(PK.b)/1000),[r['ni']//3 for r in L])
def lit(nom,ou=None):
    ou=ou or CO+'sortie/'; d=json.load(open(ou+f'corps_{nom}.json')); b=open(ou+f'corps_{nom}.bin','rb').read(); R=[]
    for r in d['lod']: a=np.frombuffer(b,DT4,r['nv'],r['v']); f=np.frombuffer(b,'<u4' if r.get('big') else '<u2',r['ni'],r['i']).reshape(-1,3).astype(int); R.append((a,f,r))
    return d,R
_base={}
def poids_base(nom,P,k=6):
    """The weights (22) of the skin of a base at the nearest places: what a piece of cloth must take."""
    if nom not in _base: q=np.load(CO+f'sortie/base_{nom}.npz'); from scipy.spatial import cKDTree; _base[nom]=(cKDTree(q['P']),q['W'])
    t,W=_base[nom]; d,i=t.query(P,k=k); w=1/(d+2e-3)**2; return (W[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
# ---------- To look at a body in a pose, as the graphics card does it ----------
def pose(m,W,P,N):
    """m: 33 x 3 x 4 matrices (where the point at rest goes)."""
    Q=np.einsum('nb,bij,nj->ni',W,m[:,:,:3],P)+W@m[:,:,3]; return Q,unit(np.einsum('nb,bij,nj->ni',W,m[:,:,:3],N))
def tors_mat(m):
    """Fills 23..32 from the others (the same as torsion() of corps.js)."""
    def tw(Q,d): v=np.array([Q[2,1]-Q[1,2],Q[0,2]-Q[2,0],Q[1,0]-Q[0,1]])@d; return math.atan2(v,np.trace(Q)-d@Q@d+1e-12 if False else (np.trace(Q)-d@Q@d))
    for s,(t1,t2,br) in(('L',(23,24,27)),('R',(25,26,28))):
        a,b,c=(RP[I[f'{s} {n}']] for n in('UpperArm','Forearm','Hand')); cl,ua,fo,ha=(m[I[f'{s} {n}'],:,:3] for n in('Clavicle','UpperArm','Forearm','Hand')); d=unit(c-b); t=tw(fo.T@ha,d)
        for k,q in((t1,.5),(t2,1.)): r=fo@axe(d,t*q); m[k,:,:3]=r; m[k,:,3]=fo@b+m[I[f'{s} Forearm'],:,3]-r@b
        d=unit(b-a); t=tw(cl.T@ua,d); r=ua@axe(d,-t*.5); m[br,:,:3]=r; m[br,:,3]=ua@a+m[I[f'{s} UpperArm'],:,3]-r@a
    for i,a,b in((29,7,8),(30,15,16),(31,10,11),(32,18,19)):
        A,Bb=m[a,:,:3],m[b,:,:3]; Q=A.T@Bb; an=math.acos(np.clip((np.trace(Q)-1)/2,-1,1)); v=np.array([Q[2,1]-Q[1,2],Q[0,2]-Q[2,0],Q[1,0]-Q[0,1]]); r=A@(axe(v,an/2) if np.linalg.norm(v)>1e-7 else np.eye(3)); m[i,:,:3]=r; m[i,:,3]=Bb@RP[b]+m[b,:,3]-r@RP[b]
    return m
