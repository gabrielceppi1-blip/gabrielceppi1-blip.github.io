# The music of the whole film (pret/fin2_musique.mp3), cut like a trailer and laid on the figures of finale2_plans.js and of ev2.py. Run again whenever they change: python3 musique2.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base2 import *
from ev2 import EV
n=int((TOT+4)*SR);M=np.zeros((n,2),np.float32);E=lambda s:DEB[s]
def tr(id_,a,b,d,db,fi=.01,fo=.02,ton=0):
    "the piece a..b of a recording, made to last d seconds; its loudness brought to db (rms)"
    x=lit(id_)[int(a*SR):int(b*SR)];x=etire(x,(b-a)/d,ton)[:int(d*SR)+400];return bords(x*10**((db-rms(x))/20),fi,fo)
def monte(d,p=3,c=6500,b=900):m=int(d*SR);return (filtre(np.stack([G.standard_normal(m) for _ in 'gd'],1),c,b)*np.linspace(0,1,m)[:,None]**p).astype(np.float32)
def coda(T,a,t,l=1.0,d=2.6,vol=.36):
    "the piece stops dead but the place still rings: only the echo of its last second"
    q=a[-int(l*SR):];r=vallee(q,d,vol);r[:len(q)]-=q;pose(T,r,t+len(a)/SR-l)
GT=[tambour(1.6,104,46,1.3,.6,k) for k in range(3)];PT=[tambour(.8,150,82,.5,.8,k+10) for k in range(4)]
def roulement(T,a,b,pas=.2727,v0=.3,v1=.95):
    q=a;k=0
    while q<b-.02:w=(q-a)/(b-a);pose(T,pan2(PT[k%4]*(v0+(v1-v0)*w),(-.5,.5)[k%2]*.7),q);k+=1;q+=pas/2 if b-q<1.0 else pas
BAR=2.18182;T0=62.64;PLEIN=84.46         # « Epic Orchestral Battle »: a bar lasts 2.18 s; PLEIN: from there on everybody plays
# 1. Alone: one held note, a heart. The dread climbs and stops with his last round.
e=EV['encercle'];d=E('phares')+EV['phares']['un'];x=np.arange(int(d*SR))/SR;a=tenue(65.41,d,6,420)*.17+tenue(98.0,d,5,520,graine=9)*np.interp(x,[0,E('encercle'),d],[0,.3,1])[:,None]*.10;c=E('encercle')+e['clics'][0]
a=a[:len(x)]*np.interp(x,[0,.6,E('encercle')-.3,c-.05,c+.05,d-.3,d],[0,.7,1.0,1.9,.7,.5,0])[:,None];pose(M,a,0)
u=e['clics'][0]+.6;h=tenue(523.25,u,8,2600,.02,3)+tenue(554.37,u,8,2600,.0,4);h*=np.linspace(0,1,len(h))[:,None]**2*(.75+.25*np.sign(np.sin(2*np.pi*9*np.arange(len(h))/SR)))[:,None];pose(M,bords(filtre(h,4200,500),.1,.05)*.16,E('encercle')-.6)
t=.9
while t<d-.2:
    v=-12 if t<E('encercle') else -8 if t<c else -4;boum(M,t,v,64,40,.45);boum(M,t+.27,v-4,58,38,.4);t+=.98 if t<E('encercle') else .78 if t<c else .95
