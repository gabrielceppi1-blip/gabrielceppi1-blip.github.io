"""meubles_ml.py : cloisons, escaliers, portes et le reste des meubles du manoir (suite de lib_ml.py)"""
from lib_ml import *
import plan_ml as PM,lib_ml as _L
rc=PM.rc;BATT={}
def batt(n,x,y,z,a): BATT.setdefault(n,[]).append(dict(x=round(float(x),3),y=round(float(y),3),z=z,a=round(a,2),w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[round(float(x+.5*C_(rd(a))),3),round(float(y+.5*S__(rd(a))),3)],v='s'))
def cl(B,p,q,z0,z1,T,ma,mb,lam=AJ,ep=.2,nu=''):
    """an inner wall papered on both sides, its doorways (middle, width, height) framed in wood"""
    L=math.dist(p,q);O=sorted((c-w/2,c+w/2,z0,z0+h) for c,w,h in T);r=_L.RANGS(B,(),lambda:mur6(B,p,q,z0,z1,ep,ma,mb,trous=O),(z0+1.02,z0+2.7,z1-.36) if z1-z0>3.3 else (z0+1.02,z1-.36))
    if not B.pres: return r
    for a,b_,_,h in O: [B.boite(r,*u,-ep-.04,.04,AJC,"xXyYzZ") for u in((a-.02,a+.1,z0,h),(b_-.1,b_+.02,z0,h),(a-.12,b_+.12,h-.02,h+.12))]
    x=0.
    for a,b_ in [(o[0],o[1]) for o in O]+[(L,L)]:
        if a-x>.3: [B.boite(r,x+.02,a-.02,z0,z0+.85,*d,lam,"xXY"+f,fil='y') for d,f in(((0,.03),"Z"),((-ep-.03,-ep),"z")) if f not in nu]
        x=b_
    [B.boite(r,0,L,z1-.16,z1,*d,PF,"y"+f) for d,f in(((0,.12),"Z"),((-ep-.12,-ep),"z")) if ma!=VI];return r
def esc(B,p0,d,L,H,w,m,mc,cotes=(),t=SOMBRE):
    """a flight with an iron rail on its open sides (cotes: 1 = left going up, -1 = right)"""
    marches(B,p0,d,L,H,w,m,mc,plein=False);d=N3(V3(d[0],d[1],0));g=V3(-d[1],d[0],0);o=V3(*p0)
    for s in cotes: a=o+g*s*(w/2-.03);grille_f(B,a+d*.12+V3(0,0,H*.12/L+.02),a+d*L+V3(0,0,H),.95,t)
def volees(B,T,zk,h,murs,w=1.45,m=TP,pieds=False):
    """two flights and their landing in the opening T; murs: a wall at (x0, x1, y1). The landing goes into the walls, every open side has its rail"""
    x0,x1,y0,ym,yn=T[0]+.78,T[1]-.78,T[2],T[2]+3.3,T[3];zm=zk+h/2;gx0,gx1,gy=x0-w/2-(.16 if murs[0] else 0),x1+w/2+(.16 if murs[1] else 0),yn+(.1 if murs[2] else 0)
    marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);dalle_poly(B,rc(gx0,gx1,ym,gy),zm,.2,(),m,PLA if m==TP else m,2.);marches(B,(x1,ym,zm),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2)
    a,c=x0+w/2-.03,x1-w/2+.03;grille_f(B,(a,y0+.1,zk+.05),(a,ym+.03,zm),.95);grille_f(B,(c,ym+.03,zm),(c,y0,zk+h),.95);B.pres and B.barre((a,ym+.03,zm+.95),(c,ym+.03,zm+.95),(0,0,1),.045,.035,PE,SOMBRE)
    if not murs[0]: e=x0-w/2+.03;grille_f(B,(e,y0+.1,zk+.05),(e,ym,zm),.95);grille_f(B,(e,ym,zm),(e,yn-.03,zm),.95)
    if not murs[1]: e=x1+w/2-.03;grille_f(B,(e,ym,zm),(e,y0,zk+h),.95);grille_f(B,(e,ym,zm),(e,yn-.03,zm),.95)
    if not murs[2]: grille_f(B,(x0-w/2+.03,yn-.03,zm),(x1+w/2-.03,yn-.03,zm),.95)
    if pieds: [(B.boite(SOL,x-.08,x+.08,y-.08,y+.08,zk,zm-.18,m,"xXyY",fil='z'),B.bloc(SOL,x-.08,x+.08,y-.08,y+.08,zk,zm-.18,"xXyY")) for x in(x0-w/2+.1,x1+w/2-.1) for y in(ym+.12,yn-.12)]
