# The other poses of the film. Everything is counted in pictures (30 a second).
INFO={}
def lerpG(A,B,k,arc=(0,0,0)):return A[0]*(1-k)+B[0]*k+np.array(arc,float)*math.sin(math.pi*k),slerp(A[1],B[1],k)
def lie(a,b,k):
    "between two hands or two feet: (place, turn)"
    return a[0]*(1-k)+b[0]*k,slerp(a[1],b[1],k)
def pend(c,s,bal=0.,ecart=0.):
    "an arm that hangs"
    q=-1 if s=='L' else 1;w=c.X[0]+V(q*(.268+ecart),-.055,-.05-bal);return w,main_(s,(q*-.05,-1,-.16-bal*.6),(-q,0,-.20))
def droit(t=0.,pen=.02,tete=(0,0),ecart=.12,hanche=0.,bas=.012,tourne=0.):
    "standing on the ground, breathing"
    s=si(t);c=C();c.corps((hanche,.8952-bas+.002*s,.005),pyr(pen*.3,tourne*.5,-hanche*.8),pyr(pen+.012*s,tourne,hanche*.6),pyr(*tete));c.jambe('L',(-ecart,.1016,-.06),.16,genou=(-.15,0,-1));c.jambe('R',(ecart,.1016,.06),-.24,genou=(.2,0,-1));return c
def genou(c0=None,y=.475,pen=.10,tourne=0.,tete=(0,0),d=(0,0,0),roule_=0.):
    "on the right knee, the left foot ahead"
    c=C();c.corps(V(.0+d[0],y+d[1],.06+d[2]),pyr(pen*.35,tourne*.5),pyr(pen,tourne,roule_),pyr(*tete));c.jambe('L',(-.15,.1016,-.33),.12,genou=(-.18,.2,-1));c.jambe('R',(.14,.135,.44),-.10,1.15,genou=(.10,-.8,-.6),orteil=-1.0);return c
RIFLE_BAS=lambda c:(c.X[3]+V(.10,-.29,-.25),n1((-.50,-.62,-.60)))
# ---------- The rope ----------
CORDE=V(0,0,-.255)
def corde_(t,deplie=0.):
    c=C();a=.10*si(t);c.corps(V(.012*si(t+.2),.90+.008*si(2*t),.045),pyr(-.10,a*.4,.03*si(t)),pyr(.02+.02*si(2*t),a,.04*si(t+.1)),pyr(.42+.05*si(t),a+.18*si(t+.3)))
    for s,q,y in(('R',1,1.70),('L',-1,1.44)):f=n1((-q*.5,.05,-.87));w,r=prise(s,CORDE+V(0,y,0),f,(-q*.87,0,.5),.026);c.bras(s,w,r,(q*.75,-.75,-.05))
    for s,q in(('L',-1),('R',1)):c.jambe(s,(q*(.062+.02*deplie),.150-.03*deplie+.06*(q>0)*(1-deplie),-.255+q*.045*(1-deplie)+.10*deplie),-q*.25,.35*(1-deplie)-.1,genou=(q*.55,.1,-1))
    c.dos();return c
