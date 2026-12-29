"""plan3.py : le plan de la nouvelle map (dessine par nous). Repere : metres, x = est, y = nord, milieu en 0, cadre -1024..1024 ; tour en degres, sens inverse des aiguilles.
Donne LIEUX, COTE, RIVIERE, RAIL, ROUTES (lignes sans hauteur sauf rail et autoroute), COINS. python3 plan3.py -> plan3.json"""
import math,json,os,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.ndimage import gaussian_filter1d as g1, map_coordinates
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
N=2049;R=1024;DY=-90.
def bruit(x,y,g=0):
    """grain doux 0..1, une bosse par unite (tableaux numpy)"""
    x=np.asarray(x,float);y=np.asarray(y,float);i=np.floor(x);j=np.floor(y);f=x-i;h=y-j;i=i.astype(np.int64);j=j.astype(np.int64)
    def de(a,b):
        k=(a*374761393+b*668265263+(g*997+13)*1274126177)&0xffffffff;k=((k^(k>>13))*1103515245)&0xffffffff;k=((k^(k>>16))*1540483477)&0xffffffff;return ((k^(k>>15))&0xffffffff)/4294967296.
    u=f*f*f*(f*(f*6-15)+10);v=h*h*h*(h*(h*6-15)+10);return (de(i,j)*(1-u)+de(i+1,j)*u)*(1-v)+(de(i,j+1)*(1-u)+de(i+1,j+1)*u)*v
