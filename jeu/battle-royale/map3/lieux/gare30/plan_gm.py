"""plan_gm.py : le plan cote de GARE-MINUIT, repere local (u, v) centre sur le lieu, tour du plan3. `python3 plan_gm.py` : distances aux routes, lignes de tir a plat, dessin plan.png"""
import json,math,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/gare30/'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='GARE-MINUIT')
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
RDC,ET=4.2,3.5
def H(n,r=RDC,e=ET): z=[0.];[z.append(round(z[-1]+(r if k==0 else e),3)) for k in range(n)];return z
# ---- les voies : axe v, le vrai train d'abord (jamais touche) ; quais (v bas, v haut) a 1,2 m
VRAI=-28.;VOIES=dict(T1=-7.05,T2=-16.85,T4=-39.15,T5=-44.);QUAIS=dict(q1=(-5.35,1.05),q2=(-15.15,-8.75),q3=(-24.95,-18.55),q4=(-37.45,-31.05));ZQ=1.2;ROT=(-90.,-7.05);R0,R1,A0,A1=13.,27.,62.,197.
def eventail(m=0.): return [((R1+m)*math.cos(math.radians(t)),(R1+m)*math.sin(math.radians(t))) for t in np.linspace(A0,A1,6)]+[((R0-m)*math.cos(math.radians(t)),(R0-m)*math.sin(math.radians(t))) for t in np.linspace(A1,A0,6)]
# nom : u, v, tour, contour au sol, niveaux, hauteur du plancher (z local, 0 = pied du vrai rail)
BAT={
 'hall':dict(u=0.,v=11.05,a=0,P=rc(-9,9,-10,10),Z=[0.,4.2,11.5],zf=1.2),
 'aile_o':dict(u=-23.,v=7.05,a=0,P=rc(-14,14,-6,6),Z=H(2),zf=1.2),
 'aile_e':dict(u=22.,v=7.05,a=0,P=rc(-13,13,-6,6),Z=H(3),zf=1.2),
 'tour':dict(u=12.7,v=16.75,a=0,P=rc(-3.7,3.7,-3.7,3.7),Z=[0.,4.2,7.9,11.6,15.3,19.],zf=1.2),
 'cheminots':dict(u=91.,v=23.,a=8,P=rc(-12,12,-5.5,5.5),Z=H(4,3.9,3.1),zf=2.4),
 'maison':dict(u=-84.,v=-47.6,a=14,P=rc(-5.5,5.5,-4.5,4.5),Z=H(2,3.4,3.),zf=.25),
 'depot':dict(u=26.,v=-53.2,a=0,P=rc(-18,18,-5.3,5.3),Z=[0.,3.4,6.4],zf=1.2),
 'rotonde':dict(u=ROT[0],v=ROT[1],a=0,P=eventail(),Z=[0.,8.],zf=.12),
 'atelier':dict(u=-62.,v=30.5,a=5,P=rc(-11,11,-5.5,5.5),Z=H(3,4.,3.3),zf=.35),
 'lampes':dict(u=-111.,v=-44.,a=-24,P=rc(-6,6,-4.5,4.5),Z=H(2,3.4,3.),zf=.15),
 'cantine':dict(u=97.,v=-46.,a=-9,P=rc(-9,9,-5,5),Z=H(2,3.7,3.1),zf=.3),
 'tri':dict(u=117.,v=1.,a=-14,P=rc(-6,6,-9,9),Z=H(3,3.8,3.2),zf=1.),
 'consigne':dict(u=62.,v=20.,a=-11,P=rc(-6.5,6.5,-4.5,4.5),Z=H(2,3.7,3.2),zf=1.6),
 'poste':dict(u=73.,v=-18.6,a=0,P=rc(-4.5,4.5,-2.4,2.4),Z=[0.,3.6,7.],zf=.12)}