add('corde',[corde_(i/48) for i in range(48)])
def arrive(i):
    if i<5:return corde_(i/48,i/5.)
    a=corde_(5/48,1.);k=cle(i,(5,0),(13,1));m=cle(i,(13,0),(25,1));haut=cle(i,(26,0),(38,1),(75,1));y=float(cle(i,(5,.90),(12,.60),(16,.62),(25,.475)));pen=float(cle(i,(5,.02),(12,.52),(25,.16),(38,.05)));tete=(float(cle(i,(5,.42),(12,.45),(25,.10),(38,-.50),(60,-.42),(75,-.50))),float(cle(i,(25,0),(38,.30),(58,-.25),(75,-.05))))
    c=C();c.corps(V(0,y,.045+.02*k),pyr(pen*.35,0),pyr(pen,-.12*m),pyr(*tete));pl=V(-.15,.1016,-.12)*(1-m)+V(-.15,.1016+.07*math.sin(math.pi*m),-.33)*m;pr=V(.14,.1016,.0)*(1-m)+V(.14,.135,.44)*m
    d=k if i<13 else 1;c.jambe('L',a.X[I['L Foot']]*(1-d)+pl*d,.12*d,-.05*(1-d),genou=(-.35,.2,-1));c.jambe('R',a.X[I['R Foot']]*(1-d)+pr*d,-.12,1.15*m,genou=(.35-.25*m,-.8*m,-1+.4*m),orteil=-1.0*m)
    # The weapon comes from the back, round the right side, into the hands.
    b=C();b.X=c.X;b.R=c.R;b.dos();g=float(cle(i,(14,0),(30,1)));p,v=RIFLE_BAS(c);z=C();z.arme(p+V(0,.05,-.02),n1((-.30,-.35,-.88)));c.g=lerpG(b.g,z.g,g,(.42,.02,.02))
    for s,q,y_ in(('R',1,1.70),('L',-1,1.44)):
        f=n1((-q*.5,.05,-.87));w,r=prise(s,CORDE+V(0,y_-.22*k,0),f,(-q*.87,0,.5),.026);bas=pend(c,s,.10,.10);l=float(cle(i,(8,0),(18,1)));w,r=lie((w,r),bas,l);n=float(cle(i,(17,0),(28,1)) if s=='R' else cle(i,(22,0),(33,1)))
        if n>0:
            G=c.g[1];h=prise('R',c.sur((0,-.043,.077)),G@V(0,-.31,-.951),G@V(-1,0,0),.032) if s=='R' else prise('L',c.sur((-.021,.011,-.225)),G@V(.62,-.34,-.70),G@V(.64,.77,.10),.013);w,r=lie((w,r),h,n)
        c.bras(s,w,r,(q*.75,-.7,.2))
    return c
add('corde_arrive',[arrive(i) for i in range(75)],0,0)
# ---------- Under the blast ----------
def couvre(t):
    v=.5+.5*si(2*t);c=genou(y=.470,pen=.62+.05*v+.02*si(7*t),tourne=-.10,tete=(.95+.05*v,-.12+.03*si(5*t)),d=(.006*si(5*t),.006*si(3*t),.02*v),roule_=.05+.02*si(3*t));h=c.X[5];w=h+V(.045+.006*si(7*t),.060,-.245);c.epaule('L',.35,.25);c.bras('L',w,main_('L',(.80,.42,-.10),(.10,-.15,1)),(-.75,-.25,-.75));c.arme(c.X[0]+V(.27,.16,-.22),n1((-.10,-.55,-.83)));c.droite((.7,-.2,.6));return c