# nom, ce que c'est, x, y (avant detente), demi-long, demi-large, tour, altitude, S(erre) / O(uvert), couleur du plan
L0=[("PIERRE-FENDUE","carrière",-640,625,97,86,21,48,'O','#b9ab93'),("MORTE-LUNE","manoir",-335,690,88,78,-17,50,'O','#c9a25e'),("FORT-SILENCE","forteresse ronde",-55,600,118,118,0,57,'S','#a79c8c'),
("HAUTE-TENSION","centrale",300,705,126,104,16,36,'S','#9db3bd'),("BOIS-DEBOUT","scierie",625,600,92,78,-26,44,'S','#b98a56'),
("COUDE-À-COUDE","hameau de bois",-770,335,95,80,-13,37,'S','#a9764a'),("COUP-FRANC","stade",-440,385,126,106,27,28,'O','#7fae62'),("GARDE-À-VOUS","caserne",-165,300,90,76,-24,28,'S','#8d9465'),
("BÉTON-FRAIS","chantier",135,395,120,104,7,20,'S','#d9a441'),("SANG-FROID","hôpital",430,330,88,82,-15,26,'O','#dfe4e2'),("BOTTE-D'OR","serres et ferme",735,330,95,86,19,33,'O','#c8bb5a'),
("CLAIR-ALLÉE","lotissement moderne",-640,20,96,88,15,24,'O','#e2c9a6'),("PLEIN-PHARE","station-service",-350,95,94,76,-28,18,'O','#5fa7c9'),("VERTIGE","centre-ville",-45,20,130,114,11,10.5,'S','#c4b3a8'),
("GARE-MINUIT","gare",240,120,112,70,-9,17,'S','#b9745c'),("DERNIER-RANG","école",500,40,88,76,23,20,'O','#d98c5f'),("TÔLE-FROIDE","entrepôts",770,10,120,106,-36,16,'S','#7f9db5'),
("GRAND-FRISSON","fête foraine",-470,-215,95,86,-19,13,'O','#e08a8a'),("CENT-MARCHES","grande place",-215,-255,94,85,31,13,'O','#d8cdb4'),("BONNE-AFFAIRE","marché couvert",60,-215,84,74,-14,9,'S','#cf7d4e'),
("BRAISE-NOIRE","zone industrielle",335,-215,128,112,17,10,'S','#9a8f8a'),("VENT-DEBOUT","aérodrome",655,-300,138,68,-22,12,'O','#aeb7ad'),
("MARÉE-BASSE","bord de mer",-370,-505,102,68,8,4.6,'O','#e9d59b'),("PORT-ROUILLE","port",50,-520,132,94,-5,3.2,'S','#b0674a')]
P0=[("LE PHARE","phare",-870,-640,28,24,10,22),("LA CROIX","calvaire",-500,845,26,22,-20,66),("LE BELVÉDÈRE","point de vue",75,850,28,22,12,60),("LE BIVOUAC","tentes",-880,600,33,27,24,58),("LA CASSE","épaves",905,-200,35,28,-12,21),
("LES CABANONS","plage",400,-490,35,24,14,4.5),("LE BUNKER","béton",840,-560,30,25,-28,16),("LES ÉOLIENNES","colline",-885,130,33,24,34,38),("L'ANTENNE","grand mât",885,560,28,24,18,64),("LE REFUGE","chalet",545,850,30,25,-15,62),
("LE VIEUX MOULIN","moulin",-700,-235,32,27,29,18),("LA BERGERIE","enclos",-890,-150,33,28,-21,27),("LE VERGER","pommiers",800,800,30,26,31,66),("LE LAVOIR","sources",-650,-470,31,26,-10,9),("LA MINE","galeries",-810,820,33,27,-32,68),("LE RADEAU","pontons",-150,-540,26,20,20,2.6),("LE CHÊNE","vieil arbre",-900,-400,28,25,15,20)]
class Lieu:
    def __init__(s,n,q,x,y,a,b,t,z,g='O',c='#cdbb92'): s.petit=a<40;s.nom,s.quoi,s.x,s.y,s.a,s.b,s.tour,s.z,s.genre,s.coul=n,q,float(x),float(y),a,b,t,z,g,c;s.rond=a==b and a>90;s.gr=abs(hash(n.encode().hex()))%1;s.k=sum(map(ord,n))%97
    def loc(s,x,y): c,d=math.cos(math.radians(s.tour)),math.sin(math.radians(s.tour));x=x-s.x;y=y-s.y;return x*c+y*d,-x*d+y*c
    def monde(s,u,v): c,d=math.cos(math.radians(s.tour)),math.sin(math.radians(s.tour));return s.x+u*c-v*d,s.y+u*d+v*c
    def net(s,x,y):
        """metres jusqu'au bord (negatif dedans), forme nette"""
        u,v=s.loc(x,y)
        if s.rond: return np.hypot(u,v)-s.a
        r=min(s.a,s.b)*.55;p=np.abs(u)-s.a+r;q=np.abs(v)-s.b+r;return np.hypot(np.maximum(p,0),np.maximum(q,0))+np.minimum(np.maximum(p,q),0)-r
    def d(s,x,y):
        """bord irregulier : la meme chose, mangee de +-7 m par vagues"""
        u,v=s.loc(x,y);w=(bruit(u*.028+s.k,v*.028)-.5)*(5 if s.petit else 12)+(bruit(u*.09,v*.09+s.k)-.5)*4;return s.net(x,y)+w*(.35 if s.nom=='TÔLE-FROIDE' else 1)
    def tour_de(s,n=72): 
        L=[]
        for i in range(n):
            a=2*math.pi*i/n;lo,hi=0.,260.
            for _ in range(26):
                m=(lo+hi)/2
                if s.net(s.x+m*math.cos(a),s.y+m*math.sin(a))<0: lo=m
                else: hi=m
            L.append((s.x+lo*math.cos(a),s.y+lo*math.sin(a)))
        return np.array(L)
