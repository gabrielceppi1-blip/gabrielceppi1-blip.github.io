# One bed of noises for each shot (pret/fin2_<shot>.mp3), laid on finale2_plans.js and ev2.py. python3 lits2.py [shots…]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base2 import *
from ev2 import EV
MANQUE=set();ICI=lambda n:os.path.exists(D+n+'.mp3') if n.isdigit() else any(os.path.exists(p+n+'.mp3') for p in J)
_m=mets
def mets(T,n,*a,**k):
    if not ICI(n):MANQUE.add(n);return
    _m(T,n,*a,**k)
B={n:np.zeros((int((d+2.5)*SR),2),np.float32) for n,d in PL}
def tir(T,t,db=0,pan=0,g=0,grave=1.):
    "one shot of ours: crack, body, the air that moves"
    r=np.random.default_rng(int(abs(t)*1000)+g);n=int(.42*SR);x=np.arange(n)/SR;b=r.standard_normal(n);a=b*np.exp(-x*160)*1.3;c=filtre(np.stack([b*np.exp(-x*26)]*2,1),2400*grave,220)[:,0]*1.5;s=np.sin(2*np.pi*np.cumsum(60+90*np.exp(-x*40))/SR)*np.exp(-x*20)*.9;pose(T,pan2(np.stack([np.tanh((a+c+s)*1.4)]*2,1),pan).astype(np.float32)*.30*10**(db/20),t)
def rafale(T,t,n,cad=.075,db=0,pan=0,grave=1.):
    for i in range(n):tir(T,t+i*cad+G.uniform(-.004,.004),db+G.uniform(-1.5,.5),pan,i,grave)
def canon(T,t,db=0,pan=0,loin=.45,dl=-7):
    "a tank gun, then its shell that lands"
    boum(T,t,db+2,84,26,2.0,pan);k=int(abs(t)*100)%3;mets(T,('239135','127845','239135')[k],t-.01,db+1,(0,0,3.46)[k],2.6,.002,1.0,pan,G.uniform(.88,1.0));mets(T,'702245',t-.02,db-6,0,None,.002,.4,pan,.8);mets(T,'259300',t,db-6,0,2.6,.004,1.2,pan,1.15,2600);tir(T,t,db+3,pan,1,.6)
    if loin:boum(T,t+loin,db+dl,60,24,1.6,-pan*.6);mets(T,'121371',t+loin,db+dl-1,0,None,.004,.6,-pan*.6,.9)
def cri(T,t,db=0,d=2.0,r=.62,pan=0):
    "the giant: several throats, slowed down"
    mets(T,'398908',t,db,1.42,d,.05,.6,pan,r);mets(T,'489901',t+.12,db-4,0,d,.05,.6,pan-.2,r*.9);mets(T,'320345',t+.05,db-6,2.95,d,.05,.6,pan+.2,r*.8);n=int(d*SR);x=np.arange(n)/SR;s=np.sin(2*np.pi*np.cumsum(46+10*np.sin(x*2.2))/SR)*(1+.5*np.sign(np.sin(2*np.pi*23*x)));pose(T,bords(np.stack([s,s],1).astype(np.float32),.1,.6)*.10*10**(db/20),t)
def pas_geant(T,t,db=0,pan=0):boum(T,t,db,52,24,1.3,pan);mets(T,'531725',t-.02,db-6,0,.9,.005,.5,pan,.8,900);mets(T,'146778',t+.05,db-15,4.6,1.0,.05,.6,pan,.8,500)
def moteurs(T,t,d,db=0,fi=.1,fo=.15,r=1.,bas=2200):
    "lorries: three engines, never the same"
    mets(T,'406884',t,db,9,d,fi,fo,-.35,.86*r,bas);mets(T,'406884',t,db-3,5,d,fi,fo,.4,.68*r,bas*.7);mets(T,'quad_fort',t,db-7,0,d,fi,fo,.1,.62*r,bas*.8);mets(T,'pickup_arrive',t,db-6,.5,min(d,2.6),fi,fo,-.1,.9*r)
def chenilles(T,t,d,db=0,pan=0,cad=.105):
    mets(T,'329800',t,db+13,3.0+6*cad*9%1,d,.12,.15,pan-.2,.9,3800);mets(T,'161885',t,db+12,7,d,.12,.15,pan+.3,1.0)
    for i in range(int(d/cad)):mets(T,'enclume',t+i*cad+G.uniform(-.012,.012),db+(i%3)-1,0,.09,.002,.05,pan+(-1)**i*.25,G.uniform(.52,.72),2600)
