"""plan3.py : le plan de la nouvelle map (dessine par nous). Repere : metres, x = est, y = nord, milieu en 0, cadre -1024..1024 ; tour en degres, sens inverse des aiguilles.
Donne LIEUX, COTE, RIVIERE, RAIL, ROUTES (lignes sans hauteur sauf rail et autoroute), COINS. python3 plan3.py -> plan3.json"""
import math,json,os,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.ndimage import gaussian_filter1d as g1, map_coordinates
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
N=2561;R=1280
def bruit(x,y,g=0):
    """grain doux 0..1, une bosse par unite (tableaux numpy)"""
    x=np.asarray(x,float);y=np.asarray(y,float);i=np.floor(x);j=np.floor(y);f=x-i;h=y-j;i=i.astype(np.int64);j=j.astype(np.int64)
    def de(a,b):
        k=(a*374761393+b*668265263+(g*997+13)*1274126177)&0xffffffff;k=((k^(k>>13))*1103515245)&0xffffffff;k=((k^(k>>16))*1540483477)&0xffffffff;return ((k^(k>>15))&0xffffffff)/4294967296.
    u=f*f*f*(f*(f*6-15)+10);v=h*h*h*(h*(h*6-15)+10);return (de(i,j)*(1-u)+de(i+1,j)*u)*(1-v)+(de(i,j+1)*(1-u)+de(i+1,j+1)*u)*v
# nom, ce que c'est, x, y (avant detente), demi-long, demi-large, tour, altitude, S(erre) / O(uvert), couleur du plan
L0=[("PIERRE-FENDUE","carrière",-440,830,104,84,34,62,'O','#b9ab93'),("MORTE-LUNE","manoir",-330,500,90,76,-19,57,'O','#c9a25e'),("FORT-SILENCE","forteresse ronde",10,820,118,118,0,86,'S','#a79c8c'),
("HAUTE-TENSION","centrale",300,610,126,102,41,46,'S','#9db3bd'),("BOIS-DEBOUT","scierie",690,690,112,66,-47,74,'S','#b98a56'),
("COUDE-À-COUDE","hameau de bois",-880,250,104,74,63,30,'S','#a9764a'),("COUP-FRANC","stade",-560,130,126,104,-14,27,'O','#7fae62'),("GARDE-À-VOUS","caserne",-690,545,92,78,22,49,'S','#8d9465'),
("BÉTON-FRAIS","chantier",0,480,122,100,-31,24,'S','#d9a441'),("SANG-FROID","hôpital",60,215,94,80,12,23,'O','#dfe4e2'),("BOTTE-D'OR","serres et ferme",650,340,124,72,17,53,'O','#c8bb5a'),
("CLAIR-ALLÉE","lotissement moderne",420,-740,108,82,-28,36,'O','#e2c9a6'),("PLEIN-PHARE","station-service",-210,215,92,74,38,30,'O','#5fa7c9'),("VERTIGE","centre-ville",130,-95,130,112,24,9.5,'S','#c4b3a8'),
("GARE-MINUIT","gare",430,90,136,60,-21,20,'S','#b9745c'),("DERNIER-RANG","école",110,-440,92,74,-37,28,'O','#d98c5f'),("TÔLE-FROIDE","entrepôts",810,30,122,104,-58,36,'S','#7f9db5'),
("GRAND-FRISSON","fête foraine",-190,-690,96,84,9,24,'O','#e08a8a'),("CENT-MARCHES","grande place",-250,-60,92,84,-8,19,'O','#d8cdb4'),("BONNE-AFFAIRE","marché couvert",-150,-350,86,72,52,6,'S','#cf7d4e'),
("BRAISE-NOIRE","zone industrielle",440,-290,132,106,6,19,'S','#9a8f8a'),("VENT-DEBOUT","aérodrome",790,-480,146,66,-33,31,'O','#aeb7ad'),
("MARÉE-BASSE","bord de mer",90,-800,118,60,-3,4.8,'O','#e9d59b'),("PORT-ROUILLE","port",-440,-560,140,80,205.5,3.2,'S','#b0674a')]
# formes qui ne sont ni rondes ni carrees : morceaux (u, v, demi-long, demi-large, tour) dans le repere du lieu
FORME={"PIERRE-FENDUE":[(-52,-14,52,58,18),(14,16,60,50,-8),(66,-10,40,52,-28)],"HAUTE-TENSION":[(-34,8,88,86,0),(74,-36,52,58,6)],"BOIS-DEBOUT":[(-30,-6,80,56,0),(58,12,54,48,14)],"COUDE-À-COUDE":[(-60,-18,46,48,24),(0,12,54,50,0),(62,-14,44,50,-22)],
"SANG-FROID":[(-22,0,70,78,0),(56,-32,40,44,0)],"BOTTE-D'OR":[(-54,10,68,56,8),(56,-10,68,52,-6)],"CLAIR-ALLÉE":[(-54,-16,54,58,20),(8,14,58,54,0),(64,-10,44,60,-18)],"PLEIN-PHARE":[(-26,12,64,56,0),(44,-20,48,46,24)],
"VERTIGE":[(-20,14,108,92,0),(66,-54,62,54,10)],"DERNIER-RANG":[(-26,8,62,62,0),(44,-26,48,42,0)],"TÔLE-FROIDE":[(-8,-2,112,84,0),(48,50,62,48,8)],"BONNE-AFFAIRE":[(-22,6,62,62,0),(42,-14,44,50,16)],"GRAND-FRISSON":[(-28,14,66,64,0),(42,-24,54,52,30)],
"BRAISE-NOIRE":[(-40,20,90,82,0),(68,-30,62,72,-7)],"MARÉE-BASSE":[(-70,4,54,48,-13),(0,-7,56,48,0),(70,4,54,46,15)],"BÉTON-FRAIS":[(-30,-14,88,80,0),(62,34,58,62,-12)],"GARDE-À-VOUS":[(-18,0,74,74,0),(48,20,44,50,18)],"MORTE-LUNE":[(0,0,84,62,0),(-20,-30,50,46,20)],"CENT-MARCHES":[(0,0,84,70,0),(0,0,62,84,0)],"PORT-ROUILLE":[(-10,4,130,70,0),(70,28,66,56,-12)]}
# petits lieux : ceux qui ont une place a eux, puis ceux qui se posent au milieu des grands vides
P0=[("LE PHARE","phare",-925,-845,28,24,10,30),("LE RADEAU","îlot, pontons",-735,-262,36,28,28,5.5),("LES CABANONS","plage",-255,-845,32,24,-14,5),("LE BUNKER","béton",505,-960,30,25,-28,26),("L'ANTENNE","grand mât",905,505,28,24,18,96),("LA MINE","galeries",330,930,33,27,-32,92),("LES ÉOLIENNES","colline",-1010,40,33,24,34,44)]
PLUS=[("LE CARREFOUR","arrêt de bus",30,26,-23),("LE KIOSQUE","petit parc",32,27,12),("LE VIEUX MOULIN","moulin",32,27,29),("LE TERRAIN VAGUE","ferraille",35,28,-26),("LE TRANSFO","pylônes",30,25,28),("LA CITERNE","château d'eau",28,25,-14),("LE PONT CASSÉ","ancienne route",34,25,22),("LE LAVOIR","sources",31,26,-10),
("LA CASSE","épaves",36,29,-12),("LE BELVÉDÈRE","point de vue",28,23,12),("LE SILO","grain",28,25,19),("LES GRADINS","ruines",32,26,8),("LA GUÉRITE","barrage",28,24,-31),("LE POTAGER","cabanes",32,26,15),("LE BASSIN","retenue",34,27,-18),("LA CROIX","calvaire",27,23,-20),("LES TUYAUX","gros tubes",35,27,-9),("LA CLAIRIÈRE","grands pins",32,27,-12),
("LE REFUGE","chalet",30,25,-15),("LA BERGERIE","enclos",33,28,-21),("LES RUCHERS","prairie",30,25,33)]
import re as _re
def tasse(z): return round(z if z<=14 else 14+(z-14)*.60 if z<60 else 41.6+(z-60)*.50,1)
ALT={'VERTIGE':12.,'GARE-MINUIT':20.,'SANG-FROID':19.}
class Lieu:
    def __init__(s,n,q,x,y,a,b,t,z,g='O',c='#cdbb92'): s.petit=a<40;s.nom,s.quoi,s.x,s.y,s.a,s.b,s.tour,s.z,s.genre,s.coul=n,q,float(x),float(y),a,b,t,z,g,c;s.rond=n=='FORT-SILENCE';s.k=sum(map(ord,n))%97;s.mor=FORME.get(n) or [(0,0,a,b,0)]
    def loc(s,x,y): c,d=math.cos(math.radians(s.tour)),math.sin(math.radians(s.tour));x=x-s.x;y=y-s.y;return x*c+y*d,-x*d+y*c
    def monde(s,u,v): c,d=math.cos(math.radians(s.tour)),math.sin(math.radians(s.tour));return s.x+u*c-v*d,s.y+u*d+v*c
    def netl(s,u,v):
        if s.rond: return np.hypot(u,v)-s.a
        o=1e9
        for cu,cv,a,b,t in s.mor: c,d=math.cos(math.radians(t)),math.sin(math.radians(t));p=(u-cu)*c+(v-cv)*d;q=-(u-cu)*d+(v-cv)*c;r=min(a,b)*.5;p=np.abs(p)-a+r;q=np.abs(q)-b+r;o=np.minimum(o,np.hypot(np.maximum(p,0),np.maximum(q,0))+np.minimum(np.maximum(p,q),0)-r)
        return o
    def net(s,x,y): return s.netl(*s.loc(x,y))
    def d(s,x,y):
        """bord irregulier, mange par vagues"""
        u,v=s.loc(x,y);w=(bruit(u*.028+s.k,v*.028)-.5)*(5 if s.petit else 13)+(bruit(u*.09,v*.09+s.k)-.5)*4;return s.netl(u,v)+w*(.35 if s.nom=='TÔLE-FROIDE' else 1)
    def tour_de(s,n=72):
        A=2*math.pi*np.arange(n)/n;L=np.arange(2,230,1.5);x=s.x+L[None]*np.cos(A)[:,None];y=s.y+L[None]*np.sin(A)[:,None];k=s.net(x,y)<0;i=k.shape[1]-1-np.argmax(k[:,::-1],1);return np.c_[s.x+L[i]*np.cos(A),s.y+L[i]*np.sin(A)]