add('accroupi_couvre',[couvre(i/60) for i in range(60)])
# ---------- The empty rifle, then the pistol ----------
VN=112;CH=68
def vide(i):
    k=lambda *K:float(cle(i,*K));clic=[8,13,18];q=sum(math.exp(-(i-f)*.9)*(i>=f) for f in clic)
    c=droit(i/90,k((0,.16),(20,.16),(34,.05),(60,.04),(92,.13)),(k((0,.07),(20,.07),(32,.52),(44,.50),(56,.02),(112,.03)),k((0,.0),(20,0),(32,.16),(44,.16),(56,.10),(80,0))),.17,k((44,0),(60,.03),(80,0)),.035,k((0,-.30),(20,-.30),(34,0),(62,-.18),(92,-.08)));c.R[5]=c.R[5]@rot('Z',k((0,-.16),(20,-.16),(30,0)))
    # Three places of the rifle: at the shoulder, held up to be looked at, hanging in front of the left hip.
    a=C();a.X=c.X;a.R=c.R;a.arme(c.X[I['R UpperArm']]+c.R[3]@V(-.055,.012,-.205)+V(0,-.004*q,.006*q),n1((.02,-.02-.012*q,-1)));b=C();b.arme(c.X[3]+V(.12,-.16,-.31),n1((-.62,.30,-.72)),(.55,.80,.05));p=C();sw=math.exp(-max(0,i-54)*.075)*math.sin((i-54)*.30)*(i>54);p.arme(c.X[3]+c.R[3]@V(-.03+.06*sw,-.345,-.205),c.R[3]@n1((-.36+.20*sw,-.90,-.10)),(.25,.1,-1))
    g=lerpG(a.g,b.g,k((20,0),(33,1)));g=lerpG(g,p.g,k((44,0),(55,1)));c.g=g;G=g[1];hr=prise('R',c.sur((0,-.043,.077)),G@V(0,-.31,-.951),G@V(-1,0,0),.032);hl=prise('L',c.sur((-.021,.011,-.225)),G@V(.62,-.34,-.70),G@V(.64,.77,.10),.013)
    if i==CH-1:INFO['pendu']=(np.linalg.inv(np.vstack([np.c_[c.R[3],c.X[3]-c.R[3]@H[3]],[0,0,0,1]]))@np.vstack([np.c_[c.g[1],c.g[0]],[0,0,0,1]]))
    # The holster on the right thigh, then the pistol in both hands.
    ho=c.X[0]+V(.215,-.13,-.02);z=C();z.arme(ho,n1((.02,-1,-.12)),(0,.1,-1));o=c.X[5]+V(.010,-.010,-.455);y=C();rec=0;y.arme(o,n1((-.01,-.03,-1)));mi=C();mi.arme(c.X[3]+V(.10,-.12,-.30),n1((-.05,-.12,-1)))
    if i>=CH:n=k((CH,0),(CH+10,1));g=lerpG(z.g,mi.g,n);c.g=lerpG(g,y.g,k((CH+9,0),(94,1)))
    F=(lambda c_:(lambda G:prise('R',c_.sur((0,-.071,.083)),G@V(-.10,.26,-.96),G@V(-1,0,0),.030))(c_.g[1]));main_h=F(z);w,r=hr if i<CH else F(c)
    if i<CH:w,r=lie(hr,main_h,k((45,0),(64,1)));w=w+V(.10*math.sin(math.pi*k((45,0),(64,1))),0,.02)
    CK['vide']=max(CK.get('vide',0),c.bras('R',w,r,(.75,-.5,.45) if i<92 else (.6,-.85,.2)))
    w,r=lie(hl,pend(c,'L',.12,.03),k((48,0),(60,1)))
    if i>=CH:G=c.g[1];w,r=lie((w,r),prise('L',c.sur((0,-.091,.060)),G@V(.24,.16,-.95),G@V(1,0,.22),.040),k((72,0),(90,1)))
    c.bras('L',w,r,(-.6,-.85,.15));return c
add('vide',[vide(i) for i in range(VN)],0,0);INFO['vide']=dict(clics=[8,13,18],lache=44,change=CH,vise=94,images=VN)
# He keeps the pistol up, breathing.
def vise_pistolet(t):
    c=droit(t,.13,(.03,.02*si(t)),.17,0,.035,-.08);c.arme(c.X[5]+V(.010,-.010+.004*si(2*t),-.455),n1((-.01+.03*si(t),-.03+.008*si(3*t),-1)));G=c.g[1];c.bras('R',*prise('R',c.sur((0,-.071,.083)),G@V(-.10,.26,-.96),G@V(-1,0,0),.030),(.6,-.85,.2));c.bras('L',*prise('L',c.sur((0,-.091,.060)),G@V(.24,.16,-.95),G@V(1,0,.22),.040),(-.6,-.85,.15));return c
