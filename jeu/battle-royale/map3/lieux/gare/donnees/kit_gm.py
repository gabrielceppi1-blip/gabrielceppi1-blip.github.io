"""kit_gm.py : quais, voies, trains, petits objets de la gare. x le long de la voie, z=0 au pied du rail (quais : z=0 = dessus du quai).  py.sh kit_gm.py [vite] [noms] -> pret/gm_kit.json/.bin"""
from lib_gm import *
# ---------- voies et quais ----------
def voie(B,L=16.,fin=0):
    bx(B,SOL,-L/2,L/2,-1.55,1.55,-.5,.07,BT,"Z");[(quad(B,[(-L/2,s*1.55,.07),(L/2,s*1.55,.07),(L/2,s*2.75,-.75),(-L/2,s*2.75,-.75)],(0,s*.57,.82),BT,bute=False)) for s in(-1,1)];B.loin or [quad(B,[(e*L/2,-1.55,.07),(e*L/2,1.55,.07),(e*L/2,2.75,-.75),(e*L/2,-2.75,-.75)],(e,0,0),BT,bute=False) for e in(-1,1)];B.bloc(SOL,-L/2,L/2,-1.7,1.7,-.4,.07,"yYZ")
    if not B.loin:
        n=round(L/(.66 if B.pres else 1.32))
        for i in range(n): x=-L/2+(i+.5)*L/n;bx(B,SOL,x-.13,x+.13,-1.22,1.22,.06,.2,W_,"xXyYZ" if B.pres else "Z",0,False,'y')
    for s in(-1,1): bx(B,SOL,-L/2,L/2,s*.755-.06,s*.755+.06,.2,.235,ACI,"yYZ" if B.pres else "Z",0);bx(B,SOL,-L/2,L/2,s*.755-.05,s*.755+.05,.235,.35,ACI,"yYZ",0);B.bloc(SOL,-L/2,L/2,s*.755-.05,s*.755+.05,.07,.35,"yYZ")
def buttoir(B):
    [B.tube([(-.9,s*.75,.1),(.35,s*.75,1.15)],.07,PE,6,ROUGE) for s in(-1,1)];[bx(B,SOL,.28,.5,s*.75-.12,s*.75+.12,0,1.45,PE,"xXyYZ",ROUGE,True) for s in(-1,1)];bx(B,SOL,.1,.36,-1.35,1.35,.85,1.3,W_,"xXyYzZ",0,True);[B.tube([(-.05,s*.86,1.07),(.1,s*.86,1.07)],.2,PE,10,SOMBRE,True) for s in(-1,1)];bx(B,SOL,.38,.62,-1.3,1.3,0,.7,BB,"xXyYZ",0,True)
def quai(B,trou=None,g=0,L=16.,W=6.4):
    """a length of platform; trou=(x0,x1,y0,y1): the well of the stairs of the underpass"""
    T=[trou] if trou else [];dalle_poly(B,[(-L/2,-W/2+.62),(L/2,-W/2+.62),(L/2,W/2-.62),(-L/2,W/2-.62)],0,.25,T,(DL,PV)[g],BB,2.,True)
    for s in(-1,1):
        a,b_=sorted((s*W/2,s*(W/2-.62)));bx(B,SOL,-L/2,L/2,a,b_,-.25,0,BB,"yYzZ");B.bloc(SOL,-L/2,L/2,a,b_,-.25,0,"yYzZ");c,e=sorted((s*(W/2-.72),s*(W/2-.60)));B.loin or bx(B,SOL,-L/2,L/2,c,e,-.01,.006,PE,"Z",JPALE)
        r=R((0,s*(W/2-.1),0),(-s,0,0),(0,0,1));B.nappe(r,-L/2,L/2,-1.5,-.25,MQ,0,pas=2.6) if B.pres else B.boite(r,-L/2,L/2,-1.5,-.25,-.1,0,MQ,"Z");B.bloc(r,-L/2,L/2,-1.5,-.25,-.1,0,"Z")
        if B.pres: [B.boite(r,x-.05,x+.05,-1.4,-.25,0,.05,BB,"xXZ") for x in np.arange(-L/2+2,L/2,4.)]
    for s in(-1,1): bx(B,SOL,s*L/2-.01,s*L/2+.01,-W/2+.1,W/2-.1,-1.5,-.02,MQ,"xX");B.bloc(SOL,s*L/2-.02,s*L/2+.02,-W/2+.1,W/2-.1,-1.5,0,"xX")
    if trou:
        x0,x1,y0,y1=trou
        for p,q in(((x0,y0-.1),(x1+.1,y0-.1)),((x1+.1,y0-.1),(x1+.1,y1+.1)),((x1+.1,y1+.1),(x0,y1+.1))): r,l=repere(p,q);B.boite(r,0,l,-.25,.62,-.16,.0,FA,"xXyYzZ");B.boite(r,-.04,l+.04,.62,.7,-.2,.04,BB,"xXyYzZ");B.bloc(r,0,l,-.25,.7,-.16,0);garde(B,[tuple(r.p(.05,.7,-.08)),tuple(r.p(l-.05,.7,-.08))],.42,VERT,plinthe=False)
        for y in(y0-.18,y1+.18): B.tube([(x0,y,0),(x0,y,2.75)],.05,PE,8,VERT)
        r=R((x0,(y0+y1)/2,2.5),(0,-1,0),(0,0,1));B.boite(r,-1.3,1.3,-.3,.3,-.05,.05,PE,"xXyYzZ",BLEU);sn(B,r,'passage',0,0,2.2,None,.062);sn(B,R(r.o,(0,1,0),(0,0,1)),'passage',0,0,2.2,None,.062)