PLUS=[("LE PONT CASSÉ","ancienne route",33,25,22),("LA CITERNE","château d'eau",27,25,-14),("LES RUCHERS","prairie",30,25,33),("LE TERRAIN VAGUE","ferraille",34,27,-26),("LE KIOSQUE","petit parc",30,27,12),("LA GUÉRITE","barrage",28,24,-31),("LE SILO","grain",27,25,19),("LES TUYAUX","gros tubes",35,26,-9),("LE TRANSFO","pylônes",30,25,28),("LE BASSIN","retenue",33,27,-18),("LES GRADINS","ruines",31,26,8),("LE CARREFOUR","arrêt de bus",28,24,-23),("LE POTAGER","cabanes",31,25,15),("LA CLAIRIÈRE","grands pins",32,27,-12)]
GRANDS=[Lieu(*l) for l in L0];LIEUX=GRANDS+[Lieu(*l) for l in P0];NOM={l.nom:l for l in LIEUX}
def ecarts(P): 
    n=len(P);G=np.full((n,n),1e9);V={}
    for i in range(n):
        for j in range(i+1,n):
            d=np.hypot(P[i][:,None,0]-P[j][None,:,0],P[i][:,None,1]-P[j][None,:,1]);k=np.unravel_index(d.argmin(),d.shape);G[i,j]=G[j,i]=d[k];V[i,j]=P[j][k[1]]-P[i][k[0]]
    return G,V
# ---------- la cote (au sud) : y de la cote pour chaque x ----------
def cote(x):
    K=[(-1100,-640),(-1010,-690),(-930,-722),(-860,-716),(-790,-670),(-690,-610),(-580,-590),(-470,-604),(-370,-596),(-270,-604),(-170,-592),(-80,-622),(50,-634),(190,-636),(290,-606),(400,-556),(510,-536),(620,-560),(720,-618),(820,-652),(920,-650),(1010,-610),(1100,-590)]
    xs=np.linspace(-1100,1100,1101);y=np.interp(xs,[k[0] for k in K],[k[1] for k in K]);y=g1(y,13);libre=1-np.exp(-((xs-52)/165.)**4)*.97;y=y+((bruit(xs*.017,7.3)-.5)*40+(bruit(xs*.05,1.7)-.5)*17+(bruit(xs*.14,4.1)-.5)*5)*libre
    return np.interp(np.asarray(x,float),xs,y)
COTIERS={'PORT-ROUILLE':8,'MARÉE-BASSE':16,'LES CABANONS':14,'LE PHARE':22,'LE BUNKER':34,'LE RADEAU':8}
def detend():
    """les lieux se poussent les uns les autres jusqu'a remplir toute la terre, avec le plus grand vide egal possible"""
    n=len(LIEUX);bon=None;g=44.;XM=930;haut=lambda x:868-.00006*x*x
    for l in LIEUX: l.t48=l.tour_de(40)-[l.x,l.y]
    def bouge(g):
        pire=0
        for i in range(n):
            for j in range(i+1,n):
                A,B=LIEUX[i],LIEUX[j];w=[B.x-A.x,B.y-A.y];h=math.hypot(*w)
                if h>max(A.a,A.b)*1.42+max(B.a,B.b)*1.42+g: continue
                p=A.t48+[A.x,A.y];q=B.t48+[B.x,B.y];d=np.hypot(p[:,None,0]-q[None,:,0],p[:,None,1]-q[None,:,1]);k=np.unravel_index(d.argmin(),d.shape);e=d[k];dedans=min(A.net(q[:,0],q[:,1]).min(),B.net(p[:,0],p[:,1]).min())
                if dedans<0: e=dedans;v=np.array(w)/h
                else: v=(q[k[1]]-p[k[0]])/max(e,1e-6)
                gg=g*(.9 if A.petit or B.petit else 1)
                if e<gg: m=(gg-e)*.5;pire=max(pire,gg-e);a=(B.a*B.b)/(A.a*A.b+B.a*B.b);a=min(.85,max(.15,a));A.x-=v[0]*m*a;A.y-=v[1]*m*a;B.x+=v[0]*m*(1-a);B.y+=v[1]*m*(1-a)
        for l in LIEUX:
            p=l.t48+[l.x,l.y];l.x+=max(0,-XM-p[:,0].min())-max(0,p[:,0].max()-XM);l.y-=max(0,(p[:,1]-haut(p[:,0])).max());m=(p[:,1]-cote(p[:,0])).min();c=COTIERS.get(l.nom)
            if c is not None: l.y+=(c-m)*.7
            elif m<48: l.y+=48-m
        return pire
    def pousse(g):
        for _ in range(110):
            p=bouge(g)
            if p<1.5: break
        return p
    while g<74: pousse(g);g+=5
    # les trous qui restent recoivent un petit lieu de plus
    c=np.arange(-900,901,14.);x,y=np.meshgrid(c,np.arange(-620,880,14.))
    for nom_,quoi,a,b,tr in PLUS:
        v=np.min([l.net(x,y) for l in LIEUX],0);v=np.minimum(v,np.minimum((y-cote(x))-22,np.minimum(930-np.abs(x),haut(x)-y)+34));k=np.unravel_index(v.argmax(),v.shape)
        if v[k]<84: break
        X_,Y_=float(x[k]),float(y[k]);q=sorted(LIEUX,key=lambda l:math.hypot(l.x-X_,l.y-Y_))[:4];w=[1/math.hypot(l.x-X_,l.y-Y_)**2 for l in q];l=Lieu(nom_,quoi,X_,Y_,a,b,tr,round(sum(l.z*e for l,e in zip(q,w))/sum(w),1));l.t48=l.tour_de(40)-[X_,Y_];LIEUX.append(l);NOM[nom_]=l;n=len(LIEUX);pousse(66)
    pousse(74);pousse(70)
    for l in LIEUX: l.x,l.y=round(l.x,1),round(l.y,1)
    return ecarts([l.tour_de() for l in LIEUX])[0]
