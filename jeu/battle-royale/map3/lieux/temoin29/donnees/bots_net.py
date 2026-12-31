"""bots_net.py : ote de bots_tf.json les points et les liens que les batiments neufs bouchent (compare a l'ancien TOLE-FROIDE). Repart toujours de avant/bots_tf.json."""
import json,math,os,shutil,numpy as np;from scipy.spatial import cKDTree
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/';A=D+'../temoin/';o=D+'donnees/avant_bots_tf.json';os.path.exists(o) or shutil.copyfile(A+'donnees/bots_tf.json',o)
import sys;sys.path.insert(0,D+'donnees');import plan31 as PL
def nuage(P):
    O=[]
    for n,u,v,z,a in PL.BAT:
        if not os.path.exists(P+n+'.json'): continue
        c=json.load(open(P+n+'.json'))['assets'][n]['col'];T=np.frombuffer(open(P+n+'.bin','rb').read(),'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float)
        for t in T:
            m=int(max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]))/.14)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;q=t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]);O.append(q+[u,v,z])
    return np.concatenate(O)
def bouche(N):
    def f(Q):
        Q=np.array(Q,float);r=np.zeros(len(Q),bool)
        for h in(.55,.8,1.05,1.3,1.55): r|=N.query(Q+[0,0,h],distance_upper_bound=.24)[0]<.24
        return r
    return f
B=json.load(open(o));P=B['points'];
for q in P:      # la tour ronde des bureaux a pris un coin du toit : ses points glissent a cote
    x,y=q[0]+38-7.6,q[1]-17+5.1;d_=math.hypot(x,y)
    if q[2]>15 and d_<2.5: q[0],q[1]=round(-38+7.6-2.2,1),round(17-5.1+2.2,1);print('point du toit deplace')
X=[q[:3] for q in P];av,ap=(bouche(cKDTree(nuage(p))) for p in(A+'pret/',D+'pret/'));neuf=ap(X)&~av(X);seg=lambda a,b:[[X[a][k]+(X[b][k]-X[a][k])*t for k in range(3)] for t in np.linspace(0,1,max(2,int(math.dist(X[a],X[b])/.2)))]
L=[];ol=0
for l in B['liens']:
    if neuf[l[0]] or neuf[l[1]]: continue
    s=seg(*l[:2])
    if (ap(s)&~av(s)).any(): ol+=1;print('lien',[round(v,1) for v in X[l[0]]],[round(v,1) for v in X[l[1]]]);continue
    L.append(l)
K=json.load(open(D+'pret/tf_kit.json'))['assets'];KB=open(D+'pret/tf_kit.bin','rb').read();O=[]
for n,u,v,z,an in json.load(open(D+'essai/objets.json')):
    if n not in K or not K[n]['col']['n']: continue
    c=K[n]['col'];T=np.frombuffer(KB,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);w=np.random.default_rng(1).dirichlet((1,1,1),40);q=(w@T).reshape(-1,3);an=math.radians(an);O.append(q@np.array([[math.cos(an),math.sin(an),0],[-math.sin(an),math.cos(an),0],[0,0,1]])+[u,v,z])
ob=bouche(cKDTree(np.concatenate(O)))
def morceaux(L):
    p=list(range(len(P)))
    def f(i):
        while p[i]!=i: p[i]=p[p[i]];i=p[i]
        return i
    for l in L: p[f(l[0])]=f(l[1])
    return [f(i) for i in range(len(P))]
m0=morceaux(B['liens']);aj=0
while True:      # on raccorde ce qui a ete coupe, par le plus court chemin libre, a la meme hauteur
    m=morceaux(L);C=sorted((math.dist(X[i],X[j]),i,j) for i in range(len(P)) for j in range(i) if m[i]!=m[j] and m0[i]==m0[j] and abs(X[i][2]-X[j][2])<.45 and math.dist(X[i],X[j])<14)
    for d_,i,j in C:
        s=seg(i,j)
        if not ap(s).any() and not ob(s).any(): L.append([i,j]);aj+=1;break
    else: break
print('morceaux avant',len(set(m0)),'apres',len(set(morceaux(L))),'liens ajoutes',aj)
g=[i for i in range(len(P)) if not neuf[i]];re_={i:k for k,i in enumerate(g)};json.dump(dict(B,points=[P[i] for i in g],liens=[[re_[l[0]],re_[l[1]],*l[2:]] for l in L]),open(D+'donnees/bots_tf.json','w'))
v={k:0 for k in range(len(g))};E={}
for a,b in((re_[l[0]],re_[l[1]]) for l in L): E.setdefault(a,[]).append(b);E.setdefault(b,[]).append(a)
print('BOTS points %d -> %d, liens %d -> %d (bouches %d), seuls %d ; otes'%(len(P),len(g),len(B['liens']),len(L),ol,sum(k not in E for k in v)),[tuple(round(c,1) for c in X[i]) for i in range(len(P)) if neuf[i]])

# les portes : un corps passe-t-il au milieu et a 45 cm de chaque bord ? (ancien, neuf)
PO=dict(entrepot_tf_a=(14,9,[('s',5,9.4,.1),('s',10.5,12.7,4.1),('s',16.35,17.35,.1),('n',6,10,.1),('e',6,10.4,.1),('w',13.5,14.5,.1)]),entrepot_tf_b=(13,8,[('s',3,7.4,.1),('s',21.4,22.4,.1),('n',5.6,10,.1),('n',23.4,24.4,.1),('e',5.6,10.4,.1),('w',12.4,13.4,.1)]),entrepot_tf_atelier=(8,5.5,[('s',4,5,.1),('s',10,13.4,.1),('e',8,9,.1),('n',5.2,6.4,.1),('e',5,6,3.5)]));mal=0
for n,(HX,HY,L_) in PO.items():
    _,u,v,z,_a=next(b for b in PL.BAT if b[0]==n)
    for c,a,b,h in L_:
        for w in({(a+b)/2} if b-a<1.5 else {a+.45,(a+b)/2,b-.45}):
            f=dict(s=lambda d:(-HX+w,-HY-d),n=lambda d:(HX-w,HY+d),e=lambda d:(HX+d,-HY+w),w=lambda d:(-HX-d,HY-w))[c];s=[(u+f(d)[0],v+f(d)[1],z+h) for d in np.arange(-.8,.9,.1)];o,k=av(s).any(),ap(s).any()
            if k: mal+=1;print('PORTE BOUCHEE',n,c,round(w,2),h,'ancien aussi' if o else 'NOUVEAU')
print('PORTES 17, passages bouches',mal)
