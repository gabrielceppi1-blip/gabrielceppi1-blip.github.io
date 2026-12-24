# ---------- The last act: on the ramp of the helicopter ----------
# Lies on his belly at the edge, head towards -z, the floor at y = 0; the big gun fires down over the edge (the edge is at z = -.62; the muzzle points 35 degrees down).
def couche_tire(i):
    t=i/N;k=math.exp(-(i%3)*.7);s=.012*si(7*t)+.008*si(11*t);c=C();ventre=.155;b=rot('X',-math.pi/2+.10)
    c.corps(V(.02+s,ventre+.004*k,.34),b,rot('Y',.10)@rot('X',-math.pi/2+.36+.02*si(2*t)),pyr(.34+.03*si(3*t),.03+.05*si(t)))
    for q,x,z,g,r in(('L',-.20,1.17,(-.5,-.3,0),.55),('R',.30,1.08,(1,.1,-.2),-.75)):
        c.jambe(q,(x,.135,z),0,0,genou=g);B_=rot('Y',r)@rot('X',-math.pi/2+.10);c.R[I[f'{q} Foot']]=B_;c.R[I[f'{q} Toe0']]=B_@rot('X',.35);c.chaine(I[f'{q} Foot'],I[f'{q} Toe0'])
    ep=c.X[I['R UpperArm']];v=n1((-.02+.05*si(t),-.57+.03*si(2*t)+.012*k,-.82));c.arme(V(.105+s,max(.185,ep[1]-.045)+.004*k,ep[2]-.20+.018*k),v);CK['couche']=max(CK.get('couche',0),c.droite((.9,-.35,.25)));CK['couche2']=max(CK.get('couche2',0),c.gauche((-.9,-.30,.1)));return c
add('couche_tire',[couche_tire(i) for i in range(N)])
# Kneels behind him and holds him by the vest with the right hand; the left one holds on to the wall or the net, higher. The other's back is .30 m above the floor, .55 m ahead.
def retient(i):
    t=i/N;d=V(.018*si(3*t)+.010*si(7*t),.010*si(5*t),.020*si(2*t));c=genou(y=.46,pen=.62+.04*si(2*t),tourne=.22,tete=(.42+.05*si(t),.06),d=(d[0],d[1],d[2]),roule_=.10);w,q=prise('R',V(.03,.40,-.62)+d*.4,(-.15,-.75,-.65),(-.10,-.62,.78),.040);CK['retient']=max(CK.get('retient',0),c.bras('R',w,q,(.85,-.15,.45)));w,q=prise('L',V(-.62,1.22,.02),(-.75,.10,-.65),(-.62,-.10,.78),.030);CK['retient2']=max(CK.get('retient2',0),c.bras('L',w,q,(-.3,-.95,.2)));return c
add('retient',[retient(i) for i in range(N)])
# The case is held on the left forearm, against the belly: its middle at MAL. The right thumb goes down on the switch at picture 38.
MAL=V(0,1.02,-.335);AN=75
def appuie(i):
    k=lambda *K:float(cle(i,*K));t=i/90;c=droit(t,k((0,.05),(30,.09),(75,.08)),(k((0,.42),(26,.62),(40,.66),(75,.60)),0),.14,0,.02,k((0,0),(26,-.08)));w,q=prise('L',MAL+V(-.035,-.075,-.01),(.80,.0,-.60),(.10,.99,.05),.030);CK['mallette']=max(CK.get('mallette',0),c.bras('L',w,q,(-.55,-.85,.35)))
    a=k((0,0),(20,1));p=k((26,0),(34,.35),(38,1),(60,1),(75,.55));bt=MAL+V(.045,.042,.02);h=(bt+V(.045,.115-.045*p,.085),main_('R',(-.42,-.62,-.66),(-.86,-.10,.50)));w,q=lie(pend(c,'R'),h,a);w=w+V(.05,0,-.06)*math.sin(math.pi*a);CK['appuie']=max(CK.get('appuie',0),c.bras('R',w,q,(.85,-.70,.30)));return c
add('appuie',[appuie(i) for i in range(AN)],0,0)
# The commander shows the open case with both hands, then the cover goes up at picture 24.
def presente(i):
    k=lambda *K:float(cle(i,*K));t=i/90;a=k((0,0),(22,1),(75,1));c=droit(t,.04+.03*a,(k((0,.25),(26,.40),(44,.10)),k((0,0),(44,.02))),.14,0,.014,0);m=V(0,1.07,-.34-.06*a)+V(0,.03*a,0);w,q=prise('L',m+V(-.075,-.075,.0),(.62,.05,-.78),(.10,.99,.05),.030);CK['presente']=max(CK.get('presente',0),c.bras('L',w,q,(-.55,-.85,.35)));l=k((10,0),(18,1),(30,1),(42,0));bas=prise('R',m+V(.10,-.075,.02),(-.45,.10,-.89),(-.20,.97,.10),.030);cap=(m+V(.075,.135+.04*k((20,0),(26,1)),.085),main_('R',(-.35,-.55,-.75),(-.80,-.30,.50)));w,q=lie(bas,cap,l);CK['presente2']=max(CK.get('presente2',0),c.bras('R',w,q,(.75,-.80,.30)));return c
add('presente',[presente(i) for i in range(75)],0,0)
INFO['mallette']=dict(appuie=38,images=AN,couvercle=22,place=MAL.tolist(),place_presente=[0,1.10,-.40])
