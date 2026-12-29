"""ville29.py : tout ce qui habite les rues de VERTIGE (29 dec.) : lanternes, cables, bancs, voitures garees, terrasses, points de bots. `py.sh ville29.py` fabrique le paquet pret/vt_v29 ; pose.py appelle compose()."""
import sys,os,json,math,random
sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/rue29/donnees','/tmp/claude-0/s/676820219990/scratchpad/equipes/rue29/pylib']
import numpy as np,plan_vt as PB
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue29/'
import shapely as sh
def poly(n): return sh.Polygon(PB.contour_b(n))
def rue(k,s,cote=0.,recul=0.):
    """a place along the street k: s metres from its start, cote +1 left / -1 right, recul: from the kerb towards the houses (negative: on the road). Gives u, v, angle of the street"""
    P,w=PB.RUES[k];P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];f=lambda x:np.array([np.interp(x,d,P[:,0]),np.interp(x,d,P[:,1])]);a,b=f(max(0,s-1.)),f(min(d[-1],s+1.));e=(b-a)/np.hypot(*(b-a));c=f(s)+np.array([-e[1],e[0]])*cote*(w+recul);return float(c[0]),float(c[1]),math.degrees(math.atan2(e[1],e[0])),float(d[-1])
def cables():
    """[(name of the piece, centre, [cables: p, q, height p, height q])]: between fronts that face each other over a street"""
    N=list(PB.BAT);O=[];Q={n:poly(n) for n in N};ST=[sh.LineString(P) for P,_ in PB.RUES];q=random.Random(4)
    for i,a in enumerate(N):
        for b in N[i+1:]:
            d=Q[a].distance(Q[b])
            if not 7.<d<17.5 or 'marche' in(a,b) or 'parking' in(a,b): continue
            l=sh.shortest_line(Q[a],Q[b]);s=next((r for r in ST if r.distance(l)<.01),None)
            if s is None or any(n not in(a,b) and Q[n].buffer(.3).intersects(l) for n in N): continue
            p,r=[np.array(c) for c in l.coords];e=np.array([-(r-p)[1],(r-p)[0]])/d;C=[]
            for k in range(3):
                o1,o2=q.uniform(-3.5,3.5),q.uniform(-3.5,3.5);x,y=[],[]
                m=sh.shortest_line(Q[a],sh.Point(*(p+e*o1+(r-p)*.35))).coords[0];n=sh.shortest_line(Q[b],sh.Point(*(r+e*o2-(r-p)*.35))).coords[0]
                if math.dist(m,n)<19: C.append((m,n,6.0+k*.55+q.uniform(-.2,.2),6.2+k*.5+q.uniform(-.2,.2)))
            if C: O.append((a,b,C))
    return O
