"""controle29.py : batiments et piste dans le contour, distance a la route, a l'helico, entre voisins, part de sol libre"""
import sys;D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path[:0]=[D+'donnees',D+'pylib'];import plan_vd as P,plan29 as N,shapely as sh
from shapely import affinity as A
G=P.donnees();C=sh.Polygon(P.contour_l(G)).buffer(0);R=sh.union_all([sh.LineString(r) for r in P.routes(G,185) if len(r)>1]);H=sh.Point(N.HELICO);B={n:A.translate(A.rotate(sh.Polygon(b['P']),b['a'],origin=(0,0)),b['u'],b['v']) for n,b in N.BAT.items()};B['PISTE']=sh.box(N.PISTE[0],N.PISTE[2],N.PISTE[1],N.PISTE[3])
for n,b in B.items(): print(n,'dedans' if C.contains(b) else 'SORT du contour','route %.0f m'%R.distance(b),'helico %.0f m'%H.distance(b),'voisin %.1f m'%min(b.distance(q) for m,q in B.items() if m!=n))
a=sum(b.area for n,b in B.items() if n!='PISTE');print('lieu %d m2, batiments %d m2, sol libre %.0f %%'%(C.area,a,100-100*a/C.area))
