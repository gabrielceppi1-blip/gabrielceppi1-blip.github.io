import json,numpy as np
from collections import Counter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=S+'final/etat/'
import os
R=[p for p in (F+'pret/m2_reseau.json',F+'data/m2_reseau.json') if os.path.exists(p)][0]
W=json.load(open(R))['W'];print(len(W),list(W[0].keys()))
P=json.load(open(F+'data/m2_placements.json'));print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in P.items()})
neuf={w['nom'] for w in json.load(open(S+'voies/neuf.json')).get('W',[])} if isinstance(json.load(open(S+'voies/neuf.json')),dict) else set()
lo=[]
for w in W:
    p=np.array(w['P'],float);h=np.array(w['h'],float);d=np.hypot(*np.diff(p,axis=0).T)+1e-6;s=np.abs(np.diff(h))/d
    k=max(1,int(4/w['ds']));t=np.unwrap(np.arctan2(*np.diff(p,axis=0).T[::-1]));c=np.abs(t[k:]-t[:-k])/(k*w['ds']) if len(t)>k else np.array([0])
    lo.append((w['nom'],len(p)*w['ds'],s.max(),1/max(c.max(),1e-3),w.get('l',w.get('w',0))))
print('PENTES >14%');[print(' ',n,round(L),'m',round(s*100),'%') for n,L,s,r,l in sorted(lo,key=lambda q:-q[2])[:14] if s>.14]
print('VIRAGES < 9 m');[print(' ',n,round(L),'m r',round(r,1),l) for n,L,s,r,l in sorted(lo,key=lambda q:q[3])[:16] if r<9]
