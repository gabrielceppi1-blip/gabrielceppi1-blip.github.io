"""plan_pr.py : plan cote de PORT-ROUILLE (u, v en metres, z local 0 = dessus du quai) et calcul des lignes de tir sur le plan.  python plan_pr.py -> chiffres + essai/plan.png"""
import json,math,random,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/port29/';NOM='PORT-ROUILLE'
_p=next(l for l in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if l['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
_t=open(S+'equipes/vertige/donnees/plan_vt.py',encoding='utf8').read().replace("'VERTIGE'","'PORT-ROUILLE'")
for k in('tourne','contour_b','dedans','dseg','dpoly','donnees','routes','contour_l'): exec('def '+k+_t.split('\ndef '+k)[1].split('\ndef ')[0].split('\n#')[0])
rc=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)]
QV=-89.                       # nu du mur de quai (terrain3, ouvrages27.js)
# P : emprise ; Z : hauteurs des niveaux ou l'on marche ; z : pied (None = lu sur le terrain) ; plein : arrete la vue ; sol : aplanit le terrain autour
BAT={
 'cargo':dict(u=-28.,v=-101.6,a=0,P=[(-52,-7),(-48,-9),(40,-9),(48,-5.5),(52,0),(48,5.5),(40,9),(-48,9),(-52,7)],Z=[-2.4,0.,3.2,6.2,9.2,12.2],z=0.,plein=1,sol=0),
 'grue_a':dict(u=-36.,v=-78.,a=0,P=rc(-7,7,-9,9),Z=[4.8,18.],z=0.,plein=0,sol=0),
 'grue_b':dict(u=72.,v=-78.5,a=0,P=rc(-5,5,-5,5),Z=[6.],z=0.,plein=0,sol=0),
 'hangar':dict(u=-86.,v=-34.,a=5,P=rc(-18,18,-10.5,10.5),Z=[.1,4.3,8.6],z=None,plein=1,sol=1),
 'criee':dict(u=82.,v=-38.,a=-8,P=rc(-14,14,-7.5,7.5),Z=[.15,4.2,8.],z=None,plein=1,sol=1),
 'capi':dict(u=113.,v=-19.,a=-17,P=rc(-7,7,-5.5,5.5),Z=[.15,3.45,6.75,10.05],z=None,plein=1,sol=1),
 'cale':dict(u=38.,v=-57.,a=0,P=rc(-7,7,-26.5,26.5),Z=[-2.8],z=0.,plein=0,sol=0),
 'chalutier':dict(u=38.2,v=-64.,a=90,P=rc(-11,11,-3,3),Z=[0.,3.2,5.7],z=-2.8,plein=1,sol=0),
 'phare':dict(u=-121.,v=-77.,a=180,P=[(3.9*math.cos(t*math.pi/6),3.9*math.sin(t*math.pi/6)) for t in range(12)],Z=[.2,13.],z=0.,plein=1,sol=0),
 'jetee':dict(u=104.,v=-112.,a=0,P=rc(-9,9,-24,24),Z=[-1.9],z=0.,plein=0,sol=0),
 'filets':dict(u=-66.,v=39.,a=-4,P=rc(-9.5,9.5,-5.5,5.5),Z=[.15,3.75,7.35],z=None,plein=1,sol=1),
 'douane':dict(u=61.,v=46.,a=14,P=rc(-5,5,-3.8,3.8),Z=[.15,3.4],z=None,plein=1,sol=1)}
