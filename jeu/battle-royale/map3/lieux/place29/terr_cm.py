"""terr_cm.py : les grandes marches (28+28+28), cascade, murs de terrasse, balustrades, dallages, ruelles en escalier, funiculaire, passages couverts, rempart : 3 modeles en repere du lieu. Et cm_kit : les objets.  py.sh terr_cm.py [kit|terr] [vite]"""
from bat_cm import *
F=PC.F;VL=PC.VL
def pente(B,p,q,w,h,m=TA_,bas=1.2):
    """a cheek wall that follows the slope"""
    r,L=repere(p[:2],q[:2]);a,b_=p[2],q[2]
    for s in(-1,1): Q=[r.p(0,max(a-bas,-.85),s*w/2),r.p(L,max(a-bas,-.85),s*w/2),r.p(L,b_+h,s*w/2),r.p(0,a+h,s*w/2)];quad(B,Q,np.array(r.z)*s,m,bute=True)
    c=w/2+.07;quad(B,[r.p(0,a+h,-c),r.p(0,a+h,c),r.p(L,b_+h,c),r.p(L,b_+h,-c)],(0,0,1),PI_,bute=True);[quad(B,[r.p(x,max(z-bas,-.85),-w/2),r.p(x,max(z-bas,-.85),w/2),r.p(x,z+h,w/2),r.p(x,z+h,-w/2)],np.array(r.x)*s,m,bute=True) for x,z,s in((0,a,-1),(L,b_,1))]
def bande(B,p,q,z,l=2.9,d0=0.):
    """paving behind a wall, over the step of the ground"""
    r,L=repere(p,q);B.bute([r.p(0,z,-d0),r.p(L,z,-d0),r.p(L,z,-l),r.p(0,z,-l)]);B.boite(r,0,L,z-.5,z,-l-.02,-l,PI_,"xXz");quad(B,[r.p(0,z-.5,-l),r.p(L,z-.5,-l),r.p(L,z,-l),r.p(0,z,-l)],-np.array(r.z),PI_)
def soutien(B,p,q,k,haut=1.4,bal=True,bas=1.):
    """retaining wall k with its balustrade"""
    r,L=repere(p,q)
    if L<.3: return
    z0,z1=HE_*k-bas,HE_*(k+1);n=max(1,round(L/6.));B.boite(r,0,L,z0,z1,-.5,0,TA_,"xXYZz");B.bloc(r,0,L,z0,z1,-.5,0);B.boite(r,0,L,z1-.22,z1,0,.10,PI_,"xXyYZ");B.loin or [B.boite(r,x-.35,x+.35,z0,z1-.22,0,.16,PI_,"xXYZ") for x in np.linspace(.35,L-.35,n+1)];bal and balustre(B,r.p(0,0,-.2)[:2],r.p(L,0,-.2)[:2],z1)
def cotes(f):
    """free parts of the three wall lines, in x of the wing"""
    o=[]
    for k in range(3):
        X=sorted([(b_['u'],n) for n,b_ in BAT.items() if b_['g'] in 'MGT' and b_['k']==k]);occ=[]
        for n,b_ in BAT.items():
            if b_['g'] in 'MGT' and b_['k']==k and (b_['a']>0)==(f=='O'): a=math.radians(b_['a']);o_=(PC.UO if f=='O' else PC.UE,VL[k]);xc=(b_['u']-o_[0])*math.cos(a)+(b_['v']-o_[1])*math.sin(a);h=max(p[0] for p in b_['P']);occ.append((xc-h,xc+h))
        occ+=[(x0,x1) for g,kk,x0,x1,l in PC.RUEL if g==f and kk==k];occ.sort();lim=((-57,-47,-31)[k]+1-PC.UO)/math.cos(math.radians(16)) if f=='O' else ((73,60,50)[k]-1-PC.UE)/math.cos(math.radians(16));x=lim if f=='O' else 0.
        fin=0. if f=='O' else lim
        for a,b_ in occ: a-x>.25 and o.append((k,x,a));x=max(x,b_)
        fin-x>.25 and o.append((k,x,fin));o.append((k,min(lim,0.),max(lim,0.),'b'))
    return o
