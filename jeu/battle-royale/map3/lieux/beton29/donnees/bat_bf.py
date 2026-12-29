"""Les batiments de BETON-FRAIS, d'apres plan_bf.py : tour ronde, immeuble carre, parking, grue, base vie, deux coques, passerelle.  py.sh bat_bf.py [vite] [noms] -> pret/<nom>.json/.bin"""
from kit_bf import *
import plan_bf as PB
from base26 import echaf,etai,plancher
from objets import extincteur
BATT={};pol=lambda r_,n=24:[(r_*math.cos(2*math.pi*i/n),r_*math.sin(2*math.pi*i/n)) for i in range(n)];pa=lambda r_,a:(r_*math.cos(math.radians(a)),r_*math.sin(math.radians(a)))
def batt(n,x,y,z,a): BATT.setdefault(n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[0,0],v='s'))
def parapet(B,p,q,z,h=1.05,ep=.16,m=BB,zb=0.): r,L=repere(p,q);B.boite(r,0,L,z-zb,z+h,-ep,0,m,"xXYzZ");B.bloc(r,0,L,z-zb,z+h,-ep,0);sale(B,r,L,z,z+h,int(L*7+z));B.pres and sg(B,R(r.p(L,0,-ep),-r.x,r.y,-r.z),'bas',L/2,z+.35,min(L-.1,2.6),.7,.01);return r
def lame(B,x,y,z0,z1,a,fer=False,l=.62,e=.34): r=sols(x,y,0,a);B.boite(r,-l/2,l/2,-e/2,e/2,z0,z1,BB,"xXyY"+("Z" if fer else ""));B.bloc(r,-l/2,l/2,-e/2,e/2,z0,z1,"xXyYZ" if fer else "xXyY");fer and fers(B,x,y,z1)
def coin_(B,x,y,z,a,l,w,h,zb=-.6):
    """a small ramp of concrete, x forward"""
    r=sols(x,y,0,a);quad(B,[r.p(0,-w/2,z),r.p(0,w/2,z),r.p(l,w/2,z-h),r.p(l,-w/2,z-h)],(0,0,1),BB,bute=True)
    for s in(-1,1): quad(B,[r.p(0,s*w/2,z),r.p(l,s*w/2,z-h),r.p(l,s*w/2,zb),r.p(0,s*w/2,zb)],r.y*s,BB)