def rampe_q(B,W=6.4,L=9.):
    """the end of a platform, a slope down to the ground"""
    P=[(-L/2,-W/2,0),(-L/2,W/2,0),(L/2,W/2,-1.12),(L/2,-W/2,-1.12)];quad(B,P,(.12,0,1),DL,bute=True)
    for s in(-1,1): quad(B,[(-L/2,s*W/2,-1.5),(-L/2,s*W/2,0),(L/2,s*W/2,-1.12),(L/2,s*W/2,-1.5)],(0,s,0),MQ,bute=True)
# ---------- trains ----------
def essieux(B,X,t=SOMBRE):
    for x in X:
        for s in(-1,1):
            n=20 if B.pres else 10;B.tube([(x,s*.735,.80),(x,s*.84,.80)],.45/math.cos(math.pi/n),ACI,n,0,True)
            if B.loin: continue
            B.tube([(x,s*.66,.80),(x,s*.70,.80)],.49,ACI,n,0,True);B.tube([(x,s*.70,.80),(x,s*.735,.80)],.44,ACI,n,0);B.tube([(x,s*.84,.80),(x,s*.846,.80)],.36,PE,n,NOIR,True)
            if B.pres: B.tube([(x,s*.846,.80),(x,s*.90,.80)],.12,ACI,10,0,True);[B.tube([(x+.27*math.cos(a),s*.848,.8+.27*math.sin(a)),(x+.27*math.cos(a),s*.856,.8+.27*math.sin(a))],.055,PE,8,SOMBRE,True) for a in np.arange(0,6.28,1.257)];bx(B,SOL,x-.11,x+.11,min(s*.9,s*1.03),max(s*.9,s*1.03),.68,.92,PE,"xXyYzZ",SOMBRE)
        B.loin or B.tube([(x,-.7,.8),(x,.7,.8)],.075,ACI,8,0)
def chassis(B,L,bog=True,t=SOMBRE):
    X=[s*(L/2-2.4)+u for s in(-1,1) for u in((-.95,.95) if bog else (0,))];essieux(B,X)
    if bog and not B.loin: [bx(B,SOL,s*(L/2-2.4)-1.4,s*(L/2-2.4)+1.4,e*.98-.08,e*.98+.08,.62,.95,PE,"xXyYzZ",SOMBRE) for s in(-1,1) for e in(-1,1)]
    bx(B,SOL,-L/2,L/2,-1.38,1.38,1.0,1.22,PE,"xXyYz",t);B.bloc(SOL,-L/2,L/2,-1.38,1.38,.35,1.22)
    if B.pres: bx(B,SOL,-1.8,1.6,-1.1,1.1,.5,1.,PE,"xXyYz",SOMBRE);[(B.tube([(s*L/2,e*.86,1.05),(s*(L/2+.32),e*.86,1.05)],.08,PE,6,GRIS),B.tube([(s*(L/2+.32),e*.86,1.05),(s*(L/2+.37),e*.86,1.05)],.2,PE,10,SOMBRE,True)) for s in(-1,1) for e in(-1,1)]
def toit_w(B,L,z,w=1.46,f=.52,t=GRIS,m=PE):
    P=[(y,z+h) for y,h in arc_(w,f,8 if B.pres else 4)]
    for (y0,z0),(y1,z1) in zip(P,P[1:]): feuille(B,[(-L/2,y0,z0),(L/2,y0,z0),(L/2,y1,z1),(-L/2,y1,z1)],(0,-(z1-z0),y1-y0),m,t,True,PE)
    for s in(-1,1): Q=[(s*L/2,y,h) for y,h in P];o=(s*L/2,0,z);[B.tri(m,np.array([o,Q[i],Q[i+1]] if s<0 else [o,Q[i+1],Q[i]])[::-1 if 0 else 1],(s,0,0),np.array([(0,0),(1,0),(1,1)])*.5,t) for i in range(len(Q)-1)]