def passe(T,t,db,s=1,r=1.):mets(T,'406889',t-1.0,db,4.05-1.0,2.0,.35,.55,[-.85*s,.85*s],r)
def klaxon(T,t,db,pan=0,r=1.,d=.6):mets(T,'131930',t,db,0,d,.02,.3,pan,.86*r,2800);mets(T,'546528',t+.06,db-5,0,d*.9,.02,.3,-pan,.8*r,2200)
def horde(T,t,d,db,de=3,bas=None,fi=.2,fo=.2,r=.9):mets(T,'669845',t,db,de,d,fi,fo,-.4,r,bas);mets(T,'25280',t,db-2,de+4,d,fi,fo,.45,r*.96,bas)
def jets(T,t,db,s=1):mets(T,'640505',t-4.05,db,0,None,.8,1.2,[-.4*s,.4*s],1.);mets(T,'349714',t+.12-1.05,db-3,0,4.0,.3,1.0,[.5*s,-.5*s],1.);boum(T,t-.05,db-5,58,34,1.0)
f=DUR
b=B['silence'];d=f['silence'];mets(b,'vent_brume',0,-19,2,d+.3,.5,.3);mets(b,'feu_boucle',0,-20,1,d+.2,.5,.3,-.35);mets(b,'braises_boucle',0,-25,1,d,.5,.3,.4);mets(b,'264449',.5,-29,3,2.2,.4,.8,.5,.95,2600);mets(b,'25280',d-1.25,-12,2.2,1.5,.05,.4,-.75,.80,2400)
b=B['encercle'];d=f['encercle'];e=EV['encercle'];c=e['clics'];horde(b,0,c[0]+.4,-12,3,None,.25,.3);mets(b,'669845',.2,-16,14,c[0]+.3,.6,.2,.7,.75);horde(b,c[0]+.2,d-c[0],-19,9,1300,.1,.2);mets(b,'vent_brume',0,-26,1,d+.2,.1,.2)
rafale(b,.05,5,.078,-6,.15);rafale(b,.70,6,.078,-6,-.2);rafale(b,1.34,5,.078,-6,.1);rafale(b,2.02,6,.078,-6,-.05)
for q in c:mets(b,'674568',q-.02,-4,0,None,.002,.05,.05);mets(b,'725402',q-.02,-8,0,None,.002,.05,.05)
mets(b,'701647',c[0]+1.2,-17,2,.6,.05,.25,-.1);mets(b,'415304',e['pistolet']-.5,-10,0,1.3,.02,.2,.15);mets(b,'r_p_culasse',e['pistolet']+.4,-11,0,None,.002,.1,.1)
b=B['phares'];d=f['phares'];e=EV['phares'];horde(b,0,d+.2,-16,3,2500,.05,.3,.85)
for i,(t,v) in enumerate([(e['un'],-11)]+[(e['dix']+k*.1,-14-k%2) for k in range(4)]+[(e['quarante']+k*.12,-14-k%2) for k in range(6)]):boum(b,t,v,130,70,.22,(-1)**i*.4);mets(b,'r_l_claque',t,v-9,0,None,.002,.05,(-1)**i*.4,.6)
mets(b,'406884',e['un'],-14,4,d,.6,.3,-.2,.72,900);moteurs(b,e['dix'],d-e['dix']+.2,-12,.9,.3,.95,1500);klaxon(b,e['klaxon'],-9,.15,1.,.5);klaxon(b,f['phares']-.45,-14,-.5,.85,.7);mets(b,'406889',e['quarante']+.2,-11,1.8,d-e['quarante'],.9,.2,-.3,.8,1700)
b=B['percee'];d=f['percee'];e=EV['percee'];a=e['atterrit'];mets(b,'406889',0,-3,3.0,a+.3,.02,.4,[.1,-.1],.46,1500);mets(b,'406884',0,-8,9,a+.3,.03,.4,0,.42,800);boum(b,.02,-2,72,26,2.2);mets(b,'669845',.1,-16,8,a,.3,.4,0,.45,900);mets(b,'237375',.5,-12,.3,1.5,.04,.6,.4,.5,1200);boum(b,.6,-8,80,40,.7,.4);boum(b,1.2,-9,80,40,.7,-.5);boum(b,a,-3,74,30,1.3);mets(b,'pickup_arrive',a-.05,-8,.5,2.2,.04,.4,-.2)
for i in range(3):passe(b,a+.45+i*.75,-8-(i%2),(-1)**i,[1.08,.95,1.14][i])
horde(b,a,d-a+.2,-19,18,None,.1,.2);rafale(b,a+.5,5,.09,-14,-.5,.7);rafale(b,a+1.3,6,.09,-14,.5,.7)
b=B['debout'];d=f['debout'];e=EV['debout'];t0=e['tous'];moteurs(b,0,d+.2,-13,.04,.15,1.05,2000);mets(b,'448975',0,-13,15,d+.2,.05,.2,.5,1.15);mets(b,'vent_brume',0,-22,2,d+.2,.05,.2,0,1.3)
for t,n_,p in((.0,4,-.4),(.55,3,.5),(1.15,4,-.2),(1.6,4,.4)):rafale(b,t,n_,.088,-12,p)
q=t0;k=0;le=min(d,e['lent'])
while q<le:mets(b,'165394',q,-7-(k%2),0 if k%2 else .3,min(1.5,le-q+.1),.01,.12,(.3,-.35)[k%2],(1.,.94,1.05)[k%3]);q+=1.25;k+=1
mets(b,'404334',t0,-9,4.6,le-t0+.1,.02,.12,-.2)
for i in range(int((le-t0)/.55)):rafale(b,t0+.04+i*.55,G.integers(4,8),.082,-8,(-.6,.5,-.3,.65)[i%4])
# The last seconds are slowed down, on the faces: the same guns, as heavy as doors.
if le<d:mets(b,'165394',le,-6,0,d-le+.1,.01,.1,.2,.60);mets(b,'404334',le,-9,7,d-le+.1,.02,.1,-.3,.60);rafale(b,le+.05,int((d-le)/.13),.13,-9,-.4,.55)
horde(b,t0,d-t0+.1,-21,3)
for i in range(4):boum(b,.4+i*1.35,-14,70,38,.35,(-1)**i*.3)
b=B['chars'];d=f['chars'];e=EV['chars'];w=e['mur'];moteurs(b,0,d+.1,-13,.05,.15,.72,900);boum(b,w,1,70,24,1.8,-.2);boum(b,w+.16,-5,96,40,.8,.2);mets(b,'121658',w,-7,0,2.2,.01,.6,-.2,.62);mets(b,'146778',w+.05,-9,4.7,1.8,.02,.8,.1,.95);mets(b,'494071',w+.03,-13,2.0,1.4,.02,.5,.2,1.2);chenilles(b,.0,d,-29)
for i,t in enumerate(e['tirs']):canon(b,t,1-i,(-.25,.3,.1)[i%3],.45 if t<d-.7 else 0)
# The whole army, on a front of a hundred and fifty metres: engines, tracks, horns, men, then the blades that come out of the dust.
b=B['armee'];d=f['armee'];e=EV['armee'];moteurs(b,0,d+.1,-8,.25,.15,1.,2600);mets(b,'406884',0,-10,12,d+.1,.4,.15,.7,.55,1000);mets(b,'406884',.3,-11,2,d-.2,.5,.15,-.7,.95,2600);chenilles(b,0,d,-26,-.2,.1);chenilles(b,.05,d,-27,.4,.13)
t=.55;i=0
while t<d-.5:passe(b,t,-6-(i%3),(-1)**i,(1.05,.88,1.18,.8,.97)[i%5]);boum(b,t,-10,66,32,.7,(-1)**i*.5);t+=.62 if t<e['helicos'] else .85;i+=1
for t,p,r in((.35,-.6,.94),(1.7,.6,1.),(2.9,-.3,.82),(4.1,.5,1.05),(5.3,-.6,.9)):
    if t<d-.6:klaxon(b,t,-14,p,r,.7)
