# where do the triangles go: compte.py <id>
import sys,os;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v192/outils')
from atelier import *
import atelier,collections,traceback
ID=sys.argv[1];D=f'{S}/v192/cartes/{ID}'
bpy.ops.wm.read_factory_settings(use_empty=True);C=Carte(ID);ns=dict(vars(atelier));ns.update(C=C,ICI=D);src=open(D+'/plan.py').read();exec(compile(src,D+'/plan.py','exec'),ns)
cnt=collections.Counter();lay=collections.Counter();colc=collections.Counter();t0=C.tri;d0=C.dur
def who():
    f=sys._getframe(2);n=None
    while f:
        if f.f_code.co_filename.endswith('/plan.py'): n=f.f_lineno;break
        f=f.f_back
    return n
def tri(P,mat,U=None,c='gros',dur=False,m=None):
    k=len(np.asarray(P,np.float32).reshape(-1,3,3));w=who();cnt[(w,c)]+=k;lay[c]+=k
    if dur: colc[w]+=k
    return t0(P,mat,U,c,dur,m)
def dur(P): colc[who()]+=len(np.asarray(P,np.float32).reshape(-1,3,3));return d0(P)
C.tri=tri;C.dur=dur
ns['plan'](C);L=src.split('\n')
print(lay)
for (w,c),k in cnt.most_common(int(sys.argv[2]) if len(sys.argv)>2 else 40): print(k,c,w,L[w-1].strip()[:130] if w else '')
print('chocs',sum(colc.values()))
for w,k in colc.most_common(14): print(k,w,L[w-1].strip()[:110] if w else '')