def voiture(B,c='vert',tete=0,g=0,L=16.8,W=2.84):
    """a coach one walks through: two doors on each side, seats, some panes gone"""
    chassis(B,L,True);z,zt=1.22,3.42;bx(B,SOL,-L/2,L/2,-W/2,W/2,1.18,z,W_,"zZ",0,False,'x');m,mi=PT[c],PT['creme'];D_=[-L/2+2.6,L/2-2.6];XF=np.linspace(-L/2+4.6,L/2-4.6,5);Q=PV0(L,W)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        l=math.dist(p,q);s=1 if i==0 else -1
        if i%2==0:
            O=[(l/2+s*x-.62,l/2+s*x+.62,z,z+2.05) for x in D_]+[(l/2+s*x-.62,l/2+s*x+.62,z+.86,z+1.78) for x in XF];r=mur6(B,p,q,z,zt,.07,m,mi,trous=sorted(O));B.boite(r,0,l,z+.62,z+.74,0,.02,PE,"yYZ",CREME);B.boite(r,0,l,zt-.08,zt+.04,0,.05,PE,"yYZ",SOMBRE);k=0
            for o in sorted(O):
                if o[2]>z+.3:
                    k+=1;casse=(k*3+g+i)%5==0;B.loin or [B.boite(r,*b_,-.02,.03,PE,"xXyYZ",GRIS) for b_ in((o[0]-.05,o[0],o[2]-.05,o[3]+.05),(o[1],o[1]+.05,o[2]-.05,o[3]+.05),(o[0],o[1],o[3],o[3]+.05),(o[0],o[1],o[2]-.05,o[2]))]
                    if not casse: B.face(r,[(o[0],o[2],-.03),(o[1],o[2],-.03),(o[1],o[3],-.03),(o[0],o[3],-.03)],VE);B.pres and B.bloc(r,o[0],o[1],o[2],o[3],-.05,-.01,"zZ")
                else: B.loin or (B.boite(r,o[1]+.02,o[1]+.62,z+.02,o[3],.03,.07,PE,"xXyYZ",CREME),B.boite(r,o[0]-.05,o[0],z,o[3]+.05,-.02,.04,PE,"xXyYZ",JAUNE),B.boite(r,o[0],o[1],z-.32,z-.26,0,.26,'ind_grille_wire' if 0 else PE,"xXyYzZ",GRIS))
            sn(B,r,'w%d'%(2+g%2*3),l/2,z+.32,1.5,None,.03);B.bloc(r,0,.01,z,zt,-.07,0,"Z")
        else:
            av=tete and i==1;T=[(l/2-1.1,l/2+1.1,z+.95,z+1.8)] if av else [(l/2-.42,l/2+.42,z,z+2.0)];r=mur6(B,p,q,z,zt,.07,m if not av else PT['orange'],mi,trous=T);av and (B.face(r,[(T[0][0],T[0][2],-.03),(T[0][1],T[0][2],-.03),(T[0][1],T[0][3],-.03),(T[0][0],T[0][3],-.03)],VE),B.bloc(r,*T[0],-.05,-.01,"zZ"),[(B.tube([r.p(x,z+.45,0),r.p(x,z+.45,.09)],.15,PE,12,GRIS,True),B.lampes.append((*r.p(x,z+.45,.3),(1.3,1.2,.9),4.,False))) for x in(.45,l-.45)] if not B.loin else None,sn(B,r,'w5',l/2,z+.4,1.0,None,.03),B.boite(r,.1,l-.1,.55,.95,.0,.25,PE,"xXyYZ",ROUGE))
            not av and B.pres and B.boite(r,l/2-.55,l/2+.55,z-.05,z+2.12,0,.2,PE,"xXY",NOIR)
    toit_w(B,L,zt)
    if B.pres:
        for k,x in enumerate(np.arange(-L/2+3.9,L/2-3.7,1.5)):
            for s in(-1,1):
                if (k*2+s+g)%7==0: continue
                y=s*.92;bx(B,SOL,x-.04,x+.42,y-.44,y+.44,z+.12,z+.46,'ind_toile',"xXyYZ",(BLEU,BORDEAUX,VERT)[g%3]);bx(B,SOL,x-.12,x+.02,y-.44,y+.44,z+.12,z+1.12,'ind_toile',"xXyYZ",(BLEU,BORDEAUX,VERT)[g%3]);B.bloc(SOL,x-.12,x+.42,y-.44,y+.44,z,z+1.12)
        for s in(-1,1): B.tube([(-L/2+3.6,s*.55,zt-.1),(L/2-3.6,s*.55,zt-.1)],.02,PE,5,GRIS);B.barre((-L/2+3.6,s*1.2,zt-.42),(L/2-3.6,s*1.2,zt-.42),(0,0,1),.36,.03,PE,GRIS)
        [B.lampes.append((x,0,zt+.1,(1.5,1.4,1.15),6.,False)) for x in(-5.,0.,5.)]
    B.dedans.append((-L/2,-W/2,L/2,W/2,z-.1,zt+.3))
