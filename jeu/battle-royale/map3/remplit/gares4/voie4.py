"""voie4.py : la ligne de train/ligne.json en coordonnees (m metre, v ecart a gauche du sens de la ligne)"""
import json,math,numpy as np
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
LI=json.load(open(S+'train/ligne.json'));V=np.array(LI['voie']);G_={g[0]:g[1] for g in LI['gares']};_t=np.gradient(V[:,:2],axis=0);_t=np.array([_t[max(0,i-3):i+4].mean(0) for i in range(len(V))]);T_=_t/np.hypot(*_t.T)[:,None];AR=cKDTree(V[:,:2])
def pt(m,v=0.):
    """-> x, y, z du rail, cap en degres"""
    m=min(max(m,0),len(V)-1.001);i=int(m);f=m-i;p=V[i]*(1-f)+V[i+1]*f;t=T_[i]*(1-f)+T_[i+1]*f;t=t/np.hypot(*t);return p[0]-t[1]*v,p[1]+t[0]*v,float(p[2]),math.degrees(math.atan2(t[1],t[0]))
def mv(xy):
    """points (n,2) -> m, v"""
    xy=np.atleast_2d(xy);_,k=AR.query(xy);d=xy-V[k,:2];t=T_[k];return k+(d*t).sum(1),t[:,0]*d[:,1]-t[:,1]*d[:,0]
