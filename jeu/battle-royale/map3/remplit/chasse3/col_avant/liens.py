"""liens.py : 3. chaque chemin de bot (portes, couloirs, escaliers, rues) avale par un corps de 35 cm de rayon et 1,8 m de haut, tous objets poses -> liens.json [[modele,x,y,nb de chemins coupes, libre], ...]"""
from monde import *;import collections,time
t0=time.time();T,K,OB=fait();c,L=range_(T);print(len(T),'triangles',len(OB),'objets',round(time.time()-t0,1),'s')
B=PL['bots'];Q=np.array([p[:3] for p in B['points']],float);E_=np.array(B['liens']);a,b=Q[E_[:,0]],Q[E_[:,1]];n=np.maximum(1,np.ceil(np.linalg.norm(b-a,axis=1)/.25)).astype(int);i=np.repeat(np.arange(len(n)),n+1);k=np.concatenate([np.arange(m+1)/m for m in n]);P=a[i]+(b-a)[i]*k[:,None]
d,w=gene(P,T,K,c,L,.55,1.75);R=float(os.environ.get('RAYON',.33));bad=d<R;print('points',len(P),'genes',bad.sum(),round(time.time()-t0,1),'s')
lb=np.unique(i[bad]);print('chemins coupes',len(lb),'sur',len(n));dm=np.full(len(n),9.);np.minimum.at(dm,i,d);wm=np.zeros(len(n),int);s=np.argsort(-d);wm[i[s]]=w[s]
R_={}
for e in lb: R_.setdefault(int(wm[e]),[]).append((round(float(dm[e]),2),int(e)))
O=sorted([[OB[o][0],*[round(v,1) for v in OB[o][1][:3]],len(v),min(v)[0]] for o,v in R_.items()],key=lambda r:-r[4]);json.dump(O,open(ICI+'liens.json','w'));json.dump([int(e) for e in lb],open(ICI+'liens_coupes.json','w'))
cc=collections.Counter()
for o in O: cc[o[0]]+=o[4]
print(cc.most_common(40));print(O[:25])