PV0=lambda L,W:[(-L/2,-W/2),(L/2,-W/2),(L/2,W/2),(-L/2,W/2)]
def couvert(B,t='ind_tf_bois',g=0,L=12.,W=2.8):
    """a covered goods wagon, both doors slid open: a passage from one track to the other"""
    chassis(B,L,False);z,zt=1.22,3.5;bx(B,SOL,-L/2,L/2,-W/2,W/2,1.18,z,W_,"zZ",0,False,'x');Q=PV0(L,W);m=(PT['orange'],W_,PT['vert'])[g%3]
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        l=math.dist(p,q);O=[(l/2-1.25,l/2+1.25,z,zt-.16)]+([(1.4,2.3,zt-.85,zt-.35)] if i==0 else []) if i%2==0 else [];r=mur6(B,p,q,z,zt,.09,m,W_,trous=sorted(O))
        if B.loin: continue
        [B.boite(r,x-.05,x+.05,z-.08,zt,0,.08,PE,"xXZ",SOMBRE) for x in np.arange(.06,l,(l-.12)/(8 if i%2==0 else 3)) if i%2 or abs(x-l/2)>1.2]
        if i%2==0: s=1 if (g+i//2)%2 else -1;x0=l/2+s*2.55;B.boite(r,x0-1.22,x0+1.22,z+.02,zt-.1,.1,.17,m,"xXyYZ");B.pres and [B.barre(r.p(x0-1.2,y0,.18),r.p(x0+1.2,y1,.18),r.z,.07,.03,PE,SOMBRE) for y0,y1 in((z+.1,zt-.2),(zt-.2,z+.1))];B.boite(r,l/2-4.,l/2+4.,zt-.12,zt-.04,.08,.2,PE,"xXyYZ",SOMBRE);sn(B,r,'w%d'%(1+g%2*4),l/2-s*3.6,z+1.25,1.5,None,.095);sn(B,r,'w3',l/2-s*3.6,z+.8,1.1,None,.095)
    toit_w(B,L+.2,zt,W/2+.06,.42,GRIS if g%2 else BRUN)
    if B.pres: k=random.Random(g);[cartons(B,s*k.uniform(3.4,4.9),k.uniform(-.5,.5),z,k.uniform(0,90),0) for s in(-1,1)];B.pose_ if 0 else None;bx(B,sols(-3.,.6,z,8),-.6,.6,-.45,.45,0,.95,WC,"xXyYZ",0,True);B.lampes.append((0,0,zt-.2,(1.3,1.2,1.),6.,False))
    B.dedans.append((-L/2,-W/2,L/2,W/2,z-.1,zt+.2))
def citerne(B,t=CREME,L=11.2):
    chassis(B,L,False);B.tube([(-L/2+.7,0,2.42),(L/2-.7,0,2.42)],1.16,PE,20 if B.pres else 10,t,False)
    for s in(-1,1): x=s*(L/2-.7);n=20 if B.pres else 10;P=lambda r_,d:[(x+s*d,r_*math.cos(2*math.pi*i/n),2.42+r_*math.sin(2*math.pi*i/n)) for i in range(n)];a,b_,c=P(1.16,0),P(.85,.24),P(.02,.32);[quad(B,[u[i],u[(i+1)%n],v[(i+1)%n],v[i]],(s*(.6 if v is c else .35),math.cos(2*math.pi*(i+.5)/n),math.sin(2*math.pi*(i+.5)/n)) if v is not c else (s,0,0),PE,t) for u,v in((a,b_),(b_,c)) for i in range(n)]
    [B.bloc(SOL,-L/2+.6,L/2-.6,-w,w,2.42-h,2.42+h,"xXyYzZ") for w,h in((1.12,.45),(.8,.82),(.45,1.08))]
    if B.loin: return
    [bx(B,SOL,x-.12,x+.12,-1.05,1.05,1.2,1.75,PE,"xXyY",SOMBRE) for x in(-3.6,0,3.6)];[B.tube([(x,1.18*math.cos(a),2.42+1.18*math.sin(a)) for a in np.linspace(-.6,math.pi+.6,14)],.035,PE,5,SOMBRE) for x in(-3.6,-1.2,1.2,3.6)];B.tour((0,0,3.52),[(.42,0),(.42,.28),(0,.32)],PE,12,t);bx(B,SOL,-1.6,1.6,-.55,.55,3.6,3.64,PE,"xXyYzZ",GRIS)
    for s in(-1,1): r=R((0,s*1.17,0),(-s,0,0),(0,0,1));B.boite(r,-3.,3.,2.24,2.6,-.02,.02,PE,"xXyYZ",ROUGE);sn(B,r,'w5' if s<0 else 'w6',1.6,2.42,1.4,None,.03);[B.tube([r.p(u,1.2,.16),r.p(u,3.62,-.55)],.025,PE,5,GRIS) for u in(-.25,.25)];B.pres and [B.tube([r.p(-.25,1.3+i*.3,.16-.71*(i*.3+.1)/2.42),r.p(.25,1.3+i*.3,.16-.71*(i*.3+.1)/2.42)],.018,PE,4,GRIS) for i in range(8)]
def plat(B,g=0,L=12.):
    chassis(B,L,False);bx(B,SOL,-L/2,L/2,-1.4,1.4,1.22,1.3,W_,"xXyYZ",0,True,'y');B.loin or [bx(B,SOL,x-.05,x+.05,s*1.38-.05,s*1.38+.05,1.2,2.5,PE,"xXyYZ",SOMBRE) for x in(-5.2,-2.6,0,2.6,5.2) for s in(-1,1)]
    if g==0:      # big pipes
        for j,(y,z) in enumerate(((-.68,1.98),(.68,1.98),(0,3.12))): c=(ORANGE,CIELP,CREME)[j];B.tube([(-5.3,y,z),(5.3-.6*j,y,z)],.66,PE,18 if B.pres else 9,c);B.tube([(5.29-.6*j,y,z),(-5.29,y,z)],.58,PE,18 if B.pres else 9,SOMBRE);B.bloc(SOL,-5.3,5.3-.6*j,y-.55,y+.55,z-.55,z+.55)
    else:         # timber
        k=random.Random(3)
        for i in range(3):
            for j in range(4): x=-3.9+i*3.9+k.uniform(-.1,.1);bx(B,SOL,x-1.8,x+1.8,-1.2,1.2,1.34+j*.48,1.74+j*.48,W_ if (i+j)%3 else WC,"xXyYZz",0,False,'x')
        B.bloc(SOL,-5.8,5.8,-1.2,1.2,1.3,3.2);B.pres and [B.tube([(x,-1.24,1.3),(x,-1.24,3.22),(x,1.24,3.22),(x,1.24,1.3)],.02,PE,4,JAUNE) for x in(-5.,-2.8,-1.,1.,2.8,5.)]
def tombereau(B,g=0,L=12.):
    chassis(B,L,False);z=1.22;Q=PV0(L,2.8);bx(B,SOL,-L/2,L/2,-1.4,1.4,1.2,z,W_,"zZ");c=(BORDEAUX,BLEU)[g]
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])): r,l=repere(p,q);B.boite(r,0,l,z,z+1.45,-.07,0,PE,"xXyYzZ",c);B.bloc(r,0,l,z,z+1.45,-.07,0);B.loin or [B.boite(r,x-.05,x+.05,z,z+1.45,0,.08,PE,"xXYZ",SOMBRE) for x in np.linspace(.08,l-.08,9 if i%2==0 else 4)];B.boite(r,0,l,z+1.45,z+1.52,-.1,.1,PE,"xXyYzZ",SOMBRE);i%2==0 and sn(B,r,'w2',l/2+2.2,z+.75,1.3,None,.09)
    butte(B,5.4,1.25,.85,BT,g+5,0,0,z+.75)