GUI=[((-50.5,-33.4),(-49.6,-43.),4.6),((-38.5,-32.9),(-34.,-43.),4.6),((-27.,-32.2),(-24.,-43.),4.6),((-11.,-26.),(-9.,-41.7),5.2)]      # strings of bulbs over the lane behind the three houses
def compose(PB_,LB,sol,ZL):
    """[name, u, v, z or None, turn]: all by hand, in lines, nothing sown"""
    O=[];B={n:poly(n) for n in PB.BAT};tout=sh.union_all(list(B.values()));RU=sh.union_all([sh.LineString(P).buffer(w) for P,w in PB.RUES]);pl=sh.Polygon(PB.PLACE)
    libre=lambda u,v,m=1.:tout.distance(sh.Point(u,v))>m and RU.distance(sh.Point(u,v))>.2 and all(math.hypot(u-q[1],v-q[2])>m+.9 for q in O)
    # lanterns: every 15 m, one side then the other, 40 cm behind the kerb, the lantern over the street
    for k,(P,w) in enumerate(PB.RUES):
        if k in(1,8): continue
        L=rue(k,0)[3];s=6.;j=k
        while s<L-3:
            for c in((1 if j%2 else -1),(-1 if j%2 else 1)):
                u,v,a,_=rue(k,s,c,.40)
                if libre(u,v,.75) and not pl.contains(sh.Point(u,v)): O.append(['vt_lanterne1',u,v,None,a-90*c]);break
            j+=1;s+=15.
    for a_ in range(0,360,60): u,v=-26+17.*math.cos(math.radians(a_+20)),5+13.*math.sin(math.radians(a_+20));pl.buffer(-1.5).contains(sh.Point(u,v)) and libre(u,v,1.2) and O.append(['vt_lanterne2',u,v,None,a_+20])
    # the square: fountain, four benches round it, the kiosk, two flower tubs a side
    O.append(['vt_fontaine',-26,5,None,0]);[O.append(['vt_banc',-26+6.4*math.cos(t),5+6.4*math.sin(t),None,math.degrees(t)-90]) for t in(math.radians(q) for q in(45,135,225,315))];O.append(['vt_kiosque',-41.5,13.5,None,-60])
    for n,ss,y in(('rangee',(-14.6,-3.4,3.8,14.8),7.35),('barre',(-9.5,9.5,0.),-13.4)):
        b=PB.BAT[n]
        for x in ss: u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];O.append(['vt_bac',u,v,None,b['a']])
    # cars parked along the kerb, in the direction of the street: (street, place, side, name)
    for k,s,c,n in((0,14,-1,'break_bleu'),(0,20.5,-1,'gm_taxi'),(0,49,1,'fourgon'),(0,63,-1,'tv_citadine'),(0,128,1,'gm_taxi2'),(0,134.5,1,'tv_citadine'),(0,163,-1,'break_bleu'),(3,20,1,'tv_citadine'),(3,42,-1,'gm_taxi'),(5,13,-1,'vt_camionnette'),(6,18,1,'tv_citadine'),(6,47,-1,'fourgon'),(7,16,1,'break_bleu'),(2,20,-1,'gm_taxi'),(2,48,1,'vt_camionnette2')):
        u,v,a,L=rue(k,s,c,-1.15)
        if s<L: O.append([n,u,v,None,a+(180 if c>0 else 0)])
    # the bus stop, the ice cream van by the square
    u,v,a,_=rue(0,83,-1,1.35);O.append(['vt_abribus',u,v,None,a+90 if 0 else a]);u,v,a,_=rue(0,83,-1,-1.5);O.append(['vt_bus',u,v,None,a]);u,v,a,_=rue(2,7.5,1,-1.15);O.append(['vt_camion_glace',u,v,None,a+180])
    # bins and benches with their back to a wall
    for n,c,x in(('m1','S',4.8),('m3','S',5.2),('m10','S',4.),('residence','S',8.5),('residence','S',-8.5),('m5','S',0.),('m7','S',5.5)):
        b=PB.BAT[n];y=b['P'][0][1];u,v=PB.tourne([(x,y-.62)],b['u'],b['v'],b['a'])[0];O.append(['vt_banc',u,v,None,b['a']+180])
    for n,x in(('hotel',5.2),('m6',6.6),('r3',8.4),('m9',5.5),('r5',-8.2)):
        b=PB.BAT[n];y=b['P'][2][1];u,v=PB.tourne([(x,y+.75)],b['u'],b['v'],b['a'])[0];O.append(['vt_poubelles',u,v,None,b['a']])
    # inside the market: two rows of stalls; inside the garage: cars in their places
    b=PB.BAT['marche'];zb=LB.ZB
    for x in(-8.,-1.,6.):
        for y in(-3.6,3.2): u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];O.append(['vt_etals',u,v,zb['marche']+.14,b['a']])
    b=PB.BAT['parking']
    for i,n in enumerate(('fourgon','tv_citadine','tv_depanneuse','gm_taxi','break_bleu')): u,v=PB.tourne([(-14.+5.4*i,-8.2)],b['u'],b['v'],b['a'])[0];O.append([n,u,v,zb['parking']+.14,b['a']+90])
    for n,x,y in(('tf_bidons_bleus',16.4,-10.4),('tf_palette',16.2,9.6),('tf_palette',13.8,10.)): u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];O.append([n,u,v,zb['parking']+.14,b['a']+8])
    # the barricade at the end of the trial street stays
    for q in PB.RUE_O:
        if 'voiture' in q[0] or 'camionnette' in q[0] or 'pickup' in q[0]: continue
        O.append([q[0],*PB.TS(q[1],q[2]),None if len(q)<5 else ('+',q[4]),PB.RUE_A+q[3]])
    for n,LM in MEUB.items():
        b=PB.BAT[n]
        for m,x,y,e,r in LM: u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];O.append(['ml_mb_'+m,u,v,zb[n]+(ET1[n] if e else .10+.03)+.01,b['a']+r])
    # cables: one piece for each pair of fronts; height taken from the lower of the two houses
    for i,(a,b_,C) in enumerate(cables()): M=np.mean([c for q in C for c in q[:2]],0);O.append(['vt_fils%d'%i,float(M[0]),float(M[1]),min(zb[a],zb[b_]),0])
    for i,(p,q,h) in enumerate(GUI): O.append(['vt_guirlande%d'%i,(p[0]+q[0])/2,(p[1]+q[1])/2,zb['rangee'],0])
    print('ville29 :',len(O),'objets');return O