RDCF={'aile_o':['vdvvdvv','mdm','fvdvvdf','fdf'],'aile_e':['vvdvvd','fdf','vdvvmm','mdm'],'cheminots':['vdvvfdf','fmd','fdffmdf','vdf'],'maison':['fdf','fm','fdf','mf'],'atelier':['GDGdG','GG','GdGDG','dG'],'lampes':['fdf','mf','fdf','fd'],'cantine':['vdvv','fd','fdfm','vf'],'tri':['vdv','fdfmf','fdf','vvdv'],'consigne':['vdq','fm','fdf','md']}
_L=lambda n,Q:tourne(Q,BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])
def portes():
    o=[]
    for n,F in RDCF.items():
        P=contour_b(n)
        for i,f in enumerate(F):
            a,b=P[i],P[(i+1)%len(P)]
            for k,c in enumerate(f):
                if c in 'dDq': t=(k+.5)/len(f);o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    r=lambda t:(R0*math.cos(math.radians(t)),R0*math.sin(math.radians(t)))
    return o+_L('hall',[(-5.4,10),(0,10),(5.4,10),(-5.4,-10),(0,-10),(5.4,-10)])+_L('tour',[(0,3.7)])+_L('depot',[(-18,-1),(18,1.5),(-14.6,5.3),(-2,5.3),(10.4,5.3),(3,-5.3)])+_L('rotonde',[r(t) for t in(75.5,102.5,129.5,156.5,183.5)]+[(R1*math.cos(math.radians(89)),R1*math.sin(math.radians(89))),(R1*math.cos(math.radians(170)),R1*math.sin(math.radians(170)))])+_L('poste',[(-3.4,2.4),(3.,-2.4)])
# passage souterrain (u, milieu en v, bouts et escaliers relatifs) ; passerelle (idem)
UT,VT_=-29.7,-18.65;BAT_T=dict(y0=-17.75,y1=17.75,esc=[-2.15-VT_,-11.95-VT_,-35.2-VT_]);PASS=dict(u=50.,v=-22.,y0=-27.6,y1=22.9,esc=[21.9,9.1,1.7],sud=-26.7,pieds=[22.2,10.05,.25,-12.25,-26.6]);TRAVEES=(-32.,-16.,0.,16.,32.);HALLE_V=-16.8
PLACE=[(-38,14.5),(-9.6,14.5),(-9.6,22.5),(9,22.5),(9,21.5),(17.5,21.5),(17.5,14.5),(37,14.5),(43,24.5),(30,26.2),(5,25.2),(-20,25.7),(-39,29)]
RUES=[([(-46,42.5),(-41,34.5),(-32,30.4),(-20,28.7),(5,28.2),(28,29.2),(42,33),(52,42),(49.9, 47.5)],3.)]
SHOP=(24.,20.5)
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1])]);return np.where(dedans(C,U,V),-d,d)
def drue(U,V,avec=RUES): return np.minimum.reduce([np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(P,P[1:])])-w for P,w in avec])
def donnees(f=S+'equipes/terrain3/pret/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[tuple(p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)];P=[L(*p) for p in P]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']=='GARE-MINUIT')['contour']]
# obstacles hauts (plus de 1,8 m) : nom -> demi-longueur, demi-largeur
HAUTS=dict(tf_conteneur_vert_traversant=(3.1,1.3),tf_conteneur_orange_ouvert=(3.1,1.3),tf_conteneur_creme_traversant=(3.1,1.3),bf_buses_pile=(3.,1.6),bf_mur_dalle=(2.4,.3),gm_auto=(8.6,1.45),gm_voiture=(8.6,1.45),gm_voiture2=(8.6,1.45),gm_couvert=(6.2,1.45),gm_couvert2=(6.2,1.45),gm_citerne=(5.8,1.4),gm_ecran=(2.6,.3),gm_ecran2=(2.6,.3),gm_guerite=(1.6,2.),gm_plat=(6.2,1.4),gm_plat2=(6.2,1.4),gm_tomb=(6.2,1.4),gm_loco=(6.8,1.45),gm_chateau=(2.6,2.6),gm_kiosque=(1.9,1.3),gm_salle=(2.6,1.35),gm_pub=(.25,1.5),gm_bagages=(1.6,.9),vt_bus=(6.,1.3),vt_camionnette=(2.7,1.05),vt_kiosque=(1.7,1.4),vt_colonne=(.8,.8),vt_haie=(1.9,.55),vt_etal=(1.5,1.1),vt_abribus=(2.2,.9),vt_palissade=(2.,.12),vt_panneau=(1.7,.2),vt_camion_glace=(2.6,1.1),vt_echaf=(3.,.7),vt_mur_vert=(2.4,.3),vt_wc=(1.2,.9),vt_mur3=(6.2,.3),vt_mur2=(4.1,.3),vt_haie3=(5.9,.6),vt_haie2=(3.9,.6),vt_etals=(3.4,1.1),vt_colonne2=(.8,.8),vt_mur2b=(4.1,.3),vt_mur3b=(6.2,.3),vt_claustra=(2.6,.3),vt_claustra2=(2.6,.3),vt_chantier=(3.3,.4),vt_chantier2=(3.3,.4),vt_totem=(.7,.4),vt_haut=(1.95,.6),vt_camionnette2=(2.7,1.05),vt_bus2=(6.,1.3),vt_velos=(2.4,1.3),vt_rideau=(4.4,.65),vt_rideau2=(4.4,.65),vt_affiche4=(4.45,.35))
TRAINS=[('gm_auto',-34.4,'T1',180),('gm_voiture',-16.8,'T1',0),('gm_voiture2',.8,'T1',0),('gm_voiture',36.,'T1',180),('gm_voiture2',-31.,'T2',0),('gm_couvert2',-12.,'T2',0),('gm_couvert',10.5,'T2',0),('gm_plat',23.6,'T2',0),('gm_voiture',45.,'T2',0),
 ('gm_couvert',-55.,'T4',0),('gm_couvert2',-42.,'T4',0),('gm_citerne',-29.,'T4',0),('gm_plat',-3.,'T4',0),('gm_tomb',10.,'T4',0),('gm_citerne',36.,'T4',0),('gm_couvert',49.,'T4',0),('gm_tomb',62.,'T4',0),
 ('gm_tomb',-66.,'T5',0),('gm_couvert',-38.,'T5',0),('gm_plat2',-25.,'T5',0),('gm_couvert2',-10.,'T5',0),('gm_couvert2',11.4,'T5',0),('gm_couvert',24.,'T5',0),('gm_couvert2',36.4,'T5',0),('gm_plat2',66.,'T5',0)]