GRANDS=[Lieu(*l) for l in L0];LIEUX=GRANDS+[Lieu(*l) for l in P0];NOM={l.nom:l for l in LIEUX}
for l in LIEUX: l.z=ALT.get(l.nom,tasse(l.z))
def ecarts(P): 
    n=len(P);G=np.full((n,n),1e9);V={}
    for i in range(n):
        for j in range(i+1,n):
            d=np.hypot(P[i][:,None,0]-P[j][None,:,0],P[i][:,None,1]-P[j][None,:,1]);k=np.unravel_index(d.argmin(),d.shape);G[i,j]=G[j,i]=d[k];V[i,j]=P[j][k[1]]-P[i][k[0]]
    return G,V
# ---------- la forme de la terre : un haricot penche, la mer au sud et a l'ouest, une baie profonde, les montagnes en arc au nord-est ----------
from scipy import ndimage as nd
TERRE=[(-150,1400),(-190,1230),(-300,1120),(-450,1065),(-590,1010),(-680,920),(-790,830),(-900,760),(-925,650),(-880,540),(-930,440),(-1055,380),(-1120,250),(-1125,90),(-1060,-20),(-950,-55),(-850,-25),(-740,-35),(-640,-95),(-520,-165),(-420,-190),(-345,-255),(-352,-345),(-440,-420),(-560,-478),(-650,-560),(-770,-640),(-880,-730),(-985,-800),(-1010,-885),(-925,-935),(-800,-880),(-680,-800),(-560,-775),(-470,-830),(-380,-925),(-260,-950),(-130,-905),(0,-868),(140,-862),(270,-895),(370,-975),(450,-1065),(570,-1080),(650,-1000),(690,-885),(780,-790),(900,-760),(1010,-810),(1110,-770),(1160,-650),(1230,-560),(1400,-520),(1400,1400)]
ARC=[(-260,1400),(-150,1215),(20,1085),(240,1050),(450,1010),(640,925),(800,810),(920,660),(1000,480),(1035,270),(1060,60),(1075,-150),(1110,-340),(1250,-470),(1400,-520)]
ILOT=[(-795,-250),(-770,-205),(-715,-198),(-668,-232),(-662,-285),(-700,-325),(-760,-318)]
def catmull(P,ferme,pas=.06):
    P=np.array(P,float);n=len(P);O=[]
    for i in range(n if ferme else n-1):
        a,b,c,d=(P[(i+k)%n] if ferme else P[min(max(i+k,0),n-1)] for k in(-1,0,1,2));s=np.arange(0,1,pas)[:,None];O.append(.5*(2*b+(c-a)*s+(2*a-5*b+4*c-d)*s**2+(3*b-a-3*c+d)*s**3))
    return np.concatenate(O+([] if ferme else [P[-1:]]))
