import sys;sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees']
from lib_vt import *
import base,base26,batir;print(base.__file__,base26.__file__,batir.__file__)
P=base.Paquet if hasattr(base,'Paquet') else None
import inspect
K=Kit
print(sorted(n for n in dir(K) if not n.startswith('__')))
for n in ('boite','bloc','bute','bute_barre','face','tri','tube','barre','profil','tour','tablier','escalier','garde','hublot','porte'):
    f=getattr(K,n,None)
    if f: print(n,inspect.signature(f),'|',(inspect.getdoc(f) or '')[:160],inspect.getsourcefile(f).split('/')[-1])
for f in (volees,mur6,mur_m,dalle_poly,sols,repere,quad,poser if 'poser' in globals() else pose,R): print(f.__name__,inspect.signature(f) if callable(f) else '',(inspect.getdoc(f) or '')[:300])
print(inspect.getsource(R)[:1400]); print(inspect.getsource(fab)[:2600]); print(inspect.getsource(volees)[:1800]); print(inspect.getsource(mur6)[:1800])
print({k:v for k,v in globals().items() if isinstance(v,int) and k.isupper()})