# real furniture (converted by the manor's team): (piece, x, y, floor, turn); its front looks to -y
MEUB=dict(loft=[('grandbiblio',-6.9,-2.66,0,0),*[('casier',x,-2.62,0,0) for x in(.2,1.8,3.4,5.)],('table',1.5,-7.6,0,0),('billard',-1.2,8.,0,0),('piano',-7.2,10.2,0,140),('table',5.2,7.9,0,90),*[('chaise',5.2+s*1.05,7.9+y,0,90*s) for s in(-1,1) for y in(-.7,.7)],('horloge',-2.6,11.4,0,0),
  ('lit',-5.6,-10.4,1,180),('armoire',-2.2,-11.2,1,180),('canape',5.2,-11.2,1,180),('bergere',2.5,-8.4,1,90),('lit_fer',-4.6,10.6,1,0),('biblio_h',1.3,7.8,1,-90),('bureau',5.2,11.2,1,0),('chaisebureau',5.2,10.3,1,180)],
 hotel=[('canape',3.,-6.75,0,180),('bergere',.4,-5.6,0,90),('voltaire',5.6,-5.6,0,-90),('horloge',-.85,-4.2,0,90),('malle',-5.4,6.8,0,0),('globe',9.9,6.4,0,0),('lit',-4.6,-5.9,1,180),('lit_b',1.4,-6.,1,180),('lit',7.6,-5.9,1,180),('lit_b',-4.6,6.,1,0),('lit',1.4,5.9,1,0),('lit_b',7.6,6.,1,0),('armoire',3.6,-6.6,1,180),('armoire',-2.4,6.6,1,0)],
 rangee=[('grandbiblio',-3.6,-2.35,0,180),('grandbiblio',3.4,-2.35,0,180),('casier',7.4,-2.35,0,180),('casier',9.,-2.35,0,180),('table',-13.6,1.4,0,0),('horloge',-7.,-2.3,0,180)],r1=[('grandbiblio',-3.5,1.78,0,0),('grandbiblio',3.1,1.78,0,0),('voltaire',8.,-3.8,0,-90)],r3=[('grandbiblio',-3.6,4.12,0,0),('casier',2.6,4.12,0,0),('casier',4.2,4.12,0,0),('chester',8.95,-1.6,0,-90),('voltaire',-8.7,-.4,0,90),('horloge',-8.95,-4.6,0,90)],r5=[('biblio_h',-3.2,4.1,0,0),('biblio_h',-2.1,4.1,0,0),('casier',3.2,4.1,0,0),('table',4.6,-3.,0,0)])
ET1=dict(loft=4.4,hotel=4.0)
DEDANS=dict(loft=([(4.5,-7.2),(4.5,-11.),(-3,-7.2),(-7,-8),(4.5,7.8),(4.5,11.),(-3,7.8),(3,.6),(-3.6,0.)],[(0,1),(0,2),(2,3),(4,5),(4,6),(7,8),(2,8),(6,8)],[(0,(11.,-7.)),(4,(11.,8.5))]),hotel=([(8.,0.),(3,-4),(3,3.6),(-4,3.6),(-5,-4.4)],[(0,1),(0,2),(2,3),(1,4)],[(0,(13.,0.))]),
 rangee=([(-12,3),(-12,-4.6),(.5,3),(-1.5,-4.6),(11.5,3),(10.,-4.6)],[(0,1),(2,3),(4,5)],[(0,(-15.4,8.6)),(2,(0.,8.6)),(4,(14.8,8.6)),(1,(-11.3,-8.4)),(3,(.1,-8.4)),(5,(11.4,-8.4))]),r1=([(-5.4,-2.8),(5.4,-2.8),(-5.4,3.6),(5.4,3.6),(0.,3.6)],[(0,2),(1,3),(2,4),(3,4)],[(0,(-1.9,-7.4)),(1,(1.9,-7.4)),(4,(-.9,7.6))]),r3=([(-5.4,-3.8),(5.4,-3.8),(-5.4,6.),(5.4,6.),(0.,6.)],[(0,2),(1,3),(2,4),(3,4)],[(0,(-1.9,-9.8)),(1,(1.9,-9.8)),(4,(-1.6,10.))]),marche=([(-9,0),(-3,0),(3,0),(9,0),(4.5,6.6),(-4.6,6.6)],[(0,1),(1,2),(2,3),(2,4),(1,5)],[(4,(4.5,10.5)),(5,(-4.6,10.5)),(3,(14.,0.))]),
 parking=([(-16,0),(-8,-2),(0,-2),(8,-2),(16,0),(0,4),(-6,9.5),(4,9.5)],[(0,1),(1,2),(2,3),(3,4),(2,5),(6,7)],[(0,(-21.,0.)),(4,(21.,0.)),(5,(-.6,-15.))]))
