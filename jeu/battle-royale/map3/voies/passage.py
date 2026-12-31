"""passage.py [reseau] [dossier des formes] : une voiture roule sur toutes les voies (3 files, a 0,5 et 1,2 m du sol) : quelle forme de route, de pont ou de mur la bloque ?"""
import json,gzip,sys,numpy as np
from scipy.spatial import cKDTree
import collections
d=(sys.argv[1] if len(sys.argv)>1 else 'o').rstrip('/')+'/';W=json.load(open(d+'m2_reseau.json'))['W'];J=json.load(open(d+'m2_voies.json'));B=gzip.open(d+'m2_voies.bin.gz').read();T,N_=[],[]
for f in J:
    w=4 if f['nv']>65535 else 2;V=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);X=np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3);t=V[X];n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);l=np.linalg.norm(n,axis=1)+1e-9;k=(np.abs(n[:,1])/l<.6)&(l>.02);T.append(t[k]);N_+=[f['n']]*int(k.sum())
T=np.concatenate(T);C=T.mean(1);R=np.linalg.norm(T-C[:,None],axis=2).max(1);K=cKDTree(C[:,[0,2]]);P0,P1,Q=[],[],[]
for w in W:
    p=np.array(w['P'],float);h=np.array(w['h'],float);s=max(1,int(1.6/w['ds']));I=np.arange(0,len(p)-s,s)
    if not len(I): continue
    a,b=p[I],p[I+s];t=b-a;t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;m=np.stack([-t[:,1],t[:,0]],1)
    for u in((-1.,0,1.) if w['rail'] else (-w['l']*.32,0,w['l']*.32)):
        for z in((.5,1.6) if w['rail'] else (.5,1.2)): P0.append(np.c_[a[:,0]+m[:,0]*u,h[I]+z,a[:,1]+m[:,1]*u]);P1.append(np.c_[b[:,0]+m[:,0]*u,h[I+s]+z,b[:,1]+m[:,1]*u]);Q+=[(w['nom'],int(i)) for i in I]
P0,P1=np.concatenate(P0),np.concatenate(P1);G=K.query_ball_point((P0[:,[0,2]]+P1[:,[0,2]])/2,9.);i=np.repeat(np.arange(len(G)),[len(g) for g in G]);j=np.concatenate([np.array(g,int) for g in G if len(g)]);o=P0[i];D=P1[i]-o;a,b,c=T[j,0],T[j,1],T[j,2];e1,e2=b-a,c-a;pv=np.cross(D,e2);de=(e1*pv).sum(1);de=np.where(abs(de)<1e-9,1e-9,de);tv=o-a;u=(tv*pv).sum(1)/de;qv=np.cross(tv,e1);v=(D*qv).sum(1)/de;t=(e2*qv).sum(1)/de;k=(u>=0)&(v>=0)&(u+v<=1)&(t>=0)&(t<=1)
S={}
for x,y in zip(i[k],j[k]): S.setdefault((Q[x][0],Q[x][1]//12,N_[y].split()[0]),P0[x])
for (n,z,f),p in sorted(S.items()): print(n,'vers',z*12,'m',f,[round(float(p[0])),round(float(-p[2])),round(float(p[1]),1)])
print(len(P0),'passages essayes',len(S),'endroits bloques')
