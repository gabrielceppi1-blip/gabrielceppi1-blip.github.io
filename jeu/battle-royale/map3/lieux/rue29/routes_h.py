"""routes_h.py : for each house, the nearest outside road, its distance from the wall and its height (local); same for a few points"""
import sys,json,numpy as np
sys.argv=['x','pose'];import lieu_vt as LB,plan_vt as PB,shapely as sh
P=PB.D+'../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);ro=sh.union_all([sh.LineString(r) for r in PB.routes(G,175)]);z=lambda u,v:float(LB.US.RV.lit(H,*PB.W(u,v)))-12.2
for n in PB.BAT:
    g=sh.Polygon(PB.contour_b(n));l=sh.shortest_line(g,ro)
    if l.length<22:
        a,b=[np.array(q) for q in l.coords];e=(b-a)/l.length;print(n,'route a %.1f'%l.length,'en',[round(q) for q in b],'haut route %.2f'%z(*b),'profil mur->route',[round(z(*(a+e*d)),2) for d in np.arange(0,l.length+.1,2)])
for i,(R_,w) in enumerate(PB.RUES): print('rue',i,[(round(u),round(v),round(z(u,v),2)) for u,v in R_])
