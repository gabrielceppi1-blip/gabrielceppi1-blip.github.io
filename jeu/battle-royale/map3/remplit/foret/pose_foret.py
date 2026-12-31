"""pose_foret.py : la grosse foret (HAUTE-TENSION, VIEUX MOULIN, BOIS-DEBOUT) et les bosquets et haies des vides 1 et 6.
def pose(X) : deterministe, moins de 30 s. On AJOUTE seulement. Les sentiers, clairieres et le ruisseau sont calcules et ecrits dans plan.json (lu par sol.py)."""
import os,sys,json,math,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,distance_transform_edt as edt,binary_opening,label,zoom
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D));sys.path.insert(0,D)
from outil import *
from terrain_libre import fenetre
ZF=(420,800,385,790);ZB=(-260,20,640,810)
bruit=lambda g,sh,s:(lambda a:a/a.std())(gaussian_filter(g.standard_normal(sh),s))
def zone(X,Z,lieu,ptes=()):
    """tout ce qu'il faut savoir par case de 1 m (nord en haut)"""
    o=fenetre(X,*Z);x0,x1,y0,y1=Z;o['x0'],o['y1']=x0,y1;sh=o['H'].shape
    for x,y,r,n in X.neufs:                # ce que les autres equipes viennent d'ajouter
        if x0<x<x1 and y0<y<y1 and not n.startswith(('buisson','souche','rocher_0')): i,j=np.ogrid[:sh[0],:sh[1]];o['dur']=np.minimum(o['dur'],np.hypot(j+x0-x,y1-i-y)-(1.1 if n.startswith(('arbre','sapin')) else r))
    L=lieu[R_-y1:R_-y0+1,x0+R_:x1+R_+1];o['lieu']=edt(~L);return o