boum(b,e['bosse'],-3,72,28,1.5);mets(b,'621374',.4,-16,.4,d-.4,.5,.3,-.4,1,3500);mets(b,'621372',1.2,-17,.6,d-1.2,.6,.3,.5,1,3500);mets(b,'448975',0,-15,9,d+.1,.1,.2,.5,1.1)
for i in range(6):rafale(b,.8+i*1.05,5,.085,-18,(-.7,.6,-.2,.8,-.5,.3)[i],.6)
h=e['helicos'];mets(b,'84472',h-1.6,-6,4.8,d-h+1.7,1.5,.15,[-.3,.2],.95,3500);mets(b,'84472',h-1.0,-8,6.2,d-h+1.1,1.2,.15,.6,1.07);mets(b,'helico_passe',h-.6,-7,0,None,.6,.4,[.6,-.6])
b=B['essaim'];d=f['essaim'];e=EV['essaim'];p=e['passe'];mets(b,'vent_brume',0,-24,2,d+.2,.1,.2);mets(b,'helico_vol',0,-16,0,p,.5,.8,0,.95,1600);mets(b,'84472',0,-12,4.6,p+.6,1.4,.6,-.2,.9,1700);mets(b,'84472',p-2.6,-8,5.2,4.0,1.6,.4,.3,1.04,2800);mets(b,'84472',p-1.7,-1,5.4,d-p+1.8,1.5,.12,[-.2,.3],.96);mets(b,'84472',p-1.2,-3,6.4,d-p+1.3,1.2,.12,.6,1.10);mets(b,'84472',p-.8,-3,7.2,d-p+.9,.9,.12,-.6,1.02);mets(b,'helico_passe',p-2.2,-7,0,None,1.,.7,[-.5,.4]);mets(b,'helico_passe',p-.7,-6,.4,None,.4,.3,[.6,-.6],1.1);boum(b,p,-6,52,28,1.4);boum(b,p+.7,-8,50,28,1.3)
b=B['cordes'];d=f['cordes'];mets(b,'84472',0,-9,8,d+.2,.02,.2,-.4,.92,3200);mets(b,'84472',0,-10,5.6,d+.2,.02,.2,.5,1.0,3200);mets(b,'helico_vol',0,-15,2,d+.2,.02,.2,0,.9)
for t,p in((.0,-.5),(.45,.5),(.9,-.1)):mets(b,'138981',t,-15,8+t,.7,.02,.4,p,1.25);mets(b,'68161',t+.1,-16,0,1.2,.05,.4,p,1.2)
for i,t in enumerate(EV['cordes']['pose']):mets(b,'atterrit_herbe',t,-10,0,None,.005,.1,(-.6,.5,-.1,.7)[i%4],G.uniform(.88,1.08));boum(b,t,-17,110,60,.18,(-.6,.5,-.1,.7)[i%4])
mets(b,'611449',.9,-11,.4,1.4,.03,.2,.5,.98)
b=B['ciel'];d=f['ciel'];mets(b,'vent_brume',0,-17,3,d+.2,.05,.2,0,1.2);mets(b,'138981',0,-14,7,d,.1,.3,-.4);mets(b,'701647',.1,-17,1,d,.1,.3,.5,.9);mets(b,'448975',0,-17,3,d,.1,.3,.2,1.2);mets(b,'avion',0,-21,0,d,.2,.3,.2,.8,700);mets(b,'404334',0,-26,6,d,.2,.3,0,.9,700)
for i,t in enumerate((.1,.7,1.3,1.9)):mets(b,'138981',t,-12,9+i,.7,.03,.4,(-.7,.6,-.2,.8)[i],1.1)
# The shields close round him; under their feet the ground. Silence. Then the forest opens.
b=B['colosse'];d=f['colosse'];e=EV['colosse'];g0=e['feu'];mets(b,'404334',0,-12,11.5,g0,.02,.06,-.3,.94);mets(b,'611449',0,-14,.5,g0,.02,.06,.5);rafale(b,.1,6,.08,-9,.05);rafale(b,.7,4,.08,-9,-.1);horde(b,0,g0+.1,-14,3,None,.03,.08);mets(b,'bottes',0,-15,.4,1.,.03,.1,-.2)
for i in range(12):t=.18+i*.055;boum(b,t,-15,150,85,.2,(i-5.5)/7);mets(b,'porte_fer2',t,-22,0,.3,.004,.1,(i-5.5)/7,1.3)
for i,t in enumerate(e['sol']):boum(b,t,(-1,3)[min(i,1)],46,22,1.5);mets(b,'146778',t+.03,-12,4.7,.9,.02,.6,0,.7,500);mets(b,'braises_boucle',t+.05,-16,2+t,.5,.01,.4,.3,1.3)
o=e['foret'];mets(b,'499570',o-.05,-13,0,2.2,.03,.8,[-.3,.5]);mets(b,'65290',o,-17,6,2.2,.1,.9,[.2,-.5])
for i,t in enumerate(e['arbres']):mets(b,('515313','494071','515312')[i%3],t,-9,(2.2,1.2,.6)[i%3],2.0,.02,.8,(.2,-.5,.6,-.7,.8,-.2)[i%6],G.uniform(.85,1.05));boum(b,t+.75,-7,70,34,.8,(.2,-.5,.6,-.7)[i%4])
for i,t in enumerate(e['pas']):pas_geant(b,t,i-1,(-.2,.2)[i%2])
mets(b,'bottes',o+.1,-15,0,1.4,.05,.3,.3,1.2);c=e['cri'];cri(b,c,4,1.4,.60);mets(b,'vent_brume',c+.1,-14,4,1.2,.15,.5,0,1.4);boum(b,c+.15,-3,44,24,1.5);j=e['leve'];mets(b,'121658',j,-8,.1,1.0,.05,.4,.1,.55);mets(b,'406884',j,-16,8,.8,.1,.2,.1,.6,900);t=e['jette'];mets(b,'338969',t-.05,-12,0,1.2,.02,.6,.1,.55);choc=e['choc'];l=max(.5,choc-t);w=np.stack([G.standard_normal(int(l*SR))]*2,1)*np.sin(np.linspace(0,np.pi,int(l*SR)))[:,None]**1.5;pose(b,pan2(filtre(w,800,140),[.1,-.4]).astype(np.float32)*.34,t);mets(b,'568834',t+.2,-11,0,l,.3,.3,[.1,-.4],.5)
def ecrase(b,t):boum(b,t,3,80,28,1.6,-.4);mets(b,'237375',t,-3,.05,2.4,.004,.6,-.4,.72);mets(b,'338969',t+.02,-5,0,2.4,.004,.6,-.3,.75);mets(b,'121658',t+.05,-6,0,2.4,.004,.6,-.3,.7);mets(b,'73198',t+.45,-14,0,1.5,.02,.5,-.6)
ecrase(b,choc)
b=B['feu'];d=f['feu'];e=EV['feu'];ecrase(b,choc-f['colosse']) if choc-f['colosse']>-1.2 else None;mets(b,'404334',0,-9,6.4,d+.2,.02,.1,.2,.97);mets(b,'404334',.1,-10,12,d,.02,.1,-.4,.9)
for k in range(int(d/2.1)+1):mets(b,'165394',k*2.1,-9,0,2.2,.01,.1,(-.5,.5,-.3)[k%3],(1.,.94,1.03)[k%3]);mets(b,'611449',.3+k*2.0,-11,.45,2.1,.02,.2,(.6,-.6,.4)[k%3],(1.,.95,1.04)[k%3])
for i,t in enumerate(e['tirs']):canon(b,t,-2,(-.5,.4,-.1)[i%3],.28,-4)
for i in range(int(d/.42)):t=.15+i*.42;mets(b,'521377',t,-10,0,1.2,.01,.4,(-.8,.7,-.3,.9,-.6)[i%5],G.uniform(.9,1.2));mets(b,'roquette',t+.1,-14,0,1.1,.02,.4,(.6,-.8,.4)[i%3],G.uniform(.95,1.2));boum(b,t+.5,-9,72,32,.7,(.3,-.3)[i%2])
cri(b,e['genou']-.1,-2,1.7,.66,.1);pas_geant(b,e['genou']+.75,1);cri(b,e['debout'],3,1.3,.58);mets(b,'84472',0,-14,6,d+.1,.05,.2,.2,1,2500);mets(b,'helico_passe',1.4,-11,0,None,.4,.5,[-.7,.7],1.05)
# The planes, the three waves of bombs coming nearer, then nothing.
b=B['rapaces'];d=f['rapaces'];e=EV['rapaces'];v=e['avions'];W3=e['bombes'];mets(b,'404334',0,-13,8,v+.2,.02,.6,.1,.97);mets(b,'165394',0,-14,0,.8,.02,.5,-.4);jets(b,v,-1);jets(b,v+.35,-3,-1);mets(b,'189446',v-7.27,-8,0,None,.6,.8,-.5,1.1);cri(b,e['cri'],-4,1.0,.6)
bo=W3[0];L=max(3.0,e['tombe']-bo+.3);x=np.zeros((int((L+2)*SR),2),np.float32)
for w,t0 in enumerate(W3):
    t0-=bo;v0=(-6,-3,0)[min(w,2)]
    for i in range(11):t=t0+abs(i-5)*.03+(i%2)*.05;p=(i-5)/7;boum(x,t,v0-(i%3),64,22,2.4,p);mets(x,('121371','108640','142598')[i%3],t-.02,v0-4-(i%2)*2,0,None,.004,.8,p,G.uniform(.74,1.1))
