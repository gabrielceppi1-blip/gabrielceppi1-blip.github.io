"""dalles_cm.py : ou poser les dalles claires (partout ou le sol pose est plat) -> dalles.json. Se lance apres une premiere pose sur essai/pret."""
import json,numpy as np,lieu_cm as LB,plan_cm as PB,shapely as sh,rues_vt as RV
from shapely.ops import transform
PR=PB.D+'essai/pret/';C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);F=LB.formes(G)
ZL=next(q for q in C['bat'] if q['n']=='entrepot_cm_marches')['z'];loc=transform(lambda x,y:PB.L(np.asarray(x),np.asarray(y)),F['place']).buffer(0);h=lambda u,v:RV.lit(H,*PB.W(u,v))-ZL
BA=sh.union_all([sh.Polygon(PB.contour_b(n)) for n in PB.BAT]);L1=loc.buffer(.1).difference(BA.buffer(1.1));sh.prepare(L1);P=1.5;ok=[]
for u in np.arange(-66,78,P):
    for v in np.arange(-70,66,P):
        c=sh.box(u,v,u+P,v+P)
        if not loc.intersects(c): continue
        U,V=np.meshgrid(np.linspace(u,u+P,4),np.linspace(v,v+P,4));z=h(U,V);q=sh.contains(L1,sh.points(U,V));z=z[q] if q.any() else np.array([z.max()]);k=round(float(np.median(z))/PB.HE)      # the ground sinks along the walls: only the points a metre away decide
        if 0<=k<=3 and np.abs(z-PB.HE*k).max()<.016: ok.append((k,c))
o={'pres':[],'moyen':[]};A=PB.AXE;tout=[]
R=[sh.Point(A,-36).buffer(r+.3,quad_segs=24).difference(sh.Point(A,-36).buffer(r-.3,quad_segs=24)) for r in(5.2,9.4)]
B=[sh.box(A+s*x-.3,-62.6,A+s*x+.3,-8.6) for s in(-1,1) for x in(5.4,17.)]+[sh.box(-60,v-.3,70,v+.3) for v in(-57.,-46.8,-25.2,-15.)]
B=sh.union_all([sh.union_all(B).difference(sh.Point(A,-36).buffer(9.1,quad_segs=24)),*R])
for k in range(4):
    Z=sh.union_all([c for q,c in ok if q==k]);Z=sh.intersection(Z,loc).buffer(-.01)
    if Z.is_empty: continue
    Z=sh.union_all([g for g in sh.get_parts(Z) if g.area>4]);tout.append(Z)
    for nom,pas in(('pres',3.),('moyen',9.)):
        for b,Q in((1,Z.intersection(B)),(0,Z.difference(B))) if k==0 else ((0,Z),):
            x0,y0,x1,y1=Q.bounds
            for u in np.arange(np.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(np.floor(y0/pas)*pas,y1,pas):
                    q=Q.intersection(sh.box(u,v,u+pas,v+pas))
                    for g in sh.get_parts(q):
                        if g.geom_type!='Polygon' or g.area<.01: continue
                        S=[g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))
                        for t in S:
                            if t.area>1e-3: t=sh.geometry.polygon.orient(t);o[nom].append(dict(p=[[round(float(a),3),round(float(c),3)] for a,c in t.exterior.coords[:-1]],z=round(PB.HE*k+.03,3),b=b,c=int(nom=='pres' and t.distance(BA)<1.2)))
T=sh.union_all(tout);o['monde']=transform(lambda x,y:PB.W(np.asarray(x),np.asarray(y)),T).buffer(0).wkt;json.dump(o,open(PB.D+'donnees/dalles.json','w'));print('place %.0f m2, dalles claires %.0f m2, faces'%(loc.area,T.area),len(o['pres']),len(o['moyen']))
