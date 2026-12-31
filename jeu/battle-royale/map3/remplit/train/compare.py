"""compare.py : terrain d'essai contre la map d'aujourd'hui (final/etat) : ou change-t-il, et sous quels batiments"""
import sys,json,numpy as np;sys.path.insert(0,'../voies');import percees
from scipy.spatial import cKDTree
C,A,_=percees.charge('../final/etat/pret/');C2,B,_=percees.charge('essai/pret/');R=1280;D=B-A
z=np.load('../voies/base.npz');bs=z['bs'];eau=z['eau'];del z;pi=np.load('../voies/tenu_exact.npz')['pieds']
W=json.load(open('essai/pret/m2_reseau.json'))['W'];P=np.array(W[0]['P'])*[1,-1];O=np.array(json.load(open('ancienne.json')))[:,:2];I,J=np.nonzero(np.abs(D)>.1);q=np.c_[J-R,R-I].astype(float);dn,k=cKDTree(P).query(q);do=cKDTree(O).query(q)[0];d=D[I,J];ce=np.hypot(q[:,0]-165,q[:,1]-70)<822
print('change >10 cm',len(I),'| pres neuve(<45)',int((dn<45).sum()),'| pres ancienne seulement',int(((dn>=45)&(do<45)).sum()),'| ailleurs',int(((dn>=45)&(do>=45)&ce).sum()),'dont ville',int(((dn>=45)&(do>=45)&bs[I,J]).sum()))
a=(dn>=45)&(do>=45)&ce
if a.any():
    g={};
    for x,y,v in zip(q[a,0],q[a,1],d[a]): g.setdefault((int(x//40*40),int(y//40*40)),[]).append(v)
    print('  ailleurs :',[(c,len(v),round(max(v,key=abs),1)) for c,v in sorted(g.items(),key=lambda t:-len(t[1]))[:14]])
p=pi[I,J];print('pieds de batiment changes',int(p.sum()),'; pres neuve',int((p&(dn<45)).sum()))
g={}
for m,u,v,x,y in zip(k[p],dn[p],d[p],q[p,0],q[p,1]): g.setdefault((int(m//20*20),) if u<45 else ('loin',int(x//40*40),int(y//40*40)),[]).append((round(float(v),1),round(float(u))))
for c,v in sorted(g.items(),key=lambda t:-len(t[1]))[:24]: print('  ',c,len(v),'ecarts',min(v)[0],max(v)[0],'a',min(t[1] for t in v),'m')