def loco(B,L=13.4):
    """a road diesel in repair: cab in the middle, long hood open on one side, engine to be seen, one end on jacks"""
    chassis(B,L,True,ROUGE);z=1.22;bx(B,SOL,-L/2,L/2,-1.42,1.42,z,z+.08,PE,"xXyYzZ",SOMBRE);c=PT['bleu']
    for x0,x1,h,op in((-L/2+.5,-1.3,1.75,1),(1.3,L/2-.5,1.5,0)):
        if not op: bx(B,SOL,x0,x1,-.92,.92,z,z+h,c,"xXyYZ",0,True)
        else:
            bx(B,SOL,x0,x1,.84,.92,z,z+h,c,"xXyYzZ");bx(B,SOL,x0,x1,-.92,.92,z+h,z+h+.07,c,"xXyYzZ");[bx(B,SOL,x-.07,x+.07,-.92,.92,z,z+h,c,"xXyY") for x in(x0+.07,x1-.07,(x0+x1)/2)];B.bloc(SOL,x0,x1,-.92,.92,z,z+h)
            bx(B,SOL,x0+.4,x1-.4,-.55,.5,z+.1,z+.95,PE,"xXyYZ",GRIS)
            if B.pres:
                for i in range(6): x=x0+.8+i*.66;B.tube([(x,-.3,z+.95),(x,-.52,z+1.4)],.15,PE,10,(SOMBRE,OCRE)[i==3],True);B.tube([(x,-.55,z+.4),(x,-.66,z+.4)],.13,PE,10,OCRE if i%2 else GRIS,True)
                B.tube([(x0+.5,-.1,z+1.5),(x1-.5,-.1,z+1.5)],.1,PE,8,BRUN)
        B.loin or [bx(B,SOL,x-.03,x+.03,.92,.95,z+.2,z+h-.2,PE,"xXYZy",SOMBRE) for x in np.arange(x0+.5,x1-.3,.55)]
    for i,(p,q) in enumerate(zip(PV0(2.6,2.8),PV0(2.6,2.8)[1:]+PV0(2.6,2.8)[:1])): l=math.dist(p,q);O=[(.35,1.2,z+1.1,z+2.0),(1.5,2.3,z+.1 if i==0 else z+1.1,z+2.0)] if i%2==0 else [(.3,1.2,z+1.85,z+2.35),(1.6,2.5,z+1.85,z+2.35)];r=mur6(B,p,q,z,z+2.5,.07,c,PT['creme'],trous=O);[B.face(r,[(o[0],o[2],-.03),(o[1],o[2],-.03),(o[1],o[3],-.03),(o[0],o[3],-.03)],VE) for o in O if o[2]>z+.5];B.boite(r,0,l,z+.55,z+.8,0,.02,PE,"Z",JPALE)
    bx(B,SOL,-1.5,1.5,-1.5,1.5,z+2.5,z+2.62,PE,"xXyYzZ",GRIS,True)
    if B.loin: return
    for s in(-1,1): r=R((s*L/2,0,0),(0,s,0),(0,0,1));B.boite(r,-1.42,1.42,.75,1.3,0,.08,PE,"xXyYZ",ROUGE);sn(B,r,'w5',0,1.05,1.,None,.1);[bx(B,sols(s*(L/2-.6),e*1.75,0),-.25,.25,-.25,.25,0,1.05,PE,"xXyYZ",JAUNE,True) for e in(-1,1)]
    garde(B,[(-L/2+.1,1.36,z+.08),(-1.4,1.36,z+.08)],.95,JAUNE,plinthe=False);garde(B,[(1.4,-1.36,z+.08),(L/2-.1,-1.36,z+.08),(L/2-.1,1.36,z+.08),(1.4,1.36,z+.08)],.95,JAUNE,plinthe=False)
    bx(B,sols(-4.6,-2.6,0,12),-1.1,1.1,-.04,.04,0,1.6,c,"xXyYzZ",0,True);bx(B,sols(-1.8,-2.5,0,-8),-.7,.7,-.35,.35,0,.85,PE,"xXyYZ",ROUGE,True)
# ---------- la plaque tournante ----------
def plaque_t(B,r_=8.):
    n=32 if B.pres else 16;P=[(r_*math.cos(2*math.pi*i/n),r_*math.sin(2*math.pi*i/n)) for i in range(n)]
    for i in range(n): p,q=P[i],P[(i+1)%n];a,b_=[(v[0]*1.07,v[1]*1.07) for v in(p,q)];quad(B,[(*p,.09),(*a,.09),(*b_,.09),(*q,.09)],(0,0,1),BB,bute=True);quad(B,[(*a,-.5),(*a,.09),(*b_,.09),(*b_,-.5)],(a[0],a[1],0),BB);quad(B,[(0,0,.0),(*p,.0),(*q,.0)],(0,0,1),BT,bute=True)
    bx(B,SOL,-7.9,7.9,-1.75,1.75,.0,.14,W_,"xXyYZ",0,True,'y');[bx(B,SOL,-7.9,7.9,s*.755-.035,s*.755+.035,.14,.35,PE,"xXyYZ",GRIS,True) for s in(-1,1)];[garde(B,[(-7.4,s*1.7,.14),(-1.3,s*1.7,.14)],1.05,JAUNE,plinthe=False) for s in(-1,1)];garde(B,[(1.3,1.7,.14),(7.4,1.7,.14)],1.05,JAUNE,plinthe=False)
    bx(B,SOL,3.2,5.4,-3.7,-1.9,.0,2.4,PT['vert'],"xXyYZ",0,True) if 0 else None
    for s in(-1,1): B.tube([(s*2.2,1.75,.1),(s*2.2,1.75,3.2),(0,1.75,4.6)],.09,PE,8,VERT);B.tube([(s*2.2,-1.75,.1),(s*2.2,-1.75,3.2),(0,-1.75,4.6)],.09,PE,8,VERT)
    B.tube([(0,-1.75,4.6),(0,1.75,4.6)],.1,PE,8,VERT);r=R((0,-1.75,3.6),(1,0,0),(0,0,1));plaque(B,r,'rotonde',0,0,1.9,VERT,-.04);plaque(B,R((0,1.75,3.6),(-1,0,0),(0,0,1)),'rotonde',0,0,1.9,VERT,-.04)
