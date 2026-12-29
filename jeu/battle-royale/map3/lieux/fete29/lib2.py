"""lib2.py : outils de fete foraine au-dessus de lib_gf : profils etires, ampoules, toits de toile, chevaux, voitures de manege, cage d'escalier fermee"""
from lib_gf import *
import lib_gf,kit_vt
FA=lambda y,s=-1:R((0,y,0),(-s,0,0),(0,0,1))      # front at y, looking at s (-1 south, 1 north)
FX=lambda x,s=1:R((x,0,0),(0,s,0),(0,0,1))        # side at x, looking at s (1 east, -1 west)
def extr(B,r,P,x0,x1,m,t=0,caps=True,tc=None,bute=False):
    """a closed outline (y, z), turning left, drawn out along x"""
    for (y0,z0),(y1,z1) in zip(P,P[1:]+P[:1]):
        n=N3(r.y*(z1-z0)-r.z*(y1-y0));quad(B,[r.p(x0,y0,z0),r.p(x1,y0,z0),r.p(x1,y1,z1),r.p(x0,y1,z1)],n,m,t,bute=bute)
    if caps:
        cy,cz=sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P)
        for x,s in((x0,-1),(x1,1)): [quad(B,[r.p(x,cy,cz),r.p(x,*a),r.p(x,*b_)],r.x*s,m,t if tc is None else tc,bute=bute) for a,b_ in zip(P,P[1:]+P[:1])]
arr=lambda hw,z0,z1,c,n=3:[(-hw,z0),(hw,z0)]+[(hw-c+c*math.cos(1.5708*i/n),z1-c+c*math.sin(1.5708*i/n)) for i in range(n+1)]+[(-hw+c-c*math.sin(1.5708*i/n),z1-c+c*math.cos(1.5708*i/n)) for i in range(n+1)]
def amp(B,P,n,t=JPALE,e=.055):
    "unlit bulbs along a line"
    if B.pres:
        for a,b_ in zip(P,P[1:]): [B.tour(tuple(V3(*a)+(V3(*b_)-V3(*a))*(i+.5)/n),[(0,-e),(e,0),(0,e)],PE,5,t) for i in range(n)]
