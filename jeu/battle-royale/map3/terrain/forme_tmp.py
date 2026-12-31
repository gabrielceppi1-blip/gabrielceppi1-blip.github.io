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
    c=np.arange(-1240,1241,12.);x,y=np.meshgrid(c,c);ri,mo=rivage(x,y),mont(x,y);bord=0
    for nom_,quoi,a,b,tr in PLUS:
        G_=np.min([l.net(x,y) for l in GRANDS],0);P_=np.min([np.hypot(l.x-x,l.y-y) for l in LIEUX if l.petit],0);v=np.minimum(np.minimum(G_,(P_-60)*.62),np.minimum(ri,mo)-4);pr=np.minimum(ri,mo);v=np.where(pr<130,v*(.72 if bord<5 else .3),v);k=np.unravel_index(v.argmax(),v.shape)
        if v[k]<44: break
        X_,Y_=float(x[k]),float(y[k]);bord+=pr[k]<130;q=sorted(GRANDS,key=lambda l:math.hypot(l.x-X_,l.y-Y_))[:3];w=[1/math.hypot(l.x-X_,l.y-Y_)**2 for l in q];l=Lieu(nom_,quoi,X_,Y_,a,b,tr,round(sum(l.z*e for l,e in zip(q,w))/sum(w)+((len(LIEUX)*37)%23)-6,1));l.t48=l.tour_de(40)-[X_,Y_];LIEUX.append(l);NOM[nom_]=l
    for _ in range(40): bouge(LIEUX,GRANDE_G)
    for l in LIEUX: l.x,l.y=round(l.x,1),round(l.y,1)
    return ecarts([l.tour_de() for l in LIEUX])[0]
ECARTS=detend()
# ---------- chercher un chemin entre les lieux ----------
PAS=8;NG=2*R//PAS+1;GX=np.arange(NG)*PAS-R;gx,gy=np.meshgrid(GX,GX)
DL=np.min([l.net(gx,gy) for l in LIEUX],0);CO=rivage(gx,gy);MO=mont(gx,gy)
def ligne_lisse(P,pas=6,flou=26):
    P=np.array(P,float)
    for _ in range(2):
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(s[-1]/pas));t=np.linspace(0,s[-1],n);P=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
    k=min(flou/pas,n/5);Q=np.c_[g1(P[:,0],k,mode='nearest'),g1(P[:,1],k,mode='nearest')];w=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(2.2*k+1e-6),0,1)[:,None];w=w*w*(3-2*w);return P*(1-w)+Q*w
def dseg(X,Y,P):
    d=np.full(np.shape(X),1e9)
    for a,b in zip(P[:-1],P[1:]): u,v=b[0]-a[0],b[1]-a[1];t=np.clip(((X-a[0])*u+(Y-a[1])*v)/(u*u+v*v+1e-9),0,1);d=np.minimum(d,np.hypot(X-a[0]-t*u,Y-a[1]-t*v))
    return d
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