add('vise_pistolet',[vise_pistolet(i/60) for i in range(60)])
# ---------- He is given a loaded rifle, and arms it ----------
def tend(i):
    k=lambda *K:float(cle(i,*K));e=k((0,0),(20,1),(48,1),(66,0));part=i>=36;c=droit(i/90,.05+.10*e,(.10,.05),.15,0,.03,.10-.25*e);b=c.X[3]+V(.02,-.06,-.24)*(1-e)+V(.04,-.02,-.50)*e;c.arme(b+V(0,-.10,0),n1((-.10,.97,-.18)),(0,.2,1));w,r=prise('R',c.sur((0,.0,-.16)),(-.80,.1,-.55),(-.5,.1,.85),.030);z=c.X[3]+V(.05,-.10,-.26);w2,r2=pend(c,'R',.12);n=k((40,0),(62,1));w,r=lie((w,r),(w2,r2),n);c.bras('R',w,r,(.7,-.8,.2));c.bras('L',*pend(c,'L',.02),(-.6,-.2,.8));return c
add('tend',[tend(i) for i in range(66)],0,0)
def arme_fusil(i):
    k=lambda *K:float(cle(i,*K));c=droit(i/90,k((0,.06),(12,.10),(30,.05),(76,.14)),(k((0,.12),(30,.42),(54,.40),(68,.06)),k((0,-.05),(40,.05))),.16,0,.03,k((0,-.2),(12,-.30),(30,0),(76,-.28)))
    a=C();a.arme(c.X[3]+V(-.04,-.10,-.50),n1((-.10,.97,-.18)),(0,.2,1));b=C();b.arme(c.X[3]+V(.13,-.14,-.27),n1((-.38,.16,-.92)),(.30,.95,0));z=C();z.X=c.X;z.R=c.R;z.arme(c.X[I['R UpperArm']]+c.R[3]@V(-.055,-.05,-.205),n1((-.02,-.12,-1)));tir=k((44,0),(49,1),(51,1),(53,0));c.g=lerpG(lerpG(a.g,b.g,k((12,0),(30,1))),z.g,k((56,0),(74,1)));G=c.g[1]
    hr=prise('R',c.sur((0,-.043,.077)),G@V(0,-.31,-.951),G@V(-1,0,0),.032);hl=prise('L',c.sur((-.021,.011,-.225)),G@V(.62,-.34,-.70),G@V(.64,.77,.10),.013);le=prise('L',c.sur((-.012,.062,.095+.085*tir)),G@V(.55,-.25,-.75),G@V(.45,-.85,0),.028)
    w,r=lie(pend(c,'R',.12),hr,k((0,0),(11,1)));c.bras('R',w,r,(.8,-.6,.3));w,r=lie(pend(c,'L'),hl,k((8,0),(24,1)));w,r=lie((w,r),le,k((32,0),(43,1),(52,1),(62,0)));c.bras('L',w,r,(-.7,-.6,.1));return c
add('arme_fusil',[arme_fusil(i) for i in range(78)],0,0);INFO['fusil']=dict(prend=12,claque=[49,53],donne=36)
# ---------- They cheer ----------
def bras_leve(t,deux):
    sa=abs(si(1.5*t+.1));c=droit(0,-.04,(-.24+.05*si(2*t),.12*si(t)),.17,.012*si(t),.030-.030*sa,.10*si(t));k=.5+.5*si(3*t);c.epaule('R',0,.32);c.arme(c.X[I['R UpperArm']]+V(.13+.03*si(2*t),.40+.09*k,-.08),n1((.12+.15*si(3*t),.92,.30-.3*k)),(0,.2,1));c.droite((.95,.05,.05))
    if deux:c.epaule('L',0,.32);c.bras('L',c.X[I['L UpperArm']]+V(-.17+.03*si(3*t),.42+.08*(1-k),-.06),main_('L',(-.05,1,.05),(.5,0,-1)),(-.95,.05,.05))
    else:c.bras('L',*pend(c,'L',.04,.02),(-.7,-.2,.7))
    return c