Q1,Q2,Q3,Q4=[(a+b)/2 for a,b in QUAIS.values()]
QUAI_OBJ=[('gm_kiosque',-46.,Q1+.4,0),('gm_pub',-40.6,Q1-.9,0),('gm_kiosque',17.,Q1+.7,0),('gm_pub',31.,Q1-.6,0),('gm_salle',47.5,Q1-1.2,0),
 ('gm_salle',-42.,Q2+.9,0),('gm_pub',-27.4,Q2-1.2,0),('gm_kiosque',-9.,Q2-1.2,180),('gm_pub',-1.,Q2+1.2,0),('gm_salle',12.,Q2-1.1,180),('gm_pub',22.,Q2+1.3,0),('gm_kiosque',33.,Q2-1.,0),
 ('gm_pub',-44.,Q3+1.2,0),('gm_salle',-33.,Q3-1.,0),('gm_kiosque',-19.,Q3+1.1,0),('gm_pub',-8.,Q3-1.2,0),('gm_salle',4.,Q3+1.1,180),('gm_pub',17.,Q3-1.1,0),('gm_kiosque',28.,Q3+1.1,180),('gm_pub',39.,Q3-1.2,0),
 ('gm_pub',-42.,Q4-1.2,0),('gm_salle',-10.,Q4+.9,0),('gm_pub',3.,Q4-1.2,0),('gm_kiosque',16.,Q4+1.,0),('gm_pub',28.,Q4-1.1,0),('gm_salle',40.,Q4+.9,180)]
SOL_OBJ=[('vt_bus',-28.,33.8,None,-24),('vt_bus2',30.,34.,None,16),('vt_mur3',-50.,21.,None,84),('vt_mur2',-46.,5.,None,92),('vt_haie3',45.,14.,None,80),('vt_mur2b',58.,8.,None,100),('vt_haie2',-6.,34.,None,4),('vt_haie2',12.,34.5,None,-6),('vt_kiosque',-14.,23.,None,10),('vt_haie3',70.,33.,None,30),('vt_haie3',110.,14.,None,70),('vt_haie3',84.,2.,None,15),('gm_chateau',-56.,8.,None,0),('vt_mur3',-108.,-22.6,None,3),('vt_mur2',-74.,-22.8,None,-4),('vt_mur3',88.,-34.,None,4),('vt_mur3b',74.,-46.,None,70),('vt_mur3',-64.,-54.,None,60),('vt_haie3',-40.,-52.,None,75),('vt_mur2',-22.,-53.,None,95),('vt_haie2',-2.,-53.,None,80),('gm_ecran2',-36.,38.5,None,90),('gm_ecran2',7.,38.5,None,91),('gm_ecran',-19.5,33.2,None,88),('gm_ecran2',-8.2,24.1,None,90),('gm_ecran',16.5,24.6,None,92),('gm_ecran2',21.,33.4,None,86),('vt_kiosque',1.6,27.5,None,90),*[('gm_ecran' if (s>0)==(v>-28) else 'gm_ecran2',s*u,v,None,0) for s in(-1,1) for u in(59.7,64.95) for v in(-24.5,-31.5)],('gm_ecran',-33.6,33.9,None,80),('gm_ecran2',40.,28.4,None,102),('gm_ecran2',46.5,38.7,None,94),('vt_haut',4.,-41.6,None,90),('vt_haut',-19.,-41.6,None,90),('vt_haut',30.,-41.6,None,90),
 *[('gm_ecran' if k%3 else 'gm_ecran2',u,VRAI+s*3.52,None,0) for s in(-1,1) for k,u in enumerate((-91.-s,-85.4-s,-76.,-70.4,70.4,76.,85.4+s,91.+s))],('gm_ecran2',-112.,34.,None,40),('vt_haie3',-80.,34.,None,-8)]
