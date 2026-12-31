"""bouts.py : les bouts de route qui ne touchent rien (ni route, ni lieu, ni bord du cadre)"""
from plan3 import *
o=[]
for a,r in enumerate(ROUTES):
    p=np.array(r['pts'])[:,:2]
    for k in(0,-1):
        x,y=p[k];X_,Y_=np.array([x]),np.array([y]);d=min(float(dseg(X_,Y_,np.array(q['pts'])[:,:2])[0])-q['largeur']/2 for b,q in enumerate(ROUTES) if b!=a);l=min(float(l.net(X_,Y_)[0]) for l in LIEUX)
        if d>1.5 and l>2 and max(abs(x),abs(y))<1240: o.append((r['nom'],int(x),int(y),'route a %.0f m, lieu a %.0f m'%(d,l)))
print(len(ROUTES),'routes, bouts dans le vide :',o)