add('leve_bras',[bras_leve(i/60,1) for i in range(60)]);add('leve_bras2',[bras_leve(i/60,0) for i in range(60)])
# ---------- The slow salute: the weapon goes down in the left hand, the right one rises ----------
def salue(i,t=0.):
    k=lambda *K:float(cle(i,*K));e=k((22,0),(58,1));c=droit(t,.06-.075*e,(k((0,.10),(18,.06),(44,-.02)),0),.14-.05*e,0,.026-.02*e,k((0,-.20),(50,0)));a=C();p,v=RIFLE_BAS(c);a.arme(p,v);b=C();b.arme(c.X[3]+V(.085,-.325,-.215),n1((-.42,-.80,-.42)));c.g=lerpG(a.g,b.g,k((6,0),(34,1)));G=c.g[1];c.gauche((-.7,-.5,.35));h=c.X[5];s=(h+V(.236,.052,-.070),main_('R',(-.74,.60,-.30),(-.12,-.42,-.90)));hr=prise('R',c.sur((0,-.043,.077)),G@V(0,-.31,-.951),G@V(-1,0,0),.032);w,r=lie(hr,s,e);w=w+V(.13,-.02,-.10)*math.sin(math.pi*e);c.epaule('R',0,.12*e);CK['salut']=c.bras('R',w,r,V(.75,-.6,.35)*(1-e)+V(1,-.30,-.12)*e);return c
add('salut_lent',[salue(i) for i in range(66)],0,0);add('salut_tenu',[salue(66,i/60) for i in range(60)])
# ---------- The badge: from his chest to the other's hand. They stand 1.06 m apart. ----------
DN=120
def donne(i):
    k=lambda *K:float(cle(i,*K));c=droit(i/90,k((0,.0),(20,.05),(40,.04),(58,.09),(80,.08),(105,0)),(k((0,.05),(14,.45),(32,.40),(50,.22),(80,.10),(105,.02)),k((0,0),(14,.12),(34,.05),(50,0))),.13,0,.012,k((0,0),(24,.05),(56,-.22),(80,-.20),(110,0)));c.bras('L',*pend(c,'L'),(-.7,-.1,.8));u=c.R[3]
    A_=pend(c,'R');bad=c.X[3]+u@(V(-.090,1.350,-.185)-H[3]);B_=(bad+V(.128,-.020,-.055)+V(0,.004*si(i/6.)*(18<i<30),0),main_('R',(-.92,.20,.10),(.12,-.10,1)));m=V(.045,1.165,-.500);C_=(m+V(.055,.055,.125),main_('R',(-.35,-.36,-.86),(-.30,-.88,.20)))
    w,r=lie(A_,B_,k((0,0),(18,1)));w=w+V(.05,0,-.09)*math.sin(math.pi*k((0,0),(18,1)));n=k((30,0),(56,1));w,r=lie((w,r),C_,n);w=w+V(.05,-.02,-.05)*math.sin(math.pi*n);n=k((80,0),(104,1));w,r=lie((w,r),A_,n);CK['donne']=max(CK.get('donne',0),c.bras('R',w,r,(.8,-.75,.25)));return c
def recoit(i):
    k=lambda *K:float(cle(i,*K));c=droit(i/90+.4,k((0,.01),(40,.02),(58,.08),(90,.03)),(k((0,.03),(24,.18),(50,.30),(84,.52),(120,.50)),k((0,0),(50,-.06),(90,-.05))),.13,0,.014,k((0,0),(58,-.18),(90,0)));c.bras('L',*pend(c,'L'),(-.7,-.1,.8));A_=pend(c,'R');m=V(-.045,1.120,-.560);C_=(m+V(.075,-.035,.120),main_('R',(-.42,.10,-.90),(-.10,.99,.10)));D_=(V(.150,1.170,-.300)+V(0,.003*si(i/40.),0),main_('R',(-.72,.22,-.60),(-.10,.86,.50)))
    n=k((34,0),(58,1));w,r=lie(A_,C_,n);w=w+V(.03,0,-.05)*math.sin(math.pi*n);w,r=lie((w,r),D_,k((82,0),(106,1)));CK['recoit']=max(CK.get('recoit',0),c.bras('R',w,r,(.75,-.85,.25)));return c
