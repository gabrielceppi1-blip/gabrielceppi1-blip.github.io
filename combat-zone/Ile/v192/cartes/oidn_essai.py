import sys, time, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes')
from oidn4 import debruite
H=W=512; rs=np.random.RandomState(1); y,x=np.mgrid[0:H,0:W]; base=np.dstack([.3+.5*np.exp(-((x-200)**2+(y-260)**2)/9000.),.3+.3*np.exp(-((x-300)**2+(y-200)**2)/9000.),.4*np.ones((H,W))]).astype(np.float32); C=np.ones((H,W),bool); C[:,250:256]=False; base[~C]=0
b=base*rs.gamma(3,1/3.,base.shape).astype(np.float32); t=time.time(); d=debruite(b,C); print('erreur avant',np.abs(b-base)[C].mean(),'apres',np.abs(d-base)[C].mean(),d.shape,round(time.time()-t,2),'s')
