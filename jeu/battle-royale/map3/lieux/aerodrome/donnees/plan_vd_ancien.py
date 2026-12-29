"""plan_vd.py : le plan cote de VENT-DEBOUT (aerodrome), repere local (u, v) centre sur le lieu, tour du plan3. `python3 plan_vd.py [place]` : distances aux routes, lignes de tir a plat, dessin plan.png ; « place » cherche les ecrans -> hauts.json. AUCUN MODELE FAIT."""
import json,math,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/aerodrome/'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='VENT-DEBOUT')
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
RDC,ET=4.,3.3
def H(n,r=RDC,e=ET): z=[0.];[z.append(round(z[-1]+(r if k==0 else e),3)) for k in range(n)];return z
rond=lambda r,n,a0=0.:[(r*math.cos(math.radians(a0+360*i/n)),r*math.sin(math.radians(a0+360*i/n))) for i in range(n)]
# nom : u, v, tour, contour au sol, niveaux, hauteur du plancher au-dessus du sol
BAT={
 'hangar':dict(u=-62.,v=8.,a=4,P=rc(-19,19,-15,15),Z=[0.,4.6,12.5],zf=.15),
 'ateliers':dict(u=20.,v=43.,a=-3,P=rc(-19,19,-10,10),Z=[0.,4.2,8.4],zf=.15),
 'tour':dict(u=-14.,v=-9.,a=0,P=rond(6.,12,15.),Z=[0.,4.,7.3,10.6,13.9,17.2,21.],zf=.3),
 'vigie_bas':dict(u=-27.,v=-14.,a=-8,P=rc(-8,8,-5,5),Z=[0.,3.8],zf=.3),
 'aerogare':dict(u=34.,v=-26.,a=-4,P=[(-20,-7),(13,-7),(17.9,-5),(20,0),(17.9,5),(13,7),(-20,7)],Z=[0.,4.4,8.2],zf=.5),
 'aeroclub':dict(u=70.,v=40.,a=12,P=rc(-9,9,-6,6),Z=[0.,3.6,7.6],zf=.6),
 'pompiers':dict(u=84.,v=-22.,a=6,P=rc(-11,11,-6.5,6.5),Z=[0.,4.6,8.],zf=.15),
 'sechoir':dict(u=99.5,v=-20.,a=6,P=rc(-2.6,2.6,-2.6,2.6),Z=[0.,3.8,7.,10.2,13.4],zf=.15),
 'pilotes':dict(u=-104.,v=43.,a=9,P=rc(-13,13,-5.5,5.5),Z=[0.,3.9,7.,10.1],zf=.4),
 'moteurs':dict(u=-36.,v=47.,a=-7,P=rc(-8,8,-8,8),Z=[0.,4.4],zf=.15),
 'soufflerie':dict(u=114.,v=36.,a=-24,P=rc(-19,19,-5,5),Z=[0.,3.4,8.2],zf=.3),
 'radar':dict(u=124.,v=-31.,a=0,P=rc(-4.5,4.5,-4,4),Z=[0.,3.6,7.],zf=.2),
 'meteo':dict(u=-48.,v=-33.,a=11,P=rc(-6.5,6.5,-4.5,4.5),Z=[0.,3.5,6.6],zf=.3),
 'pompes':dict(u=-103.,v=-20.,a=-6,P=rc(-5,5,-4,4),Z=[0.,3.6],zf=.2),
 'magasin':dict(u=60.,v=4.,a=-16,P=rc(-13,13,-6,6),Z=[0.,3.8,7.4],zf=.15)}
_L=lambda n,Q:tourne(Q,BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])
def portes():
    """at least two doors each, on opposite faces"""
    o=[]
    for n,b in BAT.items():
        X,Y=max(p[0] for p in b['P']),max(p[1] for p in b['P']);o+=_L(n,[(X*.45,Y),(-X*.45,-Y),(X,0.),(-X,Y*.3)])
    return o