def aile_(f):
    def g(B):
        for q in cotes(f):
            p,s=F(f,q[0],q[1],0),F(f,q[0],q[2],0);bande(B,p,s,HE_*(q[0]+1)+.02) if len(q)>3 else soutien(B,p,s,q[0])
        for h,k,x0,x1,l in PC.RUEL:
            if h==f: a=F(f,k,(x0+x1)/2,-l);b_=F(f,k,(x0+x1)/2,0);marches(B,(*a,HE_*k),(b_[0]-a[0],b_[1]-a[1]),l+.02,HE_+.02,x1-x0,PI_,PI_,z0=HE_*k-1.,h_=.17);r=R((*a,HE_*k),N3(V3(b_[0]-a[0],b_[1]-a[1],0)),(0,0,1));B.loin or [B.boite(r,l*i/4-.2,l*i/4,HE_*i/4-1.,HE_*i/4+.45,s*(x1-x0)/2-.02 if s<0 else (x1-x0)/2-.34,s*(x1-x0)/2+.34 if s<0 else (x1-x0)/2+.02,PI_,"xXyYzZ") for i in(1,3) for s in((-1,) if i==1 else (1,))] if 0 else None
        for h,k,x,w,y0,y1 in PC.PASS:
            if h!=f: continue
            z,z1=HE_*(k+1),HE_*(k+2);C=[F(f,k,x+a,y) for a,y in((-w/2,y0),(w/2,y0),(w/2,y1),(-w/2,y1))];L=y1-y0
            for p,q in((C[1],C[2]),(C[3],C[0])): r=mur6(B,p,q,z-.6,z1-EP,.4,TA_,EN['creme'],trous=[(1.6,L-1.5,z-.6,z+2.95)]);arc(B,r,1.6,L-1.5,z+1.9,z+2.95,.4,TA_,mv=PI_,l=.26,jamb=z);balustre(B,r.p(.05,0,-.16)[:2],r.p(L-.05,0,-.16)[:2],z1);ec(B,r,'rue%d'%(k+1),.8,z+2.3,.62,dz=.02)
            for y in(1.55,L-1.5): p,q=F(f,k,x-w/2+.38,y),F(f,k,x+w/2-.38,y);r,l_=repere(p,q);s=1 if y>3 else -1;B.boite(r,0,l_,z-.6,z1-EP,-.03,.03,EN['creme'],"zZ");B.bloc(r,0,l_,z-.6,z1-EP,-.05,.05)
            dalle_poly(B,C,z1,EP,(),TM_,EN['blanc'],2.6)
    return g
def voiture_funi(B,v0,v1):
    """a stepped funicular car on its track: three compartments, open doors on the west side"""
    u=PC.FUN['u'];n=3;l=(v1-v0)/n
    for i in range(n):
        a,b_=v0+l*i+.03,v0+l*(i+1)-.03;z=float(PC.zfun(b_))+.35;c=(ROUGE,ROUGE,ROUGE)[i];bx(B,SOL,u-1.15,u+1.15,a,b_,z-.18,z,PE,"xXyYzZ",SOMBRE,True);bx(B,SOL,u-1.2,u+1.2,a-.05,b_+.05,z+2.3,z+2.42,PE,"xXyYzZ",BL_,True);bx(B,SOL,u+1.09,u+1.15,a,b_,z,z+.95,PE,"xXyYZ",c,True);bx(B,SOL,u+1.10,u+1.13,a+.1,b_-.1,z+.95,z+2.05,VE,"xX")
        [bx(B,SOL,x-.05,x+.05,y-.05,y+.05,z,z+2.3,PE,"xXyY",BL_,True) for x in(u-1.1,u+1.1) for y in(a+.05,b_-.05)];bx(B,SOL,u-1.15,u+1.15,a,a+.06,z,z+.95,PE,"xXyYZ",c,True) if i==0 else None;i==n-1 and bx(B,SOL,u-1.15,u+1.15,b_-.06,b_,z,z+.95,PE,"xXyYZ",c,True);bx(B,SOL,u+.3,u+1.05,a+.2,b_-.2,z,z+.45,W_,"xXyYZ",0,True);bx(B,SOL,u-1.13,u+1.13,a,b_,z+2.05,z+2.3,PE,"xXyY",c)
    B.pres and [B.tube([(u+s*.6-.06,y,float(PC.zfun(y))+.22),(u+s*.6+.06,y,float(PC.zfun(y))+.22)],.24,PE,10,NOIR,True) for s in(-1,1) for y in(v0+.8,v1-.8)]
