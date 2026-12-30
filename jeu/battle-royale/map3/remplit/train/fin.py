"""fin.py : controles de la ligne sur la map d'essai posee en entier (train/essai)"""
import json,sys,os,numpy as np;sys.path.insert(0,'../remplit');from outil import Map
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import pose_train as Q
X=Map('essai/pret','essai/data');RS=json.load(open('essai/pret/m2_reseau.json'));W=RS['W'];w=W[0];P=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));K=cKDTree(P);L=np.array(json.load(open('ligne.json'))['voie'])
d,k=cKDTree(L[:,:2]).query(P);print('1 voie : ecart au plan accepte',d.max().round(3),'m, hauteur',np.abs(h-L[k,2]).max().round(3),'m, pente max',round(float(np.abs(np.diff(h)).max()*100),1),'%, tunnels',w['tunnels'],'ponts',w['ponts'])
r=X.PL['rail'];print('2 jeu : boucle',r['boucle'],'gares',len(r['gares']),'passages',len(r['passages']),'tetes',len(r['tunnels']),'voie',len(r['voie']))
n=0;o=[];DI=X.DI
for I in(X.C['inst'],X.C.get('details31') or {}):
    for m,l in I.items():
        if m.startswith(Q.GARDE): continue
        for q in l:
            if q[2]<-100: continue
            a,i=K.query(q[:2])
            if a>45: continue
            c,s=np.cos(np.radians(q[3])),np.sin(np.radians(q[3]));A,B=(np.array(v)*((q[4] if len(q)>4 else 1) or 1) for v in (DI[m][:2] if m in DI else ([-.3,-.3,0],[.3,.3,1])));g=np.stack(np.meshgrid(np.linspace(A[0],B[0],9),np.linspace(A[1],B[1],9)),-1).reshape(-1,2);e,kk=K.query(np.c_[q[0]+g[:,0]*c-g[:,1]*s,q[1]+g[:,0]*s+g[:,1]*c]);j=e.argmin()
            if e[j]<1.75 and q[2]+A[2]<h[kk[j]]+4.6 and q[2]+B[2]>h[kk[j]]+.5: n+=1;o.append((m,int(kk[j]),round(float(e[j]),1)))
print('3 objets dans le gabarit du train (1,75 m) :',n,sorted(set(o),key=lambda t:t[1])[:14])
z=np.array([X.sol(*p) for p in P])-h;t=f=='2';ti=t&(np.convolve(t,np.ones(9),'same')>8);print('4 sol sous la voie ouverte : de',z[f=='0'].min().round(2),'a',z[f=='0'].max().round(2),'m, a plus de 60 cm dessous aux metres',np.flatnonzero((f=='0')&(z<-.6))[:20].tolist(),'; terre au-dessus du rail dans les tunnels, au moins',z[ti].min().round(1),'m')
S=np.array(RS['solides']);mi=np.c_[(S[:,0]+S[:,2])/2,-(S[:,1]+S[:,3])/2];a,i=K.query(mi);v=(f[i]=='2');print('5 murs solides dans les tunnels',int((v&(a>2.6)&(a<3.1)).sum()),'; murs en travers de la voie',int(((a<1.6)&(np.abs(S[:,4]-h[i])<3)).sum()),'; trous',len(set(json.load(open('trous.json')))-set(X.C['trous'])),'manquants')
B=X.PL['bots'];b=np.array([p[:3] for p in B['points']]);E=np.array([q[:2] for q in B['liens']]);c,l=connected_components(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(b),)*2));g=np.bincount(l).argmax();T=cKDTree(b[:,:2]);O=json.load(open('../final/etat/data/m2_placements.json'))['bots'];bo=np.array([p[:3] for p in O['points']]);Eo=np.array([q[:2] for q in O['liens']]);co,lo=connected_components(coo_matrix((np.ones(len(Eo)),(Eo[:,0],Eo[:,1])),shape=(len(bo),)*2));go=np.bincount(lo).argmax();To=cKDTree(bo[:,:2]);V=[]
for q in X.PL['quartiers']+X.PL['petits']:
    i=T.query_ball_point(q['centre'][:2],60);j=To.query_ball_point(q['centre'][:2],60);V.append((q['nom'],round(float((l[i]==g).mean()*100)) if i else 0,round(float((lo[j]==go).mean()*100)) if j else 0))
print('6 bots : points',len(b),'d un seul tenant',round((l==g).mean()*100,1),'% (avant',round((lo==go).mean()*100,1),'%) ; lieux a moins de 90 % ou en baisse de 3 :',[x for x in V if x[1]<90 or x[1]<x[2]-3])
m=(b[E[:,0],:2]+b[E[:,1],:2])/2;print('  points de bots sur la voie ouverte (<1,6 m)',int((K.query(b[:,:2])[0]<1.6).sum()),'; dans les tunnels',sum(1 for p in b if (lambda a,i:a<2.6 and f[i]=='2' and p[2]<h[i]+3)(*K.query(p[:2]))))
