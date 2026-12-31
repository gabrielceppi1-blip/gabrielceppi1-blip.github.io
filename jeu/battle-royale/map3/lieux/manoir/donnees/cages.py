D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def ouvre(f): return open(D+f,encoding='utf8').read()
def met(f,s): open(D+f,'w',encoding='utf8').write(s)
def R(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]);return s.replace(a,b)
m=ouvre('meubles_ml.py')
m=R(m,"if f!=nu]","if f not in nu]") if "if f!=nu]" in m else m
i=m.index("def bati(")
m=m[:i]+'''def pan_(B,P,n,ep=.2,m=PLA,m2=None):
    """a full wall of any convex outline, ep thick: P its face on the side of n"""
    n=N3(V3(*n));quad(B,list(P),n,m,bute=True);quad(B,[tuple(V3(*k)-n*ep) for k in P[::-1]],-n,m2 or m,bute=True)
def cadre_x(B,x,y0,y1,z0,z1,h=2.32):
    """framed entry of a closed stair, across y at x: post, lintel, wall above"""
    y0,y1=sorted((y0,y1));B.boite(SOL,x-.1,x+.1,y0,y1,z0+h+.1,z1,PLA,"xXyYz");B.bloc(SOL,x-.1,x+.1,y0,y1,z0+h,z1,"xXyYz")
    B.loin or [B.boite(SOL,x-.13,x+.13,*u,AJ,"xXyYzZ") for u in((y0-.03,y0+.07,z0,z0+h),(y1-.07,y1+.03,z0,z0+h),(y0-.03,y1+.03,z0+h,z0+h+.12))]
def flanc(B,x0,x1,y,yb,z0,z1,m=PLA,lam=AJ):
    """closes a straight stair that climbs from x1 to x0 against the wall yb: full side wall at y, full end wall at x0, framed entry at x1"""
    cl(B,(x1+.1,y),(x0-.2,y),z0,z1,[],m,m,lam,nu='Z');cl(B,(x0,y-.2),(x0,yb),z0,z1,[],m,m,lam,nu='Z');cadre_x(B,x1+.02,y,yb,z0,z1)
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
'''+m[i:]
met('meubles_ml.py',m)
n=ouvre('manoir_ml.py')
i=n.index("    [volees(B,T,zk,h,mu,1.45");j=n.index("    # la cave",i)
n=n[:i]+'''    [volees(B,T,zk,h,(1,1,1),w,m_) for T,zk,h,w,m_ in((TA,Z0,Z1-Z0,1.53,PS),(TA,Z1,Z2-Z1,1.53,PS),(TB,ZC,Z0-ZC,1.53,PS),(TB,Z0,Z1-Z0,1.53,PS),(TB,Z1,Z2-Z1,1.53,PS),(TR,Z2,Z3-Z2,1.55,W_))]
    # cages fermees : murs pleins, une ouverture encadree par etage
    [cage(B,*q) for q in((-1,Z0,zb),(-1,Z1,ze),(1,ZC,Z0-.35,False,True),(1,Z0,zb,True),(1,Z1,ze))];[cage_comble(B,s,Z2,Z3) for s in(-1,1)];[grille_f(B,(T[0],T[2]-.03,Z2),(T[0]+1.5,T[2]-.03,Z2),1.) for T in(TA,TB)]
    x0,x1,y0,y1=TR;zz=Z3-.3;cl(B,(x0,-3.),(x0,y1),Z2,zz,[],PLA,PLA,nu='Z');cl(B,(x1,y1),(x1,-3.),Z2,zz,[],PLA,PLA,nu='Z');cl(B,(x0-.2,y1),(x1+.2,y1),Z2,zz,[],PLA,PLA,nu='Z');cl(B,(x1+.2,-3.),(x0-.2,-3.),Z2,zz,[(1.8,1.3,2.3)],PLA,PLA)
'''+n[j:]
n=R(n,"cl(B,(23.55,2.2),(16,2.2),Z0,zb,","cl(B,(23.55,1.3),(16,1.3),Z0,zb,")
n=R(n,"trous=[(.5,3.2,Z0,Z0+3.4),(4.3,7.,Z0,Z0+3.4)]","trous=[(.5,3.2,Z0,Z0+3.4),(3.95,6.55,Z0,Z0+3.4)]");n=R(n,"in((.5,3.2),(4.3,7.))]","in((.5,3.2),(3.95,6.55))]")
n=R(n,"cl(B,(16.2,2.4),(16.2,5.55),Z0,zb,[(1.6,1.4,2.3)]","cl(B,(16.2,2.2),(16.2,5.55),Z0,zb,[(1.8,1.4,2.3)]")
n=R(n,"[(2.5,'A'),(5.6,'P'),(9.,'A'),(11.6,'a')],[(2.5,'F'),(5.6,'f'),(9.8,'F')]","[(2.5,'A'),(5.6,'P'),(8.7,'A'),(11.2,'a')],[(2.5,'F'),(5.6,'f'),(10.2,'F')]")
n=R(n,"canape2(B,22.9,.3,Z0,-90,ROUGE)","canape2(B,22.9,-.1,Z0,-90,ROUGE)");n=R(n,"(20.6,1.8,0),(21.8,1.7,0)","(20.6,.65,0),(21.8,.6,0)")
n=R(n,"(18.6,2.17,0,Z0+2.2,'q4',1.),(21.4,2.17,0,Z0+2.3,'tapis',2.2)","(19.4,1.07,0,Z0+2.2,'q4',1.),(21.6,1.07,0,Z0+2.3,'tapis',2.2)")
met('manoir_ml.py',n)
t=ouvre('toit_ml.py')
t=R(t,"((24,8),(16,8),(22.7,6.7),(17.3,6.7),[4.])","((24,8),(16,8),(22.7,6.7),(17.3,6.7),[2.3,5.7])");t=R(t,"((-16,8),(-24,8),(-17.3,6.7),(-22.7,6.7),[4.])","((-16,8),(-24,8),(-17.3,6.7),(-22.7,6.7),[2.3,5.7])")
t=R(t,"1.25,W_,W_,(-s,))","1.25,W_,W_)\n        xw=s*22.2;zz=Z3-.3;pan_(B,[(xw,-10.3,Z2),(xw,-4.4,Z2),(xw,-4.4,zz),(xw,-10.3,zz)],(s,0,0));pan_(B,[(s*22.,-10.1,Z2),(s*23.56,-10.1,Z2),(s*23.56,-10.1,zz),(s*22.,-10.1,zz)],(0,1,0));B.boite(SOL,*sorted((s*22.,s*23.56)),-4.5,-4.36,Z2+2.42,zz,PLA,'xXyYz');B.boite(SOL,*sorted((s*22.,s*23.56)),-4.53,-4.33,Z2+2.3,Z2+2.42,AJ,'xXyYzZ');B.boite(SOL,*sorted((s*21.97,s*22.23)),-4.53,-4.33,Z2,Z2+2.3,AJ,'xXyY')")
i=t.index(";xg=TC[0]") if ";xg=TC[0]" in t else None
print('xg sur la ligne :',t[t.index("xw=s*22.2"):][:900].count('xg='))
met('toit_ml.py',t)
a=ouvre('autres_ml.py')
a=R(a,"marches(B,(-4.2,3.1,z),(-1,0),7.2,H-z,1.2,PS,PS,plein=False)","marches(B,(-4.2,3.12,z),(-1,0),7.2,H-z,1.36,PS,PS,plein=True)")
a=R(a,"4.5,za-ZT,1.3,PS,VI,(1,))","4.5,za-ZT,1.3,PS,VI);cl(B,(-8.4,-2.55+.2),(-12.3,-2.55+.2),ZT,za-.3,[],VI,VI,nu='zZ');pan_(B,[(-9.,-3.9,ZT),(-9.,-2.4,ZT),(-9.,-2.4,za-.3),(-9.,-3.9,za-.3)],(1,0,0),.2,VI)")
a=R(a,"4.6,zb_-za,1.1,W_,W_,(1,))","4.6,zb_-za,1.1,W_,W_);flanc(B,-3.4,1.3,2.92,4.1,za,zb_-.28)")
a=R(a,"4.6,zg-za,1.1,W_,W_,(1,))","4.6,zg-za,1.1,W_,W_);flanc(B,-1.2,3.4,3.13,4.4,za,zg-.22)")
a=R(a,"3.7,zb_-za,1.05,W_,W_,(1,))","3.7,zb_-za,1.05,W_,W_);flanc(B,T[0],T[1],hy-1.52,hy-.35,za,zb_-.26)")
met('autres_ml.py',a)