def grandes(B):
    U1,U2=PC.UO,PC.UE;t0,t1=17.3,21.7
    for i,(a,b_) in enumerate(PC.VOL):
        for u0,u1 in PC.VOLU[i]:
            marches(B,((u0+u1)/2,a,HE_*i),(0,1),b_-a+.02,HE_+.02,u1-u0,PI_,PI_,z0=HE_*i-1.,h_=.1214)
            for u in(u0-.25,u1+.25): pente(B,(u,a-.3,HE_*i),(u,b_,HE_*(i+1)),.5,.72)
            for u in((u0-.25,u1+.25) if i!=1 else (u0-.25,)if u0<5 else (u1+.25,)): bx(B,SOL,u-.42,u+.42,a-1.,a-.2,HE_*i-1.,HE_*i+1.05,PI_,"xXyYZ",0,True);B.tour((u,a-.6,HE_*i+1.05),[(.18,0),(.12,.14),(.40,.40),(.40,.48),(0,.48)],PI_,10);B.loin or touffe(B,u,a-.6,HE_*i+1.5,.36,.36,.5,int(u*3+i))
        for u0,u1 in(((U1,2.5),(13.5,t0),(t1,U2)) if i!=1 else ((U1-0.,U1+.01),(16.1,t0),(t1,U2))): soutien(B,(u0,VL[i]),(u1,VL[i]),i)
        bande(B,(U1-.3,VL[i]),(t0,VL[i]),HE_*(i+1)+.02);bande(B,(t1,VL[i]),(U2+.4,VL[i]),HE_*(i+1)+.02)
    # the cascade between the two arms: three basins, a wall of niches, three spouts
    z=HE_;x0,x1=4.1,11.9
    for j,(a,b_) in enumerate(((4.3,7.2),(7.2,10.),(10.,12.5))): zt=z+.55+j*.95;bx(B,SOL,x0,x1,a,b_,z-1.,zt-.22,PI_,"xXyY");[bx(B,SOL,*c,zt-.25,zt,PI_,"xXyYZ") for c in((x0,x1,a,a+.35),(x0,x0+.35,a,b_),(x1-.35,x1,a,b_))];bx(B,SOL,x0+.35,x1-.35,a+.35,b_,zt-.30,zt-.14,PE,"Z",CIELP);B.bloc(SOL,x0,x1,a,b_,z-1.,zt);j<2 and B.pres and [bx(B,SOL,u-.5,u+.5,b_-.06,b_+.0,zt-.1,zt+.72,PE,"yXx",BL_) for u in(6.,8.,10.)]
    r,L=repere((x0,12.5),(x1,12.5));B.boite(r,0,L,z,2*z,-.6,0,TA_,"xXYZ");B.bloc(r,0,L,z,2*z,-.6,0);[B.boite(r,x-.7,x+.7,z+2.45,z+2.55,0,.06,PI_,"xXyYZ") for x in(1.9,3.9,5.9)] if B.pres else None;B.pres and [B.tour(tuple(r.p(x,z+2.62,.06)),[(0,0),(.16,.10),(.18,.24),(.1,.36),(0,.4)],PI_,8) for x in(1.9,3.9,5.9)];B.pres and [B.tube([r.p(x,z+2.72,.12),r.p(x,z+2.66,.42),r.p(x,z+2.42,.6)],.035,PE,5,BL_) for x in(1.9,3.9,5.9)];balustre(B,(x0,12.7),(x1,12.7),2*z)
    # the track: a stone ramp, rails, sleepers, cheeks open at the two level crossings
    f=PC.FUN;u=f['u'];zf=lambda v:float(PC.zfun(v));v0,v1=f['v0'],f['v1'];n=17 if B.pres else 3
    for i in range(n): a,b_=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n;quad(B,[(u-2.,a,zf(a)),(u+2.,a,zf(a)),(u+2.,b_,zf(b_)),(u-2.,b_,zf(b_))],(0,0,1),PV)
    B.bute([(u-2.,v0,0),(u+2.,v0,0),(u+2.,v1,zf(v1)),(u-2.,v1,zf(v1))]);[B.barre((u+s*.6,v0,zf(v0)+.09),(u+s*.6,v1,zf(v1)+.09),(0,0,1),.07,.12,PE,SOMBRE) for s in(-1,1)];B.pres and [B.boite(R((u,v,zf(v)),(1,0,0),(0,0,1)),-.95,.95,-.04,.05,-.12,.12,W_,"xXyYZ") for v in np.arange(v0+.5,v1,.95)]
    c1,c2=[v0+(v1-v0)*k/3. for k in(1,2)]
    for s in(-1,1):
        for a,b_ in((v0,c1-1.9),(c1+1.9,c2-1.9),(c2+1.9,v1)): pente(B,(u+s*2.1,a,zf(a)),(u+s*2.1,b_,zf(b_)),.34,.55,TA_,4.)
        for k,(a,b_) in enumerate(((VL[0],c1+.1),(VL[1],c2+.1))): z=HE_*(k+1)+.02;x=sorted((u+s*2.2,u+s*4.3));B.bute([(x[0],a+2.8,z),(x[1],a+2.8,z),(x[1],b_,z),(x[0],b_,z)]);x_=u+s*2.0;quad(B,[(x_,a,zf(a)-.5),(x_,b_,z-.5),(x_,b_,z),(x_,a,z)],(-s,0,0),PI_,bute=True)
    voiture_funi(B,3.2,10.4);bx(B,SOL,u-2.2,u+2.2,v0-.5,v0,-.8,.7,PI_,"xXyYZ",0,True);[B.tube([(u+s*.6,v0-.9,.4),(u+s*.6,v0-.5,.4)],.16,PE,10,SOMBRE,True) for s in(-1,1)]
    # the edge of the square: low stone wall, two gate piers on the axis of the steps, the closed yards
    for a,b_,c,d,h in PC.MURETS:
        k=0 if b_<30 else 3;bs=2.6 if k==0 and a>13 else 1.2;r,L=repere((a,b_),(c,d));z0=HE_*k;nw=max(1,round(L/1.6)) if not B.loin else 1;[B.boite(r,L*i/nw,L*(i+1)/nw,y0,y1,-.18,.18,TA_,("x" if i==0 else "")+("X" if i==nw-1 else "")+"zZ") for i in range(nw) for y0,y1 in((z0-bs,z0-.3),(z0-.3,z0+h))];B.boite(r,-.05,L+.05,z0+h,z0+h+.10,-.25,.25,PI_,"xXyYzZ");B.bloc(r,0,L,z0-bs,z0+h,-.18,.18);B.loin or [B.boite(r,x-.25,x+.25,z0-bs,z0+h+.22,-.27,.27,PI_,"xXYzZ") for x in(.1,L-.1)]
    for u_ in(3.1,12.9): bx(B,SOL,u_-.55,u_+.55,-63.95,-62.85,-.9,3.6,TA_,"xXyY",0,True);bx(B,SOL,u_-.7,u_+.7,-64.1,-62.7,3.6,3.85,PI_,"xXyYzZ");bx(B,SOL,u_-.65,u_+.65,-64.05,-62.75,-.9,.5,PI_,"xXyYZ");B.tour((u_,-63.4,3.85),[(.25,0),(.16,.18),(.50,.55),(.50,.65),(0,.65)],PI_,10);B.loin or touffe(B,u_,-63.4,4.4,.45,.45,.6,int(u_));ec(B,R((u_,-63.95,0),(1,0,0),(0,0,1)),'rue0',0,2.4,.95,dz=.03)
    # north rampart
    N_=PC.NORD[::-1]
    for p,q in zip(N_,N_[1:]): soutien(B,p,q,2,bas=3.2);bande(B,p,q,3*HE_+.02,2.6)
