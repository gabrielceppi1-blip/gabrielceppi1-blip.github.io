"""controle.py : regles et cout, sur la map posee (essai/) comparee a la map d'avant (final/etat)"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
from outil import *
X=Map(D+'/essai/pret',D+'/essai/data');A=json.load(open(S+'final/etat/pret/m2_carte.json'))['inst'];ar=lambda n:n.startswith(('arbre','sapin'));TS=np.array([[q[0],q[1],q[4],i] for i,(n,l) in enumerate(X.C['inst'].items()) if ar(n) for q in l if q[2]>-100]);NV=np.array([q[:5] for n,l in X.C['inst'].items() if ar(n) for q in l[len(A.get(n,[])):]])
pl=json.load(open(D+'/plan.json'));print('anciens intacts',all(X.C['inst'][n][:len(l)]==l for n,l in A.items()),'neufs',len(NV))
d=X.TV.query(NV[:,:2]);b=d[0]-X.V[d[1],2];print('bord de voie : min',round(b.min(),2),' <3 m :',int((b<3).sum()))
k=cKDTree(TS[:,:2]).query(NV[:,:2],k=2)[0][:,1];print('entre troncs : min',round(k.min(),2),'mediane',round(np.median(k),2),' <1,8 m :',int((k<1.8).sum()))
bt=np.array([[q['x'],q['y'],s] for q in X.C['bat'] for s in [X.rayon(q['n'])]]);print('batiments (cercle) <4 m :',int(((np.hypot(NV[:,None,0]-bt[:,0],NV[:,None,1]-bt[:,1])-bt[:,2]).min(1)<4).sum()))
P=np.array([p[:2] for p in X.PL['bots']['points']]);L=np.array(X.PL['bots']['liens']);a,c=P[L[:,0]],P[L[:,1]];T=cKDTree(NV[:,:2]);mn=9;co=0
for p,q in zip(a,c):
    for i in T.query_ball_point((p+q)/2,np.hypot(*(q-p))/2+1.5): u=q-p;t=np.clip(((NV[i,:2]-p)@u)/(u@u+1e-9),0,1);e=np.hypot(*(p+t*u-NV[i,:2]));mn=min(mn,e);co+=e<1.
print('liens de bots : tronc le plus proche',round(mn,2),' <1 m :',co)
for i,s in enumerate(pl['sentiers']): s=np.array(s);print('sentier',i,'arbre le plus proche',round(cKDTree(TS[:,:2]).query(s)[0].min(),2),'pente max',round(max(X.pente(*p) for p in s),2),'pres de bots',round(float(cKDTree(P).query(s)[0].max()),1))
# vue : depuis 300 points de la foret, 24 rayons, tronc de 0,3 m (et fourre de 0,8 m)
M=np.load(D+'/masque.npz')['foret'];g=np.random.default_rng(1);I=np.argwhere(M>200);Q=I[g.integers(0,len(I),300)]*[-1,1]+[790,420];bu=np.array([q[:2] for n,l in X.C['inst'].items() if n.startswith(('buisson_0','buisson_1','buisson_3')) for q in l if 400<q[0]<820 and 380<q[1]<800]);F=TS[(TS[:,0]>400)&(TS[:,0]<820)&(TS[:,1]>380)]
def vue(O,r):
    o=[]
    for y,x in Q:
        v=O[:,:2]-[x,y];n=np.hypot(*v.T);s=(n<90)&(n>r);v,n=v[s],n[s]
        for an in np.arange(24)*math.pi/12: u=np.array([math.cos(an),math.sin(an)]);l=v@u;w=np.abs(v@[-u[1],u[0]])<r;h=l[w&(l>0)];o.append(h.min() if len(h) else 90)
    return np.array(o)
for nm,v in(('troncs',vue(F,.3)),('troncs et fourres',np.minimum(vue(F,.3),vue(bu,.7)))): print('vue bouchee par',nm,': mediane',round(np.median(v)),'m, plus de 40 m :',round(100*(v>40).mean()),'%')
for nm,W in(('avant',np.array([q[:2] for n,l in A.items() if ar(n) for q in l if q[2]>-100])),('apres',TS[:,:2])): h=np.histogram2d(W[:,0],W[:,1],bins=np.arange(-1280,1281,64))[0];print('arbres par carre de 64 m',nm,': max',int(h.max()),'; a moins de 150 m d un joueur au coeur',max(len(cKDTree(W).query_ball_point(p,150)) for p in ((742,614),(690,660),(520,460),(486,748))))