ECARTS=detend()
# ---------- chercher un chemin entre les lieux ----------
PAS=8;NG=2*R//PAS+1;GX=np.arange(NG)*PAS-R;gx,gy=np.meshgrid(GX,GX)
DL=np.min([l.net(gx,gy) for l in LIEUX],0);CO=gy-cote(gx)
def ligne_lisse(P,pas=6,flou=26):
    P=np.array(P,float)
    for _ in range(2):
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(s[-1]/pas));t=np.linspace(0,s[-1],n);P=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
    k=min(flou/pas,n/5);Q=np.c_[g1(P[:,0],k,mode='nearest'),g1(P[:,1],k,mode='nearest')];w=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(2.2*k+1e-6),0,1)[:,None];w=w*w*(3-2*w);return P*(1-w)+Q*w
def dseg(X,Y,P):
    d=np.full(np.shape(X),1e9)
    for a,b in zip(P[:-1],P[1:]): u,v=b[0]-a[0],b[1]-a[1];t=np.clip(((X-a[0])*u+(Y-a[1])*v)/(u*u+v*v+1e-9),0,1);d=np.minimum(d,np.hypot(X-a[0]-t*u,Y-a[1]-t*v))
    return d
def chemin(pts,marge=9,cout=None,ferme=False,cible=34.):
    """la ligne la moins chere : au milieu des vides, jamais dans un lieu"""
    d=DL;C=1+np.where(d<marge,60,np.clip((cible-d)/cible,0,1)*1.6)+np.where(CO<30,40,np.clip((90-CO)/60,0,1)*2)+(bruit(gx*.012,gy*.012,3)*1.1)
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
# ---------- riviere : du nord a la mer, entre les lieux ----------
_rv=chemin([(215,1016),(165,930),entre('LE BELVÉDÈRE','HAUTE-TENSION'),entre('FORT-SILENCE','HAUTE-TENSION'),entre('GARDE-À-VOUS','BÉTON-FRAIS'),entre('VERTIGE','GARE-MINUIT'),entre('VERTIGE','BONNE-AFFAIRE'),entre('CENT-MARCHES','BONNE-AFFAIRE'),entre('LE RADEAU','PORT-ROUILLE')],marge=14)
_rv=ecarte(ligne_lisse(_rv+[(_rv[-1][0]-8,-625),(_rv[-1][0]-14,-700)],6,24),17);_s=np.r_[0,np.cumsum(np.hypot(*np.diff(_rv,axis=0).T))]
_ni=[(1016,50),(820,38),(640,29),(480,20),(330,13.5),(200,9),(60,5.6),(-60,4.2),(-200,2.8),(-400,1.2),(-520,.4),(-590,0),(-690,0)];_ns=[_s[np.abs(_rv[:,1]-y).argmin()] for y,z in _ni]
RIVIERE=[[round(float(p[0]),1),round(float(p[1]),1),round(float(np.interp(s,_ns,[q[1] for q in _ni])),2)] for p,s in zip(_rv,_s)][::1]
DR=dseg(gx,gy,_rv[::2]);EAU=np.where(DR<16,9.,1.)
# ---------- le rail : une grande boucle, presque toute sur piliers ----------
g=NOM['GARE-MINUIT'];v=NOM['VERTIGE'];P1=[g.monde(-128,-30),g.monde(128,-30)]
def morceau(*p,**k): return chemin(list(p),**k)
_r=[v.monde(90,-30),v.monde(20,-46),v.monde(-70,-44)]
_o=chemin([v.monde(-150,-30),entre('PLEIN-PHARE','CENT-MARCHES'),entre('CLAIR-ALLÉE','PLEIN-PHARE',.62),entre('COUDE-À-COUDE','COUP-FRANC',.6),entre('PIERRE-FENDUE','COUP-FRANC',.62),entre('MORTE-LUNE','COUP-FRANC',.6),entre('MORTE-LUNE','GARDE-À-VOUS',.6),entre('FORT-SILENCE','GARDE-À-VOUS',.6),entre('FORT-SILENCE','BÉTON-FRAIS',.62),entre('HAUTE-TENSION','BÉTON-FRAIS',.62),entre('HAUTE-TENSION','SANG-FROID',.6),entre('BOIS-DEBOUT','SANG-FROID',.6),entre('SANG-FROID',"BOTTE-D'OR",.4),entre('DERNIER-RANG',"BOTTE-D'OR",.5),entre('DERNIER-RANG','TÔLE-FROIDE',.4),entre('DERNIER-RANG','VENT-DEBOUT',.4),entre('DERNIER-RANG','BRAISE-NOIRE',.4)],marge=11)
_b=np.array([P1[0]]+_r+_o+[P1[1],g.monde(40,-30),g.monde(-40,-30)]+[P1[0]]);
def ferme_lisse(P,pas=4,flou=30):
    for _ in range(2): s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(s[-1]/pas);t=np.linspace(0,s[-1],n+1)[:-1];P=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
    return np.c_[g1(P[:,0],flou/pas,mode='wrap'),g1(P[:,1],flou/pas,mode='wrap')]