# ---------- objets ----------
def statue(B):
    """a flower seller with her basket, on a stone base with three steps"""
    [B.tour((0,0,.18*i),[(2.35-.4*i,0),(2.35-.4*i,.18),(0,.18)],PI_,8) for i in range(3)];B.tour((0,0,.54),[(1.05,0),(1.05,.2),(.8,.3),(.8,1.7),(1.,1.85),(1.,2.),(0,2.)],PI_,8);[B.bloc(sols(0,0,0,a),-w,w,-w,w,z0,z1) for a in(0,45) for w,z0,z1 in((2.,0,.18),(1.65,.18,.36),(1.3,.36,.54),(.85,.54,2.54))];z=2.54;c=VERT;B.tour((0,0,z),[(.55,0),(.50,.25),(.36,.9),(.24,1.25),(.30,1.5),(.33,1.8),(.15,2.02),(.09,2.1),(.09,2.2)],PE,12,c);B.tour((0,0,z+2.18),[(.0,0),(.13,.05),(.17,.18),(.14,.32),(0,.4)],PE,10,c);B.tour((0,-.02,z+2.42),[(.36,0),(.34,.03),(.17,.05),(.15,.2),(0,.24)],PE,12,c)
    B.tube([(.3,0,z+1.78),(.52,-.18,z+1.4),(.34,-.5,z+1.28)],.07,PE,6,c);B.tube([(-.3,0,z+1.78),(-.55,-.1,z+2.1),(-.62,-.2,z+2.55)],.07,PE,6,c);B.tour((.28,-.56,z+1.08),[(.16,0),(.28,.22),(0,.22)],PE,9,c);B.pres and [B.tour((.28+.14*math.cos(a),-.56+.14*math.sin(a),z+1.3),[(0,0),(.09,.07),(0,.15)],PE,6,c) for a in np.arange(0,6.2,1.05)];B.tour((-.62,-.2,z+2.55),[(0,0),(.12,.08),(.14,.18),(0,.24)],PE,8,c);r=R((0,-.76,0),(1,0,0),(0,0,1));ec(B,r,'rue0',0,1.5,.62,dz=.04)
