"""percent of horizontal shots at 0.4…1.8 m that hit the drawing but not the collision; py.sh trous_col.py [noms]"""
import sys,math,numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import rendu_bf as R
def geo(n,l='near'):
    j,B=R.ouvre(n);A=j['assets'][n];T=[]
    for p in A['parts'].get(l,[]):
        Q=B[p["p"]:p["p"]+p["n"]*8].view(np.uint16).reshape(-1,4)[:,:3]/65535.*np.array(p["sz"])+np.array(p["mn"]);I=B[p["x"]:p["x"]+p["i"]*(4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int);T.append(Q[I].reshape(-1,3,3))
    c=A['col'];return np.concatenate(T),B[c['p']:c['p']+c['n']*36].copy().view(np.float32).reshape(-1,3,3)
arb=lambda T:BVHTree.FromPolygons(T.reshape(-1,3).tolist(),[(3*i,3*i+1,3*i+2) for i in range(len(T))])
def mesure(n,k=18,fin=.35):
    T,C=geo(n)
    if not len(C): return n,'pas de collision'
    a,b=arb(T),arb(C);mn,mx=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);r=math.dist(mn[:2],mx[:2])/2+1;c=(mn+mx)/2;H=t=f=0
    for i in range(8):
        g=i*math.pi/4+.2;d=Vector((math.cos(g),math.sin(g),0));e=Vector((-d.y,d.x,0))
        for u in np.linspace(-r,r,k*2):
            for z in np.linspace(.4,min(1.8,mx[2]-.05),6):
                o=Vector((c[0],c[1],z))-d*(r+1)+e*u;h=a.ray_cast(o,d);q=b.ray_cast(o,d);L=2*r+3
                if h[0] is not None: H+=1;t+=q[0] is None or q[3]>h[3]+fin+.4
                elif q[0] is not None: f+=1
    return n,'touches %d, balle qui traverse %.0f %%, mur invisible %.0f %%'%(H,100*t/max(1,H),100*f/max(1,H))
if __name__=='__main__':
    for n in sys.argv[1:] or [n for n in R.OU if R.OU[n].endswith('bf_kit.json')]: print(*mesure(n),flush=True)