def ride(P,am,ferme=False):
    """la ligne tremble : anses et pointes"""
    P=ligne_droite(P,6);d=np.gradient(P,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;x,y=P.T;w=(bruit(x*.0085+3,y*.0085,21)-.5)*am*2+(bruit(x*.022,y*.022,22)-.5)*am*.9+(bruit(x*.07,y*.07,23)-.5)*am*.32;q=NOM['PORT-ROUILLE'];w=w*np.clip((np.hypot(x-q.x+40,y-q.y-90)-150)/80,0,1);return np.c_[x-d[:,1]*w,y+d[:,0]*w]
def ligne_droite(P,pas): s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=np.linspace(0,s[-1],int(s[-1]/pas)+1);return np.c_[np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1])]
def dans_poly(P,x,y):
    from PIL import Image,ImageDraw
    n=x.shape[0];e=(x[0,-1]-x[0,0])/(n-1);im=Image.new('L',(n,n));ImageDraw.Draw(im).polygon([((a-x[0,0])/e,(b-y[0,0])/e) for a,b in P],fill=1);return np.asarray(im)>0
_c=np.arange(-1480,1481,4.);_x,_y=np.meshgrid(_c,_c)
COTEP=ride(catmull(TERRE,True),26);ARCP=ride(catmull(ARC,False),20);ILOTP=ride(np.r_[catmull(ILOT,True),[ILOT[0]]],5)
_m=dans_poly(COTEP,_x,_y)|dans_poly(ILOTP,_x,_y);COG=(nd.distance_transform_edt(_m)-nd.distance_transform_edt(~_m))*4.
_m=dans_poly(np.r_[ARCP,[(1480,1480),(-260,1480)]],_x,_y);ARG=(nd.distance_transform_edt(~_m)-nd.distance_transform_edt(_m))*4.
def _lis(G,x,y): x=np.asarray(x,float);y=np.asarray(y,float);o=nd.map_coordinates(G,[np.ravel(y+1480)/4,np.ravel(x+1480)/4],order=1,mode='nearest').reshape(x.shape if x.shape else (1,));return o if x.shape else float(o[0])
rivage=lambda x,y:_lis(COG,x,y)     # metres jusqu'a la mer (negatif dans l'eau)
mont=lambda x,y:_lis(ARG,x,y)       # metres jusqu'au pied des montagnes (negatif dedans)
COTIERS={'PORT-ROUILLE':6,'MARÉE-BASSE':20,'LES CABANONS':18,'LE PHARE':20,'LE BUNKER':30,'LE RADEAU':10}
GRANDE_G=0
def detend():
    global GRANDE_G
    def bouge(L,g,fixes=()):
        pire=0;n=len(L)
        for i in range(n):
            for j in range(i+1,n):
                A,B=L[i],L[j];w=[B.x-A.x,B.y-A.y];h=math.hypot(*w);gg=g if not(A.petit or B.petit) else 40 if not(A.petit and B.petit) else 130
                if h>max(A.a,A.b)*1.42+max(B.a,B.b)*1.42+gg: continue
                p=A.t48+[A.x,A.y];q=B.t48+[B.x,B.y];d=np.hypot(p[:,None,0]-q[None,:,0],p[:,None,1]-q[None,:,1]);k=np.unravel_index(d.argmin(),d.shape);e=d[k];de=min(A.net(q[:,0],q[:,1]).min(),B.net(p[:,0],p[:,1]).min())
                if de<0: e=de;v=np.array(w)/h
                else: v=(q[k[1]]-p[k[0]])/max(e,1e-6)
                if e<gg: m=(gg-e)*.5;pire=max(pire,gg-e);a=.5 if A.petit==B.petit else (.97 if A.petit else .03);A.x-=v[0]*m*a;A.y-=v[1]*m*a;B.x+=v[0]*m*(1-a);B.y+=v[1]*m*(1-a)
        for l in L:
            p=l.t48+[l.x,l.y]
            for f,m,c in((rivage,26 if l.petit else 40,COTIERS.get(l.nom)),(mont,26 if l.petit else 34,None)):
                d=f(p[:,0],p[:,1]);k=d.argmin();e=(c if c is not None else m)-d[k]
                if e>0 or c is not None: q=p[k];gr=np.array([f(q[0]+8,q[1])-f(q[0]-8,q[1]),f(q[0],q[1]+8)-f(q[0],q[1]-8)]);gr=gr/(np.hypot(*gr)+1e-6);l.x+=gr[0]*e*.6;l.y+=gr[1]*e*.6;pire=max(pire,e if c is None else 0)
        return pire
    for l in LIEUX: l.t48=l.tour_de(40)-[l.x,l.y]
    g=70
    while g<125:
        S=[(l.x,l.y) for l in GRANDS]
        for _ in range(120):
            p=bouge(GRANDS,g)
            if p<1.5: break
        if p>9:
            for l,(x,y) in zip(GRANDS,S): l.x,l.y=x,y
            break
        GRANDE_G=g;g+=5
    for _ in range(60): bouge(LIEUX,GRANDE_G)
    return bouge
BOUGE=detend()
def ligne_lisse(P,pas=6,flou=26):
    P=np.array(P,float)
    for _ in range(2):
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(s[-1]/pas));t=np.linspace(0,s[-1],n);P=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
    k=min(flou/pas,n/5);Q=np.c_[g1(P[:,0],k,mode='nearest'),g1(P[:,1],k,mode='nearest')];w=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(2.2*k+1e-6),0,1)[:,None];w=w*w*(3-2*w);return P*(1-w)+Q*w