def fontaine(B): B.tour((0,0,-.2),[(2.6,0),(2.6,.62),(2.45,.72),(2.2,.72),(2.2,.45),(0,.45)],PI_,12);B.tour((0,0,.3),[(2.2,0),(0,0.02)],PE,12,CIELP);B.tour((0,0,.2),[(.45,0),(.3,.3),(.22,1.1),(.3,1.2),(1.1,1.45),(1.15,1.55),(.95,1.55),(0,1.45)],PI_,12);B.tour((0,0,1.65),[(.95,.02),(0,.03)],PE,12,CIELP);B.tour((0,0,1.6),[(.2,0),(.13,.5),(.35,.68),(.38,.76),(.1,.72),(.08,1.),(0,1.1)],PI_,10);B.pres and [B.tube([(.35*math.cos(a),.35*math.sin(a),2.3),(.7*math.cos(a),.7*math.sin(a),2.25),(.9*math.cos(a),.9*math.sin(a),1.7)],.025,PE,4,BL_) for a in np.arange(0,6.2,1.57)];[B.bloc(sols(0,0,0,a),-2.4,2.4,-1.,1.,-.2,.52) for a in(0,45,90,135)];B.bloc(SOL,-.4,.4,-.4,.4,0,2.4)
def oranger(B):
    bx(B,SOL,-.42,.42,-.42,.42,.06,.72,PE,"xXyYZ",VERT,True);[bx(B,SOL,u-.05,u+.05,v-.05,v+.05,0,.82,PE,"xXyYZ",BL_) for u in(-.42,.42) for v in(-.42,.42)];B.tube([(0,0,.7),(0,0,1.7)],.05,W_,6);touffe(B,0,0,1.5,.62,.62,1.1,4)
    if B.pres: q=random.Random(2);[B.tour((.6*math.cos(a),.6*math.sin(a),1.75+q.random()*.6),[(0,0),(.06,.05),(0,.11)],PE,6,ORANGE) for a in np.arange(0,6.2,.5)]