CO=('bleu','orange','vert','creme')
# conteneurs : u, v, tour, etages, genre du bas (f ferme, o ouvert, t traversant)
# vraies piles serrees : centre u, v, tour, longueur (en conteneurs), rangs, etages rang par rang, genre du bas de chacun ; les bouts ouverts regardent dehors
BLOCS=[(-45,-51,0,3,2,(2,2,1, 2,3,1),'offtff'),(-17,-51,0,3,2,(2,3,2, 1,2,2),'fffoff'),(8,-50,0,2,2,(3,2, 2,2),'offo'),(-31,-33,0,3,2,(1,2,2, 1,3,2),'offofo'),(-3,-33,0,3,2,(2,2,1, 2,3,1),'fftoff'),(19.5,-32,90,2,2,(2,3, 2,2),'ofof'),(-44,-15,0,3,2,(1,2,2, 1,2,1),'offffo'),(9,-14.5,0,2,2,(2,2, 1,3),'ofof'),
 (-122,-45,90,2,2,(2,3, 2,2),'offo'),(-121,-13,84,2,1,(2,1),'fo'),(-118,13,8,2,1,(2,1),'ot'),(-89,-61.5,0,3,1,(2,1,2),'oto'),(-92,-74.2,90,1,2,(2,1),'ft'),(-62,-74.2,90,1,2,(2,3),'of'),(-13,-74.2,90,1,2,(3,2),'fo'),(12,-74.2,90,1,2,(1,2),'tf'),(95,-74.2,90,1,2,(2,2),'fo'),
 (60,-45,90,2,2,(2,2, 3,2),'offo'),(58,-20,90,2,1,(2,2),'of'),(84,-9,-4,3,1,(2,2,1),'ofo'),(59,5,0,2,1,(2,2),'of'),(105,-63,0,2,1,(2,1),'ot'),
 (-27,38,4,2,1,(2,1),'ot'),(22,44,-8,2,1,(2,2),'ff'),(-106,36,84,2,1,(2,1),'ft'),(92,41,12,2,1,(2,1),'ft')]
def _blocs():
    o=[]
    for b,(u,v,a,nl,nw,H,g) in enumerate(BLOCS):
        for j in range(nw):
            for i in range(nl):
                x,y=(i-(nl-1)/2)*6.13,(j-(nw-1)/2)*2.53;q=tourne([(x,y)],u,v,a)[0];k=j*nl+i;gi=g[k]
                if gi=='o' and 0<i<nl-1: gi='f'
                o.append((q[0],q[1],a+(180 if i==0 and nl>1 or nl==1 and j%2 else 0),H[k],gi,b*5+j*2+i))
    return o