# 2. The headlights: three great strokes, then the drums run up to the leap.
e=EV['phares'];f=DUR['phares'];R=np.zeros((int((f+2)*SR),2),np.float32)
for q,v in((e['un'],.95),(e['dix'],.9),(e['dix']+.27,.75),(e['quarante'],1.05),(e['quarante']+.27,.75)):pose(R,GT[int(q*10)%3]*v,q)
roulement(R,e['quarante']+.55,f,.2727,.4);pose(R,cuivres(65.41,f-e['quarante']-.2,.5,.8)*.5,e['quarante']);pose(R,monte(1.6)*.15,f-1.6);pose(M,vallee(R,2.0,.32)*.62,E('phares'))
# 3. The army: from the leap to the moment the whole of it is seen; there, everybody plays, up to the silence.
D1=E('armee')-E('percee');k=int(np.clip(round(D1/BAR),4,10));pose(M,tr('527314',PLEIN-k*BAR,PLEIN,D1,-15.6,.004,.004),E('percee'));boum(M,E('percee'),-3,70,30,1.8);boum(M,E('debout'),-8,66,30,1.4);pose(M,monte(1.9)*.13,E('armee')-1.9)
b=E('colosse')+.0;D2=b-E('armee');k=max(5,round(D2/BAR+.25));a=tr('527314',PLEIN,PLEIN+k*BAR,D2,-13.0,.004,.012);pose(M,a,E('armee'));coda(M,a,E('armee'));boum(M,E('armee'),0,66,26,2.4);boum(M,E('essaim'),-3,64,28,2.0);boum(M,b-.02,-3,60,26,1.6)
for q in np.arange(E('armee'),E('essaim')-.1,D2/k):pose(M,GT[0]*.38,q)
# 4. Nothing. Then the giant: low brass for his steps, a great one when he roars, drums when he throws.
e=EV['colosse'];f=DUR['colosse'];Q=np.zeros((int((f+3)*SR),2),np.float32);o=e['foret']
pose(Q,cuivres(43.65,e['cri']-o-.15,.9,.75)*.55,o)
for i,q in enumerate(e['pas']):pose(Q,GT[0]*(.5+.18*i),q)
pose(Q,cuivres(32.70,1.3,.35,1.15),e['cri']);pose(Q,cuivres(46.25,1.1,.4,.95)*.55,e['cri']+.12);pose(Q,GT[1],e['cri']);pose(Q,cuivres(34.65,.8,.3,.9)*.85,e['jette']);pose(Q,GT[2]*.9,e['jette']);roulement(Q,e['jette']+.3,f,.2727,.35);pose(Q,monte(1.5)*.16,f-1.5);pose(M,vallee(Q,2.8,.30)*.68,E('colosse'))
# 5. Everything fires; the music breaks off with the first bomb.
bo=EV['rapaces']['bombes'][0];D3=DUR['feu']+bo;k=max(3,round(D3/BAR));z0=T0+29*BAR;pose(M,tr('527314',z0,z0+k*BAR,D3,-13.0,.004,.02),E('feu'));boum(M,E('feu'),-2,66,28,1.8);pose(M,monte(2.0,3,7500,700)*.2,E('rapaces')+bo-2.0)
# 6. The silence of the ash, one high note at its end; then the commander: warm, short. « Respect », a tone lower than it was written. Cut dead.
b=E('base');d=min(3.2,DUR['calme']*.7+.4);a=tenue(392.,d,8,1500,.012,7);a*=np.interp(np.arange(len(a))/SR,[0,d-.5,d],[0,1,0])[:,None];pose(M,vallee(a*.075,2.2,.4),b-d+.45)
P=.75;D4=E('retour')-b;k=int(np.clip(round(D4/(P*4)),5,10));fin4=93.03;a=tr('603711',fin4-k*4*P,fin4,D4,-15.2,.5,.006,-2);x=np.arange(len(a))/SR;a*=np.interp(x,[0,D4*.5,E('depart')-b,D4],[.72,.95,1.12,1.25])[:,None];pose(M,a.astype(np.float32),b);boum(M,E('depart'),-9,60,30,1.6)
# 7. Two others. First the ground again, then the fastest drums of the film: 172 strokes a minute, up to the moment the hand lets go.
b=E('retour');f=DUR['retour'];e=EV['retour'];Q=np.zeros((int((f+3)*SR),2),np.float32);boum(Q,.0,2,58,22,2.4);pose(Q,cuivres(32.70,1.5,.35,.95)*.75,e['foret']);pose(Q,GT[0]*.9,e['foret'])
pose(Q,cuivres(30.87,2.1,.4,1.2),e['cri']);pose(Q,cuivres(43.65,1.9,.5,1.0)*.6,e['cri']+.35);pose(Q,GT[1],e['cri']);pose(Q,GT[2],e['cri']+.35);roulement(Q,e['cri']+1.0,f,.2727,.3);pose(Q,monte(1.8)*.18,f-1.8);pose(M,vallee(Q,2.6,.28)*.68,b)
V=60/172.;L=DUR['poursuite']+EV['prise']['lache'];b=E('poursuite');Q=np.zeros((int((L+3)*SR),2),np.float32)
if os.path.exists(D+'868964.mp3'):
    q=lit('868964');q=q*10**((-12.5-rms(q))/20);l=len(q)//int(16*V*SR)*int(16*V*SR) or len(q);t=0.
    while t<L:pose(Q,bords(q[:min(l,int((L-t)*SR))],.004,.004),t);t+=l/SR
k=0;t=0.
while t<L-.02:                          # our own great drums and a stubborn low brass over it, thicker after the leap
    m=k%16;g=t>EV['poursuite']['saut'];h=t>DUR['poursuite']
    if m in(0,6,10) or g and m in(3,13):pose(Q,GT[k%3]*(.62 if m else .85),t)
    if g and k%2 or h:pose(Q,pan2(PT[k%4]*.40,(-.6,.6)[k%2]),t)
    if m in(0,3,6,10,12):pose(Q,cuivres({0:65.41,3:65.41,6:77.78,10:58.27,12:61.74}[m]*(1.0595 if h else 1),V*.85,.05,.75)*(.42 if not g else .55),t)
    k+=1;t+=V/1