def kiosque(B):
    """news stand: one walks in"""
    bx(B,SOL,-1.5,1.5,-1.3,1.3,-.2,.08,PI_,"xXyYZ",0,True);[bx(B,SOL,*c,.08,2.5,PE,"xXyYZ",VERT,True) for c in((-1.4,1.4,1.12,1.2),(-1.4,-1.32,-1.2,1.2),(1.32,1.4,-1.2,1.2),(-1.4,-.95,-1.2,-1.12),(.95,1.4,-1.2,-1.12))];B.tour((0,0,2.5),[(2.05,0),(2.05,.12),(1.3,.5),(.5,.85),(.12,1.),(.1,1.3),(0,1.45)],PE,8,VERT);B.tour((0,0,2.49),[(0,0.0),(2.05,0)],PE,8,BL_);[ec(B,R(o,x,(0,0,1)),'af%d'%k,0,1.4,.95,1.42,.02) for k,(o,x) in enumerate((((1.4,0,0),(0,1,0)),((0,1.2,0),(-1,0,0)),((-1.4,0,0),(0,-1,0))))];rayon(B,0,.9,.08,0,0,2.2,2.);comptoir(B,.65,-.2,.08,90,BL_,1.4)
def morris(B): B.tour((0,0,-.1),[(.72,0),(.72,.35),(.58,.45),(.58,2.6),(.78,2.7),(.78,2.85),(.5,3.1),(.16,3.45),(.05,3.8),(0,3.8)],PE,12,VERT);B.bloc(SOL,-.55,.55,-.55,.55,0,2.8);[ec(B,R((.60*math.sin(a),-.60*math.cos(a),0),(math.cos(a),math.sin(a),0),(0,0,1)),'af%d'%k,0,1.5,.86,1.29,.03) for k,a in enumerate((0,1.571,3.142,4.712))]
def charrette(B): r=SOL;bx(B,r,-1.1,1.1,-.5,.5,.62,.72,W_,"xXyYzZ",0,True);[bx(B,r,-1.1,1.1,s*.5-.03,s*.5+.03,.72,1.,W_,"xXyYzZ") for s in(-1,1)];[(B.tube([(.1,s*.62-.04,.5),(.1,s*.62+.04,.5)],.5,W_,14,0,True),B.tube([(.1,s*.62-.05,.5),(.1,s*.62+.05,.5)],.4,PE,14,JAUNE,True)) for s in(-1,1)];[B.tube([(-1.1,s*.4,.67),(-1.9,s*.35,.85)],.035,W_,5) for s in(-1,1)];bx(B,r,-.95,-.88,-.3,.3,0,.62,W_,"xXyY");[touffe(B,-.75+.5*i,(-1)**i*.12,.9,.3,.3,.5,i) for i in range(4)];B.pres and [B.tour((-.85+.21*i,(i*7%5-2)*.16,1.2+(i%3)*.06),[(0,0),(.13,.08),(.05,.2)],PE,6,(ROUGE,BL_,JPALE,ROSE)[i%4]) for i in range(9)]
def banc_(B): [bx(B,SOL,-1.,1.,-.24+.12*i,-.15+.12*i,.42,.47,W_,"xXyYzZ") for i in range(4)];[bx(B,SOL,-1.,1.,.27,.31,.58+.15*i,.69+.15*i,W_,"xXyYzZ") for i in range(3)];[(bx(B,SOL,u-.04,u+.04,-.24,.3,0,.42,PE,"xXyYZ",SOMBRE),bx(B,SOL,u-.04,u+.04,.24,.3,.42,1.,PE,"xXyYZ",SOMBRE)) for u in(-.8,.8)];B.bloc(SOL,-1.,1.,-.24,.3,0,.47);B.bloc(SOL,-1.,1.,.24,.31,.4,1.)
def lampe(B): B.tour((0,0,-.1),[(.2,0),(.2,.3),(.1,.45),(.055,.6),(.045,3.1),(.09,3.2),(.09,3.25)],PE,8,VERT);B.tour((0,0,3.15),[(.10,0),(.19,.45),(.24,.47),(.05,.68),(0,.8)],PE,6,VERT);B.tour((0,0,3.2),[(.11,0),(.2,.4)],PE,6,JPALE);B.bloc(SOL,-.1,.1,-.1,.1,0,3.)
def scooter(B,t=ROUGE): r=SOL;[B.tube([(u,-.05,.24),(u,.05,.24)],.24,PE,12,NOIR,True) for u in(-.62,.62)];bx(B,r,-.8,-.05,-.17,.17,.3,.62,PE,"xXyYzZ",t);bx(B,r,-.05,.42,-.14,.14,.24,.32,PE,"xXyYzZ",t);bx(B,r,.40,.48,-.2,.2,.28,.85,PE,"xXyYzZ",t);bx(B,r,-.72,-.05,-.14,.14,.62,.72,'ind_toile',"xXyYZ",BRUN);B.tube([(.62,0,.3),(.42,0,1.0)],.03,PE,6,GRIS);B.tube([(.42,-.3,1.),(.42,.3,1.)],.02,PE,6,SOMBRE);B.tour((.5,0,.8),[(0,0),(.09,.04),(0,.12)],PE,7,BL_);B.bloc(r,-.8,.65,-.2,.2,0,.9)
def lavoir(B): 
    bx(B,SOL,-3.,3.,-1.7,1.7,-.4,.08,PI_,"xXyYZ",0,True);[bx(B,SOL,*c,.08,.62,PI_,"xXyYZ",0,True) for c in((-2.2,2.2,-.9,-.65),(-2.2,2.2,.65,.9),(-2.2,-1.95,-.65,.65),(1.95,2.2,-.65,.65))];bx(B,SOL,-1.95,1.95,-.65,.65,.08,.45,PE,"Z",CIELP);[bx(B,SOL,u-.09,u+.09,v-.09,v+.09,.08,2.5,W_,"xXyY",0,True) for u in(-2.8,2.8) for v in(-1.5,1.5)];[bx(B,SOL,-3.1,3.1,v-.09,v+.09,2.5,2.68,W_,"xXyYzZ") for v in(-1.5,1.5)];toit_v(B,PC.rc(-3.,3.,-1.7,1.7),2.75,.95,'ssss',(),TU_,.3,1.5)