def remplit_baie(B,p,q,zb,zt,c,g=0,porte=None):
    """what closes a bay between two columns. a hollow clay + windows, A red brick, d wall + door, f french window, i unfinished, p parapet, r rail, t tarpaulin, o open, q wide opening for the footbridge"""
    L=math.dist(p,q);h=zt-zb;w=lambda c_,l,a,b_:(max(.35,c_*L-l/2),min(L-.35,c_*L+l/2),zb+a,zb+b_);v=(g*37%11)/11-.5
    if c=='o':
        if B.pres and g%3==0: r,_=repere(p,q);B.boite(r,0,L,zb,zb+.12,-.12,0,WC,"xXYzZ",fil='x')
    elif c=='r': garde(B,[(*p,zb),(*q,zb)],1.05,(JAUNE,ORANGE,ROUGE)[g%3])
    elif c=='p': parapet(B,p,q,zb,1.05 if g%2 else .9)
    elif c=='t':
        v_=(BA,'ind_toile','ind_toile')[(g//2)%3];voile_b(B,p,q,zb+.15,zt-.05,g,v_,bute=True,t=0 if v_==BA else (VERT,CREME)[(g//2)%3-1]);garde(B,[(*p,zb),(*q,zb)],1.05,GRIS,bute=False);r,_=repere(p,q);B.pres and B.tube([r.p(-.1,zt-.06,.06),r.p(L+.1,zt-.06,.06)],.03,PE,6,GRIS)
    elif c=='i': inacheve(B,p,q,zb,h*(.92 if g%2 else .7),(AG,BL,MQ)[g%3],.2,g,1 if g%2 else -1)
    else:
        m={'a':AG,'A':MQ,'d':(BL,AG)[g%2],'f':(MQ,AG)[g%2],'q':BL}[c];big=L>4.5
        if c=='d': T=[w(.42 if not big else .25,1.6 if not porte else 1.0,0,2.35 if not porte else 2.12)]+([w(.7,1.5,.95,2.2)] if big else [])
        elif c=='f': T=[w(.3,1.7,.0,2.35),w(.74,1.4,.9,2.3)] if big else [w(.5,1.7,0,2.35)]
        elif c=='q': T=[w(.72,2.6,0,2.55)]
        elif c=='A': T=[w(.26,1.5,.9,2.3),w(.73,1.5,.9,2.3)] if big else [w(.5+v*.12,1.5,.9,2.3)]
        else: T=[w(.3,1.5,.95,2.2),w(.74,1.1,1.3,2.2)] if big else ([w(.5,1.4,.95,2.2)] if g%4 else [w(.3,.7,1.2,2.1),w(.72,.7,1.2,2.1)])
        r=mur_m(B,p,q,zb,zt,m,T,.2,g);
        if B.pres:
            for t in T:   # a board nailed across some windows
                if t[2]>zb+.5 and (g+int(t[0]*3))%3==0: B.boite(R(r.p(t[0]-.15,t[2]+.25+(g%3)*.2,.02),N3(r.x+r.y*.12*(1 if g%2 else -1)),r.y),0,t[1]-t[0]+.3,0,.2,0,.03,WC,"xXyYzZ",fil='x')
        return r,T
# ---------- 1. la tour ronde ----------
def volees(B,x0,x1,y0,ym,yn,zk,h,w=1.45,m=BB):
    """two flights of concrete and their landing: A goes up along +y at x0, B comes back at x1"""
    marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);dalle_poly(B,rect(min(x0,x1)-w/2,max(x0,x1)+w/2,ym,yn),zk+h/2,.2);marches(B,(x1,ym,zk+h/2),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2)
    if not B.loin: xm=(x0+x1)/2;[B.tube([(xm+s*.06,a,z+.95),(xm+s*.06,b_,z2+.95)],.022,PE,6,JAUNE) for s,a,b_,z,z2 in((-1,y0,ym,zk,zk+h/2),(1,ym,y0,zk+h/2,zk+h))]
def tour_esc(B,NZ,y0=13.1,L=5.,w=1.3,t=JAUNE):
    """scaffold stairs, local: x along, y outward; NZ heights, from the ground"""
    yi,ye=y0+1.32,y0+2.72;Y0,Y1=y0,y0+3.5;x2=L/2;x3=x2+1.15
    for x in(-x3,-x2,x2,x3):
        for y in(y0+.62,Y1): B.tube([(x,y,-.3),(x,y,NZ[-1]+1.1)],.035 if not B.loin else .05,PE,6,GRIS);B.bloc(SOL,x-.05,x+.05,y-.05,y+.05,-.3,NZ[-1]+1.1,"xXyY")
    for k,(a,b_) in enumerate(zip(NZ,NZ[1:])):
        s=1 if k%2==0 else -1;y=ye if s>0 else yi;B.escalier((-s*x2,y,a),(s,0),L,b_-a,w,t,SOMBRE,marche=.2);u0,u1=sorted((s*x2,s*x3));B.tablier(u0,Y0,u1,Y1,b_+.01,LM,.12,SOMBRE);garde(B,[(s*x3,Y0+.3,b_),(s*x3,Y1,b_),(s*x2,Y1,b_)],1.05,t)
        if k==len(NZ)-2: e=ye if s<0 else yi;garde(B,[(s*x2,e-w/2,b_),(s*x2,e+w/2,b_)],1.05,t)
        if not B.loin: [B.tube([(-x2,Y1,a+.1),(x2,Y1,b_-.1)] if k%2 else [(x2,Y1,a+.1),(-x2,Y1,b_-.1)],.022,PE,5,GRIS)];[B.tube([(-x3,Y1,z),(x3,Y1,z)],.022,PE,5,GRIS) for z in(b_-.2,)]
def ronde(B):
    Q=PB.RONDE;Z=Q['niveaux'];ep=Q['ep'];P=pol(13.5);H=Q['cage']['trou'];nb=len(Z)-1
    dalle_poly(B,P,Z[0],.75);[dalle_poly(B,P,Z[k],ep,[H]) for k in range(1,nb)];zr=Z[nb]
    lo=[p for p in base.coupe([(*p,) for p in P],0,1,2.)];hi=base.coupe(base.coupe(P,0,-1,-2.),1,0,4.);dalle_poly(B,net([tuple(p) for p in lo]),zr,ep,[(H[0],H[1],H[2],2.)]);dalle_poly(B,net([tuple(p) for p in hi]),zr,ep,[(H[0],H[1],2.,H[3])])
    # the core
    x0,x1,y0,y1=-1.7,1.7,-3.25,3.25;top=19.3;S_=lambda a,b_:[(a,b_,z+1.15,z+2.0) for z in Z]
    for p,q,T in(((x1,y0),(x1,y1),S_(4.2,4.9)),((x1,y1),(x0,y1),[(1.3,2.1,z+2.5,z+3.0) for z in Z[:-1]]),((x0,y1),(x0,y0),S_(1.6,2.3))): r=mur_m(B,p,q,Z[0],top,BB,T,.2,int(p[0]*3+p[1]),lint=False)
    for k,z in enumerate(Z):
        zt=Z[k+1]-ep if k<nb else top;r=mur_m(B,(x0,y0),(x1,y0),z,zt,BB,[(1.0,2.4,z,z+2.25)],.2,k+2);sg(B,r,('raies','danger','n07','raies','n12','danger')[k],2.95 if k%3 else .5,z+1.6,.55,dz=.02)
        if k<nb: volees(B,-.775,.775,-1.55,1.45,3.05,z,Z[k+1]-z);B.pres and B.lampes.append((0,2.4,z+2.7,(1.5,1.35,1.1),6.,False))
    garde(B,[(-1.5,-1.5,zr),(0,-1.5,zr),(0,1.45,zr)],1.05,JAUNE);dalle_poly(B,rect(-2.,2.,-3.6,3.6),top+.2,.2)
    # columns, skirt walls
    for k in range(nb):
        for i in range(12): a=15+30*i;x,y=pa(12.4,a);cov=k<nb-1 or not(x>4 and y>2);lame(B,x,y,Z[k],Z[k+1]-ep if cov else Z[k]+(2.9 if i%2 else 1.3),a,not cov)
        for i in range(6):
            a=30+60*i;x,y=pa(6.6,a);cov=k<nb-1 or not(x>4 and y>2);lame(B,x,y,Z[k],Z[k+1]-ep if cov else Z[k]+2.2,a+90,not cov,.5,.4)
    for i in range(12):
        x,y=pa(12.4,15+30*i);x>4 and y>2 or B.moyen or B.loin or fers(B,x,y,zr,.8)
    # the bays
    for k in range(nb):
        zb,zt=Z[k],Z[k+1]-ep
        for i,c in enumerate(Q['travees'][k][:12]):
            p,m_,q=pa(13.36,15+30*i),pa(13.36,30+30*i),pa(13.36,45+30*i);g=i+k*5
            if k==nb-1 and 0<=i<=1: c='r'
            for j,(u,v) in enumerate(((p,m_),(m_,q))):
                cc=c
                if c=='d' and j: cc='a'
                if c=='i' and j==(g%2): cc='p' if g%3 else 'i'
                if c=='A' and j and g%3==0: cc='i'
                remplit_baie(B,u,v,zb,zt,cc,g*2+j)
    # partitions between the inner and the outer ring, never twice at the same place
    for k in range(nb):
        for j in range(3):
            a=45+120*j+37*k
            if k==nb-1 and 20<a%360<80: continue
            p,q=pa(6.9,a),pa(12.,a);zb,zt=Z[k],Z[k+1]-ep;c=(k+j)%3
            if c==0: inacheve(B,p,q,zb,2.6,BL,.2,k*3+j,1)
            elif c==1: mur_m(B,p,q,zb,zt,AG,[(1.9,3.1,zb,zb+2.2)],.2,k+j)
            else: inacheve(B,p,q,zb,2.4,AG,.2,k*3+j,-1);
        p,q=pa(6.3,20+60*k),pa(6.3,62+60*k);k%2 and mur_m(B,p,q,Z[k],Z[k+1]-ep,MQ,[(1.2,2.7,Z[k]+.95,Z[k]+2.2)],.2,k)
    # the roof: a quarter is still planks on props
    for i,(a,b_,c,d) in enumerate(((4.,6.4,2.,6.),(6.4,8.8,2.,5.2),(4.,6.4,6.,9.6),(8.8,11.2,2.,4.4))): dalle_poly(B,rect(a,b_,c,d),zr-ep,.06,(),PY,PY,3.)
    for x,y in((5.2,3.),(5.2,5.4),(5.2,7.6),(7.6,3.),(7.6,4.8),(10.,3.),(5.2,9.2)): etai(B,x,y,Z[nb-1],zr-ep-.06,(ROUGE,JAUNE)[int(x*y)%2])
    if B.pres: [B.tube([(4.-.1,y,zr-.14),(4.9,y+.03,zr-.10+.1*math.sin(y*5))],.012,PE,4,BRUN) for y in np.arange(2.3,12.,.42)];[B.tube([(x,2.1,zr-.12),(x+.02,1.2+1.8,zr-.08+.1*math.sin(x*7))],.012,PE,4,BRUN) for x in np.arange(4.3,12.9,.42)]
    for a0,a1,c in((45,75,None),(100,130,'p'),(130,160,'r'),(160,175,'p'),(230,245,'r'),(245,275,'p'),(275,300,'r'),(312,345,'p')):
        if c: S__=np.radians(np.linspace(a0,a1,max(2,round((a1-a0)/15)+1)));W_=[(13.36*math.cos(t),13.36*math.sin(t)) for t in S__];[remplit_baie(B,u,v,zr,zr+2.5,c,i+a0) for i,(u,v) in enumerate(zip(W_,W_[1:]))]
    parapet(B,(-8,-4.5),(-4.6,-5.6),zr,1.15);parapet(B,(3.,-8.),(6.4,-7.2),zr,1.15);parapet(B,(-6.4,6.),(-3.,7.8),zr,1.15)
    for i,c in enumerate(Q['travees'][0][:12]):
        if c in 'od' and i!=6: a=30+30*i-(7.5 if c=='d' else 0);coin_(B,*pa(13.45,a),Z[0],a,2.4,2.2,.42)
    for k in range(1,nb): z=Z[k];B.pres and [B.boite(sols(*pa(13.5,a),0,a),-.02,.14,-.05,.05,z-.2,z-.08,PE,"XyYzZ",BRUN) for a in range(4+k*3,360,24)]
    pose(B,lambda b_:tour_esc(b_,[0.]+Z[1:]),0,0,0,120)
    # a chute for the rubble, along the wall at 142 degrees
    if not B.loin: x,y=pa(14.1,142);[B.tour((x+.02*(i%2),y,1.2+i*1.02),[(.34,1.1),(.42,.0)],PE,12,ORANGE) for i in range(12 if B.pres else 12)];B.barre((x-.3,y+.3,13.6),(x+1.2*.9,y-.7,13.6),(0,0,1),.1,.1,WC)
# ---------- 2. l'immeuble carre ----------
CF=[dict(s='Aod',e='ao',n='diA',w='oa'),dict(s='ofA',e='Ar',n='iAa',w='ao'),dict(s='AoA',e='t-',n='-pa',w='qA'),dict(s='fAo',e='i-',n='-ot',w='po')]
def carre(B):
    Q=PB.CARRE;Z=Q['niveaux'];ep=Q['ep'];T=Q['trou'];CX,CY=Q['poteaux'];nb=4
    for k,L_ in Q['dalles'].items():
        for i,q in enumerate(L_): dalle_poly(B,rect(*q),Z[k],ep if k else .8,[T] if k and i==0 else [])
    for k in range(nb+1):
        for x in CX:
            for y in CY:
                if x>8 and y>7: k==1 and lame(B,x,y,Z[1],4.6,0,True,.45,.45);k==0 and lame(B,x,y,Z[0],Z[1]-ep,0,False,.45,.45);continue
                if k==nb: B.pres and fers(B,x,y,Z[4],.8);continue
                lame(B,x,y,Z[k],Z[k+1]-ep,0,False,.45,.45)
    e=.225
    for k in range(nb):
        zb,zt=Z[k],Z[k+1]-ep;F=CF[k];X,Y=CX[-1]+e,CY[-1]+e
        for c,pts in(('s',[(x,-Y) for x in CX]),('e',[(X,y) for y in CY]),('n',[(x,Y) for x in CX[::-1]]),('w',[(-X,y) for y in CY[::-1]])):
            for i,(p,q) in enumerate(zip(pts,pts[1:])):
                t=F[c][i]
                if t=='-': continue
                d=N3(V3(q[0]-p[0],q[1]-p[1],0))*e;remplit_baie(B,(p[0]+d[0],p[1]+d[1]),(q[0]-d[0],q[1]-d[1]),zb,zt,t,k*7+i*3+ord(c)%5)
        volees(B,-7.125,-5.475,T[2],5.45,T[3],zb,Z[k+1]-zb,1.55)
        k and [garde(B,g_,1.05,JAUNE) for g_ in([(T[1]+.05,T[2],zb),(T[1]+.05,T[3],zb)],[(T[0]-.05,T[2],zb),(T[0]-.05,T[3],zb)])]
        # inner walls
        if k==0: mur_m(B,(-3.1,-7.),(-3.1,-.3),zb,zt,BL,[(4.4,5.8,zb,zb+2.2)],.2,3);mur_m(B,(3.1,.3),(3.1,7.),zb,zt,AG,[(1.,2.4,zb,zb+2.2)],.2,5);inacheve(B,(-2.8,0),(2.8,0),zb,2.4,AG,.2,2)
        if k==1: mur_m(B,(-9.,0),(-3.4,0),zb,zt,BL,[(3.6,5.,zb,zb+2.2)],.2,4);mur_m(B,(-2.9,0),(2.9,0),zb,zt,MQ,[(.6,1.9,zb+.95,zb+2.2),(3.2,4.6,zb,zb+2.2)],.2,1);inacheve(B,(3.1,-7.),(3.1,-1.6),zb,2.6,BL,.2,7,-1)
        if k==2: mur_m(B,(-3.1,-7.),(-3.1,-.3),zb,zt,AG,[(1.,2.3,zb,zb+2.2)],.2,6);inacheve(B,(-2.8,1.4),(2.6,1.4),zb,2.6,MQ,.2,9);inacheve(B,(3.1,-.4),(3.1,-5.6),zb,2.,BL,.2,4)
        if k==3: mur_m(B,(-9.,0),(-3.4,0),zb,zt,MQ,[(2.,3.4,zb,zb+2.2)],.2,8);inacheve(B,(.0,-7.),(.0,-2.),zb,2.4,AG,.2,3);inacheve(B,(-3.1,2.),(-3.1,6.8),zb,2.4,BL,.2,5,-1)
        if k==2 or k==3: garde(B,[(3.6,.35,zb),(10.4 if k==3 else 11.7,.35,zb)],1.05,ORANGE)
        if k==3: garde(B,[(3.45,8.4,zb),(3.45,.5,zb)],1.05,ROUGE)
        if k in(1,3): [etai(B,x,y,zb,zt,(JAUNE,ROUGE)[(int(x)+k)%2]) for x,y in((-1.4,3.4),(1.2,3.6),(-1.2,5.6),(1.4,5.4),(6.,-3.),(6.2,-5.2))]
    zr=Z[4];garde(B,[(T[1]+.05,T[2]-.05,zr),(T[1]+.05,T[3],zr),(T[0]-.05,T[3],zr),(T[0]-.05,T[2],zr),(-6.35,T[2],zr)],1.05,JAUNE);parapet(B,(-10.4,8.4),(-10.4,-2.),zr);parapet(B,(3.4,8.4),(-2.,8.4),zr);garde(B,[(-2.,8.4,zr),(-10.4,8.4,zr)],1.05,ORANGE);garde(B,[(3.45,8.4,zr),(3.45,.4,zr),(8.1,.4,zr),(8.1,-8.4,zr)],1.05,ORANGE);parapet(B,(-3.,-3.4),(.6,-4.2),zr,1.15);parapet(B,(-1.,3.2),(1.8,4.4),zr,1.15)
    # the slab that fell: one walks up on it
    q=Q['dalle_tombee'];(xa,za),(xb,zb_)=q['haut'],q['bas'];ya,yb=q['y'];d=N3(V3(xb-xa,0,zb_-za));r=R((xa,ya,za),d,(0,1,0));L=math.hypot(xb-xa,zb_-za);B.boite(r,0,L,0,yb-ya,-.26,0,BB,"xXyYzZ");B.bloc(r,0,L,0,yb-ya,-.26,0);B.pres and [B.tube([(xa-.1,y,za-.12),(xa+.5,y+.05,za-.05+.06*math.sin(y*9)),(xa+.9,y+.02,za-.42)],.012,PE,4,BRUN) for y in np.arange(ya+.2,yb,.36)];[sg(B,r,'tache',x,y,1.8,1.4,.01,) for x,y in((2.,2.),(5.,4.6))]
    # scaffold on the south face, its flights in an outer lane
    x0,x1,y0,y1=Q['echafaudage'];N=Z[1:];VO=((6.2,-1,0.,N[0]),(-2.2,-1,N[0],N[1]),(.3,1,N[1],N[2]),(-2.2,-1,N[2],N[3]));lp=1.4;ou={z:[] for z in N};[(ou[zb_].append(tuple(sorted((xs+s*4.2,xs+s*(4.2+lp))))),za and ou[za].append(tuple(sorted((xs,xs-s*lp))))) for xs,s,za,zb_ in VO];echaf(B,x0,x1,y0,y1,N,N[-1]+1.1,GRIS,dehors=-1,ouvre=ou,z0=-.2)
    yl=-10.86;pal=lambda a,b_,z:(plancher(B,a,b_,-11.62,y0,z,.06,PL),garde(B,[(a,-11.6,z),(b_,-11.6,z)],1.05,ORANGE),[(B.tube([(x,-11.6,-.3),(x,-11.6,z+1.05)],.03,PE,6,GRIS),B.bloc(SOL,x-.04,x+.04,-11.64,-11.56,-.3,z+1.05,"xXyY")) for x in(a,b_)])
    for xs,s,za,zb_ in VO:
        B.escalier((xs,yl,za),(s,0),4.2,zb_-za,1.3,ORANGE,SOMBRE,marche=.2);xe=xs+s*4.2;a,b_=sorted((xe,xe+s*lp));pal(a,b_,zb_);za and pal(*sorted((xs,xs-s*lp)),za);garde(B,[(xe+s*lp,-11.6,zb_),(xe+s*lp,y0,zb_)],1.05,ORANGE)
    for i,(k,g) in enumerate(((1,2),(6,5))): a=x0+(x1-x0)*k/9;voile_b(B,(a,y0-.06),(a+2.3*(1+i%2),y0-.06),N[1]+1.15 if i else N[0]+1.1,N[2]-.1 if i else N[1]-.1,g,bute=True)
    [coin_(B,x,y,Z[0],a,2.2,2.4,.4) for x,y,a in((0,-8.75,-90),(-10.75,3.6,180),(10.75,3.6,0))];coin_(B,7.6,8.75,Z[0],90,2.2,2.,.4);B.pres and [B.boite(SOL,x-.05,x+.05,-8.6,-8.48,z-.2,z-.08,PE,"xXyzZ",BRUN) for z in Z[1:] for x in(-8,-4,0,4,8)]
    if B.pres: B.lampes+=[(-6.,-3.5,Z[1]-.5,(2.4,2.1,1.6),9.,False),(0.,-3.6,Z[2]-.5,(2.4,2.1,1.6),9.,False)]
# ---------- 3. le parking ----------
def parking(B):
    Q=PB.PARKING;z=Q['z'];zf=Q['sol'];ep=Q['ep'];X,Y=19.,13.;ra=Q['rampe'];T=[ra['trou'],Q['puits'][0],Q['escalier']];CX,CY=Q['poteaux'];zt=z-ep
    dalle_poly(B,rect(-20.8,X+.3,-Y-.3,14.8),z,ep,T,BB,BB,2.6);dalle_poly(B,rect(-X,X,-Y,Y),zf,.6,(),BB,BB,2.6)
    for p,q in(((-20.8,14.8),(-20.8,-13.3)),((19.3,14.8),(-20.8,14.8))): r,L=repere(p,q);B.boite(r,0,L,-1.4,.0,-.2,0,BB,"xXYZz")
    for i,(p,q) in enumerate((((X,Y),(-X,Y)),((-X,Y),(-X,-Y)))):
        r=mur_m(B,p,q,zf-.5,zt,BB,(),.3,i*3,lint=False);L=math.dist(p,q);f=R(r.p(L,0,-.3),-r.x,r.y,-r.z);sale(B,f,L,zf,zt,i+5);[sg(B,f,k,x,zf+1.45,l,dz=.02) for k,x,l in((('n12',5.4,1.5),('raies',11.6,1.6),('n07',24.,1.5),('danger',30.4,.6)) if i==0 else (('n07',8.6,1.4),('danger',14.6,.6),('raies',20.6,1.6)))]
        not B.loin and [B.tuyau([f.p(a,zt-.35,.16),f.p(b_,zt-.35,.16)],.07,PE,c) for a,b_,c in(((1,L-1.,ORANGE),) if i==0 else ((1.,L-7,GRIS),))]
    for x in CX:
        for y in CY:
            if ra['trou'][0]-.2<x<ra['trou'][1]+.2 and ra['trou'][2]-.2<y<ra['trou'][3]+.2: continue
            if 12.3<x<15.3 and 3.8<y<9.8 or 3.9<x<8.5 and -4.5<y<-.5: continue
            lame(B,x,y,zf,zt,0,False,.5,.5);r=R((x-.25,y-.25,0),(1,0,0),(0,0,1));B.pres and [sg(B,R(p,d,(0,0,1)),'raies',.25,zf+.35,.48,.3,.006) for p,d in(((x-.25,y-.25,0),(1,0,0)),((x+.25,y-.25,0),(0,1,0)),((x+.25,y+.25,0),(-1,0,0)),((x-.25,y+.25,0),(0,-1,0)))]
    for i,c in enumerate('pottid'): a,b_=CX[i]+.25,CX[i+1]-.25;remplit_baie(B,(a,-Y),(b_,-Y),zf,zt,c.replace('d','a'),i+3)
    for i,c in enumerate('opto'): a,b_=CY[i]+.25,CY[i+1]-.25;remplit_baie(B,(X,a),(X,b_),zf,zt,c,i+2)
    # the ramp (solid) and what surrounds the holes above
    xa,xb,ya,yb=ra['trou'];(u0,h0),(u1,h1)=ra['de'],ra['a'];quad(B,[(u0,ya,h0),(u1,ya,zf),(u1,yb,zf),(u0,yb,h0)],(0,0,1),BB,bute=True);[quad(B,[(u0,y,h0),(u1,y,zf),(u0,y,zf)],(0,s,0),BB,bute=True) for y,s in((ya,-1),(yb,1))];quad(B,[(u0,ya,zf),(u0,yb,zf),(u0,yb,h0),(u0,ya,h0)],(-1,0,0),BB,bute=True)
    for p,q in(((xb+.16,ya-.16),(xa+2.,ya-.16)),((xb+.16,yb+.16),(xb+.16,ya-.16)),((xa+2.,yb+.16),(xb+.16,yb+.16))): parapet(B,p,q,z,.95)
    a,b_,c,d=Q['puits'][0];garde(B,[(a-.05,c-.05,z),(b_+.05,c-.05,z),(b_+.05,d+.05,z)],1.05,ORANGE);parapet(B,(b_,d+.2),(a,d+.2),z,.9)
    a,b_,c,d=Q['escalier'];marches(B,((a+b_)/2,d-.1,zf),(0,-1),d-.1-c,z-zf,2.1,BB,BB,plein=True,z0=zf);garde(B,[(a-.05,c,z),(a-.05,d+.05,z),(b_+.05,d+.05,z),(b_+.05,c,z)],1.05,JAUNE)
    # two closed rooms in the corners, with their doors: a green lamp in one, an orange one in the other
    for n,(p,q,t) in enumerate((((-11.7,-5.6),(-18.7,-5.6),None),((-11.7,-12.7),(-11.7,-5.6),(4.,5.)),((6.,12.7),(6.,5.6),(4.6,5.6)),((6.,5.6),(11.9,5.6),(2.,3.4)),((11.9,5.6),(11.9,9.4),None))):
        tt=[(t[0],t[1],zf,zf+2.12)] if t else [];n==0 and tt.append((2.4,3.8,zf+1.,zf+2.1));mur_m(B,p,q,zf,zt,BL if n<2 else AG,tt,.2,n)
        if t and t[1]-t[0]<1.1: r,_=repere(p,q);w=r.p(t[0],0,0);batt('entrepot_bf_parking',w[0],w[1],zf,round(math.degrees(math.atan2(r.x[1],r.x[0]))))
    if B.pres: B.lampes+=[(-16.,-9.6,zt-.35,(.35,2.6,.7),9.,False),(9.,10.4,zt-.35,(3.,1.35,.25),9.,False),(-7.5,-2.,zt-.3,(2.2,2.,1.6),10.,False),(1.,8.6,zt-.3,(2.2,2.,1.6),10.,False),(14.,-6.,zt-.3,(2.2,2.,1.6),10.,False)]
    if not B.loin:
        for x,y,c in((-16.,-9.6,VERT),(9.,10.4,ORANGE),(-7.5,-2.,GRIS),(1.,8.6,GRIS),(14.,-6.,GRIS)): B.boite(SOL,x-.6,x+.6,y-.07,y+.07,zt-.13,zt-.02,PE,"xXyY",c);B.boite(SOL,x-.56,x+.56,y-.05,y+.05,zt-.16,zt-.13,LA_,"xXyYz")
        [B.tuyau([(x,-12.6,zt-.3),(x,12.4,zt-.3)],.05,PE,c) for x,c in((-9.,ROUGE),(3.2,GRIS))]
    B.pres and [fers(B,x,y,z,.8) for x in CX[1:-1:2] for y in CY[::2] if not any(q[0]-.4<x<q[1]+.4 and q[2]-.4<y<q[3]+.4 for q in T)];parapet(B,(-9.,-8.),(-5.2,-8.6),z,1.15);parapet(B,(10.,-9.4),(12.8,-7.4),z,1.15);parapet(B,(-14.,.5),(-11.,-.6),z,1.15);parapet(B,(-1.,3.6),(1.4,1.6),z,1.15);B.dedans.append((-X,-Y,X,Y,zf-.1,zt));coin_(B,-20.75,6.,z,180,1.8,3.,.4,-.5);coin_(B,-20.75,-6.,z,180,1.8,3.,.4,-.5);coin_(B,-4,14.75,z,90,1.8,3.,.4,-.5);coin_(B,12,14.75,z,90,1.8,3.,.4,-.5)
# ---------- 4. la grue ----------
def grue(B):
    z=np.load(D+'engins/grue.npz');K=dict(corps=JAUNE,petit=SOMBRE,beton=0,verre=CIEL)
    for k,t in K.items():
        A=z[k].astype(float)
        if B.loin and k!='corps' or B.moyen and k=='petit': continue
        if B.loin or B.moyen: s=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);A=A[np.argsort(-s)[:900 if B.loin else 4500]]
        m={'corps':PE,'petit':PE,'beton':BB,'verre':PE}[k];U=np.stack([A[...,0]+A[...,1],-A[...,2]],-1)/COTE.get(m,1);B.tri(m,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),U.reshape(-1,2),t,np.arange(len(A)*3).reshape(-1,3))
    dalle_poly(B,rect(-3.2,3.2,-3.2,3.2),.25,.9);B.bloc(SOL,-.95,.95,-.95,.95,.25,37.)
    for x,y,a in((-2.2,-1.9,0),(2.1,1.9,0),(-2.1,2.1,90),(2.2,-2.,90)): r=sols(x,y,0,a);[B.boite(r,-.7,.7,-.42,.42,.25+i*.6,.84+i*.6,BB,"xXyYZ") for i in range(2)];B.bloc(r,-.7,.7,-.42,.42,.25,1.45)
    if not B.loin: garde(B,[(-3.,-3.1,.25),(3.1,-3.1,.25),(3.1,3.1,.25)],1.05,ROUGE);r=R((-.2,-1.05,0),(1,0,0),(0,0,1));sg(B,r,'danger',.2,1.8,.7,dz=.02);[B.tube([(x,-1.02,.3),(x,-1.02,8.)],.02,PE,5,GRIS) for x in(.45,.8)];B.pres and [B.tube([(.45,-1.02,q),(.8,-1.02,q)],.012,PE,4,GRIS) for q in np.arange(.6,8.,.3)]
