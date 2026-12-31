import json,numpy as np,sys
from scipy.spatial import cKDTree
W=json.load(open('o/m2_reseau.json'));O=json.load(open('../final/etat/pret/m2_reseau.json'))
R=W['W'][0];RP=np.array(R['P']);T=cKDTree(RP);H=np.fromfile('t/H0.f32','<f4').reshape(2561,2561)
for n in sys.argv[1:]:
    w=[w for w in W['W'] if w['nom']==n][0];P=np.array(w['P']);d,k=T.query(P);y=H[np.round(P[:,1]+1280).astype(int),np.round(P[:,0]+1280).astype(int)];o=[a for a in O['W'] if a['nom']==n];ob=[(a['ponts'],len(a['P'])) for a in o]
    print(n,'n',len(P),'ponts',w['ponts'],'avant',ob)
    for a,b in w['ponts']:
        for i in range(max(0,a-4),min(len(P),b+5),max(6,(b-a)//10)): print('  ',i,P[i].round(),'h',w['h'][i],'nat',y[i].round(1),'rail d',d[i].round(1),'m',k[i],'zr',R['h'][k[i]])