# la piste : bande d'asphalte usee, coupee par les ateliers, le gros avion casse et les alveoles ; elle n'est plus droite d'un bout a l'autre
PISTE=[([(-138,29),(-92,27),(-78,27)],9.),([(-42,27),(-6,24),(44,24)],9.),([(82,18),(138,12)],9.)]
PLACE=[(-34,-6),(46,-8),(46,12),(4,14),(-34,12)]
RUES=[([(-24,-50),(-22,-34),(-8,-26),(8,-34),(10,-50)],3.),([(58,-50),(62,-30),(66,-12)],3.),([(-131,2),(-112,4),(-88,-4)],3.)]
SHOP=(0.,2.)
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
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']=='VENT-DEBOUT')['contour']]
# obstacles hauts (plus de 1,8 m) : nom -> demi-longueur, demi-largeur
HAUTS=dict(vd_cargo_nez=(8.5,2.6),vd_cargo_corps=(9.,2.6),vd_cargo_queue=(8.5,2.6),vd_aile=(9.5,2.2),vd_alveole=(8.,1.6),vd_biplan=(3.6,1.2),vd_bimoteur=(5.6,1.3),vd_chasseur=(4.6,1.1),vd_citerne_c=(4.,1.3),vd_bus_piste=(5.5,1.35),vd_tribune=(6.,1.8),vd_tente=(4.,2.6),vd_caisse_m=(1.7,1.3),vd_escalier=(2.4,.9),vd_pare_souffle=(5.,.8),vd_cuve=(4.4,2.4),vd_mur_logo=(4.5,.35),vd_haie=(4.,.6),vd_generateur=(2.,1.1),vd_helice=(1.6,.6),vd_conteneur=(3.05,1.25),vd_radar_mob=(2.4,1.2),vd_merlon=(6.5,1.9))
SOL_OBJ=[('vd_cargo_nez',-24.,29.,None,38),('vd_cargo_corps',-9.,31.5,None,-12),('vd_cargo_queue',-2.,16.5,None,62),('vd_aile',-20.,16.5,None,-62),
 ('vd_alveole',-86.,34.,None,90),('vd_alveole',-90.,24.,None,0),('vd_alveole',92.,8.,None,95),('vd_alveole',101.,15.5,None,4),('vd_alveole',101.,.5,None,4),
 ('vd_cuve',-118.,-29.,None,90),('vd_cuve',-110.,-33.,None,90),('vd_cuve',-90.,-34.,None,0),('vd_merlon',-114.,-12.,None,0),('vd_merlon',-92.,-10.,None,-14),('vd_merlon',-122.,-18.,None,90),
 ('vd_tribune',44.,16.,None,-6),('vd_tente',26.,20.,None,10),('vd_tente',35.,22.,None,-8),('vd_bus_piste',10.,-14.,None,70),('vd_citerne_c',-36.,8.,None,75),('vd_pare_souffle',-41.,20.,None,88),('vd_pare_souffle',52.,28.,None,80),('vd_bimoteur',8.,7.,None,25),('vd_biplan',50.,-8.,None,100),('vd_chasseur',-88.,8.,None,60)]
MAIN=[list(q) for q in SOL_OBJ]
def coeur(G,U,V):
    """the place itself: inside its outline, 4 m off the road that runs along its north side"""
    return dedans(contour_l(G),U,V)&(np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<175])>4)