# ---------- 5. la base vie ----------
def base_vie(B):
    H=2.62;C=(((-6.4,2.2,0.,0),('creme',ORANGE,1)),((0.,2.35,0.,0),('bleu',BLANC,2)),((6.5,2.1,0.,0),('creme',VERT,3)),((-7.6,-2.9,0.,0),('vert',BLANC,4)),((-3.2,2.25,H,0),('orange',BLANC,5)),((3.3,2.3,H,0),('creme',BLEU,6)))
    for (x,y,z,a),(t,b_,g) in C: pose(B,lambda k,t=t,b_=b_,g=g:cabine(k,t if t in PT else 'creme',b_,True,g),x,y,z,a)
    z=H+.02;y0,y1=-.35,1.05
    B.tablier(-9.4,y0,9.5,y1,z,LM,.14,SOMBRE);garde(B,[(-9.4,y1,z),(-9.4,y0,z),(-8.1,y0,z)],1.05,JAUNE);garde(B,[(-6.9,y0,z),(9.5,y0,z)],1.05,JAUNE);[B.poteau(x,y0+.1,-.3,z-.14,"x",.12,.10,SOMBRE) for x in(-9.3,-4.6,.1,4.8,9.4)]
    B.escalier((9.5+4.2,.35,0),(-1,0),4.2,z,1.2,JAUNE,SOMBRE);[dalle_poly(B,rect(a,b_,-4.12,y0),z,.1,(),PY,PY) for a,b_ in((-10.6,-4.6),)];garde(B,[(-4.6,y0,z),(-4.6,-2.6,z)],1.05,JAUNE);garde(B,[(-4.6,-4.1,z),(-10.6,-4.1,z),(-10.6,y0,z)],1.05,JAUNE);B.escalier((-4.55+4.2,-3.35,0),(-1,0),4.2,z,1.2,JAUNE,SOMBRE)
    garde(B,[(9.4,1.2,z),(9.4,3.3,z),(6.4,3.3,z)],1.05,JAUNE);pose(B,KIT['tf_caisse_g'],7.6,2.6,z,12);pose(B,KIT['tf_caisse_p'],8.6,1.9,z,-20)
    [B.boite(sols(x,y,0,0),-.3,.3,-.3,.3,-.5,.02,BL,"xXyYZ") for x in(-9.2,-3.6,.2,3.4,9.2) for y in(1.2,3.3)]
    if B.pres: B.tuyau([(-3.,3.6,.4),(-3.,3.6,5.6)],.05,PE,GRIS);[B.tube([(x,3.5,5.25),(x+6.2,3.55,5.0)],.012,PE,4,NOIR) for x in(-6.,0.)]
    B.lampes+=[(0.,.2,z+2.4,(2.,1.8,1.4),8.,False)] if B.pres else []