PILES=_blocs()+[(-117,-27,14,1,'t'),(116,-73,6,1,'t'),(-5,27,62,1,'o'),(104,28,-58,1,'o'),(-42,-68.5,3,1,'t')]
# gros objets du kit (hauteur > 1,8 m) : demi-longueur, demi-largeur
HAUTS=dict(tf_conteneur=(3.05,1.25),pr_filets=(3.1,.6),pr_casiers=(2.6,.75),pr_caisses=(2.5,.7),pr_bateau=(5.2,1.7),pr_tracteur=(5.6,1.3),pr_bobines=(2.4,1.1),pr_mur=(3.05,.25),pr_glace=(1.7,1.2),pr_remorque=(6.1,1.3),pr_cabane=(6.6,1.45),pr_mur12=(6.1,.25),pr_mur12b=(6.1,.25))
MIS=[('pr_bateau2',41,5,7),('pr_filets',-70,-85.2,90),('pr_mur',-101,-85.4,92),('pr_remorque',-19,-82.4,88),('pr_filets2',8,-85.3,90),('pr_remorque2',55,-82.4,91),('pr_tracteur2',88,-83,-90),('pr_filets',114,-85.3,88),('pr_bateau',-76,12,24),('pr_bateau2',18,8,-30),('pr_filets',62,-68,84),('pr_filets2',50,-34,8),('pr_filets',101,-38,68),('pr_casiers',67,-61,4),('pr_casiers2',94,-54,86),('pr_casiers',-58,-60,80),('pr_caisses',66,-46,78),('pr_tracteur',-66,-22,96),('pr_tracteur2',-2,50,176),('pr_tracteur',100,8,20),('pr_bobines',-73,-55,3),('pr_bobines',-107,-40,86),('pr_mur',-90,16,8),('pr_mur',-52,14,-6),('pr_mur2',34,14,5),('pr_mur',72,17,3),('pr_glace',63,-34,84),('pr_mur2',-28,-68,88),('pr_mur',50,-73,92),('pr_mur2',108,-80,86),('pr_mur',-106,-81,88),('pr_mur2',22,-83,90)]
ROUTE=[('pr_mur12',-97,50.9,90),('pr_tracteur',-90,67.2,-90),('pr_remorque',-58,51.0,88),('pr_mur12b',-51,67.4,92),('pr_cabane',-20,50.4,90),('pr_remorque2',-13,67.2,-90),('pr_mur12',13,52.,96),('pr_tracteur2',19,70.,-82),('pr_mur12b',43,64.2,86),('pr_remorque',50,79.6,94),('pr_cabane',74,60.6,98),('pr_mur12',81,74.4,100),('pr_tracteur',101,54.,70)]
PORTES=dict(hangar=[(-9,-11.5),(9.5,-11.5),(-19,3),(19,-4),(0,11.5)],criee=[(-15,0),(15,2),(-6,-8.5),(6,-8.5),(4,8.5)],capi=[(0,-6.5),(-8,1),(3,6.5)],filets=[(-4,-6.5),(10.5,0),(3,6.5)],douane=[(-6,0),(1,-4.8)],cale=[(0,27.5),(-9,-10),(9,6)],phare=[(-5.4,0)],jetee=[(0,25)],cargo=[(-26,14),(22,14),(48,14)])
def portes(): return [tourne([q],BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])[0] for n,P in PORTES.items() for q in P]+[(-49.,-11.),(-49.,-8.)]
MODS=[('pr_remorque',6.1,1.3),('mur12',6.1,.25),('pr_cabane',6.6,1.45),('filets12',6.2,.6),('pr_tracteur',5.6,1.3),('pr_bateau',5.2,1.7),('mur12',6.1,.25),('pr_remorque2',6.1,1.3)]
# rien de pose par le calcul ici : la cale, le devant de la criee, de la capitainerie et du hangar
def clair(U,V): return dedans(tourne(rc(-10,10,-28,36),38,-57,0),U,V)|dedans(tourne(rc(-14,14,-18,-7),82,-38,-8),U,V)|dedans(tourne(rc(-7,7,-15,-5),113,-19,-17),U,V)|dedans(tourne(rc(-14,14,-17,-10),-86,-34,5),U,V)
import os
def ecrans(): return json.load(open(D+'donnees/ecrans.json')) if os.path.exists(D+'donnees/ecrans.json') else []
def drue(U,V): return np.full(np.shape(U),50.)
def coeur(G,U,V):
    C=contour_l(G);U,V=np.asarray(U,float),np.asarray(V,float);q=dedans(C,U,V)|((V<-52)&(V>-88)&(np.abs(U)<129));q&=V>-88
    for P in routes(G,175):
        for a,b in zip(P,P[1:]):
            if abs(a[0])<190 and abs(a[1])<150: q&=dseg(U,V,a,b)>4.
    return q
_h=lambda n:HAUTS.get(n) or HAUTS[n.rstrip('2')]
def obstacles(plus=()):
    o=[contour_b(n) for n,b in BAT.items() if b['plein']];cale=tourne(rc(-7.6,7.6,-26,14),38,-57,0)
    for n in('grue_a','grue_b'):
        b=BAT[n];o+=[tourne(rc(sx*x-1,sx*x+1,sy*y-1,sy*y+1),b['u'],b['v'],0) for x,y in(((6,8),) if n=='grue_a' else ((4,4),)) for sx in(-1,1) for sy in(-1,1)]
    o+=[tourne(rc(-3.05,3.05,-1.25,1.25),u,v,a) for u,v,a,*_ in PILES]+[tourne(rc(-_h(n)[0],_h(n)[0],-_h(n)[1],_h(n)[1]),u,v,a) for n,u,v,a in list(MIS)+ROUTE+list(plus)];return o,cale