ETAGE=dict(parking={6:3.35,7:3.35})
def bots(O,sol,ZL,LB):
    """a net of points every 4 m on what is free outside, the rooms one enters, and the terrace"""
    B=sh.union_all([poly(n) for n in PB.BAT if n!='barre']+[sh.Polygon(PB.tourne(PB.rc(-15,15,-6.5,6.5),PB.BAT['barre']['u'],PB.BAT['barre']['v'],PB.BAT['barre']['a']))]);R0=dict(vt_bus=(6.,1.4),vt_camion=(2.8,1.2),vt_abribus=(2.6,1.),vt_fontaine=(3.3,3.3),vt_kiosque=(1.8,1.8));ob=[]
    for q in O:
        if q[0].startswith(('vt_fils','vt_guir')) or isinstance(q[3],float): continue
        a,b=next((v for k,v in R0.items() if q[0].startswith(k)),(2.3,1.) if q[0].startswith(('gm_t','tv_','break','fourgon','vt_cam')) else (.9,.6));ob.append(sh.Polygon(PB.tourne(PB.rc(-a,a,-b,b),q[1],q[2],q[4])))
    ter=sh.Polygon(PB.tourne(PB.rc(-15,15,-12.7,-6.4),PB.BAT['barre']['u'],PB.BAT['barre']['v'],PB.BAT['barre']['a']));F=sh.union_all([B,ter,*ob]).buffer(.75);sh.prepare(F);C=sh.Polygon([(-104,-78),(-104,70),(-52,72),(-10,68),(28,70),(66,58),(66,24),(92,-8),(100,-34),(106,-74),(60,-88),(36,-88),(18,-66),(-8,-70),(-66,-64)]);P,L,G=[],[],{}
    for i,u in enumerate(np.arange(-104,108,4.)):
        for j,v in enumerate(np.arange(-88,74,4.)):
            p=sh.Point(u,v)
            if C.contains(p) and not F.contains(p): G[i,j]=len(P);P.append([round(float(u),2),round(float(v),2),round(sol(*PB.W(u,v))-ZL,2),2])
    ok=lambda a,b:not F.intersects(sh.LineString([a[:2],b[:2]]))
    for (i,j),k in G.items(): L+=[[k,G[q]] for q in((i+1,j),(i,j+1),(i+1,j+1),(i+1,j-1)) if q in G and abs(P[k][2]-P[G[q]][2])<1.2 and ok(P[k],P[G[q]])]
    n0=len(P)
    def pres(u,v): return min(range(n0),key=lambda k:math.hypot(P[k][0]-u,P[k][1]-v))
    for n,(Q,LI,PO) in DEDANS.items():
        b=PB.BAT[n];o=len(P)
        for k,(x,y) in enumerate(Q): u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];P.append([round(u,2),round(v,2),round(LB.ZB[n]+.13+ETAGE.get(n,{}).get(k,0),2),2])
        L+=[[o+a,o+c] for a,c in LI]
        for k,(x,y) in PO: u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];P.append([round(u,2),round(v,2),round(sol(*PB.W(u,v))-ZL,2),2]);L+=[[o+k,len(P)-1],[len(P)-1,pres(u,v)]]
    b=PB.BAT['barre'];T=[];
    for x in(-13,-9.5,-5,0,5,9.5,13): u,v=PB.tourne([(x,-9.6)],b['u'],b['v'],b['a'])[0];T.append(len(P));P.append([round(u,2),round(v,2),round(LB.ZB['barre']+1.17,2),2])
    L+=[[a,c] for a,c in zip(T,T[1:])]
    for k,x in((1,-9.5),(5,9.5)): u,v=PB.tourne([(x,-16.)],b['u'],b['v'],b['a'])[0];P.append([round(u,2),round(v,2),round(sol(*PB.W(u,v))-ZL,2),2]);L+=[[T[k],len(P)-1],[len(P)-1,pres(u,v)]]
    print('ville29 :',len(P),'points de bots,',len(L),'liens');return P,L