q=W3[-1]-bo;mets(x,'259300',q,0,0,5,.004,2.2,-.2,.82);mets(x,'156500',q+.1,-4,0,5,.004,2.2,.3,.8);mets(x,'146778',q+.3,-8,4.6,4.0,.3,2.0,0,.7)
y=np.arange(len(x))/SR;g=filtre(x,240);k=np.clip((y-q-.35)/.5,0,1)[:,None];x=(x*(1-k)+g*1.3*k)*np.interp(y,[0,q+.8,q+1.9,q+2.7,L+2],[1,1,.40,.0,0])[:,None];pose(b,x.astype(np.float32),bo)
n=int(2.8*SR);y=np.arange(n)/SR;s=(np.sin(2*np.pi*4180*y)+.5*np.sin(2*np.pi*4192*y))*np.interp(y,[0,.4,1.2,2.8],[0,1,.55,0]);pose(b,np.stack([s,s*.9],1).astype(np.float32)*.0125,W3[-1]+.6)
o=np.zeros((int(3.*SR),2),np.float32);cri(o,.0,-9,1.2,.46);boum(o,1.0,4,50,20,1.5);mets(o,'146778',1.03,-5,4.6,1.4,.02,.6,0,.7,700);pose(b,filtre(o,520)*1.05,e['tombe']-1.0)
# Ash. No music.
b=B['calme'];d=f['calme'];s0=EV['calme']['salut'];mets(b,'vent_brume',0,-34,3,d+.2,.8,.2,0,.8);mets(b,'braises_boucle',.2,-33,1,d,.8,.3,.3);mets(b,'701647',s0-.4,-24,3,.5,.05,.3,.1);mets(b,'r_p_sort',s0-.3,-27,0,None,.002,.1,.1,.8)
for i in range(8):mets(b,'701647',s0+.6+i*.24+G.uniform(-.05,.05),-29,1+i*.7,.3,.03,.2,(-.8,.6,-.4,.9,-.2,.3,-.6,.7)[i])
mets(b,'275988',d-1.8,-27,20,2.,.8,.2,.4)
b=B['base'];d=f['base'];mets(b,'328762',.05,-15,0,None,.01,.1,-.5,.92,5000);mets(b,'118341',.6,-18,1.6,1.8,.05,.2,.5,.95,4500);mets(b,'406884',0,-22,10,d,.2,.3,.3,.75,600);mets(b,'bottes',0,-19,0,d,.1,.3,.2)
for i in range(6):boum(b,.1+i*.38,-10-(i%3)*2,95,48,.5,(-.5,.4,0)[i%3])
mets(b,'138981',.3,-15,9,1.4,.1,.6,0,.85);mets(b,'448975',.9,-11,11.2,d-.8,.2,.2,.1);mets(b,'275988',0,-28,28,d,.2,.3,.4)
b=B['geant'];d=f['geant'];mets(b,'84472',0,-6,4.6,d+.1,.4,.1,0,.74);mets(b,'84472',.2,-9,4.9,d-.1,.4,.1,.3,.70);mets(b,'84472',0,-11,6,d,.5,.1,-.7,1.02);mets(b,'helico_vol',0,-13,0,d+.1,.4,.1,.6,1.0);mets(b,'162243',0,-14,6,d+.1,.6,.1,0,.8,900);mets(b,'helico_passe',.6,-9,0,None,.5,.6,[-.8,.6]);jets(b,1.0,-7);jets(b,1.6,-10,-1);moteurs(b,.5,d-.5,-21,.6,.3,.8,900);boum(b,d-.7,-10,60,32,.8)
def pas(b,t0,t1,db):
    for q in range(9):
        for i,(o,p) in enumerate(((0,0),(.17,-.35),(.31,.35))):
            t=q*.54+o
            if t0<=t<t1:boum(b,t-t0,db-3*(i>0),170,90,.09,p);mets(b,'pas'+str((q+i)%4),t-t0,db-6-3*(i>0),0,None,.002,.06,p)
