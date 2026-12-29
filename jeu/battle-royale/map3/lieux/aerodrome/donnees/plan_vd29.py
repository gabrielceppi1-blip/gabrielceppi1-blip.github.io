"""plan_vd29.py : plan29 dans la forme que lisent lieu29.py, pose.py et verifie29.py (reperes et outils de plan_vd.py)"""
from plan_vd import *
import plan29 as P9
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};HAUTS=P9.HAUTS;HZ,CREUX={},{};ENTRE=dict(vd_ligne=(6.6,1.3,.9,1.7));SHOP=(84.,40.5);portes=lambda:[(999.,999.)]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def cloture(): return [list(q) for q in P9.cloture()]
PENTE=.36;pente=lambda u:-PENTE*np.clip((-121.-np.asarray(u,float))/10.,0,1)      # la rue de service descend vers la route de l'ouest