def dseg(X,Y,P):
    d=np.full(np.shape(X),1e9)
    for a,b in zip(P[:-1],P[1:]): u,v=b[0]-a[0],b[1]-a[1];t=np.clip(((X-a[0])*u+(Y-a[1])*v)/(u*u+v*v+1e-9),0,1);d=np.minimum(d,np.hypot(X-a[0]-t*u,Y-a[1]-t*v))
    return d
def entre(a,b,t=.5,s=0):
    A,B=NOM[a],NOM[b];P,Q=A.tour_de(120),B.tour_de(120);d=np.hypot(P[:,None,0]-Q[None,:,0],P[:,None,1]-Q[None,:,1]);i,j=np.unravel_index(d.argmin(),d.shape);v=Q[j]-P[i];p=P[i]+v*t;return float(p[0]-v[1]/d[i,j]*s),float(p[1]+v[0]/d[i,j]*s)
def ecarte(P,m):
    """repousse la ligne hors des lieux"""
    P=np.array(P)
    for _ in range(14):
        for l in LIEUX:
            d=l.net(P[:,0],P[:,1]);k=np.nonzero((d<m)&(d>-25))[0];k=k[(k>1)&(k<len(P)-2)]
            for i in k:
                e=1.;g=np.array([l.net(P[i,0]+e,P[i,1])-l.net(P[i,0]-e,P[i,1]),l.net(P[i,0],P[i,1]+e)-l.net(P[i,0],P[i,1]-e)]);g=g/(np.hypot(*g)+1e-9);P[i]+=g*(m-d[i])*.6
        Q=P.copy();Q[2:-2]=(P[:-4]+2*P[1:-3]+3*P[2:-2]+2*P[3:-1]+P[4:])/9;P=Q
    return P
# ---------- riviere : une gorge dans les montagnes, des meandres, la baie ----------
E_=entre;_w=[(610,1300),(640,1215),(560,1150),(585,1070),(478,1010),(455,905),E_('FORT-SILENCE','HAUTE-TENSION',.5,20),(205,650),E_('HAUTE-TENSION','BÉTON-FRAIS',.55),(330,440),(255,345),(330,215),E_('SANG-FROID','GARE-MINUIT',.6),E_('SANG-FROID','VERTIGE',.4),E_('PLEIN-PHARE','SANG-FROID',.5,-40),(-105,60),E_('CENT-MARCHES','VERTIGE',.6),E_('CENT-MARCHES','BONNE-AFFAIRE',.45,30),(-262,-232),(-352,-275),(-440,-292)]
_rv=ligne_lisse(catmull(_w,False),6,14);_s=np.r_[0,np.cumsum(np.hypot(*np.diff(_rv,axis=0).T))];_d=np.gradient(_rv,axis=0);_d/=np.hypot(*_d.T)[:,None];_mm=(15*np.sin(_s/36.+1.5*np.sin(_s/170.)))*np.clip(np.minimum(_s-60,_s[-1]-_s-190)/80,0,1);_rv=np.c_[_rv[:,0]-_d[:,1]*_mm,_rv[:,1]+_d[:,0]*_mm];_rv=ecarte(_rv,24)
_s=np.r_[0,np.cumsum(np.hypot(*np.diff(_rv,axis=0).T))];_i=lambda p:_s[np.hypot(_rv[:,0]-p[0],_rv[:,1]-p[1]).argmin()];_ni=[(0,58),(_i((585,1070)),47),(_i((455,905)),33),(_i((205,650)),21.5),(_i((255,345)),12),(_i(E_('SANG-FROID','VERTIGE')),6.4),(_i((-105,60)),4.6),(_i((-262,-232)),.7),(_i((-345,-272)),0),(_s[-1],0)]
RIVIERE=[[round(float(p[0]),1),round(float(p[1]),1),round(float(np.interp(s,[q[0] for q in _ni],[q[1] for q in _ni])),2)] for p,s in zip(_rv,_s)]
# ---------- les petits lieux, au milieu des vides ----------
def petits():
    c=np.arange(-1240,1241,12.);x,y=np.meshgrid(c,c);ri,mo=rivage(x,y),mont(x,y);bord=0;DRV=dseg(x,y,_rv[::3])
    for nom_,quoi,a,b,tr in PLUS:
        G_=np.min([l.net(x,y) for l in GRANDS],0);P_=np.min([np.hypot(l.x-x,l.y-y) for l in LIEUX if l.petit],0);v=np.minimum(np.minimum(np.minimum(G_,DRV-8),(P_-60)*.62),np.minimum(ri,mo)-4);pr=np.minimum(ri,mo);v=np.where(pr<130,v*(.72 if bord<5 else .3),v);k=np.unravel_index(v.argmax(),v.shape)
        if v[k]<42: break
        X_,Y_=float(x[k]),float(y[k]);bord+=pr[k]<130;q=sorted(GRANDS,key=lambda l:math.hypot(l.x-X_,l.y-Y_))[:3];w=[1/math.hypot(l.x-X_,l.y-Y_)**2 for l in q];l=Lieu(nom_,quoi,X_,Y_,a,b,tr,round(sum(l.z*e for l,e in zip(q,w))/sum(w)+((len(LIEUX)*37)%11)-3,1));l.t48=l.tour_de(40)-[X_,Y_];LIEUX.append(l);NOM[nom_]=l
    # chaque nom va la ou il a un sens
    from scipy.optimize import linear_sum_assignment as lsa
    L=LIEUX[24+len(P0):];cen=NOM['VERTIGE'];au=lambda l:max(0,mont(l.x,l.y));ea=lambda l:float(dseg(np.array([l.x]),np.array([l.y]),_rv[::3])[0]);vi=lambda l:math.hypot(l.x-cen.x,l.y-cen.y);me=lambda l:max(0,rivage(l.x,l.y));V={'LE REFUGE':au,'LE BELVÉDÈRE':au,'LA CROIX':au,'LES TUYAUX':au,'LE KIOSQUE':vi,'LE CARREFOUR':vi,'LES GRADINS':vi,'LE BASSIN':ea,'LE LAVOIR':ea,'LE PONT CASSÉ':ea,'LE VIEUX MOULIN':ea,'LA CASSE':lambda l:math.hypot(l.x-600,l.y+380),'LA GUÉRITE':lambda l:math.hypot(l.x-1000,l.y+400),'LE SILO':lambda l:math.hypot(l.x-650,l.y-200),'LE POTAGER':me}
    N_=[l.nom for l in L];C=np.array([[V[n](l) if n in V else 420. for l in L] for n in N_]);a,b=lsa(np.minimum(C,900.)**1.2);D_={n:(n,q,a_,b_,t_) for n,q,a_,b_,t_ in PLUS}
    for n in N_: NOM.pop(n)
    for i,j in zip(a,b): l=L[j];n,q,*_=D_[N_[i]];l.nom,l.quoi=n,q;l.k=sum(map(ord,n))%97;NOM[n]=l
    for _ in range(40): BOUGE(LIEUX,GRANDE_G)
    for l in LIEUX: l.x,l.y=round(l.x,1),round(l.y,1)
