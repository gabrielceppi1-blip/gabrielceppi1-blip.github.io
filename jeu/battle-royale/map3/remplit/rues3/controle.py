"""controle.py : la map d'essai/ relue par un calcul a part (triangles des voies, des batiments et du kit) ; tout doit etre a 0"""
import sys;sys.path[:0]=['..','.'];from outil import *;import shapely as sh,gzip,collections
A=json.load(open('avant/pret/m2_carte.json'))['inst'];SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];av=sys.argv;sys.argv=['f','avant/pret','126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
X=Map('essai/pret','essai/data');X.DI.update(json.load(open('kit/dims_r3.json')));PIED=('ht_lampe','vt_lanterne','mo_reverbere','mo_globes','mo_feu','mo_potence','mo_stop','mo_s_passage','mo_rue_');M=[]
assert all(X.C['inst'][n][:len(l)]==l for n,l in A.items()),'un objet existant a bouge';pl=json.load(open('avant/data/m2_placements.json'))['inst'];assert all(X.PL['inst'][n][:len(l)]==l for n,l in pl.items())
def coins(n,q):
    a,b=([-.2]*3,[.2,.2,5]) if n.startswith(PIED) else X.DI[n][:2];c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));return np.array([(q[0]+i*c-j*s,q[1]+i*s+j*c) for i,j in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))])
for n,l in X.C['inst'].items(): M+=[(n,q,coins(n,q)) for q in l[len(A.get(n,[])):]]
T_=[m for m in M if m[0].startswith('r3_pub_t')];M=[m for m in M if not m[0].startswith('r3_pub_t')];P=[sh.Polygon(p) for *_,p in M];T=sh.STRtree(P);nom=lambda I:[(M[i][0],round(M[i][1][0]),round(M[i][1][1])) for i in sorted(set(int(i) for i in I))]
def dit(t,L): print(t,len(L),L[:5])
print('objets',len(M)+len(T_));F=[]
for i,(n,q,p) in enumerate(M):
    if n.startswith('r3'): continue
    if q[2]+max(X.DI[n][0][2],0)-min(X.sol(*c) for c in p)>.35: F.append(i)
dit('flottent',nom(F))
J=json.load(open('avant/pret/m2_voies.json'));B=gzip.open('avant/pret/m2_voies.bin.gz').read();R=[]
for f in J:
    if f['n'].startswith(('chaussee','ballast')): v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);R.append(np.stack([v[:,0],-v[:,2]],1)[np.frombuffer(B,'<u2',f['ni'],f['x']).reshape(-1,3)])
R=sh.polygons(np.concatenate(R));R=R[sh.area(R)>1e-4];dit('sur une voie',nom(T.query(R,'intersects')[1]))
O=[]
for n,p in X.PL['portes_m'].items():
    for q in X.C['inst'].get(n,[])+[(b['x'],b['y'],0,b['tour']) for b in X.C['bat'] if b['n']==n]:
        t=math.radians(q[3])
        for a,b,o,*_ in p: w={'n':(0,1),'s':(0,-1),'e':(1,0),'w':(-1,0)}[o];O+=[(q[0]+(a+w[0]*k)*math.cos(t)-(b+w[1]*k)*math.sin(t),q[1]+(a+w[0]*k)*math.sin(t)+(b+w[1]*k)*math.cos(t)) for k in(.4,1.2)]
dit('devant une porte',nom(T.query(sh.buffer(sh.points(O),.7),'intersects')[1]));mu=set();nb=0
C=np.array([p.centroid.coords[0] for p in P]);TC=cKDTree(C)
for n,l in [*X.C['inst'].items()]+[(b['n'],[(b['x'],b['y'],b.get('z',0),b['tour'])]) for b in X.C['bat']]:
    if n not in g['KIT'] or not n.startswith(('entrepot','immeuble','cheminee','ch_','gm_couvert','gu_bunker','mt_bouche')): continue
    r=math.hypot(*(max(abs(X.DI[n][0][k]),abs(X.DI[n][1][k])) for k in(0,1)))+8 if n in X.DI else 40
    for q in l:
        I=TC.query_ball_point(q[:2],r) if q[2]>-100 else []
        if not I: continue
        t=g['tourne'](g['col'](n),q)
        if not len(t): continue
        nb+=1;lo,hi=t[:,:,2].min(1),t[:,:,2].max(1);x0,x1=t[:,:,:2].min(1),t[:,:,:2].max(1)
        for i in I:
            h=min(X.DI[M[i][0]][1][2],2.4 if M[i][0].startswith(PIED) else 9.9);z=M[i][1][2];b=P[i].bounds;k=(hi>z+.3)&(lo<z+h)&(x0[:,0]<b[2])&(x1[:,0]>b[0])&(x0[:,1]<b[3])&(x1[:,1]>b[1])
            if any(sh.LineString(e).intersects(P[i]) if sh.Polygon(e).area<1e-4 else sh.Polygon(e).intersects(P[i]) for e in t[k][:,:,:2]): mu.add(i)