# ---------- objets de quai et de cour ----------
def kiosque(B):
    """the paper stand"""
    Q=PV0(3.6,2.3);dalle_poly(B,Q,.1,.1,(),CA,BB,3.)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        l=math.dist(p,q);O=[(.4,l-.4,1.02,2.2)] if i==0 else [(.6,1.6,.1,2.2)] if i==1 else [];r=mur6(B,p,q,.1,2.6,.08,PT['vert'],PT['creme'],trous=O);B.boite(r,0,l,2.3,2.75,0,.07,PE,"xXyYZ",VERT);sn(B,r,'presse' if i%2==0 else 'cafe',l/2,2.52,1.6,.36,.085)
        if i==0: B.boite(r,.3,l-.3,.98,1.05,-.25,.4,W_,"xXyYzZ");store(B,r,.1,l-.1,2.35,ROUGE,1.1);B.pres and [B.boite(r.a(.7+j*.42,1.06,.1),-.16,.16,0,.24,-.02,.02,PE,"xXyYZ",(ROUGE,CIELP,JPALE,BL_,VTENDRE,ORANGE)[j]) for j in range(6)]
        if i in(2,3): [sn(B,r,'p%d'%((j*2+i)%6),l*(j+.5)/2,1.25,1.05,None,.012) for j in(0,1)]
    bx(B,SOL,-2.1,2.1,-1.45,1.45,2.75,2.87,PE,"xXyYzZ",VERT,True);[quad(B,p,n,PE,VTENDRE) for p,n in(([(-2.1,-1.45,2.87),(2.1,-1.45,2.87),(.9,0,3.5),(-.9,0,3.5)],(0,-.5,1)),([(2.1,1.45,2.87),(-2.1,1.45,2.87),(-.9,0,3.5),(.9,0,3.5)],(0,.5,1)),([(2.1,-1.45,2.87),(2.1,1.45,2.87),(.9,0,3.5)],(.6,0,1)),([(-2.1,1.45,2.87),(-2.1,-1.45,2.87),(-.9,0,3.5)],(-.6,0,1)))];B.pres and (meuble(B,0,.85,.1,0,0,2.4,1.9,5,1,.35),B.lampes.append((0,0,2.5,(1.6,1.4,1.),5.,False)))
def salle_q(B):
    """the glazed waiting room of a platform"""
    Q=PV0(5.2,2.6);dalle_poly(B,Q,.06,.06,(),CA,BB,3.)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        l=math.dist(p,q);O=[(.3,1.6,1.0,2.25),(1.9,3.2,.06,2.25),(3.6,4.9,1.0,2.25)] if i==0 else [(.3,1.7,1.4,2.25),(2.1,3.2,1.4,2.25)] if i==2 else [(.7,1.9,.06,2.25)] if i==1 else [];r=mur6(B,p,q,.06,2.55,.12,MQ,CR['jaune'],trous=O);B.boite(r,0,l,2.45,2.8,0,.06,PE,"xXyYZ",VERT)
        for o in O: o[2]>.5 and fen(B,r,o,VERT,False,.12,i,None,1)
        i==0 and sn(B,r,'attente',2.55,2.62,1.3,.3,.075);i==2 and sn(B,r,'p4',4.2,1.4,1.1,None,.012);i==3 and [sn(B,r,'p%d'%(j*3+1),.65+j*1.25,1.4,1.1,None,.012) for j in(0,1)];i==0 and None
    bx(B,SOL,-2.9,2.9,-1.7,1.7,2.8,2.94,PE,"xXyYzZ",VERT,True)
    if B.pres: banc(B,-1.4,.85,.06,0,1.8);banc(B,1.6,.85,.06,0,1.4);B.lampes.append((0,0,2.5,(1.7,1.5,1.1),6.,False))
    B.dedans.append((-2.6,-1.3,2.6,1.3,0,2.8))
def pub(B,g=0):
    """a big board across the platform, posters on both sides"""
    for y in(-1.38,1.38): B.tube([(0,y,0),(0,y,2.75)],.07,PE,8,VERT);B.loin or B.tour((0,y,2.75),[(.1,0),(.1,.1),(0,.18)],PE,8,VERT)
    bx(B,SOL,-.1,.1,-1.35,1.35,.12,2.62,PE,"xXyYzZ",VERT,True)
    for s in(-1,1): r=R((s*.1,0,0),(0,s,0),(0,0,1));[sn(B,r,'p%d'%((g*2+j*3+(s>0))%6),-.67+1.34*j,1.4,1.24,1.78,.015) for j in(0,1)];sn(B,r,'horloge',0,2.62,.5,None,.03) if 0 else None
def bagages(B,g=0):
    """a platform truck and its luggage"""
    bx(B,SOL,-1.5,1.5,-.62,.62,.38,.48,W_,"xXyYzZ",0,True);[B.tube([(x,s*.5,.2),(x,s*.62,.2)],.2,PE,12,NOIR,True) for x in(-1.,1.) for s in(-1,1)];B.tube([(-1.5,-.5,.48),(-1.62,-.5,1.35),(-1.62,.5,1.35),(-1.5,.5,.48)],.025,PE,6,GRIS);k=random.Random(5+g);z=.48;C_=[(BRUN,1),(BORDEAUX,1),(BLEU,1),(OCRE,1),(VERT,1),(JPALE,0),(ROSE,0)];k.shuffle(C_)
    for i,(x,y,z,l,w,h) in enumerate(((-1.,-.25,.48,.8,.5,.55),(-.95,.32,.48,.75,.36,.7),(-.1,0,.48,.75,.8,.62),(.75,-.2,.48,.7,.6,.42),(.8,.36,.48,.8,.3,.6),(-.5,0,1.1,1.0,.55,.32),(.72,-.2,.9,.62,.5,.38))): bx(B,sols(x,y,z,k.uniform(-7,7)),-l/2,l/2,-w/2,w/2,0,h,PE,"xXyYZ",C_[i][0],i<5);B.pres and [bx(B,sols(x,y,z),u-.03,u+.03,-w/2-.012,w/2+.012,0,h+.012,PE,"yYZ",SOMBRE) for u in(-l*.28,l*.28)]
