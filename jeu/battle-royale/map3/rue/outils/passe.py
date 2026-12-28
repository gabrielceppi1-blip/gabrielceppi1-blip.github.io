"""passe.py : un joueur (rayon 0,30 m, 1,75 m) passe-t-il de la rue au toit ? distances aux murs de choc le long du chemin"""
import bpy,json,math,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
R='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/pret/entrepot_vt_'
def chemin(por,yf,xa,ya,run,NZ):
    x0,x1=xa+.81,xa+2.29;y0=ya+1.35;ym=y0+run;yl=ym+.65;xd=xa+1.5;P=[(por,yf-2.5,NZ[0]),(por,yf+1.6,NZ[0]),(xd,ya-1.6,NZ[0]),(xd,ya+.65,NZ[0])]
    for a,b in zip(NZ,NZ[1:]): P+=[(x0,ya+.7,a),(x0,y0,a),(x0,ym,(a+b)/2),(x0,yl,(a+b)/2),(x1,yl,(a+b)/2),(x1,ym,(a+b)/2),(x1,y0,b),(x1,ya+.7,b)]
    return P+[(xd,ya+.6,NZ[-1]),(xd,ya-1.5,NZ[-1])]
for n,P in dict(r1=chemin(.13,-5.5,5.7,-1.2,3.55,[.1,4.86,9.02,13.18,17.18]),r3=chemin(-1.15,-9.1,6.3,2.2,3.,[.04,3.86,7.72,11.45,15.3,20.02])).items():
    j=json.load(open(R+n+'.json'))['assets']['entrepot_vt_'+n]['col'];V=np.frombuffer(open(R+n+'.bin','rb').read(),'<f4',j['n']*9,j['p']).reshape(-1,3).astype(float);b=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True);bad=[];tr=0
    for p,q in zip(P,P[1:]):
        p,q=np.array(p),np.array(q);m=max(2,int(np.linalg.norm(q-p)/.15))
        for i in range(m):
            c=p+(q-p)*i/m;s=b.ray_cast((c[0],c[1],c[2]+1.),(0,0,-1),2.2);sol=s[0].z if s[0] else None
            if sol is None: tr+=1;continue
            d=min(b.find_nearest((c[0],c[1],sol+h))[3] for h in(.62,1.1,1.55));t=b.ray_cast((c[0],c[1],sol+.3),(0,0,1),3.)[3]
            if d<.27 or (t and t<1.5): bad.append((*(round(float(v),2) for v in c),round(d,2),t and round(t+.3,2)))
    print('PASSE',n,'sans sol',tr,'points genants',len(bad),bad[:8])