RL=ferme_lisse(_b,4,44)
_d=g.loc(RL[:,0],RL[:,1]);_w=np.clip((150-np.abs(_d[0]))/70,0,1)*(np.abs(_d[1]+30)<40);_w=_w*_w*(3-2*_w);_q=np.array([g.monde(u,-30) for u in _d[0]]);RL=RL*(1-_w[:,None])+_q*_w[:,None]
RL=ferme_lisse(np.r_[RL,RL[:1]],4,9);DRAIL=dseg(gx,gy,np.r_[RL[::4],RL[:1]])
# hauteurs du rail : quelques points donnes, le reste en pente douce
_K=[(g.monde(-40,-30),17.1),(g.monde(100,-30),17.1),(v.monde(20,-46),19.6),(v.monde(-80,-44),21.),(entre('PLEIN-PHARE','CENT-MARCHES'),24.5),(entre('CLAIR-ALLÉE','PLEIN-PHARE',.62),30.),(entre('COUDE-À-COUDE','COUP-FRANC',.6),36.),(entre('PIERRE-FENDUE','COUP-FRANC',.62),40.),(entre('MORTE-LUNE','COUP-FRANC',.6),41.),(entre('FORT-SILENCE','GARDE-À-VOUS',.6),39.),(entre('FORT-SILENCE','BÉTON-FRAIS',.62),36.),(entre('HAUTE-TENSION','BÉTON-FRAIS',.62),35.),(entre('BOIS-DEBOUT','SANG-FROID',.6),36.),(entre('SANG-FROID',"BOTTE-D'OR",.4),35.),(entre('DERNIER-RANG','TÔLE-FROIDE',.4),27.),(entre('DERNIER-RANG','BRAISE-NOIRE',.4),21.5)]
_s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[RL,RL[:1]],axis=0).T))];LRAIL=float(_s[-1]);_s=_s[:-1];_k0=sorted((float(_s[np.hypot(RL[:,0]-p[0],RL[:,1]-p[1]).argmin()]),z) for p,z in _K);_k=[_k0[0]]+[b for a,b in zip(_k0,_k0[1:]) if b[0]-a[0]>70]
_z=np.interp(_s,[_k[-1][0]-LRAIL]+[k[0] for k in _k]+[_k[0][0]+LRAIL],[_k[-1][1]]+[k[1] for k in _k]+[_k[0][1]]);_z=g1(_z,60/4,mode='wrap')
RAIL=[[round(float(a),2),round(float(b),2),round(float(z),3)] for (a,b),z in zip(RL,_z)]
# ---------- routes : chacune rejoint le reseau deja trace (carrefours en Y) ----------
ROUTES=[];DV=np.full(gx.shape,1e9)
def route(nom,genre,l,pts,flou=30,h=None,colle=True):
    global DV
    pts=[(entre(*p) if isinstance(p[0],str) else p) for p in pts];C=EAU*np.where(DRAIL<17,6.,1.)*(np.where(DV<9,.3,np.where(DV<26,2.6,1.)) if colle else 1.);P=ecarte(ligne_lisse(chemin(pts,marge=l/2+5,cout=C),6,flou),l/2+4)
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
route('autoroute','route',11,[(-960,-20),entre('CLAIR-ALLÉE','LES ÉOLIENNES'),('COUDE-À-COUDE','CLAIR-ALLÉE'),('COUP-FRANC','PLEIN-PHARE'),('GARDE-À-VOUS','VERTIGE'),('BÉTON-FRAIS','GARE-MINUIT'),('SANG-FROID','GARE-MINUIT'),('SANG-FROID','DERNIER-RANG'),("BOTTE-D'OR",'TÔLE-FROIDE'),(880,170),(958,250)],flou=70,colle=False)
t=NOM['TÔLE-FROIDE']
A=lambda n,u,v:NOM[n].monde(u,v)
VOIES_TOLE=[(-50,3.5),(-43.9,2.3),(-38.2,.4),(-32.4,-1),(-26.4,-1.5),(-20.4,-.9),(-14.5,.2),(-8.7,1.8),(-2.9,3.2),(3,4),(9,4.2),(15,3.7),(20.9,2.8),(26.8,1.8),(32.7,.9),(38.8,.1),(44.4,-.1),(50,0)]
H_TOLE=[9.93,9.52,9.07,8.65,8.25,7.92,7.63,7.46,7.35,7.34,7.3,7.25,7.14,7.0,6.86,6.74,6.75,6.95]
_t=[t.monde(*q) for q in VOIES_TOLE];_t=[t.monde(-122,9),t.monde(-96,8),t.monde(-72,6)]+_t+[t.monde(74,1),t.monde(98,3),t.monde(124,2)]
def bout(a,b,cible): # un tournant doux depuis le bout de la route de Tole-Froide
    return [b,(b[0]+(b[0]-a[0])/math.hypot(b[0]-a[0],b[1]-a[1])*26,b[1]+(b[1]-a[1])/math.hypot(b[0]-a[0],b[1]-a[1])*26),cible]
