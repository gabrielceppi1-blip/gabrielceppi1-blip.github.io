# The new movements of the second great ending: pret/anim_fin2.json + .bin (same format as anim_fin). python3 poses2.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from corps2 import *
D=S+'/v21/materiel/';OUTC={};ALL=[];CK={}
def add(n,L,speed=0,loop=1):OUTC[n]=[len(ALL),len(L),speed,loop];ALL.extend(c.mat() for c in L)
si,co=lambda t:math.sin(2*math.pi*t),lambda t:math.cos(2*math.pi*t)
BAR=V(0,1.14,-.38)                      # the bar in front of him: 1.14 m above his soles, .38 m ahead
# ---------- Standing in the bed of a pick-up ----------
N=60
def roule(t,g=0.,force=1.):
    "how the ground moves him: height, side, along, tips (four incommensurable shakes that close on N pictures)"
    a=t+g;return force*V(.016*si(3*a)+.010*si(5*a+.2)+.005*si(11*a),.020*si(2*a+.1)+.008*si(7*a),.014*si(2*a+.4)+.007*si(5*a)),force*V(.045*si(2*a+.35)+.02*si(5*a),.05*si(1*a+.2),.050*si(2*a+.1)+.018*si(7*a))
def debout(t,g=0.,pen=.10,tourne=0.,bas=.050,ecart=.20,force=1.,tete=(0,0),pieds=(.04,-.13)):
    "feet still on the floor, knees soft, the body swings"
    d,r=roule(t,g,force);c=C();h=V(d[1],.8952-bas+d[0],.03+d[2]);c.corps(h,pyr(pen*.3+r[0]*.3,tourne*.45,r[2]*.35),pyr(pen+r[0],tourne+r[1]*.5,-r[2]*.7),pyr(tete[0]+r[0]*.35,tete[1]+r[1]*.4,-r[2]*.15))
    c.jambe('L',(-ecart,.1016,pieds[1]),.20,genou=(-.22,0,-1));c.jambe('R',(ecart,.1016,pieds[0]+.13),-.32,genou=(.30,0,-1));return c
def tient(c,s,x,coude=None):
    "a hand on the bar, from above, thumb under it"
    k=-1 if s=='L' else 1;w,q=prise(s,BAR+V(x,0,0),(k*-.10,-.42,-.90),(0,-.90,.42),.046);return c.bras(s,w,q,coude or (k*.75,-.65,.35))
# One hand on the bar, the weapon ready in the other, muzzle up and out.
def benne_tient(t,g=0.,regard=.35):
    c=debout(t,g,.07,-.10,tete=(-.02+.03*si(t),regard*si(t+.1)+.05));d,r=roule(t-.03,g);c.arme(V(.235+d[1],1.115+d[0]*1.6,-.20+d[2]),n1((.20+r[2]*.5,.62+r[0],-.76)),(0,1,.3));c.droite((.75,-.55,.45));e=tient(c,'L',-.10);CK['tient']=e;return c
add('benne_tient',[benne_tient(i/N) for i in range(N)])
# The same, firing over the cab: stock at the shoulder, one hand on the bar; the shots shake him.
def tir(i,k=1.):return k*(math.exp(-(i%3)*1.1)),
def epaule(c,vise,pt,rec,cote=.0):
    q3=c.R[3];c.arme(c.X[I['R UpperArm']]+q3@V(-.055+cote,.012,-.205)+V(0,.004*rec,.020*rec)+np.array(pt),n1(vise));return c
def benne_tire(i,g=.37,main='bar'):
    t=i/N;c=debout(t,g,.17,-.30,.070,.21,.8,tete=(.08,.03));f=1 if (i%20)<14 else 0;k=f*math.exp(-(i%3)*.9);d,r=roule(t-.02,g);c.R[5]=c.R[5]@rot('Z',-.16);vise=(.02+.05*si(t)+r[2]*.25,-.075+.012*k+r[0]*.2,-1);epaule(c,vise,(0,0,0),k);c.droite((.85,-.55,.25))
    if main=='bar':CK['tire']=tient(c,'L',-.17)
    else:CK['vise']=c.gauche((-.5,-.85,.0))
    return c