petits()
ECARTS=ecarts([l.tour_de() for l in LIEUX])[0]

# ---------- chercher un chemin entre les lieux ----------
PAS=8;NG=2*R//PAS+1;GX=np.arange(NG)*PAS-R;gx,gy=np.meshgrid(GX,GX)
DL=np.min([l.net(gx,gy) for l in LIEUX],0);CO=rivage(gx,gy);MO=mont(gx,gy)
def libre_(p,m):
    k=(DL>m)&(CO>12);d=np.where(k,np.hypot(gx-p[0],gy-p[1]),1e9);i=np.unravel_index(d.argmin(),d.shape);return (float(gx[i]),float(gy[i])) if d[i]>PAS else p
def chemin(pts,marge=9,cout=None,ferme=False,cible=50.,mer=40.):
    """la ligne la moins chere : au milieu des vides, jamais dans un lieu"""
    d=DL;C=1+np.where(d<marge,60,np.clip((cible-d)/cible,0,1)*1.6)+np.where(CO<14,mer,np.clip((70-CO)/60,0,1)*1.6)+np.where(MO<10,30,0)+(bruit(gx*.012,gy*.012,3)*1.1)
    if cout is not None: C=C*cout
    I=np.arange(NG*NG).reshape(NG,NG);r,c,w=[],[],[]
    for di,dj in((0,1),(1,0),(1,1),(1,-1),(1,2),(2,1),(2,-1),(1,-2)):
        a=I[max(0,-di):NG-max(0,di),max(0,-dj):NG-max(0,dj)];b=I[max(0,di):NG+min(0,di),max(0,dj):NG+min(0,dj)] if False else None
        i0,i1=0,NG-di;j0,j1=max(0,-dj),NG-max(0,dj);a=I[i0:i1,j0:j1];b=I[i0+di:i1+di,j0+dj:j1+dj];l=math.hypot(di,dj)*PAS;v=(C.ravel()[a]+C.ravel()[b])/2*l;r.append(a.ravel());c.append(b.ravel());w.append(v.ravel())
    r,c,w=map(np.concatenate,(r,c,w));A=coo_matrix((w,(r,c)),shape=(NG*NG,)*2).tocsr();O=[];n=lambda p:I[int(round((p[1]+R)/PAS)),int(round((p[0]+R)/PAS))]
    if ferme: pts=list(pts)+[pts[0]]
    for p,q in zip(pts,pts[1:]):
        D_,pr=dijkstra(A,directed=False,indices=n(p),return_predecessors=True);k=n(q);S=[k]
        while S[-1]!=n(p): S.append(pr[S[-1]])
        O+=[(GX[k%NG],GX[k//NG]) for k in S[::-1]][(1 if O else 0):]
    O[0]=tuple(pts[0]);O[-1]=tuple(pts[-1]);return O
DR=dseg(gx,gy,_rv[::2]);EAU=np.where(DR<18,8.,1.)
# ---------- le rail : une grande boucle, presque toute sur piliers ----------
g=NOM['GARE-MINUIT'];v=NOM['VERTIGE'];P1=[g.monde(-150,-28),g.monde(150,-28)]
_o=chemin([v.monde(-120,96),E_('PLEIN-PHARE','CENT-MARCHES'),E_('COUP-FRANC','PLEIN-PHARE',.45),E_('COUP-FRANC','MORTE-LUNE',.6),E_('GARDE-À-VOUS','MORTE-LUNE',.62),E_('PIERRE-FENDUE','MORTE-LUNE',.6),E_('FORT-SILENCE','MORTE-LUNE',.55),E_('FORT-SILENCE','BÉTON-FRAIS',.6),E_('HAUTE-TENSION','BÉTON-FRAIS',.5),E_('HAUTE-TENSION',"BOTTE-D'OR",.45),E_('BOIS-DEBOUT',"BOTTE-D'OR",.55),E_("BOTTE-D'OR","L'ANTENNE",.4),(955,170),(960,-60),E_('TÔLE-FROIDE','VENT-DEBOUT',.45),E_('BRAISE-NOIRE','TÔLE-FROIDE',.55)],marge=13,cout=np.where(DR<12,3.,1.))
_b=np.array([P1[0]]+[v.monde(78,104),v.monde(0,72),v.monde(-60,78)]+_o+[P1[1],g.monde(40,-28),g.monde(-40,-28),P1[0]])
def ferme_lisse(P,pas=4,flou=30):
    for _ in range(2): s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(s[-1]/pas);t=np.linspace(0,s[-1],n+1)[:-1];P=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
    return np.c_[g1(P[:,0],flou/pas,mode='wrap'),g1(P[:,1],flou/pas,mode='wrap')]
RL=ferme_lisse(_b,4,46)
_d=g.loc(RL[:,0],RL[:,1]);_w=np.clip((190-np.abs(_d[0]))/90,0,1)*(np.abs(_d[1]+28)<60);_w=_w*_w*(3-2*_w);_q=np.array([g.monde(u,-28) for u in _d[0]]);RL=RL*(1-_w[:,None])+_q*_w[:,None]
RL=ferme_lisse(np.r_[RL,RL[:1]],4,12);DRAIL=dseg(gx,gy,np.r_[RL[::4],RL[:1]])
_K=[(g.monde(-60,-28),20.1),(g.monde(120,-28),20.1),(v.monde(0,72),23.),(E_('PLEIN-PHARE','CENT-MARCHES'),28.),(E_('COUP-FRANC','PLEIN-PHARE',.45),34.),(E_('COUP-FRANC','MORTE-LUNE',.6),42.),(E_('PIERRE-FENDUE','MORTE-LUNE',.6),50.),(E_('FORT-SILENCE','BÉTON-FRAIS',.6),47.),(E_('HAUTE-TENSION','BÉTON-FRAIS',.5),40.),(E_('HAUTE-TENSION',"BOTTE-D'OR",.45),46.),(E_('BOIS-DEBOUT',"BOTTE-D'OR",.55),52.),((955,170),50.),(E_('TÔLE-FROIDE','VENT-DEBOUT',.45),38.),(E_('BRAISE-NOIRE','TÔLE-FROIDE',.55),30.)]
_s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[RL,RL[:1]],axis=0).T))];LRAIL=float(_s[-1]);_s=_s[:-1];_k0=sorted((float(_s[np.hypot(RL[:,0]-p[0],RL[:,1]-p[1]).argmin()]),z) for p,z in _K);_k=[_k0[0]]+[b for a,b in zip(_k0,_k0[1:]) if b[0]-a[0]>70]
_z=np.interp(_s,[_k[-1][0]-LRAIL]+[k[0] for k in _k]+[_k[0][0]+LRAIL],[_k[-1][1]]+[k[1] for k in _k]+[_k[0][1]]);_z=g1(_z,70/4,mode='wrap');_f=np.clip((165-np.abs(_d[0]))/40,0,1) if len(_d[0])==len(_z) else 0
for _ in range(3):   # jamais plus de 2,8 % : le train tourne sans fin
    _y=np.tile(_z,3);_g=.028*4.;_a1=_y.copy();_b1=_y.copy()
    for i in range(1,len(_y)): _a1[i]=min(_a1[i],_a1[i-1]+_g);_b1[i]=max(_b1[i],_b1[i-1]-_g)
    for i in range(len(_y)-2,-1,-1): _a1[i]=min(_a1[i],_a1[i+1]+_g);_b1[i]=max(_b1[i],_b1[i+1]-_g)
    _z=((_a1+_b1)/2)[len(_z):2*len(_z)];_z=g1(_z,5,mode='wrap');_z=_z*(1-_f)+20.1*_f
