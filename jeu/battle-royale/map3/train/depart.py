"""depart.py A | B : essaie les quais les plus plats, garde la ligne la moins chere. A : terminus du bas a droite -> m_riviere_A.npy ; B : quai de TOLE-FROIDE -> m_ouest_est_B.npy"""
import sys,math,time,numpy as np
from scan import scan
from trace_train import cherche,V,VAR
q=sys.argv[1];t0=time.time();C=[];b=(1e9,)
for r in scan(*((590,880,-460,-300) if q=='A' else (690,960,-190,-60)),12):
    if r[0]<7 and all(math.hypot(r[1]-c[1],r[2]-c[2])>40 or abs(r[3]-c[3])>20 for c in C): C.append(r)
    if len(C)>=7: break
print(q,round(time.time()-t0),'s',C,flush=True)
for r in C:
    for a in(r[3],r[3]+180):
        u=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);c0=np.array(r[1:3]);e=c0-u*56
        if time.time()-t0>50: break
        if q=='A':
            if u[0]<-.3: continue                   # on s'eloigne vers l'est, jamais de demi-tour
            i=215;T,c=cherche(V[i,:2],math.atan2(*(V[i+6]-V[i-6])[1::-1]),V[i,2],VAR['riviere'][0][:-1]+[(*e,11,a%360)])
            if T is not None: T=np.r_[T,T[-1]+u*np.arange(8,118,8)[:,None]]
        else:
            if u[0]<-.3: continue
            i=25;T,c=cherche(V[i,:2],math.atan2(*(V[i-6]-V[i+6])[1::-1]),V[i,2],[(*e,11,a%360),(*(c0+u*56),11,a%360)]+VAR['ouest_est'][1][1:])
        if T is not None and c+r[0]*60<b[0]: b=(c+r[0]*60,r,a);np.save('m_riviere_A.npy' if q=='A' else 'm_ouest_est_B.npy',T);print(' mieux',round(b[0]),r,a,flush=True)