def chateau(B):
    """the water tower of the engines"""
    n=12 if B.pres else 8
    for i in range(6): a=math.pi/3*i;x,y=2.1*math.cos(a),2.1*math.sin(a);B.tube([(x*1.1,y*1.1,-.4),(x,y,6.8)],.13,PE,8,VERT);B.bloc(SOL,x*1.05-.15,x*1.05+.15,y*1.05-.15,y*1.05+.15,-.3,6.8,"xXyY");b_=a+math.pi/3;X,Y=2.1*math.cos(b_),2.1*math.sin(b_);B.loin or [B.tube([(x*1.06,y*1.06,2.6+j*3.4 if 0 else (.6,3.7)[j]),(X*1.03,Y*1.03,(3.4,6.5)[j])],.035,PE,5,GRIS) for j in(0,1)]
    B.tour((0,0,6.8),[(2.45,0),(2.6,.12),(2.6,3.3),(2.75,3.35),(1.4,4.15),(.25,4.55),(.25,4.9),(0,4.95)],W_,24 if B.pres else 12,0);B.tour((0,0,6.78),[(0,0),(2.45,.02)],PE,16,SOMBRE);[B.tour((0,0,h),[(2.64,0),(2.64,.12)],PE,24 if B.pres else 12,SOMBRE) for h in(7.3,8.3,9.3)] if not B.loin else None;B.bloc(SOL,-2.3,2.3,-2.3,2.3,6.8,10.4);bx(B,SOL,-1.1,1.1,-1.1,1.1,-.3,2.5,MQ,"xXyYZ",0,True);B.tube([(0,0,2.5),(0,0,6.8)],.22,PE,10,VERT);B.tube([(0,1.1,2.2),(0,2.6,2.6),(0,3.2,2.5),(0,3.25,1.9)],.13,PE,10,VERT);r=R((0,-1.1,0),(1,0,0),(0,0,1));plaque(B,r,'rotonde',0,1.9,1.6,VERT)
def taxi(B,c=CREME,L=4.5):
    w=.92;S1=[(-w,.28),(w,.28),(w+.02,.6),(w-.02,.98),(-w+.02,.98),(-w-.02,.6)];B.profil((-L/2,0,0),(L/2,0,0),(0,0,1),S1,PE,c,True);bx(B,SOL,-L/2-.06,L/2+.06,-w+.05,w-.05,.3,.52,PE,"xXyYzZ",GRIS)
    X=[(-1.75,.98),(-1.3,1.5),(.55,1.5),(1.25,.98)];hw=.78
    for s in(-1,1): Q=[(x,s*(w-.03 if z<1. else hw),z) for x,z in X];quad(B,Q,(0,s,.3),VE);B.loin or [B.barre(Q[i],Q[i+1],(0,s,0),.05,.06,PE,c) for i in range(3)];B.loin or B.barre((-.35,s*(w-.03),.98),(-.4,s*hw,1.5),(0,s,0),.05,.07,PE,c)
    quad(B,[(X[3][0],-w+.05,.98),(X[3][0],w-.05,.98),(X[2][0],hw,1.5),(X[2][0],-hw,1.5)],(.6,0,.7),VE);quad(B,[(X[0][0],-w+.05,.98),(X[0][0],w-.05,.98),(X[1][0],hw,1.5),(X[1][0],-hw,1.5)],(-.6,0,.7),VE);bx(B,SOL,-1.32,.57,-hw-.02,hw+.02,1.48,1.56,PE,"xXyYzZ",c);bx(B,SOL,-1.5,1.1,-w+.1,w-.1,.95,1.0,PE,"Z",SOMBRE);B.pres and [bx(B,SOL,x-.12,x+.12,y-.25,y+.25,.98,1.38,'ind_toile',"xXyYZ",BRUN) for x in(-1.,.1) for y in(-.4,.4)]
    for x in(-1.42,1.38):
        for s in(-1,1): B.tube([(x,s*.72,.33),(x,s*.95,.33)],.33,PE,14 if B.pres else 8,NOIR,True);B.pres and B.tube([(x,s*.95,.33),(x,s*.965,.33)],.19,PE,10,GRIS,True)
    if not B.loin:
        bx(B,SOL,-.6,-.2,-.35,.35,1.56,1.76,PE,"xXyYZ",JAUNE);[sn(B,R((-.4+s*.2,0,1.66),(0,s,0),(0,0,1)),'taxi',0,0,.66,.17,.008) for s in(-1,1)];[bx(B,SOL,-L/2+.1,L/2-.1,s*.945-.004,s*.945+.004,.7,.8,PE,"yY",SOMBRE) for s in(-1,1)];[B.tube([(s*(L/2-.02),e*.62,.72),(s*(L/2+.04),e*.62,.72)],.11,PE,10,BL_ if s>0 else ROUGE,True) for s in(-1,1) for e in(-1,1)]
    B.bloc(SOL,-L/2,L/2,-w,w,0,.98);B.bloc(SOL,-1.4,.7,-hw,hw,.98,1.55)
def signal(B):
    B.tube([(0,0,-.3),(0,0,4.6)],.07,PE,8,GRIS);bx(B,SOL,-.12,.12,-.28,.28,3.5,4.6,PE,"xXyYzZ",NOIR,True);B.bloc(SOL,-.08,.08,-.08,.08,0,3.5,"xXyY");B.loin or [B.tube([(.12,0,z),(.16,0,z)],.1,PE,10,c,True) for z,c in((4.35,VERT),(4.05,JAUNE),(3.75,ROUGE))];bx(B,SOL,-.25,.25,-.25,.25,-.3,.15,BB,"xXyYZ");B.pres and [B.tube([(-.08,-.2,z),(-.08,.2,z)],.015,PE,4,GRIS) for z in np.arange(.6,3.4,.35)]
def lampe_q(B):
    B.tour((0,0,0),[(.16,0),(.16,.25),(.08,.4),(.06,3.6)],PE,10,VERT);B.bloc(SOL,-.09,.09,-.09,.09,0,3.6,"xXyY")
    for s in(-1,1): B.loin or B.tube([(0,0,3.5),(0,s*.5,3.75),(0,s*1.,3.6)],.03,PE,6,VERT);B.tour((0,s*1.,3.25),[(0,0),(.17,.1),(.2,.25),(.1,.38),(0,.4)],PE,10,BL_);B.lampes.append((0,s*1.,3.2,(1.7,1.5,1.1),7.,False))