print('batiments relus',nb);dit('dans un mur',nom(mu));k=T.query(P,'intersects');dit('entre nous',[(M[a][0],M[b][0],*M[a][1][:2]) for a,b in k.T if a<b and P[a].intersection(P[b]).area>.02])
# l'escalier : on marche dessus avec les triangles solides du kit et le vrai terrain
K=json.load(open('kit/pret/r3_kit.json'))['assets'];KB=open('kit/pret/r3_kit.bin','rb').read();rate=[]
for n,q,_ in [m for m in M if m[0].startswith('r3')]+T_:
    c=K[n]['col'];t=np.frombuffer(KB,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);co,si=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));to=n[7]=='t';W=[(5.2,.84),(-2.6,.84)] if to else [(5.,(.34 if n[7]=='a' else 1.62)+.56)];W+=[] if to else [(-4.9,W[0][1]),(-4.9,-.8),(3.9,-.8)]
    te=lambda x,y:0. if to else X.sol(q[0]+x*co-y*si,q[1]+x*si+y*co)-q[2];x,y=W[0];z=te(x,y);z0=z;mp=0;bad=None
    def sous(x,y,z):      # le plus haut appui sous le pied, et rien a hauteur du corps (rayon 0,3)
        a,b,c_=t[:,0],t[:,1],t[:,2];d=(b[:,1]-c_[:,1])*(a[:,0]-c_[:,0])+(c_[:,0]-b[:,0])*(a[:,1]-c_[:,1]);m=np.abs(d)>1e-9;a,b,c_,d=a[m],b[m],c_[m],d[m];u=((b[:,1]-c_[:,1])*(x-c_[:,0])+(c_[:,0]-b[:,0])*(y-c_[:,1]))/d;v=((c_[:,1]-a[:,1])*(x-c_[:,0])+(a[:,0]-c_[:,0])*(y-c_[:,1]))/d;i=(u>=0)&(v>=0)&(u+v<=1);h=(u*a[:,2]+v*b[:,2]+(1-u-v)*c_[:,2])[i]
        s=max([te(x,y),*h[h<=z+.36]]);k=(t[:,:,2].max(1)>s+.42)&(t[:,:,2].min(1)<s+1.8)&(t[:,:,0].min(1)<x+.28)&(t[:,:,0].max(1)>x-.28)&(t[:,:,1].min(1)<y+.28)&(t[:,:,1].max(1)>y-.28);return s,bool(k.any())
    for a,b in zip(W,W[1:]):
        for f in np.linspace(0,1,int(math.dist(a,b)/.06)+1):
            x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f;s,bl=sous(x,y,z)
            if bl or s<z-.36: bad=bad or ('bloque' if bl else 'tombe',round(x,2),round(y,2),round(z,2))
            mp=max(mp,s-z);z=s
    if bad or abs(z-(1.26 if to else 5.2))>.02: rate.append((n,bad,round(z,2)))
    else: print(n,'monte a',round(z-z0,2),'m au-dessus du sol, plus haute marche',round(mp,2),end=' ; ')
print();dit('escaliers rates',rate);print('pente',round(math.degrees(math.atan(5.2/29/.262))),'et',round(math.degrees(math.atan(1.26/7/.262))),'degres')
F=[q[:2] for n in('mo_feu','mo_potence') for q in X.C['inst'][n] if q[2]>-100];print('feux en tout',len(F),'; grands panneaux',sum(n.startswith('r3') for n,*_ in M+T_))
I=X.C['inst'];inn=lambda n:sum(q[2]>-100 and math.hypot(q[0]-JX,q[1]-JY)<JR for q in I.get(n,[]));print('dans le cercle',{n:inn(n) for n in 'mo_reverbere mo_globes vt_lanterne1 ht_lampe mo_feu mo_potence mo_stop ru_cedez rp_incendie mo_s_passage vt_potelets mo_lettres mo_corbeille vt_banc mo_cabine nu_morris ca_abribus'.split()})
# jamais stops et feux au meme carrefour, sauf ceux d'avant nous
import pose_rues3 as Q;V=Q.voies(X);G=lambda I,*N:np.array([q[:2] for n in N for q in I.get(n,[]) if q[2]>-100]).reshape(-1,2);mix=lambda I:{(round(c[0]),round(c[1])) for c,b in Q.noeuds(X,V) if min(e[6] for e in b)<=60 and all((np.hypot(*(G(I,*N)-c).T)<26).any() for N in(('mo_stop','ru_cedez'),('mo_feu','mo_potence')))}
print('carrefours avec stops ET feux : avant',sorted(mix(A)));dit('ajoutes par nous',sorted(mix(I)-mix(A)))