Ld=[donne(i) for i in range(DN)];Lr=[recoit(i) for i in range(DN)];add('donne',Ld,0,0);add('recoit',Lr,0,0)
# He goes on looking at what lies in his hand.
add('regarde_main',[recoit(120+0*i) if 0 else (lambda c:c)(recoit(119)) for i in range(2)])
def dans(c,f,p,x,y):                     # a point of the right hand, at rest: f along the fingers, p out of the palm; the badge's face towards y (in the world), its top towards -x...
    Rb=c.R[17];pt=c.X[17]+Rb@(FIN['R']*f)+Rb@(np.cross(FIN['R'],n1(POU['R']-FIN['R']*(POU['R']@FIN['R'])))*-1*p);yy=n1(y);zz=n1(np.array(x,float)-yy*(np.array(x,float)@yy));q=np.stack([np.cross(yy,zz),yy,zz],1);W_=np.vstack([np.c_[q,pt],[0,0,0,1]]);B_=np.vstack([np.c_[Rb,c.X[17]-Rb@H[17]],[0,0,0,1]]);return np.linalg.inv(B_)@W_,pt
(a,pa),(b,pb)=dans(Ld[70],.160,.034,(0,0,-1),(0,1,.1)),dans(Lr[70],.104,.058,(0,0,1),(0,1,.05));INFO['insigne']=dict(sort=24,passe=72,images=DN,donneur=a,receveur=b);print('BADGE giver',pa.round(3),'receiver',(pb*V(-1,1,-1)+V(0,0,-1.06)).round(3))
# ---------- Up the ramp of the helicopter ----------
def rampe(i,n=22,v=1.02,pente=.646):
    t=i/n;th=math.atan(pente);N_=V(0,math.cos(th),math.sin(th));T_=n/30.;st=.60;L_=v*T_*st;c=C();c.corps(V(.018*si(t+.08),.8952-.060+.020*math.cos(4*math.pi*t+.6),.015),pyr(.16,.07*si(t+.25),.02*si(t)),pyr(.34,-.09*si(t+.25)),pyr(-.06,0))
    for s,q,d in(('L',-1,0.),('R',1,.5)):
        u=(t+d)%1
        if u<st:z=-L_*.58+L_*u/st;h=0;lv=-th+max(0,(u/st-.72)/.28)*.62
        else:w=(u-st)/(1-st);e=ease(w);z=L_*.42-L_*e;h=.135*math.sin(math.pi*w)**.9;lv=-th+.62*(1-w)-.10*math.sin(math.pi*w)
        a=V(q*.095,-z*pente+h,z)+N_*.1016;c.jambe(s,a,-q*.10,lv,genou=(q*.10,0,-1));k=math.cos(2*math.pi*(u+.08))
        o='R' if s=='L' else 'L';c.bras(o,*pend(c,o,.17*k+.05),(-q*.55,-.2,.8))
    c.dos();return c
add('monte_rampe',[rampe(i) for i in range(22)],1.02)
# ---------- Hanging on the outside of an armoured pick-up ----------
BARRE=V(-.43,1.50,-.10)                  # the bar, for the man on the RIGHT side: .43 m inwards, 1.50 m above the step, along the vehicle
def accroche(i,g=.3):
    t=i/N;d,r=roule(t,g,1.15);p=.20+.05*si(2*t)+r[2]*.5;c=C();c.corps(V(.10+d[1]*1.4,.8952-.055+d[0]*.8,.03+d[2]),pyr(.05,-.12,-p*.75),pyr(.10+r[0]*.6,-.42,-p),pyr(.05,-.30+.22*si(t),-p*.35))
    c.jambe('L',(-.10,.1016,-.15),.10,genou=(-.05,0,-1));c.jambe('R',(.085,.1016,.13),-.45,genou=(.45,0,-1));w,q=prise('L',BARRE,(-.62,-.10,-.78),(-.35,-.92,.0),.036);CK['accroche']=max(CK.get('accroche',0),c.bras('L',w,q,(-.15,-.9,.35)))
    k=math.exp(-(i%3)*.9)*(1 if i%30<20 else 0);u=c.R[3];c.arme(c.X[I['R UpperArm']]+u@V(.03,-.10,-.36+.014*k)+V(0,.01*si(2*t+.3),0),n1((.42+.10*si(t),.02+.03*k,-1)));c.droite((.75,-.70,.35));return c