def traverses(B):
    """a stack of old sleepers"""
    k=random.Random(2)
    for j in range(6):
        for i in range(6): o=(i-2.5)*.42+k.uniform(-.04,.04);z=.02+j*.23;bx(B,SOL,-1.3,1.3,o-.12,o+.12,z,z+.2,W_,"xXyYZz",0,False,'x') if j%2==0 else bx(B,SOL,(i-2.5)*.42-.12+k.uniform(-.04,.04),(i-2.5)*.42+.12,-1.3,1.3,z,z+.2,W_,"xXyYZz",0,False,'y')
    B.bloc(SOL,-1.3,1.3,-1.3,1.3,0,1.4)
def banc_q(B):
    [bx(B,SOL,-1.2,1.2,s*.16+j*.12*s-.05,s*.16+j*.12*s+.05,.43,.47,W_,"xXyYZ",0,False,'x') for s in(-1,1) for j in(0,1,2)];[bx(B,SOL,-1.2,1.2,-.03,.03,.55+j*.17,.67+j*.17,W_,"xXyYzZ",0,False,'x') for j in(0,1)];[(bx(B,SOL,x-.03,x+.03,-.42,.42,.37,.43,PE,"xXyYz",VERT),bx(B,SOL,x-.03,x+.03,-.05,.05,0,.9,PE,"xXyYZ",VERT)) for x in(-1.,1.)];B.bloc(SOL,-1.2,1.2,-.44,.44,0,.47);B.bloc(SOL,-1.2,1.2,-.05,.05,.47,.9)
def ecran(B,g=0,L=5.):
    H=2.6 if g==0 else 2.9;M_=MQ if g==0 else BLC_;bx(B,SOL,-L/2,L/2,-.16,.16,-.6,H,M_,"xXyY",0,True);bx(B,SOL,-L/2-.08,L/2+.08,-.24,.24,H,H+.12,BB,"xXyYzZ",0,True)
    for x in((-L/2+.2,0,L/2-.2) if not B.loin else ()): bx(B,SOL,x-.2,x+.2,-.27,.27,-.6,H,M_ if g==0 else MQ,"xXyY")
    bx(B,SOL,-L/2,L/2,-.2,.2,-.6,.3,BB,"xXyYZ")
    for s in(-1,1): r=R((0,s*.17,0),(-s,0,0),(0,0,1));[plaque(B,r,k,x,1.45,1.05,VERT if g==0 else BLEU,.0,.05) for k,x in((('p%d'%((1+s)//2+g*2),-L*.24),('p%d'%(3+(1+s)//2-g),L*.24)))]
def guerite(B):
    X,Y,H=1.25,1.7,2.5;P=[(-X,-Y),(X,-Y),(X,Y),(-X,Y)];dalle_poly(B,P,.12,.7,(),DL,BB,2.4)
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        L=math.dist(p,q);O=[(L/2-.6,L/2+.6,.12,2.25)] if i==1 else [(L/2-.5,L/2+.5,1.1,2.1)];r=mur6(B,p,q,.12,H,.18,MQ,CR['blanc'],trous=O);i!=1 and fen(B,r,O[0],VERT,i==3,.18,i,None,1);B.boite(r,0,L,-.6,.12,0,.05,BB,"yYZ");B.boite(r,-.05,L+.05,H-.18,H,0,.06,BLC_,"xXyYzZ")
    for s in(-1,1): feuille(B,[(s*(X+.35),-Y-.3,H-.02),(s*(X+.35),Y+.3,H-.02),(0,Y+.3,H+.75),(0,-Y-.3,H+.75)],(s*.5,0,1),PE,VERT)
    for s in(-1,1): quad(B,[(-X,s*Y,H),(X,s*Y,H),(0,s*Y,H+.72)],(0,s,0),W_,bute=True)
    B.pres and (bureau(B,-.55,-.9,.12,90,VERT),plaque(B,R((X+.02,0,2.42),(0,1,0),(0,0,1)),'chef',0,0,1.3,VERT,0,.04));B.bloc(SOL,-X-.3,X+.3,-Y-.3,Y+.3,H,H+.2)
BLC_=CR['blanc']
T1_=(-5.8,.8,-1.1,1.1);T4_=(-5.8,.8,-2.05,.15)
KG=dict(gm_ecran=ecran,gm_ecran2=lambda B:ecran(B,1),gm_guerite=guerite,gm_voie=voie,gm_buttoir=buttoir,gm_quai=quai,gm_quai2=lambda B:quai(B,None,1),gm_quai_esc=lambda B:quai(B,T1_),gm_quai_esc4=lambda B:quai(B,T4_),gm_rampe=rampe_q,gm_auto=lambda B:voiture(B,'bleu',1,1),gm_voiture=lambda B:voiture(B,'vert',0,0),gm_voiture2=lambda B:voiture(B,'bleu',0,2),gm_couvert=lambda B:couvert(B,g=0),gm_couvert2=lambda B:couvert(B,g=1),gm_citerne=citerne,gm_plat=plat,gm_plat2=lambda B:plat(B,1),gm_tomb=tombereau,gm_loco=loco,gm_plaque=plaque_t,gm_kiosque=kiosque,gm_salle=salle_q,gm_pub=pub,gm_pub2=lambda B:pub(B,1),gm_bagages=bagages,gm_chateau=chateau,gm_taxi=taxi,gm_taxi2=lambda B:taxi(B,VTENDRE),gm_signal=signal,gm_lampe=lampe_q,gm_traverses=traverses,gm_banc=banc_q)
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv;N=[a for a in sys.argv[1:] if a in KG] or list(KG)
    for n in N:
        try: fab(P,n,KG[n],5 if v else 14)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-900:],flush=True)
    ecrit(P,'gm_kit' if len(N)==len(KG) else 'gm_essai');print('ECRIT',len(P.assets))