MAIN=[[n,u,VOIES[t],.0,a] for n,u,t,a in TRAINS]+[[n,u,v,ZQ,a] for n,u,v,a in QUAI_OBJ]+[list(q) for q in SOL_OBJ]
def coeur(G,U,V):
    """the place itself: inside its outline, 4 m off the road that runs along its north side"""
    return dedans(contour_l(G),U,V)&(V<41.)&(np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<175])>4)
def grille(pas=1.): u=np.arange(-140,140,pas);v=np.arange(-70,70,pas);return np.meshgrid(u,v)
def occupe(U,V,OBJ=(),m=0.):
    o=np.zeros(U.shape,bool)
    for n in BAT:
        
        o|=dpoly(U,V,contour_b(n))<m
    for q in OBJ:
        if q[0] in HAUTS: a,b=HAUTS[q[0]];g=math.radians(q[-1]);x,y=(U-q[1])*math.cos(g)+(V-q[2])*math.sin(g),-(U-q[1])*math.sin(g)+(V-q[2])*math.cos(g);o|=(abs(x)<max(a,.5)+m)&(abs(y)<max(b,.5)+m)
    return o
def longues(o,libre,portee=45,nd=48,pas=1.,zone=None):
    """for each free cell: how many directions stay open beyond `portee`"""
    n=np.zeros(o.shape,int);N0,N1=o.shape;ii,jj=np.nonzero(libre);out=np.zeros(len(ii),int);LG=[]
    for k in range(nd):
        t=2*math.pi*k/nd;c,s=math.cos(t),math.sin(t);viv=np.ones(len(ii),bool);lo=np.zeros(len(ii))
        for r in np.arange(1.,96.,1.):
            i=np.round(ii+s*r/pas).astype(int);j=np.round(jj+c*r/pas).astype(int);ok=(i>=0)&(j>=0)&(i<N0)&(j<N1);b=np.ones(len(ii),bool);b[ok]=o[i[ok],j[ok]];viv&=~b;w=viv.copy();w[ok]&=(zone if zone is not None else libre)[i[ok],j[ok]];lo[w]=r
            if not viv.any(): break
        out+=lo>=portee;LG.append(lo)
    n[ii,jj]=out;return n,np.array(LG),(ii,jj)
