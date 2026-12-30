"""controle.py : nos objets poses (essai/pose) : flottent-ils, sont-ils dans un mur, bouchent-ils un passage (inondation avant / apres), porte, lien de bot. Les fautifs vont dans a_sauter.json (lu par la pose)."""
import sys;sys.path.insert(0,'.')
import cuire as Q
from cuire import *
import collections
D2=json.load(open('essai/pose/pret/m2_carte.json'))['inst'];nb0={n:len(l) for n,l in C['inst'].items()};O=[(n,q) for n,l in D2.items() for q in l[nb0.get(n,0):]];XO=np.array([q[:3] for _,q in O]);TO=cKDTree(XO[:,:2])
F=collections.defaultdict(list);_v={}
def tris(x,y):
    k=(int(x//24),int(y//24))
    if k not in _v:
        if len(_v)>4: _v.clear()
        L=[tourne(col(INST[i][0]),INST[i][1]) for i in voisins(k[0]*24+12,k[1]*24+12,20) if len(col(INST[i][0]))];_v[k]=np.concatenate(L) if L else np.zeros((0,3,3))
    return _v[k]
for i in np.lexsort((XO[:,1]//24,XO[:,0]//24)):
    n,q=O[i];e=q[4] or 1;lo,hi=np.array(DI[n][:2])*e;T=tris(q[0],q[1]);T=T[((T.max(1)>[q[0]-3,q[1]-3,q[2]-2])&(T.min(1)<[q[0]+3,q[1]+3,q[2]+3])).all(1)];m=(lo+hi)/2;c=tourne(np.array([[m[0]/e,m[1]/e,0]]),q)[0];g=math.radians(q[3]);ax=np.array([math.cos(g),math.sin(g)]);ay=np.array([-ax[1],ax[0]]);h=(hi-lo)/2
    mur=n.startswith(MURAL);sur=any(j!=i and 0<q[2]-XO[j,2]<1.4 and O[j][0] in DI and q[2]-XO[j,2]>.12 for j in TO.query_ball_point(q[:2],1.))
    if not mur and not sur:
        s=[rayon_mur(T,np.array([c[0]+a*h[0]*ax[0]+b*h[1]*ay[0],c[1]+a*h[0]*ax[1]+b*h[1]*ay[1],q[2]+.3]),np.array([0.,0.,-1.]),2.)-.3 for a,b in((0,0),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7))]
        if sum(abs(v)<.07 for v in s)<3: F['flotte ou penche'].append((n,q,[round(v,2) for v in s]))
    if not mur:
        z=q[2]+min(max(.3,(lo[2]+hi[2])/2),1.);R=[rayon_mur(T,np.array([c[0],c[1],z]),np.array([*(s*u),0.]),4.)-l for u,l in((ax,h[0]),(ay,h[1])) for s in(1,-1)]
        if min(R)<-.09: F['dans un mur ou un objet'].append((n,q,round(min(R),2)))
    elif not any(rayon_mur(T,np.array([c[0],c[1],q[2]+.25])-np.array([*(s*ay*.15),0.]),np.array([*(s*ay),0.]),.6)<.36 for s in(1,-1)): F['cadre sans mur'].append((n,q))
    if not mur and Q.bots(q[:2],q[2],.3): F['sur un lien de bot'].append((n,q))
A,B={},{}
for d,o in(('sols',A),('sols2',B)):
    for f in glob.glob(d+'/*.npz'): z=np.load(f);o.update({k:z[k] for k in z.files})
if len(B)==len(A):
    s0=s1=0
    for k,a in A.items():
        b=B[k];s0+=len(a);s1+=len(b)
        if not len(a): continue
        r=a if not len(b) else a[cKDTree(b).query(a,distance_upper_bound=.15)[0]>.15]
        if len(r): r=r[TO.query(r[:,:2])[0]>1.1]      # loin de nos meubles : du sol qu'on n'atteint plus
        if len(r)*.04>1.5: v=np.median(r,0);F['passage coupe'].append((k,round(len(r)*.04,1),v.round(1).tolist()));F['_'].extend(O[j] for j in TO.query_ball_point(v[:2],4) if abs(XO[j,2]-v[2])<1.5)
    print('sol atteint a pied : avant',round(s0*.04),'m2, apres',round(s1*.04),'m2 (la place des meubles)')
S1={(a[0],round(a[1][1-1],1),round(a[1][1],1)) for k,l in F.items() if k!='passage coupe' for a in l};f='a_sauter.json';V={tuple(x) for x in json.load(open(f))} if os.path.exists(f) else set();json.dump(sorted(V|S1),open(f,'w'))
print(len(O),'objets a nous ;',{k:len(l) for k,l in F.items() if k!='_'} or '0 probleme');[print(' ',k,l[:4]) for k,l in F.items() if k!='_']