for q,v in((0,.9),(EV['poursuite']['saut'],1.),(EV['poursuite']['geant'],.95),(DUR['poursuite']+EV['prise']['main'],1.1)):boum(Q,q,0,64,24,2.0);pose(Q,cuivres(32.70,1.4,.3,1.1)*v*.8,q)
h=tenue(622.25,DUR['prise'],8,3000,.02,3);h*=np.linspace(.15,1,len(h))[:,None]**1.5*(.7+.3*np.sign(np.sin(2*np.pi*11.47*np.arange(len(h))/SR)))[:,None];pose(Q,bords(filtre(h,4600,500),.2,.02)[:int(EV['prise']['lache']*SR)]*.17,DUR['poursuite'])
Q=Q[:int(L*SR)];Q=doux(Q*.98,.93);pose(M,bords(Q,.002,.006),b);coda(M,Q,b,.8,2.4,.34)
# 8. The case: one low note, a heart. The bomb: one thread of sound, high. Then nothing at all until the blast arrives.
b=E('ordre');f=DUR['ordre'];pr=EV['ordre']['presse'];x=np.arange(int((f+.3)*SR))/SR;a=(tenue(55.,f+.3,6,300,graine=11)*.17)[:len(x)]*np.interp(x,[0,1.0,pr-.05,pr+.25],[0,1,1.3,0])[:,None];pose(M,a,b);t=.5
while t<pr-.15:boum(M,b+t,-7,60,38,.5);boum(M,b+t+.28,-11,54,36,.4);t+=1.0
b=E('bombe');f=EV['bombe']['chute']+.35;x=np.arange(int(f*SR))/SR;a=(tenue(1174.7,f,6,3600,.006,13)*.030+tenue(587.3,f,6,1800,.0,14)*.035)[:len(x)]*np.interp(x,[0,.6,f-.4,f],[0,.6,1,0])[:,None];pose(M,vallee(a,1.2,.2)[:len(x)],b)
# 9. The blast, late. A chord as wide as the sky, that rises; the wave; the drums come back; the great theme when they come out of the dust.
b=E('champignon');so=EV['champignon']['souffle'];l=E('escorte')-b-so;x=np.arange(int(l*SR))/SR;a=sum(tenue(q,l,7,v,graine=30+i)[:len(x)]*w for i,(q,v,w) in enumerate(((49.0,500,.15),(73.42,700,.11),(98.0,900,.10),(146.83,1300,.075),(196.0,1700,.055))));a*=np.interp(x,[0,.35,1.6,l-.8,l],[0,.9,.75,1.35,.6])[:,None];pose(M,a.astype(np.float32),b+so);pose(M,vallee(cuivres(36.71,3.0,.6,1.1)*.62,3.2,.4),b+so);pose(M,GT[1]*.8,b+so)
o=E('onde');f=DUR['onde'];Q=np.zeros((int((f+2)*SR),2),np.float32);t=EV['onde']['choc'];k=0
while t<f-1.1:
    if k%8 in(0,3,6):pose(Q,GT[k%3]*.8,t);pose(Q,cuivres((73.42,73.42,69.30)[k%3],V*.9,.05,.7)*.40,t)
    pose(Q,pan2(PT[k%4]*.34,(-.6,.6)[k%2]),t);t+=V;k+=1
roulement(Q,f-1.1,f,.1744,.5,1.0);pose(Q,monte(2.2)*.18,f-2.2);pose(M,vallee(Q,2.4,.28)*.66,o)
# « Above The Sky »: its last three bars and its last chord, which falls on the title.
b=E('escorte');ti=E('fin')+EV['fin']['titre'];l=ti-b;k=max(2,round(l/3.));u=27.25;q=lit('716385');q=q*10**((-11.4-rms(q[3*SR:26*SR]))/20);r=(k*3.)/l;a=etire(q[int((u-k*3-.35)*SR):],r) if abs(r-1)<.09 else q[int((u-l-.35)*SR):];pose(M,bords(a,.30,.1),b-.35/r);boum(M,b,-3,62,26,2.2);boum(M,E('fin'),-6,62,28,1.8);boum(M,ti,-2,60,26,2.6)
x=np.arange(n)/SR;M*=np.interp(x,[0,TOT+1.2,TOT+3.9],[1,1,0])[:,None]
CIBLE_=-22.0;import base2;base2.CIBLE=CIBLE_;M=place_voix(doux(M*1.08,.88,.58),0.);ecrit(M,MAT+'pret/fin2_musique.mp3',112);np.save(MAT+'sons/f/musique.npy',M.astype(np.float16))
print('musique',round(n/SR,1),'s ; crête',round(float(np.abs(M).max()),3),'; octets',os.path.getsize(MAT+'pret/fin2_musique.mp3'));print({s:float(round(rms(M[int(DEB[s]*SR):int((DEB[s]+DUR[s])*SR)]),1)) for s in DUR})
print('par seconde',' '.join('%d'%-rms(M[i*SR:(i+1)*SR]) for i in range(int(TOT)+4)))
