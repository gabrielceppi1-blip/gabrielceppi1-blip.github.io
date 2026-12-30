"""controle_objets.py : chaque objet neuf (hors plantes et pierres) contre son rectangle : tronc, autre objet, voie, sol sous les 4 coins."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/..',D]
from outil import *
X=Map(D+'/essai/pret',D+'/essai/data');A=json.load(open(D+'/essai/avant/pret/m2_carte.json'))['inst'];I=X.C['inst'];pl=lambda n:n.startswith(('arbre','sapin','buisson','rocher','souche','lc_roseaux'))
T=[(q[0],q[1],n) for n,l in I.items() if n.startswith(('arbre','sapin')) for q in l if q[2]>-100];KT=cKDTree(np.array([t[:2] for t in T]));CO=json.load(open(D+'/coffres.json'));O=[(n,q) for n,l in I.items() if not pl(n) for q in l[len(A.get(n,[])):]]+[('COFFRE',[*c[:4],1]) for c in CO];X.DI['COFFRE']=[[-.6,-.4,0],[.6,.4,.7]]
def coins(n,q,pas=.25):
    a,b=X.DI[n][:2];u,v=np.meshgrid(np.linspace(a[0],b[0],max(3,int((b[0]-a[0])/pas))),np.linspace(a[1],b[1],max(3,int((b[1]-a[1])/pas))));c,t=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));e=q[4];return np.c_[(q[0]+e*(u*c-v*t)).ravel(),(q[1]+e*(u*t+v*c)).ravel()]
SE=cKDTree(np.concatenate([np.array(p) for k in('douce','monts') for p in json.load(open(D+'/plan_%s/bon/plan.json'%k))['sentiers']]));C=[coins(n,q) for n,q in O];autres=[(n,coins(n,q)) for n,l in I.items() if not n.startswith(('arbre','sapin','buisson','rocher_0','souche','lc_')) and n in X.DI for q in l[:len(A.get(n,[]))] if q[2]>-100 and any(math.hypot(q[0]-o[1][0],q[1]-o[1][1])<40 for o in O)]
for i,((n,q),c) in enumerate(zip(O,C)):
    z=np.array([X.sol(*p) for p in c]);d,k=KT.query(c);j=d.argmin();h=[O[m][0] for m in range(len(O)) if m!=i and cKDTree(C[m]).query(c)[0].min()<.2]+[m for m,cc in autres if cKDTree(cc).query(c)[0].min()<.2]
    print('%-16s %5d %5d tour %3d | tronc %.1f %s | sol sous lui de %.2f a %.2f | voie %.1f | sentier %.1f %s'%(n,q[0],q[1],q[3],d.min(),T[k[j]][2],z.min()-q[2],z.max()-q[2],min(X.route(*p)[0] for p in c[::7]),SE.query(c)[0].min(),('TOUCHE '+str(h)) if h else ''))
