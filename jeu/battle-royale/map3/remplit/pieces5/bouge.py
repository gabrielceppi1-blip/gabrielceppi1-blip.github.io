"""bouge.py : fumees (y a-t-il une cheminee, un brasero, une epave juste dessous ?), linge (un mur au bout de chaque corde, rien en travers), drapeaux (pied au sol, mat libre)"""
import sys;AC=sys.argv[:]
from verif2 import *
V=C['vie']
def T3(x,y,r=2.):
    o=[]
    for k in voisins(x,y,r):
        n,p,_=INST[k]
        if re.match('arbre|buisson|herbe',n): continue
        a=tourne(vis(n)[0],p);o.append(a[((a.max(1)[:,:2]>[x-r-1,y-r-1])&(a.min(1)[:,:2]<[x+r+1,y+r+1])).all(1)])
    return np.concatenate(o) if o else np.zeros((0,3,3))
B_=[]
for i,(x,y,z,k) in enumerate(V['fumees']):
    d=min(ray(T3(x,y),[x+a,y+b,z+1.5],[0,0,-1.],30.) for a,b in((0.01,0),(.2,0),(-.2,.0),(0,.2),(0,-.2)))-1.5;g=z-float(sol([x],[y])[0])
    if min(d,g)>.5: B_.append(['fumee',i,[x,y,z,k],round(d,2),round(g,2)])
for i,(x,y,u,v,z) in enumerate(V['linge']):
    l=math.hypot(u-x,v-y);d=np.array([(u-x)/l,(v-y)/l,0]);a=ray(T3(x,y),[x,y,z]+d*.6,-d,4.)-.6;b=ray(T3(u,v),[u,v,z]-d*.6,d,4.)-.6;m=ray(T3((x+u)/2,(y+v)/2,l/2),[x,y,z]+d*.5,d,l-1.)
    if max(a,b)>.75 or m<l-1.: B_.append(['linge',i,[x,y,u,v,z],round(a,2),round(b,2),round(m,2),round(l-1,2)])
for i,(x,y,z,h,c) in enumerate(V['drapeaux']):
    g=z-float(sol([x],[y])[0]);T=T3(x,y,2.);d=ray(T,[x+.01,y+.01,z+.5],[0,0,-1.],30.)-.5;w=min(ray(T,[x,y,z+e],[math.cos(t),math.sin(t),0],3.) for e in(1.5,h-.6) for t in np.arange(12)*math.pi/6)
    if min(abs(g),abs(d))>.3 or w<.25: B_.append(['drapeau',i,[x,y,z,h],round(g,2),round(d,2),round(w,2)])
print(len(V['fumees']),len(V['linge']),len(V['drapeaux']));[print(*b) for b in B_]
