"""places.py : cherche ou poser les 34 scenes (terrain, routes, rail, riviere, lieux, arbres) -> places.json"""
from sol_ca import *
import sys,shapely as sh
from sol_ca import *
from scipy.spatial import cKDTree as KT
P=D+'essai/etat/';js=lambda f:json.load(open(P+f));C=js('pret/m2_carte.json');G=js('pret/m2_jeu.json');PL=js('data/m2_placements.json');P3=json.load(open(S+'terrain3/donnees/plan3.json'));H,S_=lis_sol(P+'pret/m2_sol.bin.gz',C)
ZJ=(120.,50.,955.);RT=[(np.array(r)[:,:3],q['largeur'],q['genre']) for r,q in zip(G['routes'],P3['routes']) if len(r)>3];LR=sh.STRtree(LL:=[sh.LineString(r[:,:2]) for r,_,_ in RT]);W_=[l for _,l,_ in RT]
lx=[sh.Polygon(q['contour']) for k in('quartiers','petits') for q in PL.get(k,[]) if isinstance(q,dict) and len(q.get('contour') or [])>2];print('contours',len(lx),'routes',len(RT),'quartiers',[q.get('nom') for q in PL.get('quartiers',[])][:40])
LX=sh.union_all([q.buffer(0) for q in lx]);sh.prepare(LX);RAIL=sh.LineString(np.array(G['rail']['voie'])[:,:2]);sh.prepare(RAIL);RI=np.array(C['riviere'],float);RIV=sh.LineString(RI[:,:2]);sh.prepare(RIV)
NA=('arbre','sapin','buisson','rocher','souche','pin','bois_mort','herbe','fleur');AR=np.array([q[:2] for n,l in C['inst'].items() if n.startswith(('arbre','sapin')) for q in l]);OB=np.array([q[:2] for n,l in C['inst'].items() if not n.startswith(NA) for q in l]+[(b['x'],b['y']) for b in C['bat']]);KA,KO=KT(AR),KT(OB);BP=np.array([p[:3] for p in G['bots']['points']]);KB=KT(BP[:,:2]);RO=np.array([q[:2] for n,l in C['inst'].items() if n.startswith('rocher') and len(l) for q in l if q[4]>.5]);KR=KT(RO)
# largeur de la riviere
wi=[]
for i in range(2,len(RI)-2):
    x,y,z=RI[i]
    if math.hypot(x-ZJ[0],y-ZJ[1])>ZJ[2]: continue
    t=RI[i+2,:2]-RI[i-2,:2];t/=np.linalg.norm(t);n=np.array([-t[1],t[0]]);s=np.arange(-20,20.1,.5);h=haut(H,x+n[0]*s,y+n[1]*s);w=h<z;l=0;r=0
    while l<40 and w[40-l]: l+=1
    while r<40 and w[40+r]: r+=1
    dr=min(LL[k].distance(sh.Point(x,y)) for k in LR.query(sh.Point(x,y).buffer(80))) if len(LR.query(sh.Point(x,y).buffer(80))) else 99;wi.append((round((l+r)*.5,1),round(x),round(y),round(z,1),round(dr),round(LX.distance(sh.Point(x,y))),round(float(max(haut(H,x+n[0]*5.5,y+n[1]*5.5),haut(H,x-n[0]*5.5,y-n[1]*5.5))-z),1)))
print('riviere (largeur,x,y,z,route,lieu,berge)',sorted(q for q in wi if q[5]>40 and 8<q[4]<60)[:14])
def cote(b0,b1): return [(u,v) for u in np.linspace(-b0,b0,7) for v in np.linspace(-b1,b1,6)]
FA=dict(cab=(8.,6.5,6.5),station=(9.,5.5,.4),panneau=(3.6,3.,5.5),aire=(7.,5.,5.),haie=(8.,3.,4.))
CA={k:[] for k in FA}
for r,l,g in RT:
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(r[:,:2],axis=0),axis=1))]
    for s in np.arange(10,d[-1]-10,7.):
        p=np.array([np.interp(s,d,r[:,k]) for k in(0,1,2)]);a_,b_=(np.array([np.interp(s+e,d,r[:,k]) for k in(0,1,2)]) for e in(-9,9));t=b_[:2]-a_[:2];lt=np.linalg.norm(t)
        if lt<17. or math.hypot(p[0]-ZJ[0],p[1]-ZJ[1])>ZJ[2]: continue
        t/=lt
        for sg in(1,-1):
            n=np.array([-t[1],t[0]])*sg
            for k,(X,Y,of) in FA.items():
                if k in('station','panneau') and (g!='route' or l<5.5): continue
                if k=='station' and (abs(b_[2]-a_[2])>.40 or lt<17.8): continue
                c=p[:2]+n*(l/2+of+Y);x,y=c;q=sh.Point(x,y)
                if math.hypot(x-320,y+130)<72 or math.hypot(x-290,y-330)<182 or math.hypot(x-ZJ[0],y-ZJ[1])>ZJ[2]: continue
                if KO.query(c)[0]<max(X,Y)+7 or RAIL.distance(q)<max(X,Y)+12 or RIV.distance(q)<max(X,Y)+10 or LX.distance(q)<41+max(X,Y)*.8: continue
                bx_=sh.Polygon([c+t*a*X+n*b*Y for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
                if any(LL[j].distance(bx_)<W_[j]/2+min(of,4.)-.2 for j in LR.query(bx_.buffer(12))): continue
                Q=np.array(cote(X,Y));x_,y_=c[0]+t[0]*Q[:,0]+n[0]*Q[:,1],c[1]+t[1]*Q[:,0]+n[1]*Q[:,1];h=haut(H,x_,y_);A=np.c_[Q,np.ones(len(Q))];m,*_z=np.linalg.lstsq(A,h,rcond=None);pe=math.hypot(m[0],m[1]);re=np.abs(h-A@m).max()
                if pe>.115 or re>(.85 if k=='cab' else .55) or k=='station' and np.abs(h-p[2]).max()>1.1 or h.min()<1.2: continue   # jamais dans la mer (niveau 0)
                na=len(KA.query_ball_point(c,min(X,Y)+1.5));na2=len(KA.query_ball_point(c,30));nr=len(KR.query_ball_point(c,min(X,Y)+1.))
                if na>(1 if k not in('station','cab') else 3) or nr>1: continue
                db=KB.query(c)[0]
                if db>45: continue
                a=math.degrees(math.atan2(n[1],n[0]))-90;CA[k].append(dict(x=round(float(x),2),y=round(float(y),2),a=round(a%360,1),route=g,l=l,pente=round(pe,3),re=round(float(re),2),arb=na2,na=na,riv=round(RIV.distance(q)),bot=round(db,1),sg=sg,zr=round(float(p[2]),2)))
print({k:len(v) for k,v in CA.items()})
json.dump(CA,open(D+'essai/candidats.json','w'))
