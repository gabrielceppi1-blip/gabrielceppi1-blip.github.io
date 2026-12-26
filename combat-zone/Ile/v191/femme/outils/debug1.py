import numpy as np,json
O='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'
s=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/f/heros_soldat.json')); NB=s['os']; H0=np.array(s['tete']); I={n:i for i,n in enumerate(NB)}
for n in('Hips','Spine','Spine1','Spine2','Neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','LeftUpLeg','LeftLeg','LeftFoot'): print(n,H0[I[n]].round(3))
q=np.load(O+'sortie/homme_femme.npz'); P=q['P'];W=q['W'];pt=q['part']; c=np.load(O+'src/carte0.npz')['P']; X=q['tete']
for n in('Spine2','Neck','LeftShoulder','LeftArm','LeftForeArm'): print('elle',n,X[I[n]].round(3))
m=np.where((pt==0)&(P[:,1]>1.40)&(abs(P[:,0])>.075)&(P[:,0]<0))[0]
for i in m[np.argsort(-P[m,1])][:14]: o=np.argsort(-W[i])[:4]; print(P[i].round(3),'avant',c[i].round(3),[(NB[k],round(float(W[i,k]),2)) for k in o])