add('benne_tire',[benne_tire(i) for i in range(N)])
add('benne_vise',[benne_tire(i,.71,'arme') for i in range(N)])
# Arm raised, the weapon at the end of it, he shouts to the others.
def benne_leve(t,g=.55):
    c=debout(t,g,.02,-.12,.04,.20,1,tete=(-.16+.04*si(2*t),.10*si(t)));k=.5+.5*si(3*t);c.epaule('R',.05,.30);c.arme(c.X[I['R UpperArm']]+V(.10+.03*si(2*t),.42+.085*k,-.10-.03*k),n1((.10+.12*si(3*t),.93,.28-.25*k)),(0,.2,1));c.droite((.9,.05,.1));CK['leve']=tient(c,'L',-.10);return c
add('benne_leve',[benne_leve(i/N) for i in range(N)])
# Shows something ahead with the whole arm, the weapon on his back.
def benne_montre(t,g=.2):
    c=debout(t,g,.06,.12,.045,.20,1,tete=(-.03,-.10+.12*si(t)));c.dos();a=c.X[I['R UpperArm']];w,q=prise('R',a+V(.10+.03*si(2*t),.10+.03*si(3*t),-.62),(.08,.10,-1),(-.2,-1,0));c.bras('R',w,q,(.8,-.8,.2));CK['montre']=tient(c,'L',-.10);return c
add('benne_montre',[benne_montre(i/N) for i in range(N)])
# Behind the heavy machine gun: both hands on its handles, braced; the gun shakes him.
def benne_mitraille(i,g=.8):
    t=i/N;c=debout(t,g,.13,0,.075,.23,.55,tete=(.07,0),pieds=(.02,-.02));k=math.exp(-(i%3)*.8)
    for s,q in(('L',-1),('R',1)):w,r=prise(s,V(q*.082,1.335,-.351+.006*k),(-q*.10,.10,-1),(-q,.05,-.15),.026);CK['mit'+s]=c.bras(s,w,r,(q*.85,-.75,.25))
    return c
add('benne_mitraille',[benne_mitraille(i) for i in range(N)])
# On the step of the armoured car, looking ahead: the left hand on the bar of the roof, the weapon in the right one. marchepied_g: the mirror, for the left side.
def marchepied(i,g=.15):
    t=i/N;d,r=roule(t,g,.8);c=C();c.corps(V(.02+d[1],.8952-.022+d[0]*.5,.02+d[2]),pyr(.05,.05,.02+r[2]*.3),pyr(.08+r[0]*.6,-.12,.02-r[2]*.5),pyr(.04,.02+.25*si(t),-.02));c.jambe('L',(-.09,.1016,-.13),.06,genou=(-.12,0,-1));c.jambe('R',(.10,.1016,.12),-.25,genou=(.25,0,-1))
    w,q=prise('L',V(-.41,1.85,-.12),(-.50,.85,-.12),(-.85,-.50,.05),.030);CK['march']=c.bras('L',w,q,(-.10,-.45,-.90));k=math.exp(-(i%3)*.9)*(1 if i%30<18 else 0)
    c.arme(V(.25+d[1],1.17+d[0],-.30+.012*k),n1((.16+.05*si(t),.03+.02*k,-1)));c.droite((.8,-.5,.5));return c
L=[marchepied(i) for i in range(N)];add('marchepied',L);add('marchepied_g',[c.miroir() for c in L])
exec(open(D+'poses/poses3.py').read()) if os.path.exists(D+'poses/poses3.py') else None
Z=np.zeros((len(ALL),69,4),'<f2')
for f,m in enumerate(ALL):Z[f]=m.reshape(69,4)
P=D+'pret/'
open(P+'anim_fin2.bin.tmp','wb').write(Z.tobytes());os.replace(P+'anim_fin2.bin.tmp',P+'anim_fin2.bin');open(P+'anim_fin2.json.tmp','w').write(json.dumps({'images':len(ALL),'clips':OUTC}));os.replace(P+'anim_fin2.json.tmp',P+'anim_fin2.json')
print(len(ALL),'images',len(Z.tobytes())//1024,'Ko');print({k:round(float(v),3) for k,v in CK.items() if v>.004} or 'every hand reaches',OUTC)
