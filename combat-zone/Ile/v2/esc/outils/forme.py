"""Changes what stops the bodies (and what one sees, rarely) in a place of two against two, from the builder's file; writes the light file of the game in neuf_f/. x east, y north, z up from the main floor."""
import sys,json,os,zlib;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v2/esc/outils')
from coupe import *
D=S+'v2/esc/neuf_f/';BR=S+'v2/esc/brut/';os.makedirs(D,exist_ok=True)
def serre(J,b):
    out=[]
    def seize(at,n,c):
        v=np.frombuffer(b,np.uint16,n*c,at).reshape(-1,c);d=np.diff(v.astype(np.int32),axis=0,prepend=np.zeros((1,c),np.int32)).astype(np.int16).T.ravel();z=((d.astype(np.int32)<<1)^(d.astype(np.int32)>>15))&65535
        out.append((z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes())
    huit=lambda at,n:out.append(np.frombuffer(b,np.uint8,n*4,at).reshape(-1,4).T.tobytes())
    for p in J['parts']:
        n=p['n'];seize(p['p'],n,4);huit(p['r'],n);seize(p['u'],n,2)
        if 'l' in p: seize(p['l'],n,2)
        if 'k' in p: huit(p['k'],n)
        i=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).astype(np.int64);d=np.diff(i,prepend=0);z=np.where(d<0,-2*d-1,2*d)
        out.append((z&255).astype(np.uint8).tobytes()+(z>>8&255).astype(np.uint8).tobytes()+(z>>16).astype(np.uint8).tobytes())
    seize(J['col']['p'],J['col']['n'],9);return b'ESC1'+zlib.compress(b''.join(out),9)
class Forme:
    def __init__(s,i): s.i=i;s.J,s.b,s.T,s.B=lit(i);s.V,s.M=vue(i);s.plus=[];s.hors=np.zeros(len(s.T),bool);s.dit=[]
    def tri(s,*t): s.plus.append(np.array(t,float).reshape(-1,3,3))
    def quad(s,a,b,c,d): s.tri([a,b,c],[a,c,d])
    def boite(s,x0,y0,z0,x1,y1,z1,sauf=''):
        A=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        for n,q in(('h',(4,5,6,7)),('b',(3,2,1,0)),('s',(0,1,5,4)),('e',(1,2,6,5)),('n',(2,3,7,6)),('o',(3,0,4,7))):
            if n not in sauf: s.quad(*[A[k] for k in q])
    def montre(s,mat,x0,y0,z0,x1,y1,z1,mini=0):
        """what one sees there stops bodies too"""
        lo,hi=s.V.min(1),s.V.max(1);k=np.char.endswith(s.M,':'+mat)&(lo>=np.array([x0,y0,z0])-1e-3).all(1)&(hi<=np.array([x1,y1,z1])+1e-3).all(1);t=s.V[k];a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;t=t[a>mini];s.plus.append(t);s.dit.append(f'{mat} {len(t)}');return len(t)
    def ote(s,x0,y0,z0,x1,y1,z1):
        lo,hi=s.T.min(1),s.T.max(1);k=(lo>=np.array([x0,y0,z0])-1e-3).all(1)&(hi<=np.array([x1,y1,z1])+1e-3).all(1);s.hors|=k;return int(k.sum())
    def ecrit(s):
        J=json.loads(json.dumps(s.J));o=bytearray()
        def aj(a):
            while len(o)%4: o.append(0)
            p=len(o);o.extend(a);return p
        for p in J['parts']:
            n=p['n']
            for k,l in(('p',n*8),('r',n*4),('u',n*4),('l',n*4),('k',n*4),('x',p['i']*(4 if p['w'] else 2))):
                if k in p: p[k]=aj(s.b[p[k]:p[k]+l])
        N=np.concatenate([s.T[~s.hors],*s.plus,s.B]) if s.plus else np.concatenate([s.T[~s.hors],s.B]);q=N.reshape(-1,3);mn=np.minimum(q.min(0),s.J['col']['mn']);mx=np.maximum(q.max(0),np.array(s.J['col']['mn'])+s.J['col']['sz']);sz=mx-mn;f=lambda v:[round(float(x),5) for x in v]
        J['col'].update(n=len(N),bord=len(s.B),mn=f(mn),sz=f(sz),p=aj(np.round((q-mn)/sz*65535).astype(np.uint16).tobytes()));o=bytes(o);z=serre(J,o)
        os.makedirs(BR+s.i,exist_ok=True)
        for d,n,w in((D,f'plus_esc_{s.i}.json',json.dumps(J,separators=(',',':')).encode()),(D,f'plus_esc_{s.i}.bin',z),(BR+s.i+'/',f'plus_esc_{s.i}.json',json.dumps(J,separators=(',',':')).encode()),(BR+s.i+'/',f'plus_esc_{s.i}.bin',o)):
            open(d+n+'.n','wb').write(w);os.replace(d+n+'.n',d+n)
        print(s.i,'chocs',s.J['col']['n'],'→',len(N),'poids',os.path.getsize(S+f'plusv2/plus_esc_{s.i}.bin'),'→',len(z),s.dit)
if __name__=='__main__':        # is the game's file the builder's one?
    for i in 'cloitre rotonde serre toits chai train palace theatre'.split():
        J,b,_,_=lit(i);print(i,serre(J,b)==open(S+f'plusv2/plus_esc_{i}.bin','rb').read(),json.load(open(S+f'plusv2/plus_esc_{i}.json'))==J)