def puits(B): B.tour((0,0,-.3),[(1.05,0),(1.05,1.05),(1.12,1.1),(1.12,1.22),(.8,1.22),(.8,.6),(0,.6)],PI_,12);[B.bloc(sols(0,0,0,a),-1.,1.,-.45,.45,0,.92) for a in(0,45,90,135)];[bx(B,SOL,s*.95-.06,s*.95+.06,-.06,.06,.9,2.3,PE,"xXyY",SOMBRE,True) for s in(-1,1)];bx(B,SOL,-1.02,1.02,-.06,.06,2.3,2.42,PE,"xXyYzZ",SOMBRE);B.tube([(0,0,2.3),(0,0,1.3)],.012,PE,4,BRUN);B.tour((0,0,1.05),[(.12,0),(.16,.28),(.13,.28),(.1,.03),(0,.03)],PE,8,GRIS)
def bac_(B): bx(B,SOL,-.95,.95,-.32,.32,0,.52,PI_,"xXyYZ",0,True);touffe(B,0,0,.5,.85,.28,.75,5);B.pres and [B.tour((-.8+.2*i,-.12+.24*(i%2),1.05+.05*(i%3)),[(0,0),(.09,.05),(.03,.14)],PE,6,(ROSE,BL_,ROUGE)[i%3]) for i in range(9)]
def livres_(B): bx(B,SOL,-1.1,1.1,-.35,.35,.72,.80,W_,"xXyYzZ",0,True);[bx(B,SOL,u-.05,u+.05,v-.05,v+.05,0,.72,W_,"xXyY") for u in(-1.,1.) for v in(-.28,.28)];B.pres and [bx(B,SOL,-1.02+.115*i,-.93+.115*i,-.28+.31*j,.0+.31*j,.80,.93+.03*((i*7+j)%4),PE,"xXyYZ",(ROUGE,BLEU,VERT,OCRE,CREME,BORDEAUX)[(i*5+j*2)%6]) for i in range(18) for j in(0,1)];B.bloc(SOL,-1.1,1.1,-.35,.35,0,.9)
KCM=dict(cm_statue=statue,cm_fontaine=fontaine,cm_oranger=oranger,cm_kiosque=kiosque,cm_morris=morris,cm_charrette=charrette,cm_banc=banc_,cm_lampe=lampe,cm_scooter=scooter,cm_lavoir=lavoir,cm_puits=puits,cm_bac=bac_,cm_livres=livres_,cm_etal=lambda B:etal(B,0,0,0,0,0,True),cm_etal2=lambda B:etal(B,0,0,0,0,1,True),cm_terrasse=lambda B:parasol(B,0,0,0,0,BORDEAUX),cm_treille=lambda B:(treille(B,SOL,4.6,2.8),tab(B,0,0,0,0,0,2.,4)),cm_auto=lambda B:voiture(B,0,0,0,0,CIELP),cm_auto2=lambda B:voiture(B,0,0,0,0,OCRE))
def dalles(B):
    """the light stone of the square and of the terraces, dark bands that lead to the fountain and to the steps; only where the ground is flat (dalles.json, made by dalles_cm.py)"""
    if B.loin: return
    import json
    for q in json.load(open(D+'donnees/dalles.json'))['pres' if B.pres else 'moyen']: B.face(SOL,[(x,y,q['z']) for x,y in q['p']],DB_ if q['b'] else DA_);q['c'] and B.bute([(x,y,q['z']) for x,y in q['p']])
TER={'marches':lambda B:(grandes(B),dalles(B)),'ouest':aile_('O'),'est':aile_('E')}
if __name__=='__main__':
    v='vite' in sys.argv;A=[a for a in sys.argv[1:] if a!='vite'] or ['kit','terr']
    if 'kit' in A:
        P=Paquet();[fab(P,n,f,8) for n,f in KCM.items()];ecrit(P,'cm_kit')
    if 'terr' in A:
        for n,f in TER.items(): P=Paquet();fab(P,'entrepot_cm_'+n,f,4 if v else 12);ecrit(P,'entrepot_cm_'+n)