b=B['rampe'];d=f['rampe'];mets(b,'162243',0,-19,14,d+.1,.02,.2,0,.72,600);mets(b,'helico_vol',0,-17,2,d+.1,.02,.2,.1,.72);mets(b,'845142',.0,-13,4.5,1.6,.05,.3,0,.95);boum(b,1.55,-10,90,42,.5)
for i in range(12):mets(b,'bottes',.75+i*.010,-20,.1,.22,.004,.1,(i-5.5)/7,1.1)
pas(b[int(1.4*SR):],0,d-1.4,-15)
b=B['marche'];d=f['marche'];mets(b,'162243',0,-24,20,d+.1,.02,.2,0,.62,450);mets(b,'helico_vol',0,-22,1,d+.1,.02,.2,.1,.6);pas(b,1.1,1.1+d,-13);mets(b,'448975',0,-22,0,d,.2,.2,-.6)
b=B['main'];d=f['main'];e=EV['main'];mets(b,'helico_vol',0,-28,1,d,.02,.5,.1,.5,700);mets(b,'448975',0,-23,4,d+.1,.1,.4,-.6);mets(b,'275988',0,-24,9,d+.1,.4,.1,.4);mets(b,'701647',.0,-18,6,.6,.03,.3,0);boum(b,.12,-17,120,70,.14);t=e['insigne'];mets(b,'701647',t-.6,-19,2,.7,.05,.3,.1);mets(b,'r_p_culasse',t,-23,0,None,.002,.05,.05,1.9,None,2500);mets(b,'r_p_culasse',e['passe'],-25,0,None,.002,.05,-.05,2.1,None,2500);mets(b,'701647',e['passe']+.3,-21,5,.5,.05,.3,-.1)
b=B['depart'];d=f['depart'];e=EV['depart'];c=e['vol'];z=e['tremble']
for i in range(4):t=.1+i*.42;boum(b,t,-15,150,80,.12,(-.15,.15)[i%2]);mets(b,'porte_fer2',t,-24,0,.25,.003,.1,(-.15,.15)[i%2],.7)
mets(b,'84472',0,-15,5,c+.2,.3,.1,.2,.55,900);mets(b,'84472',c,-9,5.2,d-c+.1,.12,.1,-.3,.80,2400);mets(b,'84472',c,-11,6.2,d-c+.1,.12,.1,.4,.86,2400);mets(b,'vent_brume',c,-18,2,d-c+.1,.1,.1,0,1.25);mets(b,'621374',c-.3,-12,.4,z-c+.9,.3,.5,-.4,1,3500);mets(b,'621372',c,-13,.6,z-c+.6,.3,.5,.5,1,3500);mets(b,'480778',c-.2,-14,2.7,z-c+.8,.3,.5,0);klaxon(b,c+.3,-19,-.4,.9)
for i in range(int((d-z)/.28)+1):boum(b,z+i*.28,-14+i*1.6,44,26,.9,(-.5,.5)[i%2])
# Two others.
b=B['retour'];d=f['retour'];e=EV['retour'];boum(b,0,2,56,22,2.2);mets(b,'146778',0,-6,4.6,3.0,.02,1.0,0,.75);t=e['foret']
for i in range(8):q=t+i*.26;mets(b,('515313','494071')[i%2],q,-9,(2.2,1.2)[i%2],2.0,.03,.8,(-.8,.8,-.5,.6,-.9,.9,-.3,.4)[i],G.uniform(.78,1.0));boum(b,q+.55,-7,68,32,.8,(-.7,.7)[i%2])
mets(b,'65290',t+.3,-15,6,3,.1,.8,[.4,-.4]);c=e['cri'];cri(b,c,3,1.8,.58,-.35);cri(b,c+.45,1,1.9,.50,.4);boum(b,c+.2,-3,44,24,1.6)
q=c-.9;i=0
while q<d:pas_geant(b,q,-1-(i%2),(-.6,.6)[i%2]);q+=.52;i+=1
horde(b,c+.6,d-c-.5,-14,3,None,.6,.15);mets(b,'bottes',c+.8,-14,0,d-c-.7,.2,.15,.2,1.2);klaxon(b,c+1.4,-13,-.4,1.05);klaxon(b,c+2.2,-13,.5,.9);mets(b,'sirene_loin',c+.5,-20,0,d-c-.4,.4,.2,0,1.1);mets(b,'84472',0,-16,6,d+.1,.05,.1,.2,.9,1800);moteurs(b,c+.9,d-c-.8,-14,.8,.1)
b=B['poursuite'];d=f['poursuite'];e=EV['poursuite'];sa=e['saut'];le=min(e['lent'],d);x=np.zeros_like(b)
moteurs(x,0,sa+.1,-9,.03,.05,1.18,3000);mets(x,'406884',0,-12,2,sa+.1,.05,.05,-.6,1.05,2600);chenilles(x,0,sa,-29,.3,.09);mets(x,'vent_brume',0,-20,2,d+.1,.05,.1,0,1.4)
t=.35;i=0
while t<sa-.3:passe(x,t,-7-(i%3),(-1)**i,(1.2,1.0,1.28,1.1)[i%4]);t+=.72;i+=1
t=.25;i=0
while t<sa:pas_geant(x,t,(-6 if t<3.1 else 0)-(i%2),(-.5,.5)[i%2]);t+=.45;i+=1
for k in range(int(sa/.95)):rafale(x,.3+k*.95,G.integers(5,9),.082,-10,(-.6,.6,-.2,.4)[k%4])
for k in range(3):mets(x,'165394',.5+k*2.0,-10,0,1.6,.01,.15,(.4,-.4)[k%2],(1.,.95)[k%2])
t=e['epave'];mets(x,'237375',t,-2,.05,1.6,.004,.4,.3,.85);mets(x,'338969',t,-6,0,1.6,.004,.5,.2,.7);boum(x,t,1,80,32,1.0,.2);mets(x,'568834',e['vole']-.75,-5,0,1.3,.3,.3,[.4,-.4],.7);boum(x,e['vole'],-7,60,30,.7);cri(x,3.2,1,1.5,.56,.1);klaxon(x,1.3,-15,.6,1.1);klaxon(x,5.2,-15,-.6,.95);b+=x
# The leap over the river: slowed down, engines that scream in the void, his roar right behind; then everything falls back on its wheels.
mets(b,'406889',sa,-3,3.4,le-sa+.1,.02,.15,[.2,-.2],.60,1700);mets(b,'406884',sa,-8,9,le-sa+.1,.02,.15,0,.45,900);boum(b,sa+.02,-2,70,26,2.0);cri(b,sa+.35,3,1.8,.46,.05);
for i,t in enumerate(e['sauts']):boum(b,t+.35,-4,62,26,1.0,(-.4,.4)[i%2]);mets(b,'406889',t-.25,-6,3.7,1.0,.15,.3,([-.6,.6],[.6,-.6])[i%2],.55+.06*i,1900)
mets(b,'84472',le-.9,-9,5.2,1.6,.3,.3,[-.3,.3],1.1);cri(b,e['cri'],1,.9,.6)
moteurs(b,le-.05,d-le+.15,-8,.03,.1,1.2,3000);boum(b,le,0,76,28,1.2);mets(b,'73198',le+.05,-13,0,1.0,.01,.4,.3);mets(b,'pickup_arrive',le,-8,.5,1.1,.02,.2,-.2);passe(b,le+.5,-6,1,1.2);rafale(b,le+.2,8,.082,-9,-.4)
b+=0
b=B['prise'];d=f['prise'];e=EV['prise'];t=e['main'];l=e['lache'];q0=e['dedans'];mets(b,'84472',0,-7,5.2,q0+.05,.03,.05,0,1.1);mets(b,'vent_brume',0,-18,2,q0,.03,.05,0,1.5);pas_geant(b,.12,0,-.3);pas_geant(b,.42,2,.0);cri(b,.45,0,1.0,.62)
boum(b,t,3,76,24,1.8);mets(b,'121658',t,-3,0,2.0,.004,.5,.1,.5);mets(b,'338969',t+.02,-5,0,2.0,.004,.5,-.1,.6);mets(b,'237375',t+.03,-8,.05,1.6,.004,.5,-.2,.6)
# Inside: the noise of the hold, the alarm, the metal that suffers; the big gun.
mets(b,'162243',q0,-8,8,l-q0+.15,.02,.1,0,1.1,1500);mets(b,'84472',q0,-14,6.4,l-q0+.15,.02,.1,.4,.92,900)
k=0;q=t+.45
while q<l+.1:n=int(.13*SR);y=np.arange(n)/SR;a=np.sign(np.sin(2*np.pi*(880 if k%2 else 660)*y))*np.minimum(1,np.minimum(y*200,(n/SR-y)*200));pose(b,filtre(np.stack([a,a],1),2600,500)*.028,q);q+=.26;k+=1
for q,r in((q0+.1,.32),(q0+1.2,.28),(l-.6,.36)):mets(b,'121658',q,-9,.4,1.2,.2,.5,(.4,-.4,0)[k%3],r,900);k+=1
z=e['tire'];cri(b,z+.7,-2,1.4,.54);mets(b,'165394',z,-2,0,l-z+.05,.01,.08,.05,1.05);rafale(b,z+.02,int((l-z)/.09),.09,-5,-.05,.8)
for i in range(int((l-z)/.18)):mets(b,'r_douilles',z+i*.18,-22,0,.3,.002,.1,(-.3,.4)[i%2],1.1)
cri(b,l-.05,2,1.2,.70,.1);mets(b,'568834',l,-8,0,1.2,.05,.4,[0,.2],.7);mets(b,'84472',l+.12,-6,7,d-l,.03,.1,0,1.0);boum(b,e['ecrase'],3,60,22,1.6);mets(b,'146778',e['ecrase'],-5,4.6,1.0,.01,.3,0,.7);mets(b,'494071',e['ecrase']-.05,-9,1.2,.9,.02,.3,-.3,.9)
b=B['ordre'];d=f['ordre'];e=EV['ordre'];mets(b,'162243',0,-21,20,d+.1,.03,.2,0,.62,420);mets(b,'helico_vol',0,-24,1,d+.1,.03,.2,.1,.55,600);t=e['ouvre'];mets(b,'r_m_ouvre',t,-13,0,None,.002,.1,-.1,.8);mets(b,'r_l_claque',t+.1,-14,0,None,.002,.1,.1,.8);mets(b,'701647',t-.2,-24,2,.6,.05,.3);mets(b,'r_verrou_ouvre',e['capot'],-14,0,None,.002,.1,.05,1.2)
t=e['presse'];mets(b,'403559',t-.02,-9,0,.5,.002,.1,.05,.8);mets(b,'r_l_claque',t,-8,0,None,.002,.05,.0,1.3)
b=B['bombe'];d=f['bombe'];t=EV['bombe']['lache'];mets(b,'vent_brume',0,-18,4,d+.05,.2,.05,0,1.5);mets(b,'avion',0,-24,0,d+.05,.2,.05,.2,.7,600);mets(b,'r_verrou_ar',t,-14,0,None,.002,.1,0,.55);boum(b,t,-15,80,40,.4)
# Then the wind alone, along its flanks: it falls faster and faster.
c=EV['bombe']['chute'];n=int((d-c)*SR);y=np.arange(n)/SR;w=np.stack([G.standard_normal(n),G.standard_normal(n)],1);w=filtre(w,1300,260)*np.linspace(.3,1.,n)[:,None]**1.5*(1+.25*np.sin(2*np.pi*(1.2*y+.5*y*y)))[:,None];pose(b,bords(w.astype(np.float32)*.13,.05,.02),c)
# White: nothing at all. Then the sound arrives, late.
b=B['champignon'];d=f['champignon'];t=EV['champignon']['souffle'];mets(b,'vent_brume',t-1.6,-34,2,1.6,1.2,.05,0,.7)
for q,v in((0,5),(.09,3),(.22,2)):boum(b,t+q,v,58,16,4.2,(0,-.3,.3)[int(q*10)%3])
mets(b,'259300',t,2,0,d-t+.1,.002,.5,0,.52);mets(b,'156500',t+.05,0,0,d-t+.05,.002,.5,-.3,.6);mets(b,'142598',t+.02,-2,0,d-t,.002,.5,.3,.6);mets(b,'146778',t+.5,-4,4.6,d-t-.3,.4,.3,0,.55)
n=int((d-t)*SR);y=np.arange(n)/SR;w=np.stack([G.standard_normal(n),G.standard_normal(n)],1);an=EV['champignon']['anneau']-t;w=filtre(w,190,24)*np.interp(y,[0,.3,1.5,an,d-t],[0,1,.6,1.7,1.4])[:,None]+filtre(w,1700,280)*np.interp(y,[0,1.5,an-1.4,an-.4,an,d-t],[0,.03,.22,.9,1.9,1.2])[:,None];boum(b,t+an,3,66,22,1.4);pose(b,w.astype(np.float32)*.55,t)
b=B['onde'];d=f['onde'];e=EV['onde'];t=e['choc'];i0=e['dedans'];i1=e['dehors'];z=e['rattrape'];mets(b,'146778',0,-6,4.6,t+.3,.02,.2,0,.55);boum(b,t,4,70,20,2.6);mets(b,'259300',t,-2,0,3.2,.002,1.0,0,.8);mets(b,'349905',i0-.02,-7,0,1.6,.002,.4,-.2,1.3);mets(b,'221528',t+.05,-9,0,None,.002,.3,.4,.9);mets(b,'121658',t+.05,-7,0,2.0,.004,.6,.2,.6)
n=int(d*SR);y=np.arange(n)/SR;w=np.stack([G.standard_normal(n),G.standard_normal(n)],1);dd=np.interp(y,[i0-.02,i0+.02,i1-.02,i1+.02],[0,1,1,0])[:,None];w=(filtre(w,1500,120)*(1-dd)+filtre(w,420,60)*1.6*dd)*np.interp(y,[0,t-.05,t+.08,2.2,z-.6,z,d],[.12,.30,1,.8,.65,.35,.10])[:,None]*(1+.35*np.sin(2*np.pi*3.1*y))[:,None];pose(b,w.astype(np.float32)*.42,0)
k=0;q=t+.25
while q<z+.3:v=.046 if i0<q<i1 else .022;n=int(.15*SR);y=np.arange(n)/SR;a=np.sign(np.sin(2*np.pi*(980 if k%2 else 740)*y))*np.minimum(1,np.minimum(y*200,(n/SR-y)*200));pose(b,filtre(np.stack([a,a],1),2800,500)*v,q);q+=.30;k+=1
mets(b,'412197',i0,-13,2.5,i1-i0,.01,.05,.4,1.1)
x=lit('84472');a=x[int(5.2*SR):int((5.2+d*1.2)*SR)];r=np.interp(np.arange(int(d*SR))/SR,[0,t,t+.8,i1,z-.4,z+.1,d],[1,1,.66,.58,.62,1.14,1.0]);i=np.minimum(len(a)-2,np.cumsum(r));j=i.astype(int);k=(i-j)[:,None];a=a[j]*(1-k)+a[j+1]*k;pose(b,bords(a*(.25/10**(rms(a)/20))*.42,.02,.1),0)
for i in range(7):mets(b,('494071','515312')[i%2],e['arbres']+i*.21,-9,(1.2,.6)[i%2],1.,.02,.4,(-.6,.6)[i%2],1.2)
mets(b,'121658',i0+.7,-9,.4,1.6,.25,.6,.3,.32,900);boum(b,e['arbres'],-3,64,28,1.0);boum(b,z,-4,60,30,1.0)
b=B['escorte'];d=f['escorte'];mets(b,'84472',0,-10,4.8,d+.1,.25,.2,0,.78,2600);mets(b,'84472',0,-12,5.6,d+.1,.3,.2,-.6,1.0,2200);mets(b,'84472',.2,-12,7,d,.4,.2,.6,1.08,2200);mets(b,'helico_vol',0,-15,0,d+.1,.2,.2,.2,1.0);mets(b,'vent_brume',0,-20,2,d+.1,.1,.2,0,1.2);jets(b,3.4,-5);mets(b,'146778',0,-17,8,d,.1,1.0,0,.55,300);moteurs(b,0,2.0,-12,.05,.15,1.05,2400);mets(b,'621374',0,-14,2,2.1,.1,.4,.3,1,3500);mets(b,'621372',0,-15,1,2.1,.1,.4,-.4,1,3500);klaxon(b,.35,-16,-.5,1.);klaxon(b,1.2,-17,.5,.9)
b=B['fin'];d=f['fin'];mets(b,'448975',0,-13,15,d,.2,1.2,-.1);mets(b,'621374',0,-17,2,d-.3,.3,1.8,-.4,1,3000);mets(b,'621372',.3,-18,1,d-.7,.4,1.8,.4,1,3000);mets(b,'480778',.1,-17,2.7,d-.4,.4,1.6,-.2);moteurs(b,0,d,-23,.3,1.5,.8,900);mets(b,'275988',0,-22,30,d+.6,.2,1.2,.3);mets(b,'helico_vol',0,-23,0,d-1.4,1.0,1.4,-.4)
klaxon(b,.7,-24,-.5,.9);klaxon(b,2.0,-25,.5,1.)
NIV={}
if __name__=='__main__' or os.environ.get('LITS'):
    voulu=sys.argv[1:] if __name__=='__main__' and len(sys.argv)>1 else list(B)
    for n in B:
        x=B[n][:int(DUR[n]*SR)+int(.10*SR)].copy();r=int(.09*SR);x[-r:]*=np.linspace(1,0,r)[:,None];x=vallee(x,1.4,.09,2600)[:len(x)] if n not in('ordre','eclair','prise') else x
        B[n]=place_voix(doux(x*1.12,.84,.55),DEB[n]);NIV[n]=(round(rms(B[n]),1),round(float(np.abs(B[n]).max()),2))
        if n in voulu:ecrit(B[n],MAT+f'pret/fin2_{n}.mp3',88)
    print('sons absents',sorted(MANQUE));print('lits (rms, crête)',{k:(float(a),b) for k,(a,b) in NIV.items()});print('octets',sum(os.path.getsize(MAT+f'pret/fin2_{n}.mp3') for n in B))