_a=np.array(ROUTES[0]['pts']);_c=_a[np.hypot(_a[:,0]-_t[0][0]+25,_a[:,1]-_t[0][1]-30).argmin()];_n=bout(_t[1],_t[0],tuple(_c));_z=entre('VENT-DEBOUT','LA CASSE');_su=bout(_t[-2],_t[-1],_z)
_l=ligne_lisse(_n[::-1][:-1]+[_n[0]],6,16);_m=ligne_lisse([_su[0],_su[1],_z],6,18)
ROUTES.append(dict(nom='tole',genre='route',largeur=7,pts=[[round(float(a),1),round(float(b),1)] for a,b in np.r_[_l[:-1],np.array(_t),_m[1:]]]));DV=np.minimum(DV,dseg(gx,gy,np.array(ROUTES[-1]['pts'])))
_f=tuple(ROUTES[-1]['pts'][-1]);_o=entre('CLAIR-ALLÉE','LES ÉOLIENNES')
route('corniche','route',7,[_f,('VENT-DEBOUT','LE BUNKER'),('VENT-DEBOUT','LES CABANONS'),('BRAISE-NOIRE','LES CABANONS',.4),('BRAISE-NOIRE','PORT-ROUILLE'),('BONNE-AFFAIRE','PORT-ROUILLE'),('CENT-MARCHES','LE RADEAU'),('CENT-MARCHES','MARÉE-BASSE'),('GRAND-FRISSON','MARÉE-BASSE'),('GRAND-FRISSON','LE LAVOIR'),('GRAND-FRISSON','LE VIEUX MOULIN'),('CLAIR-ALLÉE','LE VIEUX MOULIN'),('CLAIR-ALLÉE','LA BERGERIE'),_o])
route('crete','route',7,[_o,('COUDE-À-COUDE','LES ÉOLIENNES'),(-900,330),('COUDE-À-COUDE','LE BIVOUAC'),('PIERRE-FENDUE','COUDE-À-COUDE'),('PIERRE-FENDUE','COUP-FRANC',.35),('PIERRE-FENDUE','MORTE-LUNE'),('MORTE-LUNE','LA CROIX'),('FORT-SILENCE','MORTE-LUNE',.4,-70),('FORT-SILENCE','LE BELVÉDÈRE'),('HAUTE-TENSION','LE BELVÉDÈRE'),('HAUTE-TENSION','LE REFUGE'),('BOIS-DEBOUT','LE REFUGE'),('BOIS-DEBOUT','LE VERGER'),('BOIS-DEBOUT',"L'ANTENNE"),("BOTTE-D'OR","L'ANTENNE"),(895,330),(880,170)])
route('boulevard','route',7,[('BONNE-AFFAIRE','PORT-ROUILLE'),('BONNE-AFFAIRE','BRAISE-NOIRE'),('GARE-MINUIT','BRAISE-NOIRE'),('DERNIER-RANG','BRAISE-NOIRE',.6),('DERNIER-RANG','VENT-DEBOUT',.6),('TÔLE-FROIDE','VENT-DEBOUT'),_f])
route('ville_o','rue',6,[('COUP-FRANC','PLEIN-PHARE'),('PLEIN-PHARE','VERTIGE'),('VERTIGE','CENT-MARCHES',.4),('GRAND-FRISSON','CENT-MARCHES',.5,60),('CLAIR-ALLÉE','GRAND-FRISSON'),('CLAIR-ALLÉE','LE VIEUX MOULIN')])
route('ville_s','rue',6,[('PLEIN-PHARE','VERTIGE'),('VERTIGE','CENT-MARCHES',.4),('VERTIGE','BONNE-AFFAIRE',.7),('GARE-MINUIT','BONNE-AFFAIRE',.6),('GARE-MINUIT','BRAISE-NOIRE')])
route('haute','route',6,[('PIERRE-FENDUE','COUP-FRANC',.35),('MORTE-LUNE','COUP-FRANC',.35),('COUP-FRANC','GARDE-À-VOUS'),('GARDE-À-VOUS','VERTIGE')])
route('berge','route',6,[('MORTE-LUNE','COUP-FRANC',.35),('FORT-SILENCE','GARDE-À-VOUS',.35),('FORT-SILENCE','BÉTON-FRAIS',.35),('HAUTE-TENSION','BÉTON-FRAIS',.35),('HAUTE-TENSION','SANG-FROID',.35),('BOIS-DEBOUT','SANG-FROID',.35),('BOIS-DEBOUT',"BOTTE-D'OR"),("BOTTE-D'OR","L'ANTENNE")])
route('grue','route',6,[('HAUTE-TENSION','BÉTON-FRAIS',.35),('BÉTON-FRAIS','SANG-FROID'),('SANG-FROID','GARE-MINUIT')])
route('ecole','rue',6,[('SANG-FROID','DERNIER-RANG'),('GARE-MINUIT','DERNIER-RANG'),('DERNIER-RANG','BRAISE-NOIRE',.6)])
route('place','rue',6,[('GRAND-FRISSON','CENT-MARCHES'),('CENT-MARCHES','MARÉE-BASSE')])
def vers(n,x,y,m=5.):
    l=NOM[n];T_=l.tour_de(48);i=np.hypot(T_[:,0]-x,T_[:,1]-y).argmin();q=T_[i]-[l.x,l.y];q=q/np.hypot(*q);return float(T_[i,0]+q[0]*m),float(T_[i,1]+q[1]*m)