def at(o,F,x,y): return F[np.clip(np.round(o['y1']-np.asarray(y)).astype(int),0,F.shape[0]-1),np.clip(np.round(np.asarray(x)-o['x0']).astype(int),0,F.shape[1]-1)]
def arbres_la(X,Z): return np.array([[q[0],q[1]] for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin')) for q in l if q[2]>-100 and Z[0]-9<q[0]<Z[1]+9 and Z[2]-9<q[1]<Z[3]+9])
def seme(g,o,ok,R,deja,maxi,essais=140000):
    """disques de Poisson a rayon variable : R(m) par case ; deja = arbres deja la"""
    c=2.;cases={}
    def met(x,y,r): cases.setdefault((int(x//c),int(y//c)),[]).append((x,y,r))
    for x,y in deja: met(x,y,2.6)
    I=np.argwhere(ok);k=g.integers(0,len(I),essais);P=I[k]+g.uniform(-.5,.5,(essais,2));out=[]
    for i,j in P:
        x,y=o['x0']+j,o['y1']-i;ii,jj=int(round(i)),int(round(j))
        if not(0<=ii<ok.shape[0] and 0<=jj<ok.shape[1]) or not ok[ii,jj]: continue
        r=R[ii,jj];a,b=int(x//c),int(y//c);m=int(r//c)+1;bon=True
        for u in range(a-m,a+m+1):
            for v in range(b-m,b+m+1):
                for q in cases.get((u,v),()):
                    if (q[0]-x)**2+(q[1]-y)**2<(.5*(r+q[2]))**2: bon=False;break
                if not bon: break
            if not bon: break
        if bon: met(x,y,r);out.append((x,y,r))
        if len(out)>=maxi: break
    return out
def chemin(o,cout,A,B):
    """le chemin le moins cher de A a B sur la grille de 2 m"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    c=cout[::2,::2];h,w=c.shape;H=o['H'][::2,::2];n=np.arange(h*w).reshape(h,w);E=[]
    for di,dj in((0,1),(1,0),(1,1),(1,-1)):
        a=n[:h-di,max(0,-dj):w-max(0,dj)];b=n[di:,max(0,dj):w+min(0,dj)] ;l=2*math.hypot(di,dj);p=np.abs(H.flat[a]-H.flat[b])/l;E.append((a.ravel(),b.ravel(),((c.flat[a]+c.flat[b])/2*l*(1+(p/.14)**2)).ravel()))
    a,b,v=(np.concatenate(z) for z in zip(*E));G=coo_matrix((v,(a,b)),shape=(h*w,h*w)).tocsr();k=lambda p:int(round((o['y1']-p[1])/2))*w+int(round((p[0]-o['x0'])/2))
    d,pr=dijkstra(G,directed=False,indices=k(A),return_predecessors=True);q=k(B);L=[q]
    while q!=k(A) and q>=0: q=pr[q];L.append(q)
    P=np.array([[o['x0']+2*(z%w),o['y1']-2*(z//w)] for z in L[::-1]],float);s=np.stack([gaussian_filter(P[:,0],1.5,mode='nearest'),gaussian_filter(P[:,1],1.5,mode='nearest')],1);s[0],s[-1]=P[0],P[-1];return s
def dist_a(o,P):
    sh=o['H'].shape;yy,xx=np.mgrid[:sh[0],:sh[1]];Q=[]
    for a,b in zip(P[:-1],P[1:]): n=max(2,int(np.hypot(*(b-a)))+1);t=np.linspace(0,1,n)[:,None];Q.append(a*(1-t)+b*t)
    d,_=cKDTree(np.concatenate(Q)).query(np.stack([xx+o['x0'],o['y1']-yy],-1).reshape(-1,2));return d.reshape(sh)
def essence(o,g,haut,feu,pin,x,y,bord):
    """par taches : sapins en haut et au coeur, feuillus en bas et en lisiere, un peu de pins ; quelques intrus"""
    r=g.random();h=at(o,haut,x,y)
    if r<.06: h=-h
    if h>.12: return ['sapin_n1','sapin_n2','sapin_n2','sapin_n3','sapin_n1'][int(g.integers(5))] if at(o,pin,x,y)<1.1 else 'sapin_pin'
    f=at(o,feu,x,y)
    if bord<9 and g.random()<.34: return 'arbre_bouleau'
    return 'arbre_hetre' if f>.45 else 'arbre_chene' if f>-.35 else 'arbre_erable' if f>-1.15 else 'arbre_bouleau'
def plante(X,o,g,T,champs,bordF):
    n=0
    for x,y,r in T:
        b=float(at(o,bordF,x,y));e_=essence(o,g,*champs,x,y,b);u=g.random();s=g.uniform(.58,.8) if u<.2 else g.uniform(.84,1.12) if u<.78 else g.uniform(1.12,1.32)      # jeunes, adultes, vieux
        if b<6: s*=.9
        n+=X.met(e_,x,y,g.uniform(0,360),-(.13+.1*min(1.2,X.pente(x,y,1)))*s,round(float(s),2),True)
    return n
def touffes(X,o,g,ok,poids,nb,prises,ec=1.5):
    """buissons, fougeres, souches : par taches, jamais dans un tronc"""
    I=np.argwhere(ok&(poids>.03));p=poids[ok&(poids>.03)];k=g.choice(len(I),min(len(I),nb*3),False,p/p.sum());T=[];c={}
    for x,y in prises: c.setdefault((int(x//2),int(y//2)),[]).append((x,y,1.0))
    tache=bruit(g,ok.shape,7);n=0;cp={}
    for i,j in I[k]:
        if n>=nb: break
        x,y=o['x0']+j+g.uniform(-.45,.45),o['y1']-i+g.uniform(-.45,.45);a,b=int(x//2),int(y//2)
        if any((q[0]-x)**2+(q[1]-y)**2<q[2]**2 for u in(-1,0,1) for v in(-1,0,1) for q in c.get((a+u,b+v),())): continue
        t=tache[i,j]+g.normal(0,.35);m=('souche_1' if g.random()<.05 else 'buisson_roux' if t>.95 else 'buisson_or' if t>.35 else 'buisson_3' if t>-.25 else 'buisson_0' if t>-1 else 'buisson_1')
        s=g.uniform(.75,1.15) if m=='souche_1' else g.uniform(.6,1.15) if m in('buisson_or','buisson_roux') else g.uniform(.65,1.45);X.met(m,x,y,g.uniform(0,360),-(.06+.32*min(1,X.pente(x,y,.8)))*s,round(float(s),2),True);c.setdefault((a,b),[]).append((x,y,ec*g.uniform(.6,1.1)));cp[m]=cp.get(m,0)+1;n+=1
    return cp
# ---------- le plan : clairieres (x, y, rayon), sentiers (points de passage), ruisseau, bosquets, haies
CLAIR=dict(coupe=(679,668,14.),cabane=(742,614,11.),affut=(486,748,11.))
BOSQUETS=[(-198,778,21),(-226,724,14),(-155,797,15),(-32,765,22),(-84,744,13),(-6,706,17),(-120,655,11)]
HAIES=[[(-255,747),(-205,753),(-152,748),(-131,745)],[(-176,716),(-172,745),(-163,775)],[(-58,792),(-60,760),(-52,722)],[(-52,722),(-28,731),(8,727)]]
def garde(X,o,Z):
    """ce que les arbres laissent libre : cables, departs de vehicules, coffres, points de tir"""
    sh=o['H'].shape;yy,xx=np.mgrid[:sh[0],:sh[1]];gx,gy=xx+Z[0],Z[3]-yy;m=np.full(sh,99.)
    for t in X.PL['tyroliennes']:
        a,b=np.array(t['de'][:2]),np.array(t['a'][:2]);d=b-a;u=np.clip(((gx-a[0])*d[0]+(gy-a[1])*d[1])/(d@d),0,1);m=np.minimum(m,np.hypot(gx-a[0]-u*d[0],gy-a[1]-u*d[1])-3.5)
    P=[q[:2] for q in X.C['coffres']]+[q[1:3] for q in X.PL['vehicules']+[['q',*q] for q in X.PL['quads']]]+[q[:2] for q in X.PL['snipers']]
    for x,y in P:
        if Z[0]-9<x<Z[1]+9 and Z[2]-9<y<Z[3]+9: m=np.minimum(m,np.hypot(gx-x,gy-y)-1.)
    return m
def bord_voie(o,p,dehors=1.0):
    """le bord de voie le plus proche d'un point"""
    F_=np.argwhere((o['voie']>dehors)&(o['voie']<dehors+1.5)&(o['eau']>1)&(o['dur']>1.5)&(o['pente']<.38));k=((o['x0']+F_[:,1]-p[0])**2+(o['y1']-F_[:,0]-p[1])**2).argmin();return (float(o['x0']+F_[k,1]),float(o['y1']-F_[k,0]))
class Scene:
    """pose les objets d'une clairiere un par un, a la premiere place libre autour de celle qu'on veut"""
    def __init__(s,X,c,cap): s.X,s.c,s.cap,s.faits,s.rates=X,c,cap,[],[]
    def pt(s,u,v): c,t=math.cos(math.radians(s.cap)),math.sin(math.radians(s.cap));return s.c[0]+u*c-v*t,s.c[1]+u*t+v*c
    def met(s,n,u,v,a,dz=0.,e=1,marge=.25,force=False):
        for r in (0,.8,1.6,2.4,3.2,4.2,5.2,6.4):
            for k in range(1 if r==0 else 10):
                x,y=s.pt(u+r*math.cos(k*.63),v+r*math.sin(k*.63))
                if force or s.X.libre(x,y,min(s.X.rayon(n)*e,4.),marge) and s.X.pente(x,y,1.5)<.32: s.X.met(n,x,y,a+s.cap,dz,e,True);s.faits.append((n,x,y));return x,y
        s.rates.append(n);return None
def pose(X):
    t0=time_();lieu=np.load(S+'remplit/routes/lieu.npz')['L'];CO=[];PLAN={};avant=sum(len(l) for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin')));cpt={}
    def coffre(x,y,a,nom,dz=0.): CO.append([round(x,2),round(y,2),round(X.sol(x,y)+dz,2),round(a%360,1),nom]);X.neufs.append((x,y,.6,'coffre'))
    # ===== 1. LA FORET
    g=np.random.default_rng(2912);Z=ZF;o=zone(X,Z,lieu);sh=o['H'].shape;yy,xx=np.mgrid[:sh[0],:sh[1]];gx,gy=xx+Z[0],Z[3]-yy;gar=garde(X,o,Z);bat=np.full(sh,999.)
    for q in X.C['bat']: bat=np.minimum(bat,np.hypot(gx-q['x'],gy-q['y']))
    lie=(o['lieu']>2)|(((gx>585)&(gy<628)|(gx>538)&(gy<572))&(bat>32)&(o['dur']>6));ok=(o['voie']>3.7)&(o['dur']>4)&(o['eau']>2)&(o['pente']<.8)&lie&(o['cercle']>-14)&(gar>3)
    deja=arbres_la(X,Z);gene=np.full(sh,99.);d_=cKDTree(deja).query(np.stack([gx,gy],-1).reshape(-1,2))[0].reshape(sh)
    cout=1+2.2*np.clip(bruit(g,sh,9)+.6,0,2)+60*(o['dur']<2)+70*(d_<3.6)+25*np.clip(o['pente']-.35,0,1)+12*(o['voie']<.8)+60*(o['eau']<1.5)+40*(o['cercle']<4)+18*((o['lieu']<1)&(bat>40))
    c1,c2,c3=(CLAIR[k][:2] for k in ('coupe','cabane','affut'));B=lambda *p:bord_voie(o,p)
    s1=[chemin(o,cout,B(675,627),c1),chemin(o,cout,c1,c2),chemin(o,cout,c2,B(748,556))];s2=[chemin(o,cout,B(470,732),c3),chemin(o,cout,c3,B(541,770))];s3=[chemin(o,cout,B(438,498),(560,446)),chemin(o,cout,(560,446),(604,474))]
    SE=[np.concatenate([p if i==0 else p[1:] for i,p in enumerate(s)]) for s in (s1,s2,s3)];ds=np.min([dist_a(o,p) for p in SE],0)
    cl=np.min([np.hypot(gx-x,gy-y)-r*(1+.13*np.sin(3*np.arctan2(gy-y,gx-x)+x)) for x,y,r in CLAIR.values()],0)
    # le ruisseau de pierres : la ligne de plus grande pente, de la hauteur jusqu'au fosse de la route
    Hs=gaussian_filter(o['H'],5);p=np.array([736.,694.]);RU=[p.copy()];di=np.zeros(2)
    for _ in range(120):
        i,j=int(round(Z[3]-p[1])),int(round(p[0]-Z[0]));gr=np.array([-(Hs[i,j+2]-Hs[i,j-2])/4,(Hs[i+2,j]-Hs[i-2,j])/4]);di=.55*di+gr/(np.linalg.norm(gr)+1e-6);di+=.35*np.array([-di[1],di[0]])*math.sin(_*.33);di/=np.linalg.norm(di);p=p+di*1.5
        if not(4<p[0]-Z[0]<sh[1]-5 and 4<Z[3]-p[1]<sh[0]-5) or at(o,o['voie'],*p)<3.5 or at(o,o['dur'],*p)<2: break
        RU.append(p.copy())
    RU=np.array(RU);dr=dist_a(o,RU) if len(RU)>8 else np.full(sh,99.)
    # les trois clairieres
    rt=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    e1=s1[0][-6];cap=rt(c1,e1);S1=Scene(X,c1,cap)             # u = vers l'entree du sentier
    S1.met('bd_troncs',-1.0,8.6,8);a_=S1.met('ht_bois',-7.4,2.6,90);S1.met('fs_bois',-4.2,-8.8,14);S1.met('ca_billot',2.2,-3.4,20);S1.met('bd_billots',4.6,-5.8,50);S1.met('ca_buches',-9.4,-4.4,82);S1.met('rp_tracteur',4.4,3.6,-70);S1.met('ca_brouette',.6,-5.2,200);S1.met('ev_rondin_a',.2,1.6,35);S1.met('dt_outils',2.8,-1.6,10)
    for k in range(26): an=g.uniform(0,6.28);r=g.uniform(4.5,17);x,y=c1[0]+r*math.cos(an),c1[1]+r*math.sin(an);(X.libre(x,y,.55,.5) and at(o,ds,x,y)>1.6 and X.met('souche_1',x,y,g.uniform(0,360),-.06,round(float(g.uniform(.7,1.1)),2),True))
    if a_: u=math.radians(cap);q=(a_[0]-2.7*math.cos(u),a_[1]-2.7*math.sin(u));coffre(*q,cap+180,'LA FORÊT')
    e2=s1[1][-6];cap=rt(c2,e2);S2=Scene(X,c2,cap);a_=S2.met('ca_cabane_rondins',-5.2,1.2,90)       # la porte (-y du modele) regarde le sentier
    if a_: t=math.radians(cap+90);coffre(a_[0]-1.75*math.cos(t)-1.45*math.sin(t),a_[1]-1.75*math.sin(t)+1.45*math.cos(t),cap+90,'LA FORÊT',.15)
    f=S2.met('ev_feu',3.2,-1.6,0)
    if f: [S2.met(n,3.2+2.1*math.cos(b),-1.6+2.1*math.sin(b),math.degrees(b)+90,marge=.1) for n,b in(('ev_rondin_b',2.4),('ev_rondin_a',4.1))]
    S2.met('ca_buches',-4.0,-5.8,0);S2.met('ca_tonneau',-1.6,4.7,0);S2.met('ca_banc',-.8,-4.6,150);S2.met('ca_lettres',4.2,3.4,180)
    e3=s2[0][-6];cap=rt(c3,e3);S3=Scene(X,c3,cap);S3.met('ca_ruche_a',-6.4,-3.4,82);S3.met('ca_ruche_b',-6.9,-1.2,95);S3.met('ca_ruche_c',-6.5,1.1,90);S3.met('ca_ruche_a',-6.0,3.2,104);S3.met('ca_tablepique',2.2,3.4,25);S3.met('ca_banc',-1.4,-6.3,180)
    ch=S3.met('ev_tente_c',2.6,-5.4,120)       # l'affut du garde : un vieux chene, son echelle, une caisse ; le coffre derriere, dans les fourres
    k=S3.pt(-9.6,-7.2);X.met('arbre_chene',*k,40,-.2,1.32,True);t=math.radians(cap+30);X.met('ca_echelle',k[0]+.95*math.cos(t),k[1]+.95*math.sin(t),cap+30+90,0,1,True);S3.met('ev_caisse',-7.4,-6.6,20);coffre(k[0]-2.2*math.cos(t),k[1]-2.2*math.sin(t),cap+210,'LA FORÊT')
    # les arbres
    for x,y,r,n in X.neufs:
        if Z[0]<x<Z[1] and Z[2]<y<Z[3] and not n.startswith(('souche','ev_rondin','dt_')): gene=np.minimum(gene,np.hypot(gx-x,gy-y)-min(r,5))
    libre=ok&(ds>2.7)&(cl>0)&(dr>2.3)&(gene>1.9);bois=libre&(o['bot']>1.5);bord=np.minimum(edt(ok|(o['cercle']<0)|(cl<0)|(ds<2.7)),99.)
    pat=bruit(g,sh,10);R=np.clip(2.85+2.3*np.exp(-np.maximum(0,bord-3)/6.)+.22*pat,2.6,5.6);R=np.where(o['cercle']<0,4.6,R);R=np.where((gx>585)&(o['lieu']<=2),np.maximum(R,3.2),R)
    haut=(gaussian_filter(o['H'],6)-52)/9+.75*bruit(g,sh,14);T=seme(g,o,bois,R,np.concatenate([deja,[[x,y] for x,y,r,n in X.neufs if n.startswith('arbre')]]),3150);cpt['foret']=plante(X,o,g,T,(haut,bruit(g,sh,11),bruit(g,sh,16)),bord)
    # le sous-bois : fourres en lisiere, fougeres et buissons sous les arbres, souches
    pris=[(x,y) for x,y,r in T]+deja.tolist();po=.35+1.5*np.exp(-((bord-4)/4.)**2)+.5*np.clip(bruit(g,sh,6),0,2);cpt['sous-bois']=touffes(X,o,g,ok&(ds>1.5)&(cl>-1.5)&(dr>1.6)&(gene>.7)&(o['bot']>1.0),po,2650,pris)
    n=0;pr=[]
    for q,(a,b) in enumerate(zip(RU[:-1],RU[1:])):          # les pierres du ruisseau : grosses au bord, petites au milieu, un gue ou passe le sentier
        t=(b-a)/1.5;nv=np.array([-t[1],t[0]])
        for w in (g.uniform(-.5,.5),g.uniform(1.1,1.9),-g.uniform(1.1,1.9),g.uniform(-1.5,1.5)):
            x,y=a+t*g.uniform(0,1.5)+nv*w
            if at(o,ds,x,y)<1.7 or at(o,o['bot'],x,y)<1.3 or at(o,o['voie'],x,y)<2 or at(o,gene,x,y)<.6 or at(o,d_,x,y)<1. or any((x-u)**2+(y-v)**2<.62 for u,v in pr[-26:]): continue
            gr=abs(w)>1;X.met('rocher_0' if g.random()<.6 else 'rocher_1',x,y,g.uniform(0,360),-.12,round(float(g.uniform(.42,.78) if gr else g.uniform(.2,.4)),2),True);pr.append((x,y));n+=1
    cpt['pierres']=n;PLAN.update(sentiers=[np.round(p,1).tolist() for p in SE],ruisseau=np.round(RU,1).tolist(),clairieres=[list(c) for c in CLAIR.values()],Z=Z);masque={'foret':np.round(255*np.clip(gaussian_filter(((bois|((o['bot']<=1.5)&libre))&(o['cercle']>-14)).astype(float),3),0,1)).astype('u1')}
    X.foret=dict(o=o,T=T,SE=SE,RU=RU,ok=ok,S=[S1,S2,S3])
    # ===== 2. LES BOSQUETS ET LES HAIES
    g=np.random.default_rng(16);Z=ZB;o=zone(X,Z,lieu);sh=o['H'].shape;yy,xx=np.mgrid[:sh[0],:sh[1]];gx,gy=xx+Z[0],Z[3]-yy;gar=garde(X,o,Z);ok=(o['voie']>3.7)&(o['dur']>4)&(o['eau']>2)&(o['pente']<.8)&(o['lieu']>2)&(o['cercle']>2)&(gar>3);deja=arbres_la(X,Z)
    f=np.max([1-np.hypot(gx-x,gy-y)/(r*(1+.16*np.sin(2*np.arctan2(gy-y,gx-x)+x)+.10*np.sin(5*np.arctan2(gy-y,gx-x)+y))) for x,y,r in BOSQUETS],0);bo=ok&(f>0)&(o['bot']>1.6);dh=np.min([dist_a(o,np.array(h,float)) for h in HAIES],0)
    T=seme(g,o,bo,np.clip(4.6-2.4*f,3.,4.6),deja,520);cpt['bosquets']=plante(X,o,g,T,((gaussian_filter(o['H'],6)-55)/9+.5*bruit(g,sh,14)-.25,bruit(g,sh,11),bruit(g,sh,16)),np.clip(f*20,0,99));pris=[(x,y) for x,y,r in T]+deja.tolist()
    nh=0;na=0;D0=o['bot']
    for h in HAIES:                       # haie de champ : buissons serres, un grand arbre tous les 9 a 13 m, un passage de 4 m tous les 26 m
        h=np.array(h,float);L=0.;pa=g.uniform(4,9)
        for a,b in zip(h[:-1],h[1:]):
            l=float(np.hypot(*(b-a)));t=(b-a)/l;nv=np.array([-t[1],t[0]]);u=0.
            while u<l:
                w=.55*math.sin((L+u)*.21)+g.normal(0,.22);x,y=a+t*u+nv*w;trou=(L+u)%26>22
                if not trou and at(o,ok,x,y) and at(o,D0,x,y)>1.3 and min((np.hypot(x-p,y-q) for p,q in pris),default=9)>.9:
                    if L+u>pa and min((np.hypot(x-p,y-q) for p,q in pris),default=9)>4.5: X.met(['arbre_chene','arbre_erable','arbre_bouleau','arbre_hetre'][int(g.integers(4))],x,y,g.uniform(0,360),-.2,round(float(g.uniform(.8,1.15)),2),True);pris.append((x,y));na+=1;pa=L+u+g.uniform(9,13)
                    else: X.met(['buisson_3','buisson_0','buisson_3','buisson_1','buisson_or'][int(g.integers(5))],x,y,g.uniform(0,360),-.1,round(float(g.uniform(.95,1.45)),2),True);nh+=1
                u+=g.uniform(.95,1.35)
            L+=l
    cpt['haies']=(nh,na);cpt['sous-bois bosquets']=touffes(X,o,g,ok&(f>-.18)&(o['bot']>1.),.4+1.2*np.exp(-(f/.2)**2),430,pris);masque['bosquets']=np.round(255*np.clip(gaussian_filter((bo&(f>.05)).astype(float),2.5),0,1)).astype('u1');X.bosq=dict(o=o,T=T)
    PLAN['ZB']=Z;json.dump(PLAN,open(D+'/plan.json','w'));json.dump(CO,open(D+'/coffres.json','w'),ensure_ascii=False);np.savez_compressed(D+'/masque.npz',**masque)
    apres=sum(len(l) for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin')));print('foret :',cpt);print('  arbres sur toute la map :',avant,'->',apres,'(+%.0f %%)'%(100*(apres-avant)/avant),'coffres',len(CO),'ruisseau',len(RU)*1.5,'m, sentiers',[round(float(np.hypot(*np.diff(p,axis=0).T).sum())) for p in SE],'m ; pas de place pour',S1.rates+S2.rates+S3.rates,round(time_()-t0,1),'s')
from time import time as time_
