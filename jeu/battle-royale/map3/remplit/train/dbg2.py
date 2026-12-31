import json,numpy as np
from scipy.ndimage import map_coordinates as mc
from scipy.spatial import cKDTree
R_=1280;V='../voies/';W=json.load(open(V+'o/m2_reseau.json'))['W'];w=W[0];P=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));D=np.gradient(P,axis=0);D/=np.hypot(*D.T)[:,None];M=np.c_[-D[:,1],D[:,0]]
HF=np.load('../serre/sol_neuf.npz')['H'];z=np.load(V+'base.npz');bs=z['bs'];HB=np.where(bs,z['HN'],z['H']);H1=np.fromfile(V+'t/H1.f32','<f4').reshape(2561,2561);pi=np.load(V+'tenu_exact.npz')['pieds']
at=lambda F,q,o=1:mc(F.astype('f4'),[R_-q[:,1],q[:,0]+R_],order=o)
RD=[(v['nom'],np.array(v['P'])*[1,-1],v['l'],v['h'],v['f']) for v in W[1:] if not v['rail']];K=cKDTree(np.concatenate([r[1] for r in RD]));O=np.concatenate([np.full(len(r[1]),i) for i,r in enumerate(RD)]);IX=np.concatenate([np.arange(len(r[1])) for r in RD])
za=at(HF,P)-h;o=f=='0';print('axe >.1 :',[(int(i),round(float(za[i]),2)) for i in np.flatnonzero(o&(za>.1))][:12])
U=np.arange(-26,26.1,.5)
import collections;C=collections.Counter();ex={}
S=np.stack([at(HF,P+M*u) for u in U],1);pe=np.abs(np.diff(S,axis=1))/.5
for i in np.flatnonzero(o):
    for j in np.flatnonzero(pe[i]>1.0):
        u=U[j]+.25;q=(P[i]+M[i]*u)[None];d,k=K.query(q);d=d[0];r=RD[O[k[0]]];b=at(HB,np.r_[q+M[i]*.5,q-M[i]*.5]);nat=abs(b[0]-b[1])
        c='naturel' if nat>.8 else 'pied' if at(pi,q,0)[0] else 'route '+r[0] if d<r[2]/2+4 else 'ville' if at(bs,q,0)[0] else 'autre';C[c]+=1;ex.setdefault(c,[]).append((int(i),round(float(u),1),round(float(pe[i,j]),1),round(float(S[i,j]-h[i]),1),round(float(at(HB,q)[0]-h[i]),1)))
for c,n in C.most_common(16): print(c,n,'metres',[int(v) for v in sorted({e[0]//20*20 for e in ex[c]})][:26],len({e[0] for e in ex[c]}),ex[c][::max(1,n//3)][:4])