_z=g1(_z,5,mode='wrap')
RAIL=[[round(float(a),2),round(float(b),2),round(float(z),3)] for (a,b),z in zip(RL,_z)]
# ---------- routes : chacune rejoint le reseau deja trace (carrefours en Y) ----------
ROUTES=[];DV=np.full(gx.shape,1e9)
def route(nom,genre,l,pts,flou=30,direct=None,colle=True):
    global DV
    pts=[(entre(*p) if isinstance(p[0],str) else p) for p in pts];C=EAU*np.where(DRAIL<17,6.,1.)*(np.where(DV<9,.3,np.where(DV<26,2.6,1.)) if colle else 1.);pts=list(pts)
    if colle and ROUTES and direct is None:
        for k_ in(0,-1):
            q_=np.concatenate([np.array(r_['pts'])[:,:2] for r_ in ROUTES]);d_=np.hypot(q_[:,0]-pts[k_][0],q_[:,1]-pts[k_][1]);j_=d_.argmin()
            if 24<d_[j_]<260: pts.insert(0 if k_==0 else len(pts),(float(q_[j_,0]),float(q_[j_,1])))
    pts=[libre_(p,l/2+5) if direct is None else p for p in pts];P=ecarte(ligne_lisse(chemin(pts,marge=l/2+5,cout=C) if direct is None else pts,6,flou),l/2+4)
    # ce qui suit une route deja la est ote ; le bout s'arrete sur elle
    M=[P]
    if colle and ROUTES:
        d=np.min([dseg(P[:,0],P[:,1],np.array(r['pts'])[::2,:2]) for r in ROUTES],0);loin=d>9.5;M=[];i=0
        while i<len(P):
            if not loin[i]: i+=1;continue
            j=i
            while j+1<len(P) and loin[j+1]: j+=1
            if (j-i)*6>40: M.append(P[max(0,i-2):min(len(P),j+3)])
            i=j+1
        O=[]
        for m in M:
            m=np.array(m)
            for e,k in((0,0),(1,-1)):
                b=None
                for r in ROUTES:
                    q=np.array(r['pts'])[:,:2];dd=np.hypot(q[:,0]-m[k,0],q[:,1]-m[k,1]);a=dd.argmin()
                    if dd[a]<46 and (b is None or dd[a]<b[0]): b=(dd[a],q[a])
                if b: m=np.r_[[b[1]],m[1:]] if e==0 else np.r_[m[:-1],[b[1]]]
            O.append(m)
        M=O
    for i,m in enumerate(M):
        ROUTES.append(dict(nom=nom+('' if len(M)==1 else '_%d'%(i+1)),genre=genre,largeur=l,pts=[[round(float(a),1),round(float(b),1)] for a,b in m]));DV=np.minimum(DV,dseg(gx,gy,m[::2]))