def cone(B,c,ra,rb,z0,z1,n,T=(ROUGE,BL_),m='ind_toile',val=.45,sag=0.,ov=None,bute=True):
    """a striped cloth cone from ra at z0 to rb at z1, scalloped edge; ov: (ax, ay) stretch"""
    ax,ay=ov or(1,1);k=3 if sag and B.pres else 1;n_=n if not B.loin else max(8,n//2);f=lambda i,q:V3(c[0]+ax*(ra+(rb-ra)*q)*math.cos(6.28319*i/n_),c[1]+ay*(ra+(rb-ra)*q)*math.sin(6.28319*i/n_),z0+(z1-z0)*q-sag*math.sin(math.pi*q))
    for i in range(n_):
        t=T[i%len(T)]
        for j in range(k):
            q0,q1=j/k,(j+1)/k;Q=[f(i,q0),f(i+1,q0),f(i+1,q1),f(i,q1)];Q=Q if rb>.01 or j<k-1 else Q[:3];N=N3(np.cross(Q[1]-Q[0],Q[2]-Q[0]));N=N if N[2]>0 else -N;quad(B,Q,N,m,t,bute=bute);quad(B,[p-N*.03 for p in Q],-N,m,BL_ if t!=BL_ else CREME)
        if val:
            a,b_=f(i,0),f(i+1,0);o=N3(V3((a+b_)[0]/2-c[0],(a+b_)[1]/2-c[1],0));z=V3(0,0,val);[quad(B,[a+o*.02*s,b_+o*.02*s,b_-z*.55+o*.02*s,(a+b_)/2-z+o*.02*s,a-z*.55+o*.02*s],o*s,m,T[(i+1)%len(T)]) for s in((1,-1) if B.pres else (1,))]
def boule(B,x,y,z,r_,t,n=10): B.tour((x,y,z-r_),[(0,0)]+[(r_*math.sin(math.pi*i/6),r_-r_*math.cos(math.pi*i/6)) for i in range(1,6)]+[(0,2*r_)],PE,n if B.pres else 6,t)
def fanion(B,x,y,z,t=JAUNE,h=1.1): B.tube([(x,y,z),(x,y,z+h)],.03,PE,5,GRIS);[quad(B,[(x+.02,y+s*.01,z+h),(x+.02,y+s*.01,z+h-.45),(x+.85,y+s*.01,z+h-.22)],(0,s,0),'ind_toile',t) for s in(-1,1)]
def cheval(B,x,y,z,a,t,t2=ROUGE,k=1.,mat_=True,H=3.2):
    """a carved horse at the gallop on its brass pole"""
    r=sols(x,y,z,a);p=lambda u,v,w:r.p(u*k,v*k,w*k);n=8 if B.pres else 5
    if B.loin: B.tube([p(-.5,0,1.1),p(.5,0,1.15)],.2*k,PE,5,t,True);return
    B.tube([p(-.58,0,1.06),p(-.5,0,1.12),p(-.1,0,1.1),p(.3,0,1.12),p(.52,0,1.2)],.215*k,PE,n,t,True)
    for q in(((.42,0,1.22),(.62,0,1.55),(.70,0,1.72)),): B.tube([p(*w) for w in q],.125*k,PE,n,t,True)
    B.barre(p(.62,0,1.78),p(1.02,0,1.52),(0,0,1),.17*k,.2*k,PE,t);[B.barre(p(.62,s*.06,1.86),p(.62,s*.07,1.99),(1,0,0),.05,.05,PE,t) for s in(-1,1)]
    for s,L_ in((1,((.45,1.0),(.78,.82),(.66,.5))),(-1,((.42,1.0),(.66,.68),(.92,.52))),(1,((-.5,1.),(-.72,.7),(-.95,.42))),(-1,((-.46,1.),(-.6,.62),(-.42,.34)))):
        B.tube([p(u,s*.13,w) for u,w in L_],.062*k,PE,6 if B.pres else 4,t,True);B.pres and B.barre(p(L_[2][0]-.05,s*.13,L_[2][1]-.02),p(L_[2][0]+.07,s*.13,L_[2][1]-.04),(0,0,1),.12*k,.09*k,PE,SOMBRE)
    B.barre(p(-.22,0,1.33),p(.18,0,1.33),(0,0,1),.40*k,.07*k,PE,t2);[bx(B,r,-.2*k,.16*k,s*.225*k-.012,s*.225*k+.012,.92*k,1.33*k,PE,"xXyYZz",JAUNE) for s in(-1,1)];B.barre(p(-.24,0,1.36),p(-.24,0,1.5),(1,0,0),.3*k,.06*k,PE,t2)
    if B.pres: [B.barre(p(.34+.09*i,0,1.40+.115*i),p(.26+.09*i,0,1.44+.115*i),(0,0,1),.06,.16*k,PE,JAUNE if t!=JAUNE else CREME) for i in range(4)];B.tube([p(-.74,0,1.14),p(-.95,0,1.05),p(-1.0,0,.72)],.06*k,PE,6,JAUNE if t!=JAUNE else CREME,True);[B.tour(tuple(p(.84,s*.09,1.68)),[(0,-.02),(.025,0),(0,.02)],PE,5,NOIR) for s in(-1,1)]
    mat_ and B.tube([r.p(0,0,0),r.p(0,0,H)],.035,PE,7,JAUNE);B.bloc(r,-.75*k,.9*k,-.22*k,.22*k,.5*k,1.75*k,"xXyYZz")
def auto_t(B,x,y,z,a,t):
    """a bumper car with its pole"""
    r=sols(x,y,z,a);n=14 if B.pres else 8;P=lambda q,h:[r.p(math.copysign(abs(math.cos(6.2832*i/n))**.7,math.cos(6.2832*i/n))*.98*q,math.copysign(abs(math.sin(6.2832*i/n))**.7,math.sin(6.2832*i/n))*.60*q,h) for i in range(n)]
    for q0,h0,q1,h1,c in((1.06,.10,1.06,.34,SOMBRE),(.95,.34,.90,.62,t),(.90,.62,.74,.70,t)):
        A,E_=P(q0,h0),P(q1,h1);[quad(B,[A[i],A[(i+1)%n],E_[(i+1)%n],E_[i]],N3((A[i]+A[(i+1)%n])/2-r.p(0,0,h0-.1)),PE,c) for i in range(n)]
    A=P(1.06,.34);quad(B,A,(0,0,1),PE,SOMBRE);A=P(.74,.70);[quad(B,[A[i],A[(i+1)%n],r.p(.1,0,.74)],(0,0,1),PE,t) for i in range(n)]
    bx(B,r,-.62,-.40,-.42,.42,.6,1.08,'ind_toile',"xXyYZ",BL_);bx(B,r,-.42,.05,-.42,.42,.70,.80,'ind_toile',"xXyYZ",BL_);B.tube([r.p(.36,0,.72),r.p(.26,0,.98)],.02,PE,5,GRIS);B.tube([r.p(.27,0,.97),r.p(.24,0,1.01)],.16,PE,10,NOIR,True);B.tube([r.p(-.78,0,.6),r.p(-.86,0,3.35)],.022,PE,5,GRIS);[B.tour(tuple(r.p(.92,s*.3,.48)),[(0,-.07),(.07,0),(0,.07)],PE,6,JPALE) for s in(-1,1)];B.bloc(r,-1.,1.,-.6,.6,0,.85,"xXyYZ")
def wagon(B,x,y,z,a,t,n=1,p=0.):
    """a coaster car: two benches, lap bars"""
    r=sols(x,y,z,a)
    if p: g=math.radians(p);r=R(tuple(r.o),tuple(r.x*math.cos(g)+r.z*math.sin(g)),tuple(r.y))
    for i in range(n):
        o=r.a(-i*2.75,0,0);extr(B,o,[(-.62,.15),(.62,.15),(.66,.55),(.60,.98),(-.60,.98),(-.66,.55)],-1.2,1.2,PE,t);bx(B,o,1.2,1.36,-.5,.5,.2,.8,PE,"xXyYzZ",JAUNE);[(bx(B,o,u-.5,u-.36,-.54,.54,.98,1.5,'ind_toile',"xXyYZ",SOMBRE),bx(B,o,u-.36,u+.1,-.54,.54,.98,1.04,'ind_toile',"xXyYZ",SOMBRE),B.tube([o.p(u+.22,-.5,1.0),o.p(u+.16,-.5,1.22),o.p(u+.16,.5,1.22),o.p(u+.22,.5,1.0)],.025,PE,5,GRIS)) for u in(-.5,.6)];[B.tube([o.p(u,s*.50,.12),o.p(u,s*.62,.12)],.13,PE,9,NOIR,True) for u in(-.8,.8) for s in(-1,1)];B.bloc(o,-1.2,1.3,-.62,.62,0,1.3,"xXyYZ")
        B.pres and [B.boite(R(tuple(o.p(0,s*.655,.6)),tuple(o.x*-s),tuple(o.z)),-.95,.95,-.05,.07,0,.012,PE,"Z",CREME) for s in(-1,1)]
def peluche(B,r,x,y,z,t,k=1.): p=lambda *q:tuple(r.p(x+q[0]*k,y+q[1]*k,z+q[2]*k));B.pres and (boule(B,*p(0,0,.16),.15*k,t,7),boule(B,*p(0,-.02,.38),.115*k,t,7),[boule(B,*p(s*.09,0,.49),.045*k,t,5) for s in(-1,1)])
def stand(B,L,P_,t1,t2,k,style,h=2.7):
    """a fairground stall: painted board walls, counter, striped roof, sign over the front, prizes; one goes in by the side of the counter"""
    y0,y1=-P_,P_;m=(BC,BT,BR_,BJ)[style%4];bx(B,SOL,-L,L,y1-.12,y1,-.3,h,m,"xXyYZ",0,True);[bx(B,SOL,x-.06,x+.06,y0+.5,y1,-.3,h,m,"xXyYZ",0,True) for x in(-L+.06,L-.06)];bx(B,SOL,-L,L,y0,y1,-.35,.06,W_,"xXyYZ",0,True)
    bx(B,SOL,-L+.12,L-1.25,y0+.32,y0+.8,.06,1.0,BC if m is not BC else BR_,"xXyY",0,False);bx(B,SOL,-L+.05,L-1.2,y0+.24,y0+.86,1.0,1.06,W_,"xXyYzZ");B.bloc(SOL,-L+.12,L-1.25,y0+.3,y0+.82,0,1.05,"xXyYZ");[bx(B,SOL,x-.05,x+.05,y0,y0+.1,.0,h,PE,"xXyY",BL_,True) for x in(-L+.05,L-.05)]
    n=max(6,round(2*L/.6));n=n if not B.loin else n//2
    for i in range(n):
        a,b_=-L-.15+(2*L+.3)*i/n,-L-.15+(2*L+.3)*(i+1)/n;t=(t1,t2)[i%2];Q=[V3(a,y0-.55,h-.05),V3(b_,y0-.55,h-.05),V3(b_,y1+.12,h+.42),V3(a,y1+.12,h+.42)];N=N3(V3(0,-.47,2*P_+.67));quad(B,Q,N,'ind_toile',t);quad(B,[p-N*.03 for p in Q],-N,'ind_toile',BL_);quad(B,[(a,y0-.57,h-.05),(b_,y0-.57,h-.05),(b_,y0-.57,h-.33),((a+b_)/2,y0-.57,h-.45),(a,y0-.57,h-.33)],(0,-1,0),'ind_toile',t)
    B.bute([(-L,y0-.55,h-.05),(L,y0-.55,h-.05),(L,y1,h+.42),(-L,y1,h+.42)]);[bx(B,SOL,x-.03,x+.03,y0+.5,y1,h-.02,h+.36,m,"xX") for x in(-L+.03,L-.03)];bx(B,SOL,-L,L,y1-.1,y1-.02,h-.02,h+.4,m,"yY")
    f=FA(y0-.35);w=min(2*L-.6,3.0);enseigne(B,f.a(0,0,0),k,0,h+.42,w,(JAUNE,ROUGE,JAUNE,VERT)[style%4]);amp(B,[(-L,y0-.6,h),(L,y0-.6,h)],round(2*L/.45));B.loin or [B.boite(FA(y0+.31),-L+.4+i*1.1,-L+1.2+i*1.1,.2,.85,0,.02,PE,"xXyYZ",(t1,JAUNE,CIELP)[i%3]) for i in range(int((2*L-1.6)/1.1))]
    for q in range(2): B.loin or ec(B,FA(y1+.005,1),'af%d'%((style*2+q)%6),(-1,1)[q]*L*.5,1.45,1.15,dz=.012)
    B.lampes.append((0,0,h-.3,(1.9,1.75,1.5),6.,False))
def cage2(B,cx,y0,Z,m1,m2,ym=2.7,yn=4.0,sommet=True,w=1.35,t=BLEU):
    """a closed stair well through every floor: three solid walls, one framed opening per floor, landing against the walls; a small house of the same walls on the roof"""
    xa,xb=cx-w-.22,cx+w+.22;a,b_,c,d=xa-.0,xb+.0,y0-1.35,y0+yn+.10;L=b_-a
    for k,z in enumerate(Z):
        last=k==len(Z)-1
        if last and not sommet: break
        zt=Z[k+1]-.24 if not last else z+2.6;q=(m1,m2)[k%2]
        for p0,p1,T in(((a,d),(a,c),[]),((b_,c),(b_,d),[]),((b_,d),(a,d),[]),((a,c),(b_,c),[(L/2-.75,L/2+.75,z,z+2.3)])): mur_m(B,p0,p1,z,zt,EN['blanc'],T,.16,k,q)
        if last: dalle_poly(B,rect(a-.25,b_+.25,c-.25,d+.25),zt+.16,.16,(),BB,EN['blanc']);continue
        volees(B,cx-w/2-.06,cx+w/2+.06,y0,y0+ym,y0+yn,z,Z[k+1]-z,w,BB);B.pres and B.lampes.append((cx,y0+.3,zt-.3,(2.6,2.4,2.),7.,False))
    return (a+.12,b_-.12,y0-.02,y0+yn+.05)
def nacelle(B,x=0,y=0,z=.35,a=0,t=ROUGE,treteau=True):
    """a gondola of the big wheel: round tub, bench, parasol"""
    n=14 if B.pres else 7;B.tour((x,y,z),[(0,0),(.72,.02),(1.0,.35),(1.04,.98),(1.10,1.0),(1.10,1.08),(1.0,1.08),(.95,.5),(0,.46)],PE,n,t);B.tour((x,y,z),[(1.045,.55),(1.06,.62),(1.06,.76),(1.045,.83)],PE,n,CREME);B.tube([(x,y,z+.4),(x,y,z+2.45)],.05,PE,6,BL_);B.tour((x,y,z+2.25),[(1.22,0),(1.24,.05),(.62,.36),(0,.52)],PE,n,CREME if t!=CREME else JAUNE);B.loin or [B.tube([(x+1.03*math.cos(q),y+1.03*math.sin(q),z+1.),(x+1.1*math.cos(q),y+1.1*math.sin(q),z+2.27)],.025,PE,4,BL_) for q in(.785,2.356,3.927,5.498)]
    B.bloc(SOL,x-.8,x+.8,y-.8,y+.8,z,z+1.08,"xXyYzZ");treteau and [bx(B,SOL,x-1.,x+1.,y+q-.09,y+q+.09,0,z+.04,W_,"xXyYZ") for q in(-.5,.5)]