def fabrique():
    global B_
    from lib_vt import Paquet,b,kit31,kit_bf,MATV,PE,SOMBRE,R,SOL
    import batis_ru as BR
    sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA
    for c in('lanterne','poteau'): BR.MR['ind_tv_'+c]=dict(couleur='vt_ru_%s_col.webp'%c,rugosite=.6,metal=0.,verre=False)
    Zl,Zp=[np.load(D+'engins/%s.npz'%n) for n in('lanterne','poteau')]
    def met(B,z,mat,ech,dep,tour=0.):
        A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float).copy();c,s=math.cos(tour),math.sin(tour);M=np.array([[c,-s,0],[s,c,0],[0,0,1.]]);A[...,:3]=(A[...,:3]*ech)@M.T+np.array(dep);A[...,3:6]=A[...,3:6]@M.T;B.tri(mat,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
    def lant(n):
        def f(B):
            B.tour((0,0,-.1),[(.24,0),(.24,.16),(.19,.2),(.19,.75),(.14,.85),(.12,1.),(.075,1.06),(.062,3.7),(.09,3.74),(.09,3.82),(.06,3.86),(.055,4.7),(.10,4.74),(.10,4.80),(.05,4.86),(.02,5.2),(0,5.22)],PE,12 if B.pres else 6,FA.T_NOIR);B.bloc(SOL,-.17,.17,-.17,.17,0,4.8)
            for k in range(n): t=math.pi*k;x=.05+.85;met(B,Zl,'ind_tv_lanterne',1.,(x*math.cos(t),x*math.sin(t),3.12),t)
        return f
    def pot(B): met(B,Zp,'ind_tv_poteau',.225,(0,0,-.3));B.bloc(SOL,-.16,.16,-.16,.16,0,8.)
    def fils(C):
        M=np.mean([c for q in C for c in q[:2]],0)
        def f(B):
            for p,q,h0,h1 in C:
                a,c=np.array([p[0]-M[0],p[1]-M[1],h0]),np.array([q[0]-M[0],q[1]-M[1],h1])
                if B.pres: FA.cable(B,a,c,.35+.03*math.dist(p,q),.016)
                elif B.moyen: B.tube([a,(a+c)/2-np.array([0,0,.6]),c],.02,PE,3,FA.T_NOIR)
                else: B.tube([a,c],.004,PE,3,FA.T_NOIR)
        return f
    def guir(p,q,h):
        def f(B):
            m=((p[0]+q[0])/2,(p[1]+q[1])/2);a,c=np.array([p[0]-m[0],p[1]-m[1],h]),np.array([q[0]-m[0],q[1]-m[1],h]);n=12
            if B.loin: B.tube([a,c],.004,PE,3,FA.T_NOIR);return
            P=[a+(c-a)*i/n-np.array([0,0,.75*4*(i/n)*(1-i/n)]) for i in range(n+1)];B.tube(P,.012,PE,3,FA.T_NOIR);[B.tour(tuple(v-np.array([0,0,.17])),[(0,0),(.05,.03),(.045,.09),(.02,.13)],'ind_lampe',6) for v in P[1:-1]]
        return f
    P=Paquet();BR.fab(P,'vt_lanterne1',lant(1),12);BR.fab(P,'vt_lanterne2',lant(2),12);BR.fab(P,'vt_poteau',pot,12)
    for i,(a,c,C) in enumerate(cables()): BR.fab(P,'vt_fils%d'%i,fils(C),2)
    for i,g in enumerate(GUI): BR.fab(P,'vt_guirlande%d'%i,guir(*g),2)
    [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/vt_v29',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**BR.MR,**FA.MATN});print('cables entre',[(a,c) for a,c,_ in cables()])
if __name__=='__main__': fabrique()
