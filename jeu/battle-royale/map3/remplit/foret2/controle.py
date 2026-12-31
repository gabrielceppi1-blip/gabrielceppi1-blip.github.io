"""controle.py : regles et cout des deux bois et des couloirs, sur essai/ compare a essai/avant. python controle.py"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/..',D]
from outil import *;from interdits import interdit,TYRO
X=Map(D+'/essai/pret',D+'/essai/data');A=json.load(open(D+'/essai/avant/pret/m2_carte.json'))['inst'];ar=lambda n:n.startswith(('arbre','sapin'));I=X.C['inst'];bu=lambda n:n.startswith('buisson')
nv=lambda f:np.array([q[:5] for n,l in I.items() if f(n) for q in l[len(A.get(n,[])):]]);tt=lambda M,f:np.array([q[:2] for n,l in M.items() if f(n) for q in l if q[2]>-100]);N=nv(ar);B=nv(bu);T=tt(I,ar);T0=tt(A,ar)
print('anciens intacts',all(I[n][:len(l)]==l for n,l in A.items()),'| arbres +',len(N),'buissons +',len(B),'| poids +%.1f %%'%(100*(len(N)+len(B)/4)/len(T0)),'| autres +',sum(len(l)-len(A.get(n,[])) for n,l in I.items() if not ar(n) and not bu(n)))
P=np.array([p[:2] for p in X.PL['bots']['points']]);L=np.array(X.PL['bots']['liens']);a,c=P[L[:,0]],P[L[:,1]];w=interdit((-660,985,-560,880));cab=[(np.array(t[0][:2]),np.array(t[1][:2])) for t in [(t['de'],t['a']) for t in X.PL['tyroliennes']]+TYRO]
seg=lambda q,p,r:np.hypot(*(p+np.clip(((q-p)@(r-p))/((r-p)@(r-p)+1e-9),0,1)[:,None]*(r-p)-q).T)
H=[(q[0],q[1],q[2],n) for q,n in ((o,o[3]) for o in X.O) if not n.startswith(('arbre','sapin','buisson','rocher_0','souche','herbe','fleur'))];HT=cKDTree(np.array([h[:2] for h in H]));HR=np.array([min(h[2],30) for h in H])
for nm,Q,md in(('arbres',N,3),('buissons',B,2.5)):
    q=Q[:,:2];d,k=X.TV.query(q);v=d-X.V[k,2];lien=np.full(len(q),99.);KQ=cKDTree(q)
    for p,r in zip(a,c):
        for i in KQ.query_ball_point((p+r)/2,np.hypot(*(r-p))/2+1.5): lien[i]=min(lien[i],seg(q[i:i+1],p,r)[0])
    e=[min((math.hypot(H[j][0]-x,H[j][1]-y)-HR[j] for j in HT.query_ball_point((x,y),32)),default=99) for x,y in q];cz=w[np.round(880-q[:,1]).astype(int),np.round(q[:,0]+660).astype(int)]
    print(nm,': voie min %.1f (<%s : %d)'%(v.min(),md,(v<md).sum()),'| lien de bots min %.2f (<1 m : %d)'%(lien.min(),(lien<1).sum()),'| cours, acces, coffres min %.1f'%cz.min(),'| cable min %.1f'%min(seg(q,*t).min() for t in cab),'| objet min %.1f (<0,3 : %d)'%(min(e),sum(z<.3 for z in e)),'| eau',sum(X.eau(*z) for z in q),'| hors cercle',int((np.hypot(q[:,0]-JX,q[:,1]-JY)>JR).sum()),'| pente max %.2f'%max(X.pente(*z,1) for z in q))
kt=cKDTree(T);d=kt.query(N[:,:2],k=2)[0][:,1];print('entre troncs : min %.1f, quart %.1f, mediane %.1f, trois quarts %.1f'%(d.min(),*np.percentile(d,(25,50,75))),'| tailles',np.round(np.percentile(N[:,4],(5,50,95)),2))
def glisse(W): h=np.histogram2d(W[:,0],W[:,1],bins=np.arange(-1280,1281,8))[0];c=np.pad(h.cumsum(0).cumsum(1),((1,0),(1,0)));return c[8:,8:]-c[:-8,8:]-c[8:,:-8]+c[:-8,:-8]
g0,g1=glisse(T0),glisse(T);print('arbres par carre de 64 m (fenetre glissante de 8 m) : max avant',int(g0.max()),'apres',int(g1.max()),'; max la ou on ajoute',int(g1[g1>g0].max()))
g=np.random.default_rng(1);BT=tt(I,bu)
for nm in('douce','monts'):
    p=json.load(open(D+'/plan_%s/bon/plan.json'%nm));M=np.load(D+'/plan_%s/bon/masque.npz'%nm)['foret'];Z=p['Z'];J=np.argwhere(M>200);s=(slice(None),);dans=lambda W:np.array([q for q in W[:,:2] if Z[0]<q[0]<Z[1] and Z[2]<q[1]<Z[3] and M[int(round(Z[3]-q[1])),int(round(q[0]-Z[0]))]>110]);t=dans(T);b=dans(BT);O=J[g.integers(0,len(J),220)]*[-1,1]+[Z[3],Z[0]];r=[]
    for y,x in O:
        m=90*np.ones(24)
        for W,ra in((t,.3),(b,.75)):
            v=W-[x,y];n=np.hypot(*v.T);v=v[n>ra]
            for k in range(24): u=np.array([math.cos(k*math.pi/12),math.sin(k*math.pi/12)]);l=v@u;h=l[(np.abs(v@[-u[1],u[0]])<ra)&(l>0)];m[k]=min([m[k],*h])
        r.append(m)
    r=np.array(r);print(nm,': bois',int((M>127).sum()),'m2, de',J.min(0)[::-1]+[Z[0],0],'a',J.max(0)[::-1]+[Z[0],0],'(x ; lignes %d a %d)'%(Z[3]-J[:,0].max(),Z[3]-J[:,0].min()),'| arbres',len(t),'(dont',len(dans(T0)),'deja la), %.0f par 4096 m2'%(len(t)/(M>127).sum()*4096),'buissons',len(b),'| vue bouchee : mediane %.0f m, plus de 40 m : %.0f %%'%(np.median(r),100*(r>40).mean()),'| sentiers : arbre le plus proche',[round(float(kt.query(np.array(q))[0].min()),1) for q in p['sentiers']],'pente max',[round(max(X.pente(*z) for z in q),2) for q in p['sentiers']])
V=cKDTree(np.r_[T,BT])
for k,Q in json.load(open(D+'/couloirs.json')).items():
    Q=np.array(Q);l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];u=np.arange(0,l[-1],1.);d=V.query(np.c_[np.interp(u,l,Q[:,0]),np.interp(u,l,Q[:,1])])[0]>6;m=c_=0
    for i_,z in enumerate(d):
        c_=c_+1 if z else 0
        if c_>m: m,ou=c_,(round(float(np.interp(u[i_]-c_/2,l,Q[:,0]))),round(float(np.interp(u[i_]-c_/2,l,Q[:,1]))))
    print('couloir',k,round(l[-1]),'m : a couvert (feuillage a moins de 6 m) %.0f %%, plus long decouvert %d m'%(100*(1-d.mean()),m),'vers',ou)
