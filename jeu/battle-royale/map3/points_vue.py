"""points_vue.py <pret> <data> n modele… : pour chaque modele, n places de photo a 8-12 m, sur un point de bot, la vue degagee (hauteur des yeux). Affiche la chaine VUES d'essai.sh"""
import sys,json,math,random,numpy as np
from numba import njit
A=sys.argv[:];S='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/flotte.py';SRC=open(S).read().split('\nout=[]')[0].replace('@njit(cache=True)','@njit')
sys.argv=['f',A[1],A[4] if A[4][0] in'-0123456789' else '-491,-487','135'];M=[m for m in A[4:] if m[0] not in '-0123456789'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
P=np.array([p[:3] for p in json.load(open(A[2].rstrip('/')+'/m2_placements.json'))['bots']['points']],float)
TV=[];KV=[]
for i,(n,q) in enumerate(g['IN']): t=g['tourne'](g['CO'][n],q);TV.append(t);KV.append(np.full(len(t),i))
TV=np.concatenate(TV);KV=np.concatenate(KV)
def libre(a,b,moi):
    d=b-a;e1=TV[:,1]-TV[:,0];e2=TV[:,2]-TV[:,0];h=np.cross(d,e2);k=(e1*h).sum(1);k=np.where(np.abs(k)<1e-9,1e-9,k);s=a-TV[:,0];u=(s*h).sum(1)/k;q=np.cross(s,e1);v=(q@d)/k;t=(e2*q).sum(1)/k
    return not((u>=0)&(v>=0)&(u+v<=1)&(t>.02)&(t<.97)&(KV!=moi)).any()
O=[];rng=random.Random(3)
for m in M:
    I=[(i,q) for i,(n,q) in enumerate(g['IN']) if n==m];rng.shuffle(I);k=0
    for i,q in I:
        c=np.array([q[0],q[1],q[2]+1.3]);d=np.hypot(P[:,0]-q[0],P[:,1]-q[1]);J=[j for j in np.nonzero((d>7.5)&(d<13)&(np.abs(P[:,2]-q[2])<1.5))[0]];rng.shuffle(J)
        j=next((j for j in J if libre(P[j]+[0,0,1.65],c,i)),None)
        if j is None: continue
        O.append('%s%d|11|clair|%.2f,%.2f|%.2f,%.2f,%.2f'%(m.replace('_',''),k,P[j][0],P[j][1],q[0],q[1],1.2));k+=1
        if k>=int(A[3]): break
print(';'.join(O))