def grille(pas=1.): u=np.arange(-150,150,pas);v=np.arange(-70,70,pas);return np.meshgrid(u,v)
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
ORD=['vd_alveole','vd_conteneur','vd_haie','vd_pare_souffle','vd_citerne_c','vd_mur_logo','vd_merlon','vd_bimoteur','vd_conteneur','vd_tente','vd_haie','vd_generateur','vd_mur_logo','vd_radar_mob','vd_pare_souffle','vd_chasseur','vd_haie','vd_biplan','vd_bus_piste']
def place(G,OBJ,nmax=230,cible=.10,graine=5):
    """the tall things that cut the long lines of fire: each one goes where most lines pass, across them"""
    U,V=grille();C=contour_l(G);De=dedans(C,U,V)&coeur(G,U,V);dr=np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<185]);ru=drue(U,V);lib0=np.zeros(U.shape,bool);db=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT]);dp=np.minimum.reduce([np.hypot(U-a,V-b) for a,b in portes()]);sh=np.hypot(U-SHOP[0],V-SHOP[1]);rg=np.random.default_rng(graine);k0=0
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
                I=[(min(139,max(0,int(round(q[1]+70)))),min(299,max(0,int(round(q[0]+150))))) for q in Q]
                if any(db[q]<1.6 or dp[q]<2.6 or dr[q]<4.6 or sh[q]<5.5 for q in I): continue
                if any(min(math.hypot(q[0]-c[1]-t_*math.cos(math.radians(c[-1])),q[1]-c[2]-t_*math.sin(math.radians(c[-1]))) for q in Q for t_ in np.linspace(-HAUTS[c[0]][0],HAUTS[c[0]][0],5))<(.9 if hy<.7 and HAUTS[c[0]][1]<.7 else 1.7+HAUTS[c[0]][1]*.6) for c in OBJ if math.hypot(c[1]-u,c[2]-v)<16): continue
                T_=OBJ+[[m,round(u,1),round(v,1),round(a%360,1)]]
                
                if not pied(U,V,T_,De): continue
                OBJ=T_;k0+=e+1;ok=True;break
            if ok: break
            P[max(0,i-1):i+2,max(0,j-1):j+2]=0
        if not ok: print('plus de place');break
    print('hauts',len(OBJ),'places avec vue longue %.3f'%part);return OBJ
_G=donnees()
def pied(U,V,OBJ,De):
    """everything stays joined on foot, no closed yard"""
    from scipy import ndimage as nd
    f=~occupe(U,V,OBJ,.3)&dedans(contour_l(_G),U,V);q,_=nd.label(f);c=np.bincount(q[q>0]);return f.sum()-c.max()<900
if __name__=='__main__':
    from PIL import Image,ImageDraw
    G=donnees();R_=routes(G);C=contour_l(G);U,V=grille();print('routes proches',len(R_))
    for n in BAT:
        Q=contour_b(n);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) for u,v in Q);print('%-10s'%n,'route a %.1f m'%d,'dans le contour' if all(dedans(C,np.array(u),np.array(v)) for u,v in Q) else 'DEHORS','chaussee a %.1f'%min(float(drue(np.array(u),np.array(v))) for u,v in Q),'voisin a %.1f'%min(float(np.min(dpoly(np.array([p[0] for p in Q]),np.array([p[1] for p in Q]),contour_b(m)))) for m in BAT if m!=n))
    if 'place' in sys.argv: json.dump(place(G,[list(q) for q in MAIN])[len(MAIN):],open(D+'donnees/hauts.json','w'))
    try: OBJ=MAIN+(json.load(open(D+'donnees/hauts.json')) if os.path.exists(D+'donnees/hauts.json') else [])
    except Exception: OBJ=[]
    o=occupe(U,V,OBJ);lib=~o&dedans(C,U,V)&coeur(G,U,V);print('coeur de ville %d m2'%lib.sum());n,LG,_=longues(o,lib,zone=lib);print('part des places au sol avec une vue > 45 m : %.3f'%((n[lib]>0).mean()),'directions %.3f'%((LG>=45).mean()))
    k=5;im=Image.new('RGB',(300*k,140*k),(120,130,90));d=ImageDraw.Draw(im);p=lambda q:((q[0]+150)*k,(70-q[1])*k)
    d.polygon([p(q) for q in C],fill=(150,150,120))
    for P,w in RUES: d.line([p(q) for q in P],fill=(95,95,95),width=int(2*w*k))
    for P in R_: d.line([p(q) for q in P],fill=(60,60,70),width=6*k)
    d.polygon([p(q) for q in PLACE],fill=(215,200,170));[d.line([p(q) for q in P],fill=(120,120,124),width=int(2*w*k)) for P,w in PISTE]
    A=np.asarray(im).copy();A=np.where(np.kron((n>0)[::-1],np.ones((k,k),bool))[...,None],(A*.6+np.array([255,60,40])*.4).astype('u1'),A);im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill=(235,170,90),outline=(0,0,0));d.text(p((BAT[m]['u']-4,BAT[m]['v'])),m,fill=(0,0,0))
    for q in OBJ: a,b=HAUTS.get(q[0],(1,1));d.polygon([p(z) for z in tourne(rc(-a,a,-b,b),q[1],q[2],q[-1])],fill=(40,90,200))
    im.save(D+'plan.png')