def pan_(B,P,n,ep=.2,m=PLA,m2=None):
    """a full wall of any convex outline, ep thick: P its face on the side of n"""
    n=N3(V3(*n));quad(B,list(P),n,m,bute=True);quad(B,[tuple(V3(*k)-n*ep) for k in P[::-1]],-n,m2 or m,bute=True)
def cadre_x(B,x,y0,y1,z0,z1,h=2.42):
    """framed entry of a closed stair, across y at x: post, lintel, wall above"""
    y0,y1=sorted((y0,y1));B.boite(SOL,x-.1,x+.1,y0,y1,z0+h+.1,z1,PLA,"xXyYz");B.bloc(SOL,x-.1,x+.1,y0,y1,z0+h,z1,"xXyYz")
    B.loin or [B.boite(SOL,x-.13,x+.13,*u,AJ,"xXyYzZ") for u in((y0-.03,y0+.07,z0,z0+h),(y1-.07,y1+.03,z0,z0+h),(y0-.03,y1+.03,z0+h,z0+h+.12))]
def flanc(B,x0,x1,y,yb,z0,z1,m=PLA,lam=AJ):
    """closes a straight stair that climbs from x1 to x0 against the wall yb: full side wall at y, full end wall at x0, framed entry at x1"""
    cl(B,(x1+.4,y),(x0-.2,y),z0,z1,[],m,m,lam,nu='Z');cl(B,(x0,y-.2),(x0,yb),z0,z1,[],m,m,lam,nu='Z');cadre_x(B,x1+.3,y,yb,z0,z1)
def cage(B,s,z0,z1,cote=False,cave=False,m=PLA):
    """closed stair well of the manor, against the outer walls: full side wall, front wall, one framed opening (cote: in the side wall)"""
    xs=s*20.4;yb=7.42 if cave else 7.56;m=VI if cave else m;nu='zZ' if cave else 'Z';yf=1.3;oc=[(2.0-1.1,1.2,2.3)] if cote else []
    if s>0: cl(B,(xs,1.1),(xs,yb),z0,z1,oc,m,m,nu=nu)
    else: cl(B,(xs,yb),(xs,1.1),z0,z1,[(yb-1.1-a,w,h) for a,w,h in oc],m,m,nu=nu)
    if not cote: xo=23.42 if cave else 23.56;p,q=((xo,yf),(20.2,yf)) if s>0 else ((-20.2,yf),(-xo,yf));cl(B,p,q,z0,z1,[((xo-21.3) if s>0 else 1.1,1.2,2.3)],m,m,nu='zZ' if cave else '')
    B.lampes.append((s*21.9,2.2,z0+2.7,(1.5,1.35,1.),7.,False))
def cage_comble(B,s,z0,z3):
    """the same well under the slope of the roof"""
    H=z3-z0;zt=z3-.3;xs=s*20.4;k=1.3*(H-.3)/H;P=[(1.1,z0),(7.8,z0),(8-k-.14,zt),(1.1,zt)];pan_(B,[(xs,*q) for q in P],(s,0,0))
    cl(B,*(((22.7,1.3),(20.2,1.3)) if s>0 else ((-20.2,1.3),(-22.7,1.3))),z0,zt,[(1.25,1.2,2.3)],PLA,PLA,nu='zZ');pan_(B,[(s*x,1.3,z) for x,z in((22.7,z0),(23.8,z0),(24-k-.12,zt),(22.7,zt))],(0,1,0))
    B.lampes.append((s*21.7,2.2,z0+2.4,(1.5,1.35,1.),7.,False))