def lien(nom,a,b): A,B=NOM[a],NOM[b];route(nom,'chemin',3,[vers(a,B.x,B.y),vers(b,A.x,A.y)],flou=26)
for i,(a,b) in enumerate([('LES ÉOLIENNES','LA BERGERIE'),('LA BERGERIE','LE CHÊNE'),('LE CHÊNE','LE PHARE'),('LE CHÊNE','LE LAVOIR'),('LE BIVOUAC','LA MINE'),('LA MINE','LA CROIX'),('LA CROIX','LE BELVÉDÈRE'),('LE BELVÉDÈRE','LE REFUGE'),('LE REFUGE','LE VERGER'),('LE VERGER',"L'ANTENNE"),('LA CASSE','LE BUNKER')]): lien('sentier_%d'%i,a,b)
# les entrees : du bord de chaque lieu jusqu'a la route la plus proche
def entrees():
    for l in LIEUX:
        T_=l.tour_de(72);D_=[];
        for r in ROUTES:
            if r['nom'].startswith('entree') or r['nom']=='autoroute' and not l.petit and l.nom!='PLEIN-PHARE': continue
            q=np.array(r['pts']);q=q[2:-2] if len(q)>8 else q;d=np.hypot(T_[:,None,0]-q[None,:,0],T_[:,None,1]-q[None,:,1])
            for i in range(0,72,2): j=int(d[i].argmin());D_.append((float(d[i,j]),i,q[j]))
        D_.sort(key=lambda e:e[0]);G=[]
        for d,i,q in D_:
            if d>95 or len(G)>=(1 if l.petit else 3): break
            if any(math.hypot(*(T_[i]-T_[k]))>1 and math.hypot(*(T_[i]-T_[k]))<l.b*1.5 or i==k for k in G): continue
            G.append(i);u=T_[i]-[l.x,l.y];u=u/np.hypot(*u);a=T_[i]-u*7;b=T_[i]+(q-T_[i])*.5+u*2
            if l.nom=='TÔLE-FROIDE' and d<16: continue
            ROUTES.append(dict(nom='entree_%d_%d'%(LIEUX.index(l),len(G)),genre='chemin' if l.petit else 'route',largeur=3.6 if l.petit else 5.5,pts=[[round(float(x),1),round(float(y),1)] for x,y in ligne_lisse([a,T_[i]+u*2,b,q],3,6)]))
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
      if r['nom'][:3] not in('ent','sen'): p=np.array(r['pts']);print(r['nom'],r['genre'],r['largeur'],round(float(np.hypot(*np.diff(p,axis=0).T).sum())),'m',end=' | ')
    json.dump(dict(lieux=[dict(nom=l.nom,quoi=l.quoi,x=l.x,y=l.y,z=l.z,a=l.a,b=l.b,tour=l.tour,genre=l.genre,petit=l.petit,contour=[[round(float(a),1),round(float(b),1)] for a,b in l.tour_de(36)]) for l in LIEUX],rail=RAIL,routes=ROUTES,riviere=RIVIERE,acces=acces(),coins=[]),open(ICI+'plan3.json','w'),ensure_ascii=False)