L=[accroche(i) for i in range(N)];add('accroche_droite',L);add('accroche_gauche',[c.miroir() for c in L])
# ---------- Jumps down from a bed: the feet leave at picture 11, touch at 24. The body is moved by saut() of finale2_objets.js ----------
def saute(i):
    k=lambda *K:float(cle(i,*K));y=k((0,.86),(8,.60),(12,.885),(24,.84),(29,.52),(48,.83));pen=k((0,.08),(8,.55),(13,.16),(22,.12),(29,.62),(48,.16));air=k((11,0),(16,1),(20,1),(24,0));c=C();c.corps(V(0,y+.02*air,.04+k((0,0),(8,.10),(14,-.06),(29,.09),(48,0))),pyr(pen*.35,0),pyr(pen,-.18),pyr(k((0,.20),(8,.45),(20,.55),(29,.10),(48,0)),0))
    c.jambe('L',(-.15,.1016+.17*air,-.13-.18*air+.05*k((24,0),(30,1))),.15,.25*air+k((9,0),(12,.7),(15,.1)),genou=(-.25,.1,-1));c.jambe('R',(.15,.1016+.10*air,.08+.02*air),-.25,.30*air+k((9,0),(12,.7),(15,.1)),genou=(.3,.1,-1))
    c.arme(c.X[3]+V(.20,-.16+.05*air,-.27),n1((-.25+.2*air,-.18+.45*air,-1)));c.droite((.8,-.6,.4));G_=c.g[1];h=prise('L',c.sur((-.021,.011,-.225)),G_@V(.62,-.34,-.70),G_@V(.64,.77,.10),.013);v=(c.X[I['L UpperArm']]+V(-.36,.05+.10*air,-.14),main_('L',(-.75,.25,-.60),(.1,-1,-.1)));w,q=lie(h,v,k((6,0),(13,1),(24,1),(38,0)));c.bras('L',w,q,(-.6,-.8,.2));return c
add('saute_benne',[saute(i) for i in range(48)],0,0);INFO['saute']=dict(pousse=11,touche=24,images=48)
exec(open(D+'poses/poses4.py').read())
# ---------- The giant bends a knee, gets up again (from his own fall, stopped in time) ----------
_d=json.load(open(S+'/plusfin/perso.json'));_a,_n=_d['clips']['b_mort'][:2];_R=np.frombuffer(open(S+'/plusfin/anim.bin','rb').read(),'<f2').astype(float).reshape(-1,23,3,4)
class Brut:
    def __init__(s,m):s.m=m
    def mat(s):return s.m
def fige(x):
    i=int(x);k=x-i;A,B=_R[_a+i],_R[_a+min(_n-1,i+1)];o=np.zeros((23,3,4))
    for b in range(23):o[b,:,:3]=slerp(A[b,:,:3],B[b,:,:3],k) if k>0 and b<22 else A[b,:,:3];o[b,:,3]=A[b,:,3]*(1-k)+B[b,:,3]*k
    return o
add('b_genou',[Brut(fige(float(np.interp(i,[0,26,30,56,62,66,104],[0,27.5,28.2,28.8,28,27.5,0])+.35*math.sin(i*.42)*(30<i<56)))) for i in range(105)],0,0)
json.dump({k:({a:(b.tolist() if hasattr(b,'tolist') else b) for a,b in v.items()} if isinstance(v,dict) else v.tolist()) for k,v in INFO.items()},open(D+'sortie/poses.json','w'))