if __name__=='__main__':
    from numba import njit
    from PIL import Image,ImageDraw
    G=donnees(S+'equipes/final/pret3/');pas=.5;u=np.arange(-150,150,pas);v=np.arange(-115,95,pas);U,V=np.meshgrid(u,v,indexing='ij');obs,cale=obstacles();M=np.zeros(U.shape,bool);import sys;A='place' in sys.argv;E_=[] if A else ecrans();dm={n:(a,b) for n,a,b in MODS};obs+=[tourne(rc(-dm[n][0],dm[n][0],-dm[n][1],dm[n][1]),a,b,t) for n,a,b,t in E_]
    for P in obs: M|=dpoly(U,V,P)<.1
    Z=coeur(G,U,V);LIB=Z&~M
    @njit
    def tire(M,Z,P,nd,lim):
        r=np.zeros((len(P),nd),np.float32)
        for i in range(len(P)):
            for d in range(nd):
                a=2*np.pi*d/nd;c,s=np.cos(a),np.sin(a);t=1
                while True:
                    x=int(P[i,0]+c*t);y=int(P[i,1]+s*t)
                    if x<0 or y<0 or x>=M.shape[0] or y>=M.shape[1] or M[x,y]: break
                    if Z[x,y]: r[i,d]=t
                    t+=1
        return r
    if A:
        @njit
        def compte(Q,DI,LG,viv,X,Y,ca,sa,hw):
            n=0
            for i in range(len(Q)):
                if not viv[i]: continue
                k=DI[i,0]*sa-DI[i,1]*ca
                if abs(k)<.25: continue
                dx=X-Q[i,0];dy=Y-Q[i,1];t=(dx*sa-dy*ca)/k;w=(dx*DI[i,1]-dy*DI[i,0])/k
                if t>5 and t<44 and t<LG[i]-3 and abs(w)<hw: n+=1
            return n
        @njit
        def cherche(Q,DI,LG,viv,CX,OK,hw):
            b=(0,0,0)
            for g in range(len(CX)):
                for o in range(12):
                    if not OK[g,o]: continue
                    a=np.pi*o/12;n=compte(Q,DI,LG,viv,CX[g,0],CX[g,1],np.cos(a),np.sin(a),hw)
                    if n>b[0]: b=(n,g,o)
            return b
        rng=random.Random(4);PO=np.array(portes());from scipy import ndimage as nd
        for k in range(60):
            if k%4==0:
                LIB=Z&~M;P=np.argwhere(LIB[::9,::9])*9;r=tire(M,Z,P,60,45)*pas;i,d=np.nonzero(r>45);Q=P[i]*pas+np.array([-150.,-115.]);an=2*np.pi*d/60;DI=np.stack([np.cos(an),np.sin(an)],1);LG=r[i,d];viv=np.ones(len(Q),bool);print(k,'%.2f %%'%(100*len(Q)/r.size),flush=True)
                if len(Q)<.012*r.size: break
            n,hl,hw=MODS[(k*3+k//8)%len(MODS)];LARGE=nd.distance_transform_edt(~M)*pas;Zi=nd.distance_transform_edt(Z)*pas;CX=np.argwhere(Z[::5,::5])*5*pas+np.array([-150.,-115.]);OK=np.zeros((len(CX),12),bool)
            for o in range(12):
                a=math.pi*o/12;good=np.ones(len(CX),bool)
                for s_ in np.linspace(-hl,hl,9):
                    x=CX[:,0]+s_*math.cos(a);y=CX[:,1]+s_*math.sin(a);ii=np.clip(((x+150)/pas).astype(int),0,M.shape[0]-1);jj=np.clip(((y+115)/pas).astype(int),0,M.shape[1]-1);good&=(LARGE[ii,jj]>hw+1.7)&(Zi[ii,jj]>hw+.6)&~dedans(cale,x,y)&~clair(x,y)&(np.min(np.hypot(x[:,None]-PO[None,:,0],y[:,None]-PO[None,:,1]),1)>3.+hw)
                OK[:,o]=good
            c,g,o=cherche(Q,DI,LG,viv,CX,OK,hl*.95)
            if c<4: continue
            t=o*15+rng.uniform(-4,4);X,Y=CX[g];E_.append([n,round(float(X),2),round(float(Y),2),round(t,1)]);M|=dpoly(U,V,tourne(rc(-hl,hl,-hw,hw),X,Y,t))<.1;a=math.radians(t)
            for i in range(len(Q)):
                if viv[i] and compte(Q[i:i+1],DI[i:i+1],LG[i:i+1],viv[i:i+1],X,Y,math.cos(a),math.sin(a),hl): viv[i]=False
        json.dump(E_,open(D+'donnees/ecrans.json','w'));LIB=Z&~M;print('ecrans',len(E_),{n:sum(e[0]==n for e in E_) for n in dm})
    P=np.argwhere(LIB[::8,::8])*8;r=tire(M,Z,P,96,45)*pas;from scipy import ndimage as nd
    # le talus de 2,4 m entre le bas et le haut coupe aussi des vues : non compte ici
    print('surface libre %.0f m2 ; directions a plus de 45 m : %.2f %% ; places qui en ont une : %.0f %% ; moyenne de la plus longue %.0f m'%(LIB.sum()*pas*pas,100*(r>45).mean(),100*(r.max(1)>45).mean(),r.max(1).mean()));a=nd.distance_transform_edt(~M)*pas;print('abri haut le plus proche : moyenne %.1f m, pire %.1f m (les objets bas viennent en plus)'%(a[LIB].mean(),a[LIB].max()))
    for n,b in BAT.items():
        for m,c in BAT.items():
            if n<m and not {n,m}<={'cale','chalutier'} and any(bool(dedans(contour_b(m),np.array(p[0]),np.array(p[1]))) for p in contour_b(n)): print('CHEVAUCHE',n,m)
    for q in PILES+[(q[1],q[2],q[0]) for q in MIS]:
        for n in BAT:
            d=float(dpoly(np.array(float(q[0])),np.array(float(q[1])),contour_b(n)));n not in('grue_a','grue_b') and d<2.6 and print('TROP PRES',q[:3],n,round(d,1))
        if not bool(coeur(G,np.array(q[0]),np.array(q[1]))): print('HORS ZONE',q[:3])
    import rues_pr;from shapely.geometry import Polygon
    T_=[(('pile',round(q[0]),round(q[1])),tourne(rc(-3.03,3.03,-1.22,1.22),*q[:3])) for q in PILES]+[((n,round(a),round(b)),tourne(rc(-_h(n)[0],_h(n)[0],-_h(n)[1],_h(n)[1]),a,b,c)) for n,a,b,c in list(MIS)+ROUTE]+[((n,round(a),round(b)),tourne(rc(-dm[n][0],dm[n][0],-dm[n][1],dm[n][1]),a,b,c)) for n,a,b,c in E_];T_=[(n,Polygon(p)) for n,p in T_]
    for i,(n,p) in enumerate(T_):
        for m,q in T_[i+1:]:
            if p.intersection(q).area>.15: print('SE TOUCHENT',n,m)
    print('conteneurs',sum(p[3] for p in PILES),'au sol',len(PILES))
    I=np.full(U.shape+(3,),(70,120,170),'u1');I[Z]=(214,206,186);I[M]=(120,80,60);bad=np.zeros(U.shape);[bad.__setitem__((slice(p[0]-3,p[0]+4),slice(p[1]-3,p[1]+4)),m) for p,m in zip(P,r.max(1))];w=(bad>45)&LIB;I[w]=np.stack([np.full(w.sum(),240),np.clip(230-(bad[w]-45)*3,40,230),np.full(w.sum(),60)],1);im=Image.fromarray(I.transpose(1,0,2)[::-1]).resize((900,630));d=ImageDraw.Draw(im);f=lambda a,b:((a+150)*3,(95-b)*3)
    for n in BAT: q=[f(*p) for p in contour_b(n)];d.line(q+q[:1],fill=(20,20,20),width=2);d.text(f(BAT[n]['u']-6,BAT[n]['v']+3),n,fill=(255,255,255))
    im.save(D+'essai/plan.png')
