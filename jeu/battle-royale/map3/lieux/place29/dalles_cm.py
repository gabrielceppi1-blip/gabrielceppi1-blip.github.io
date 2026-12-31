"""dalles_cm.py : la pierre claire = une SEULE surface par niveau (LB.zones_l 'dal'), jusqu'aux murs, avec ses bandes brunes -> dalles.json. Appele par fais_sol.py ; faire(h1, ZL). c=1 : le joueur marche dessus (sinon sur le terrain, a 3 cm)"""
import json,numpy as np,lieu_cm as LB,plan_cm as PB,shapely as sh,rues_vt as RV
def faire(h1,ZL):
    Z_=LB.ZO;o={'pres':[],'moyen':[]};A=PB.AXE;c_=sh.Point(A,-36);R=[c_.buffer(r+.3,quad_segs=24).difference(c_.buffer(r-.3,quad_segs=24)) for r in(5.2,9.4)];hz=lambda x,y:RV.lit(h1,*PB.W(x,y))-ZL
    B=[sh.box(A+s*x-.3,-60.,A+s*x+.3,-8.6) for s in(-1,1) for x in(5.4,17.)]+[sh.box(-26,v-.3,42,v+.3) for v in(-46.8,-25.2)];B=sh.union_all([sh.union_all(B).difference(c_.buffer(9.1,quad_segs=24)),*R]).difference(Z_['murs'].buffer(4.4,join_style='mitre'))      # no brown band under the arcades nor against a wall
    for k,Z in enumerate(Z_['dal']):
        for nom,pas in(('pres',3.),('moyen',9.)):
            for b,Q in((1,Z.intersection(B)),(0,Z.difference(B))) if k==0 else ((0,Z),):
                x0,y0,x1,y1=Q.bounds
                for u in np.arange(np.floor(x0/pas)*pas,x1,pas):
                    for v in np.arange(np.floor(y0/pas)*pas,y1,pas):
                        for g in sh.get_parts(Q.intersection(sh.box(u,v,u+pas,v+pas))):
                            if g.geom_type!='Polygon' or g.area<.002: continue
                            e=g.buffer(.5).bounds;X,Y=np.meshgrid(np.linspace(e[0],e[2],6),np.linspace(e[1],e[3],6));creux=float(np.min(hz(X,Y)))<PB.HE*k-.03;col=int(nom=='pres' and (creux or g.distance(Z_['murs'])<1.2))
                            S=[g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))
                            for t in S:
                                if t.area>5e-4: t=sh.geometry.polygon.orient(t);o[nom].append(dict(p=[[round(float(a),3),round(float(c),3)] for a,c in t.exterior.coords[:-1]],z=round(PB.HE*k+.03,3),b=b,c=col))
    json.dump(o,open(PB.D+'donnees/dalles.json','w'));print('dalles claires %s m2, faces %d / %d'%([round(q.area) for q in Z_['dal']],len(o['pres']),len(o['moyen'])))
