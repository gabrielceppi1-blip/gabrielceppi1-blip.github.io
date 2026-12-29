"""etat des vides : pente, voie la plus proche, voisins"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit')
from outil import *
B='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/scenes/essai/'
X=Map(B+'pret',B+'data')
V={9:(868,-164,46),10:(388,-420,45),12:(624,96,44),13:(4,-136,43),15:(-264,20,40),18:(516,-84,39),20:(0,84,38)}
for k,(x,y,r) in V.items():
    d,c,n,_=X.route(x,y);print(k,(x,y,r),'voie',round(d),n,'cap',round(c),'lieu',[q for q in sorted(((round(math.hypot(b['x']-x,b['y']-y)),b['lieu'],b['n'][9:]) for b in X.C['bat']))[:2]])
    print('   voies autour:',[(m,round(q)) for m,q in sorted({m:min(math.hypot(a-x,b-y)-h for (a,b,h),mm in zip(X.V[:,:3],X.Vn) if mm==m) for m in set(X.Vn)}.items(),key=lambda t:t[1])[:4]])
    for dy in range(-40,41,16): print('   ',' '.join('%5.1f'%X.sol(x+dx,y-dy) for dx in range(-40,41,16)),'  |  ',' '.join('%2d'%round(100*X.pente(x+dx,y-dy,4)) for dx in range(-40,41,16)))
for n in ['ca_sol_station','entrepot_tv_station','entrepot_pp_station']:
    for q in X.C['inst'][n]: print(n,[round(a,1) for a in q[:4]],X.route(q[0],q[1]),'pente',round(X.pente(q[0],q[1],6),3))