GRANDS=['gm_couvert','vt_haie3','vt_mur3','tf_conteneur_vert_traversant','vt_rideau','gm_citerne','vt_mur2','bf_buses_pile','vt_affiche4','vt_haie3','gm_couvert2','vt_mur3b','tf_conteneur_orange_ouvert','vt_rideau2','bf_mur_dalle','gm_voiture2','vt_haie2','gm_tomb','vt_mur2b','tf_conteneur_creme_traversant'];_G=['vt_haie3','vt_mur3','vt_etals','vt_haie2','vt_bus','vt_mur2','vt_kiosque','vt_haie3','vt_mur3','vt_camionnette','vt_haie2','vt_mur2','vt_abribus','vt_camion_glace','vt_colonne']
ORD=GRANDS or ['vt_bus','vt_kiosque','vt_haie','vt_camionnette','vt_etal','vt_mur_vert','vt_palissade','vt_colonne','vt_abribus','vt_haie','vt_camion_glace','vt_echaf','vt_panneau','vt_mur_vert']
def place(G,OBJ,nmax=230,cible=.10,graine=5):
    """the tall things that cut the long lines of fire: each one goes where most lines pass, across them"""
    U,V=grille();C=contour_l(G);De=dedans(C,U,V)&coeur(G,U,V);rt=routes(G);dr=np.minimum.reduce([dseg(U,V,a,b) for P in rt+[[(-140,-34.8),(-131,-32),(-122,-30),(-107,-28.3),(-100,-28),(100,-28),(114,-28.6),(126,-29.7),(138,-31.8)]] for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<170 or a[1]<-27]);ru=drue(U,V);lib0=np.zeros(U.shape,bool);[lib0.__ior__((V>a-.6)&(V<b+.6)&(abs(U)<57)) for a,b in QUAIS.values()];dr=np.where(lib0,0.,dr);db=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT if n!='halle']);dp=np.minimum.reduce([np.hypot(U-a,V-b) for a,b in portes()]);sh=np.hypot(U-SHOP[0],V-SHOP[1]);rg=np.random.default_rng(graine);k0=0
    for it in range(nmax):
        o=occupe(U,V,OBJ);lib=~o&De&((dr>3)|lib0);st=np.zeros_like(lib);st[it%3::3,(it//3)%3::3]=True;n,LG,(ii,jj)=longues(o,lib&st,45,32,1.,lib);part=(LG>=45).any(0).mean()
        if it%15==0: print('hauts',len(OBJ),'places avec vue longue %.3f'%part,flush=True)
        if part<cible: break
        P=np.zeros(U.shape);X=np.zeros(U.shape);Y=np.zeros(U.shape)
        for k in range(32):
            t=2*math.pi*k/32;w=LG[k]>=45
            if not w.any(): continue
            for f in np.linspace(.18,.82,14): i=np.round(ii[w]+math.sin(t)*LG[k][w]*f).astype(int);j=np.round(jj[w]+math.cos(t)*LG[k][w]*f).astype(int);np.add.at(P,(i,j),1);np.add.at(X,(i,j),math.cos(2*t));np.add.at(Y,(i,j),math.sin(2*t))
        from scipy import ndimage as nd
        P,X,Y=[nd.uniform_filter(q,5) for q in(P,X,Y)];P=P*(.35+.65*np.hypot(X,Y)/(P+1e-9))*(lib&(dr>5.5)&(db>.8)&(sh>7)&(dp>2.6));P*=rg.uniform(.9,1.1,P.shape)
        ok=False
        for _ in range(60):
            i,j=np.unravel_index(np.argmax(P),P.shape)
            if P[i,j]<=0: break
            u,v=float(U[i,j]),float(V[i,j]);a=math.degrees(.5*math.atan2(Y[i,j],X[i,j]))+90+float(rg.uniform(-14,14));route=ru[i,j]<1.
            for e in range(len(ORD)):
                m=ORD[(k0+e)%len(ORD)];hx,hy=HAUTS[m]
                if route and m not in('vt_bus','vt_camionnette','vt_camion_glace','vt_palissade','vt_panneau'): continue
                if not route and m=='vt_bus' and ru[i,j]>4: continue
                if m=='vt_bus' and sum(q[0]=='vt_bus' for q in OBJ)>=6: continue
                if m=='vt_echaf': continue
                if any(math.hypot(q[1]-u,q[2]-v)<((16 if hx<3 else 9) if q[0]==m else 0) for q in OBJ): continue
                Q=[(u+x*math.cos(math.radians(a))-y*math.sin(math.radians(a)),v+x*math.sin(math.radians(a))+y*math.cos(math.radians(a))) for x in np.linspace(-hx,hx,7) for y in(-hy,0,hy)]
                I=[(min(139,max(0,int(round(q[1]+70)))),min(279,max(0,int(round(q[0]+140))))) for q in Q]
                if any(db[q]<.25 or dp[q]<2.6 or dr[q]<4.6 or sh[q]<5.5 for q in I): continue
                if any(min(math.hypot(q[0]-c[1]-t_*math.cos(math.radians(c[-1])),q[1]-c[2]-t_*math.sin(math.radians(c[-1]))) for q in Q for t_ in np.linspace(-HAUTS[c[0]][0],HAUTS[c[0]][0],5))<(.9 if hy<.7 and HAUTS[c[0]][1]<.7 else 1.7+HAUTS[c[0]][1]*.6) for c in OBJ if math.hypot(c[1]-u,c[2]-v)<16): continue
                T_=OBJ+[[m,round(u,1),round(v,1),round(a%360,1)]]
                
                if not pied(U,V,T_,De): continue
                OBJ=T_;k0+=e+1;ok=True;break
            if ok: break
            P[max(0,i-1):i+2,max(0,j-1):j+2]=0
        if not ok: print('plus de place');break
    print('hauts',len(OBJ),'places avec vue longue %.3f'%part);return OBJ
def pied(U,V,OBJ,De):
    """everything stays joined on foot, no closed yard"""
    from scipy import ndimage as nd
    f=~occupe(U,V,OBJ,.3)&De;q,_=nd.label(f);c=np.bincount(q[q>0]);return f.sum()-c.max()<900
def roule(U,V,OBJ,db,dr,ru):
    """can a car (3.2 m of free width) still go from the road round the town to every street?"""
    from scipy import ndimage as nd
    o=occupe(U,V,OBJ);li=(nd.distance_transform_edt(~o)>1.6)&(ru<4.5)|(dr<5);q,_=nd.label(li,np.ones((3,3)));g=q[dr<4];g=np.bincount(g[g>0]).argmax()
    return all((q[(np.hypot(U-u,V-v)<5)]==g).any() for u,v in((-60,-30),(-60,-4),(-72,20),(-76,40),(-52,60),(-18,48),(12,46),(-22,34),(8,0),(24,28),(50,52),(42,12),(20,-20),(36,-42),(54,-62),(67,-10)))
if __name__=='__main__':
    from PIL import Image,ImageDraw
    G=donnees();R_=routes(G);C=contour_l(G);U,V=grille();print('routes proches',len(R_))
    for n in BAT:
        Q=contour_b(n);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) for u,v in Q);print('%-10s'%n,'route a %.1f m'%d,'dans le contour' if all(dedans(C,np.array(u),np.array(v)) for u,v in Q) else 'DEHORS','chaussee a %.1f'%min(float(drue(np.array(u),np.array(v))) for u,v in Q),'voisin a %.1f'%min(float(np.min(dpoly(np.array([p[0] for p in Q]),np.array([p[1] for p in Q]),contour_b(m)))) for m in BAT if m!=n))
    if 'place' in sys.argv: json.dump(place(G,[list(q) for q in MAIN])[len(MAIN):],open(D+'donnees/hauts.json','w'))
    try: OBJ=MAIN+(json.load(open(D+'donnees/hauts.json')) if os.path.exists(D+'donnees/hauts.json') else [])
    except Exception: OBJ=[]
    o=occupe(U,V,OBJ);lib=~o&dedans(C,U,V)&coeur(G,U,V);print('coeur de ville %d m2'%lib.sum());n,LG,_=longues(o,lib,zone=lib);print('part des places au sol avec une vue > 45 m : %.3f'%((n[lib]>0).mean()),'directions %.3f'%((LG>=45).mean()))
    k=5;im=Image.new('RGB',(280*k,140*k),(120,130,90));d=ImageDraw.Draw(im);p=lambda q:((q[0]+140)*k,(70-q[1])*k)
    d.polygon([p(q) for q in C],fill=(150,150,120))
    for P,w in RUES: d.line([p(q) for q in P],fill=(95,95,95),width=int(2*w*k))
    for P in R_: d.line([p(q) for q in P],fill=(60,60,70),width=6*k)
    d.polygon([p(q) for q in PLACE],fill=(215,200,170));[d.rectangle([p((-56,b)),p((56,a))],fill=(200,195,185)) for a,b in QUAIS.values()];d.line([p((-140,-34.8)),p((-122,-30)),p((-100,-28)),p((100,-28)),p((134,-31))],fill=(200,40,40),width=k)
    A=np.asarray(im).copy();A=np.where(np.kron((n>0)[::-1],np.ones((k,k),bool))[...,None],(A*.6+np.array([255,60,40])*.4).astype('u1'),A);im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill=(235,170,90),outline=(0,0,0));d.text(p((BAT[m]['u']-4,BAT[m]['v'])),m,fill=(0,0,0))
    for q in OBJ: a,b=HAUTS.get(q[0],(1,1));d.polygon([p(z) for z in tourne(rc(-a,a,-b,b),q[1],q[2],q[-1])],fill=(40,90,200))
    im.save(D+'plan.png')