def bati(B,r,c,z,L=1.02):
    """the fixed frame round a door leaf (hinge at c-.5): jambs, transom above the leaf, so that the leaf fills its frame"""
    B.loin or [B.boite(r,*u,-.26,.05,AJ,"xXyYzZ") for u in((c-.62,c-.505,z,z+2.36),(c+.505,c+.62,z,z+2.36),(c-.62,c+.62,z+2.12,z+2.4))]
def soleil_sol(B,x,y,z,R0=1.7):
    """the gilded sun set in the marble floor"""
    if B.loin: return
    n=24;quad(B,[(x+R0*.42*C_(2*math.pi*i/n),y+R0*.42*S__(2*math.pi*i/n),z) for i in range(n)],(0,0,1),PE,OCRE)
    for i in range(12): a=i*math.pi/6;f=lambda q,g:(x+q*C_(a+g),y+q*S__(a+g),z);quad(B,[f(R0*.48,-.17),f(R0*(1. if i%2 else .8),0),f(R0*.48,.17)],(0,0,1),PE,OCRE)
def perron(B,x,y,d,w,h=1.,l=1.7,z=0.): marches(B,(x-d[0]*l,y-d[1]*l,z),d,l,h-z,w,TP,TP,plein=True,z0=-.6)
def toit4(B,x0,x1,y0,y1,z,h,d=.3,m=SL):
    """a low hipped roof"""
    A=[(x0-d,y0-d),(x1+d,y0-d),(x1+d,y1+d),(x0-d,y1+d)];w=(x1-x0)/2+d;xm=(x0+x1)/2;R0,R1=(xm,y0-d+w,z+h),(xm,y1+d-w,z+h);Q=lambda i:(*A[i],z)
    for P,n in(((Q(0),Q(1),R0),(0,-1,1)),((Q(1),Q(2),R1,R0),(1,0,1)),((Q(2),Q(3),R1),(0,1,1)),((Q(3),Q(0),R0,R1),(-1,0,1))): quad(B,list(P),n,m,bute=True)
    quad(B,[Q(3),Q(2),Q(1),Q(0)],(0,0,-1),PLA)
def bureau2(B,x,y,z,a):
    """a writing desk with drawers, lamp, papers, its chair"""
    r=sols(x,y,z,a);B.bloc(r,-.8,.8,-.4,.4,0,.78,"xXyYZ");B.boite(r,-.82,.82,-.42,.42,.74,.79,AJ,"xXyYzZ",fil='x');[B.boite(r,*u,-.36,.36,0,.74,AJ,"xXyY",fil='z') for u in((-.78,-.36),(.36,.78))]
    if B.pres: [(B.boite(r,u,u+.34,-.375,-.36,h,h+.18,AJ,"xXyYzZ",fil='x'),B.boite(r,u+.12,u+.22,-.39,-.375,h+.08,h+.1,PE,"xXyzZ",OCRE)) for u in(-.74,.4) for h in(.12,.33,.54)];[B.boite(sols(*r.p(u,v,.79),a+g),-.11,.11,-.15,.15,0,.004,PE,"Z",BL_) for u,v,g in((-.1,-.1,8),(.12,-.05,-20),(-.45,.1,40))];B.tour(r.p(.55,.15,.79),[(.08,0),(.02,.03),(.02,.3)],PE,8,OCRE);B.tour(r.p(.55,.15,1.06),[(.16,0),(.08,.2)],TO,10,VTENDRE);B.lampes.append((*r.p(.55,0,1.2),(1.1,.9,.55),4.5,False));chaise2(B,*r.p(0,-.72,0)[:2],z,a+176,VERT)