route('autoroute','route',11,[(1262,-512),(1130,-505),('TÔLE-FROIDE','VENT-DEBOUT',.6),('BRAISE-NOIRE','TÔLE-FROIDE',.5,-50),('BRAISE-NOIRE','TÔLE-FROIDE',.4),('GARE-MINUIT','BRAISE-NOIRE'),('VERTIGE','BRAISE-NOIRE'),('VERTIGE','DERNIER-RANG',.45),('VERTIGE','BONNE-AFFAIRE'),(-262,-200),(-400,-120),('COUP-FRANC','CENT-MARCHES',.5,-70),(-600,-25),('COUDE-À-COUDE','COUP-FRANC'),('COUP-FRANC','GARDE-À-VOUS'),('COUDE-À-COUDE','GARDE-À-VOUS',.6),(-812,640),('PIERRE-FENDUE','GARDE-À-VOUS',.5,30),(-590,890),(-430,985),(-265,1060),(-205,1180),(-172,1262)],flou=64,colle=False)
t=NOM['TÔLE-FROIDE']
A=lambda n,u,v:NOM[n].monde(u,v)
VOIES_TOLE=[(-50,3.5),(-43.9,2.3),(-38.2,.4),(-32.4,-1),(-26.4,-1.5),(-20.4,-.9),(-14.5,.2),(-8.7,1.8),(-2.9,3.2),(3,4),(9,4.2),(15,3.7),(20.9,2.8),(26.8,1.8),(32.7,.9),(38.8,.1),(44.4,-.1),(50,0)]
H_TOLE=[9.93,9.52,9.07,8.65,8.25,7.92,7.63,7.46,7.35,7.34,7.3,7.25,7.14,7.0,6.86,6.74,6.75,6.95]
_t=[t.monde(*q) for q in VOIES_TOLE];_t=[t.monde(-118,14),t.monde(-96,10),t.monde(-72,6)]+_t+[t.monde(74,-4),t.monde(98,-9),t.monde(118,-14)]
_a=np.array(ROUTES[0]['pts']);_e=t.monde(150,-22);_c=_a[np.hypot(_a[:,0]-_e[0],_a[:,1]-_e[1]).argmin()];_n=(935,215)
_l=ligne_lisse([_n,t.monde(-150,22),_t[0],_t[1]],6,20);_m=ligne_lisse([_t[-2],_t[-1],_e,tuple(_c)],6,16)
ROUTES.append(dict(nom='tole',genre='route',largeur=7,pts=[[round(float(a),1),round(float(b),1)] for a,b in np.r_[_l[:-1],np.array(_t[1:-1]),_m[1:]]]));DV=np.minimum(DV,dseg(gx,gy,np.array(ROUTES[-1]['pts'])))
route('corniche','route',7,[('VERTIGE','BONNE-AFFAIRE'),('BONNE-AFFAIRE','DERNIER-RANG'),('BONNE-AFFAIRE','PORT-ROUILLE',.45),('PORT-ROUILLE','GRAND-FRISSON'),('GRAND-FRISSON','LES CABANONS'),('GRAND-FRISSON','MARÉE-BASSE'),('DERNIER-RANG','MARÉE-BASSE',.7),('MARÉE-BASSE','CLAIR-ALLÉE'),('CLAIR-ALLÉE','LE BUNKER',.4),(640,-820),('CLAIR-ALLÉE','VENT-DEBOUT'),(880,-690),(1070,-640),(1130,-505)],flou=38)
route('crete','route',7,[('PIERRE-FENDUE','GARDE-À-VOUS',.5,30),('PIERRE-FENDUE','MORTE-LUNE'),('PIERRE-FENDUE','FORT-SILENCE'),(-60,1000),(120,990),('FORT-SILENCE','LA MINE'),('HAUTE-TENSION','LA MINE'),(560,815),(700,845),('BOIS-DEBOUT',"L'ANTENNE"),("BOTTE-D'OR","L'ANTENNE",.6),(935,215),(965,30),(955,-160),(960,-400)],flou=38)
route('vallee','route',7,[('COUP-FRANC','CENT-MARCHES'),('COUP-FRANC','PLEIN-PHARE'),('MORTE-LUNE','PLEIN-PHARE'),('BÉTON-FRAIS','PLEIN-PHARE'),('BÉTON-FRAIS','SANG-FROID'),('HAUTE-TENSION','SANG-FROID',.55),('HAUTE-TENSION',"BOTTE-D'OR",.55),('BOIS-DEBOUT',"BOTTE-D'OR",.45),("BOTTE-D'OR","L'ANTENNE",.6)],flou=38)
route('centre','rue',6.5,[('COUP-FRANC','CENT-MARCHES'),('PLEIN-PHARE','CENT-MARCHES',.6),('SANG-FROID','VERTIGE',.6),('GARE-MINUIT','VERTIGE'),('GARE-MINUIT','BRAISE-NOIRE')],flou=34)
route('gare','route',6.5,[('GARE-MINUIT','VERTIGE'),('SANG-FROID','GARE-MINUIT',.62),('GARE-MINUIT',"BOTTE-D'OR"),('TÔLE-FROIDE',"BOTTE-D'OR"),(935,215)],flou=34)
route('haute','route',6.5,[('COUP-FRANC','GARDE-À-VOUS'),('COUP-FRANC','MORTE-LUNE',.4),('MORTE-LUNE','PLEIN-PHARE')],flou=34)
route('fort','route',6.5,[('PIERRE-FENDUE','MORTE-LUNE'),('FORT-SILENCE','MORTE-LUNE',.5),('FORT-SILENCE','BÉTON-FRAIS',.4),('HAUTE-TENSION','BÉTON-FRAIS',.3),('HAUTE-TENSION','SANG-FROID',.55)],flou=34)
route('garde','route',6,[('PIERRE-FENDUE','GARDE-À-VOUS',.5,-30),('GARDE-À-VOUS','MORTE-LUNE',.4),('COUP-FRANC','MORTE-LUNE',.4)],flou=34)
route('ecole','rue',6.5,[('VERTIGE','DERNIER-RANG',.45),('DERNIER-RANG','BRAISE-NOIRE'),('CLAIR-ALLÉE','BRAISE-NOIRE'),('VENT-DEBOUT','BRAISE-NOIRE'),(720,-330)],flou=34)
route('clair','route',6.5,[('VENT-DEBOUT','BRAISE-NOIRE'),('CLAIR-ALLÉE','VENT-DEBOUT')],flou=34)
route('sud','route',6.5,[('DERNIER-RANG','BRAISE-NOIRE'),('DERNIER-RANG','CLAIR-ALLÉE',.45),('MARÉE-BASSE','CLAIR-ALLÉE')],flou=34)
route('foire','route',6.5,[('BONNE-AFFAIRE','DERNIER-RANG'),('GRAND-FRISSON','DERNIER-RANG',.6),('DERNIER-RANG','MARÉE-BASSE',.7)],flou=34)
route('cap','route',6,[('PORT-ROUILLE','GRAND-FRISSON'),(-590,-690),(-760,-770),(-890,-815)],flou=34)
_r=NOM['LE RADEAU'];route('ilot','chemin',3.2,[(-690,-30),(-722,-90),(_r.x+18,_r.y+58),(_r.x+6,_r.y+30)],flou=22,direct=1)
d_auto=lambda l:not l.petit
# la route de TÔLE-FROIDE rejoint vraiment la crete (elle s'arretait 24 m avant)
_r=next(r for r in ROUTES if r['nom']=='tole');_p=np.array(_r['pts'][0]);_q=np.concatenate([np.array(r['pts'])[:,:2] for r in ROUTES if r is not _r]);_q=_q[np.hypot(*(_q-_p).T).argmin()];_m=max(1,round(float(np.hypot(*(_q-_p)))/6));_r['pts']=[[round(float(v),1) for v in _q+(_p-_q)*k/_m] for k in range(_m)]+_r['pts']
def entrees():
    for l in LIEUX:
        T_=l.tour_de(72);D_=[];
        for r in ROUTES:
            if r['nom'].startswith('entree') or l.nom=='LE RADEAU' or r['nom']=='autoroute' and l.nom not in('COUP-FRANC','CENT-MARCHES','VENT-DEBOUT','GARDE-À-VOUS','COUDE-À-COUDE','PIERRE-FENDUE','BRAISE-NOIRE','LES ÉOLIENNES') and d_auto(l): continue
            q=np.array(r['pts']);q=q[2:-2] if len(q)>8 else q;d=np.hypot(T_[:,None,0]-q[None,:,0],T_[:,None,1]-q[None,:,1])
            for i in range(0,72,2): j=int(d[i].argmin());D_.append((float(d[i,j]),i,q[j]))
        D_.sort(key=lambda e:e[0]);G=[]
        for d,i,q in D_:
            if d>(230 if l.petit else 120) or len(G)>=(1 if l.petit else 3): break
            if any(math.hypot(*(T_[i]-T_[k]))>1 and math.hypot(*(T_[i]-T_[k]))<l.b*1.5 or i==k for k in G): continue
            G.append(i);u=T_[i]-[l.x,l.y];u=u/np.hypot(*u);a=T_[i]-u*7;b=T_[i]+(q-T_[i])*.5+u*2
            if l.nom=='TÔLE-FROIDE' and d<16: continue
            ROUTES.append(dict(nom='entree_%d_%d'%(LIEUX.index(l),len(G)),genre='chemin' if l.petit else 'route',largeur=3.6 if l.petit else 5.5,pts=[[round(float(x),1),round(float(y),1)] for x,y in ligne_lisse([a,T_[i]+u*2,b+np.array([-(q-T_[i])[1],(q-T_[i])[0]])*(.16 if i%4 else -.16),q],3,min(14.,4+d*.12))]))
        if l.petit or l.nom=='TÔLE-FROIDE' or len(G)<2: continue
        A=[]
        for m in range(72):
            v=T_[m]-[l.x,l.y];h=np.hypot(*v);w=v/h;x=h
            while x>12 and l.net(l.x+w[0]*x,l.y+w[1]*x)>-15: x-=1
            A.append((l.x+w[0]*x,l.y+w[1]*x))
        g=sorted(G);tr=[(g[(k+1)%len(g)]-g[k])%72 for k in range(len(g))];s=int(np.argmax(tr));dep=g[(s+1)%len(g)];n=72-tr[s];L=[A[(dep+k)%72] for k in range(n+1)];e0=T_[dep]-np.array([l.x,l.y]);e1=T_[(dep+n)%72]-np.array([l.x,l.y]);L=[tuple(T_[dep]-e0/np.hypot(*e0)*5)]+L[1:-1]+[tuple(T_[(dep+n)%72]-e1/np.hypot(*e1)*5)]
        ROUTES.append(dict(nom='rue_%d'%LIEUX.index(l),genre='rue' if l.genre=='S' else 'route',largeur=5.5,pts=[[round(float(x),1),round(float(y),1)] for x,y in ligne_lisse(L,4,9)]))
        for k in g:
            if k not in(dep,(dep+n)%72): u=np.array(A[k]);ROUTES[[r['nom'] for r in ROUTES].index('entree_%d_%d'%(LIEUX.index(l),G.index(k)+1))]['pts'].insert(0,[round(float(u[0]),1),round(float(u[1]),1)])