# ---------- 6. les coques : petites maisons a l'arret ----------
def coque(B,g=0):
    X,Y=5.,4.;z0,z1=.3,3.3;ep=.24;M=(BL,MQ) if g else (AG,BL);dalle_poly(B,rect(-X-.2,X+.2,-Y-.2,Y+.2),z0,.9);tr=(.6,3.8,1.5,3.7) if g==0 else (-3.8,-.6,1.5,3.7)
    F=dict(s=[(1.2,2.8,z0,z0+2.3),(5.4,7.4,z0+.9,z0+2.2)],e=[(1.,2.6,z0+.95,z0+2.2),(4.6,5.6,z0,z0+2.12)],n=[(2.4,4.,z0+.95,z0+2.2),(6.2,7.8,z0,z0+2.3)],w=[(2.6,5.,z0+.9,z0+2.3)])
    for c,p,q in(("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y))):
        r=mur_m(B,p,q,z0,z1-ep,M[0],F[c],.2,g*5+ord(c)%7);sale(B,R(r.p(math.dist(p,q),0,-.2),-r.x,r.y,-r.z),math.dist(p,q),z0,z1-ep,g+3)
        if c=='e': batt('entrepot_bf_coque_'+'ab'[g],p[0],p[1]+4.6,z0,90)
    dalle_poly(B,rect(-X-.5,X+.5,-Y-.3,Y+.3),z1,ep,[tr]);[lame(B,x,y,z0,z1-ep,0,False,.4,.4) for x,y in((0,0),)];mur_m(B,(0,-3.8),(0,-.2),z0,z1-ep,M[1],[(1.2,2.5,z0,z0+2.2)],.2,g+2)
    s=1 if g==0 else -1;xs=tr[0] if s>0 else tr[1];marches(B,(xs-s*1.,2.6,z0),(s,0),4.2,z1-z0,1.9,BB,BB,plein=False,ep=.2);garde(B,[(tr[0],tr[2]-.05,z1),(tr[1],tr[2]-.05,z1)],1.05,JAUNE);garde(B,[(xs-s*.05,tr[2],z1),(xs-s*.05,tr[3],z1)],1.05,JAUNE)
    # upstairs: walls begun, one bay tarpaulin, the roof only a corner
    K=[('s',(-X,-Y),(0,-Y),'A'),('s',(0,-Y),(X,-Y),'i'),('e',(X,-Y),(X,0),'a'),('e',(X,0),(X,Y),'p'),('n',(X,Y),(0,Y),'i'),('n',(0,Y),(-X,Y),'f'),('w',(-X,Y),(-X,0),'t'),('w',(-X,0),(-X,-Y),'d')]
    if g: K=[(a,p,q,'piaditoA'[i]) for i,(a,p,q,_) in enumerate(K)]
    for i,(_,p,q,c) in enumerate(K): remplit_baie(B,p,q,z1,z1+2.7,c,i*2+g)
    dalle_poly(B,rect(-X-.4,.2,-Y-.4,.6) if g==0 else rect(-.2,X+.4,-Y-.4,.8),z1+2.94,ep);[lame(B,x,y,z1,z1+2.7,0,False,.35,.35) for x,y in(((-4.7,.3),(0,.3),(0,-3.7),(-4.7,-3.7)) if g==0 else ((4.7,.5),(.1,.5),(.1,-3.7),(4.7,-3.7)))];B.pres and [fers(B,x,y,z1,.9) for x,y in((4.7,3.7),(-4.7,3.7))]
    # the outside stair of pallets and planks: the second way up
    x=-X-.3;s=-1 if g==0 else 1
    B.escalier((s*(X+1.2),4.6 if g==0 else -4.6,0),(0,-1 if g==0 else 1),4.4,z1,1.3,ORANGE,SOMBRE);yy=.2 if g==0 else -.2;B.tablier(*((-X-1.85,-2.6,-X-.3,.25) if g==0 else (X+.3,-.25,X+1.85,2.6)),z1+.01,LM,.12,SOMBRE);garde(B,[(s*(X+1.8),yy,z1),(s*(X+1.8),-s*-2.55 if 0 else (-2.55 if g==0 else 2.55),z1),(s*(X+.5),-2.55 if g==0 else 2.55,z1)],1.05,ORANGE)
    [coin_(B,x,y,z0,a,1.8,1.9,.36) for x,y,a in((-2.95,-Y-.15,-90),(-2.,Y+.15,90))];coin_(B,X+.15,1.1,z0,0,1.8,1.6,.36)
    B.pres and B.lampes.append((-2.4,-1.,z1-.6,(2.2,1.9,1.5),8.,False))
# ---------- 7. la passerelle ----------
def passerelle(B):
    (x0,y0,z0),(x1,y1,z1)=PB.PONT;L=math.hypot(x1-x0,y1-y0)+.7;dz=(z1-z0)/2;r=R((0,0,0),N3(V3(L,0,dz*2)),(0,1,0));w=.85
    B.boite(r,-L/2,L/2,-w,w,-.06,0,PL,"xXyYzZ",fil='x');B.bloc(r,-L/2,L/2,-w,w,-.3,0);[B.boite(r,-L/2,L/2,s*w-.05,s*w+.05,-.34,-.06,PE,"xXyYzZ",GRIS) for s in(-1,1)]
    for s in(-1,1):
        garde(B,[r.p(-L/2+.3,s*w,0),r.p(L/2-.3,s*w,0)],1.05,JAUNE)
        if not B.loin: n=6;[B.tube([r.p(-L/2+L*i/n,s*w,-.3),r.p(-L/2+L*(i+.5)/n,s*w,-1.15),r.p(-L/2+L*(i+1)/n,s*w,-.3)],.03,PE,5,GRIS) for i in range(n)];B.tube([r.p(-L/2+L*.5/n,s*w,-1.15),r.p(L/2-L*.5/n,s*w,-1.15)],.035,PE,5,GRIS)
    voile_b(B,(-L*.22,-w-.06),(L*.12,-w-.06),.05,1.35,3,bute=True);h=-7.2
    for x in(-1.1,1.1):
        for y in(-w,w): B.tube([(x,y,h),(x,y,-.3)],.05,PE,6,GRIS);B.bloc(SOL,x-.07,x+.07,y-.07,y+.07,h,-.3,"xXyY")
    if not B.loin: [B.tube([(x,y,z),(X_,y2,z+1.9)],.025,PE,5,GRIS) for z in(h+.4,h+2.6,h+4.8) for x,y,X_,y2 in((-1.1,-w,1.1,-w),(1.1,w,-1.1,w),(-1.1,-w,-1.1,w))]
F={'entrepot_bf_ronde':ronde,'entrepot_bf_carre':carre,'entrepot_bf_parking':parking,'grue_bf_tour':grue,'entrepot_bf_base':base_vie,'entrepot_bf_coque_a':lambda B:coque(B,0),'entrepot_bf_coque_b':lambda B:coque(B,1),'entrepot_bf_pont':passerelle}
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        try:
            BATT.pop(n,None);P=Paquet();fab(P,n,F[n],5 if vite else 16);n in BATT and P.assets[n].update(battants=BATT[n][:len(BATT[n])//3 or 1]);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-900:],flush=True)