def cheval(B,x,y,z,a):
    """a rocking horse"""
    if not B.pres: return
    r=sols(x,y,z,a);[cous(B,r,*u,PE,CREME,3,3.) for u in((-.4,.4,-.13,.13,.45,.75),(.34,.56,-.09,.09,.65,1.05),(.46,.78,-.08,.08,.92,1.1))];cous(B,r,-.18,.12,-.15,.15,.7,.8,TO,ROUGE,3,3.);[B.tube([r.p(u,v,.5),r.p(u*1.35,v*1.6,.08)],.028,PE,5,CREME) for u in(-.3,.3) for v in(-.1,.1)];[B.tube([r.p(-.7,v,.2),r.p(-.35,v,.05),r.p(.35,v,.05),r.p(.7,v,.2)],.025,PE,5,ROUGE) for v in(-.16,.16)]
def tas(B,x,y,z,a,k=0):
    """old things of the attic, never twice the same heap"""
    if k%4==0: malle(B,x,y,z,a,k);k%8 and malle(B,x+.05,y,z+.54,a+14,k+1)
    elif k%4==1: drap(B,x,y,z,a,1.4+.2*(k%3),1.+.1*(k%2))
    elif k%4==2: malle(B,x,y,z,a,1);chaise2(B,*sols(x,y,z,a).p(.9,.1,0)[:2],z,a+50,VERT)
    else: commode2(B,x,y,z,a,ROUGE,1.1,0);malle(B,*sols(x,y,z,a).p(0,-.75,0)[:2],z,a+6,k)
def fauteuil_j(B,x,y,z,a):
    """an iron garden chair"""
    if B.pres: r=sols(x,y,z,a);[B.tube([r.p(u,v,0),r.p(u,v,.44)],.014,PE,5,BL_) for u in(-.2,.2) for v in(-.2,.2)];rev(B,r.p(0,0,.44),[(.25,0),(.26,.02),(0,.03)],PE,12,BL_);B.tube([r.p(-.22,.2,.44),r.p(-.2,.3,.85),r.p(0,.33,.98),r.p(.2,.3,.85),r.p(.22,.2,.44)],.014,PE,5,BL_);[B.tube([r.p(u,.2,.46),r.p(u*.9,.31,.9)],.008,PE,4,BL_) for u in(-.1,0,.1)]
def casier_vin(B,x,y,z,a):
    r=sols(x,y,z,a);B.bloc(r,-.7,.7,-.2,.2,0,1.8,"xXyYZ");B.boite(r,-.7,.7,-.2,.2,0,1.8,W_,"xXYZ");B.boite(r,-.7,.7,.0,.02,0,1.8,W_,"y")
    if B.pres: [B.boite(r,-.7,.7,-.2,0,h,h+.03,W_,"yzZ") for h in np.linspace(.05,1.77,7)];[B.tour(r.p(-.58+.165*i,-.1,.09+.287*j),[(.045,0),(.045,.14),(.015,.19),(.015,.23)],PE,6,(VERT,BORDEAUX,SOMBRE)[(i*3+j)%3]) for i in range(8) for j in range(6) if (i*5+j*7)%6]
def vase_j(B,x,y,z,g=0,h=.5):
    """a stone urn on its foot, a clipped bush in it"""
    if not B.loin: rev(B,(x,y,z),[(.3,0),(.3,.08),(.16,.16),(.18,h*.6),(.4,h),(.42,h+.07),(0,h+.05)],PS,10);V_.touffe(B,x,y,z+h+.03,.36,.36,.7,g)
    B.bloc(SOL,x-.32,x+.32,y-.32,y+.32,z,z+h+.4,"xXyYZ")
def image(B,x,y,a,z,k,w): r=sols(x,y,0,a);B.pres and si(B,R(r.p(0,0,0),r.x,r.z),k,0,z,w,.03)
ORIG=dict(casier_vin=casier_vin,cheval=cheval)
from vrais_mb import *      # les vrais meubles remplacent les notres
