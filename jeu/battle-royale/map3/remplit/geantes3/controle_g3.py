"""controle_g3.py : tout doit etre a 0. Compare la map d'origine (final/etat) et l'essai."""
import sys,os,json,math,gzip,numpy as np;I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[I,I+'..'];from outil import *;import pose_geantes3 as G,shapely as sh;pr=G.pr;pr.ICI=I
E=I+'../../final/etat/';A=Map(E+'pret',E+'data');B=Map(I+'essai/pret',I+'essai/data');A._mis=[];pr.objets(A);A._bp=np.array([p[:2] for p in A.PL['bots']['points']]);LI=[G.lieu_geantes(A),pr.Lieu(A,7),pr.Lieu(A,10)]
N=[(n,q) for n,l in B.C['inst'].items() for q in l[len(A.C['inst'].get(n,[])):]];bad=dict(ordre=[n for n,l in A.C['inst'].items() if B.C['inst'][n][:len(l)]!=l],flotte=[],enfonce=[],mur=[],voie=[],porte=[],objet=[],entre_nous=[],inconnu=[n for n,_ in N if n not in B.DI]);P=[]
for n,q in N:
    p=pr.coins(B,n,*q[:2],q[3],1,-.03);s=min(LI,key=lambda s:math.hypot(q[0]-s.cx,q[1]-s.cy));u,v=np.meshgrid(np.linspace(0,1,9),np.linspace(0,1,9));g=(p[0]+u[...,None]*(p[1]-p[0])+v[...,None]*(p[3]-p[0])).reshape(-1,2);i,j=s.ij(g);h=pr.sols(B,g)+s.ap[i,j];d=q[2]+B.DI[n][0][2];f=int(np.bitwise_or.reduce(s.G[i,j]));w=(n,round(q[0]),round(q[1]))
    if d-h.min()>.36 and n!='mo_affiche_03': bad['flotte'].append((*w,round(float(d-h.min()),2)))
    if h.max()-q[2]>.65: bad['enfonce'].append((*w,round(float(h.max()-q[2]),2)))
    if n.startswith('g3_place'): continue
    for k,b in(('mur',pr.MUR|pr.TOIT),('voie',pr.VOIE),('porte',pr.PORTE),('objet',pr.OBJ)):
        if f&b and not(n=='g3_pilier' and k=='objet'): bad[k].append(w)
    P.append((n,sh.Polygon(p)))
T=sh.STRtree([p for _,p in P]);X_=('g3_muret','g3_muret_2','g3_pilier','g3_barriere');bad['entre_nous']=[(P[i][0],P[j][0]) for i,j in T.query([p for _,p in P],'intersects').T if i<j and P[i][1].intersection(P[j][1]).area>.02 and not(P[i][0] in X_ and P[j][0] in X_) and {P[i][0],P[j][0]}!={'g3_local_poubelles','rp_bacs_rang'}]
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
L=np.array(A.PL['bots']['liens'])[:,:2];n=len(A._bp);c={tuple(l[:2]) for l in json.load(open(I+'liens_coupes.json'))['liens']};ot=set(json.load(open(I+'liens_coupes.json'))['points']);k=np.array([tuple(l) not in c for l in L]);co=lambda l:cc(coo_matrix((np.ones(len(l)),(l[:,0],l[:,1])),(n,n)),False);a,la=co(L);b,lb=co(L[k]);z=np.bincount(lb);y=np.bincount(la);bad['bots_perdus']=[int(y.max()-z.max())] if y.max()-z.max()>20 else [];bad['bots_isoles']=[(i,*A._bp[i].round()) for i in range(n) if i not in ot and z[lb[i]]<min(20,y[la[i]])][:9]
J=json.load(open(E+'pret/m2_voies.json'));V=gzip.open(E+'pret/m2_voies.bin.gz').read()
def haut(p,r=.9):      # sommets de la vraie chaussee pres de p, moins la hauteur du reseau
    H=[]
    for m in J:
        if not m['n'].startswith('chaussee') or not all(m['mn'][i]-r<w<m['mn'][i]+m['sz'][i]+r for i,w in((0,p[0]),(2,-p[1]))): continue
        a=np.frombuffer(V,'<u2',m['nv']*3,m['p']).reshape(-1,3)/65535*m['sz']+m['mn'];H+=list(a[np.hypot(a[:,0]-p[0],a[:,2]+p[1])<r,1])
    return H
D=[h-v[4] for v,nm in zip(A.V,A.Vn) if (nm=='p42' and -41<G.L(*v[:2])[0]<-16) or any(math.hypot(v[0]-x,v[1]-y)<9 for x,y in((64,186),(76,187),(-68,259),(-56,269),(-24,245))) for h in haut(v[:2])]
print(len(N),'objets');[print(k,len(v),v[:6]) for k,v in bad.items()];print('groupes de bots',a,'->',b,'| chaussee moins reseau',len(D),np.percentile(D,[0,50,95,100]).round(3) if D else 'aucun point')
g=np.argsort(-np.bincount(lb))[:6];main=g[0];Q=sh.STRtree([p for _,p in P])
for q in g[1:]:
    if np.bincount(la[lb==q]).argmax()==la[lb==main][0]:
        i=np.nonzero(lb==q)[0];co_=[l for l in L[~k] if (lb[l[0]]==q)!=(lb[l[1]]==q)];print('GROUPE COUPE',len(i),'milieu u,v',np.round(np.median([G.L(*A._bp[a]) for a in i],0)),'liens coupes',len(co_),__import__('collections').Counter(P[o][0] for l in co_ for o in Q.query(sh.LineString(A._bp[l]).buffer(.1),'intersects')).most_common(6),[tuple(np.round(G.L(*A._bp[l].mean(0)))) for l in co_][:12])