entrees()

def acces():
    """pour chaque lieu : les deux ou trois points de son bord les plus pres d'une route"""
    A={}
    for l in LIEUX:
        T_=l.tour_de(72);d=np.min([dseg(T_[:,0],T_[:,1],np.array(r['pts'])[::2]) for r in ROUTES if r['genre']!='chemin'],0);L=[]
        for i in np.argsort(d):
            if d[i]<70 and all(math.hypot(T_[i,0]-q[0],T_[i,1]-q[1])>l.b*1.25 for q in L): L.append((float(T_[i,0]),float(T_[i,1]),float(d[i])))
            if len(L)==3: break
        A[l.nom]=L
    return A
if __name__=='__main__':
    G=np.where(ECARTS>1e8,np.nan,ECARTS);pr=np.nanmin(G,1);print('ecart au plus proche voisin : de %.0f a %.0f m ; aux 3 plus proches : %.0f a %.0f'%(pr.min(),pr.max(),np.sort(G,1)[:,:3].min(),np.nanmax(np.sort(G,1)[:,2])))
    print('emprise',[round(f(v)) for f,v in((min,[l.x-l.a for l in LIEUX]),(max,[l.x+l.a for l in LIEUX]),(min,[l.y-l.b for l in LIEUX]),(max,[l.y+l.b for l in LIEUX]))],'rail %.0f m'%LRAIL,'pente rail max %.1f %%'%(100*np.abs(np.diff(np.array(RAIL)[:,2])).max()/4),'riviere',len(RIVIERE)*6)
    print('grands : ecart au plus proche %s'%np.round(np.nanmin(G[:24,:24],1)).astype(int).tolist())
    for r in ROUTES:
      if r['nom'][:3] not in('ent','sen','rue'): p=np.array(r['pts']);print(r['nom'],r['genre'],r['largeur'],round(float(np.hypot(*np.diff(p,axis=0).T).sum())),'m',end=' | ')
    json.dump(dict(lieux=[dict(nom=l.nom,quoi=l.quoi,x=l.x,y=l.y,z=l.z,a=l.a,b=l.b,tour=l.tour,genre=l.genre,petit=l.petit,contour=[[round(float(a),1),round(float(b),1)] for a,b in l.tour_de(36)]) for l in LIEUX],rail=RAIL,routes=ROUTES,riviere=RIVIERE,acces=acces(),coins=[]),open(ICI+'plan3.json','w'),ensure_ascii=False)
