"""plan_vt.py : le plan cote de VERTIGE (centre-ville), repere local (u, v) centre sur le lieu, tour du plan3. `python3 plan_vt.py` : distances aux routes, lignes de tir a plat, dessin plan.png"""
import json,math,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/rue29/'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='VERTIGE')
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def proue():
    a=[(-8+5.2*math.cos(math.radians(t)),5.2*math.sin(math.radians(t))) for t in np.linspace(107,253,8)];return [(13,-9.),(13,9.)]+a
# nom : u, v, tour, contour au sol, niveaux (hauteurs), groupe d'altitude
RDC,ET=3.9,3.15
def H(n,r=RDC,e=ET): z=[0.];[z.append(round(z[-1]+(r if k==0 else e),3)) for k in range(n)];return z
BAT={
 'proue':dict(u=2,v=27,a=40,P=proue(),Z=H(8),g='haut'),
 'barre':dict(u=-53,v=38,a=-16,P=rc(-15,15,-6.5,6.5),Z=H(7),g=None),
 'gradins':dict(u=45,v=33,a=12,P=rc(-13,13,-8.5,8.5),Z=H(6),g='haut'),
 'loft':dict(u=-90,v=20,a=9,P=rc(-9,9,-12,12),Z=H(4,4.2,3.6),g=None),
 'rangee':dict(u=-34,v=-27,a=4,P=rc(-17,17,-6.5,6.5),Z=H(4,3.7,3.05),g=None),
 'angle':dict(u=3,v=-21,a=-14,P=[(-10,-8.5),(10,-8.5),(10,8.5),(-6.5,8.5),(-10,5)],Z=H(5),g=None),
 'hotel':dict(u=-79,v=-23,a=-9,P=rc(-11,11,-7.5,7.5),Z=H(5,4.0,3.1),g=None),
 'residence':dict(u=13,v=60,a=-8,P=rc(-13,13,-6,6),Z=H(4),g=None),
 'halle':dict(u=44,v=-12,a=-18,P=rc(-15,15,-8.5,8.5),Z=[0,4.6],g=None),
 'marche':dict(u=33,v=-57,a=10,P=rc(-12,12,-8.5,8.5),Z=[0,4.6],g=None),
 'parking':dict(u=81,v=-57,a=-14,P=rc(-19,19,-12.5,12.5),Z=[0,3.,6.,9.],g=None)}
# ---------- LA RUE D'ESSAI : axe droit de la place a l'est, repere (t le long, s vers le nord) ; vrais immeubles r1..r7 ----------
RUE_A=14.04;_rc,_rs=math.cos(math.radians(RUE_A)),math.sin(math.radians(RUE_A));TS=lambda t,s:(-5+t*_rc-s*_rs,1+t*_rs+s*_rc);ST=lambda u,v:((u+5)*_rc+(v-1)*_rs,-(u+5)*_rs+(v-1)*_rc)
for _n in('proue','gradins','angle','halle'): BAT.pop(_n)
RUE_B=dict(r1=(9.6,1,(-9.2,9.2,-5.6,5.6)),r7=(24.6,1,(-5.,5.,-5.,5.)),r2=(48.6,1,(-7.4,7.4,-7.4,7.4)),r8=(63.8,1,(-7.4,7.4,-7.4,7.4)),r3=(8.2,-1,(-9.8,9.8,-8.,8.)),r5=(39.,-1,(-9.4,9.4,-8.,8.)),r4=(56.4,-1,(-7.4,7.4,-6.4,6.4)))
for _n,(_t,_k,_e) in RUE_B.items(): _u,_v=TS(_t,_k*(6.6-_e[2]));BAT[_n]=dict(u=_u,v=_v,a=RUE_A+(0 if _k>0 else 180),P=rc(*_e),Z=H(5),g='rue_'+('a' if _t<30 else 'b'))
def ZONE(u,v): t,s=ST(u,v);return -6.<t<81. and abs(s)<29.
# objets de la rue : nom, t, s, tour dans le repere de la rue. Barrage au bout (t 71 a 76) avec un passage de 3,6 m au milieu, trois epaves contre le trottoir
RUE_O=[('vt_ru_sacs',73.,4.4,90),('vt_ru_sacs',73.2,-4.6,92),('vt_ru_sacs',73.05,4.5,91,.9),('vt_ru_sacs',73.2,-4.7,91,.9),('vt_ru_sacs2',71.6,6.2,180),('vt_ru_herisson',76.4,3.4,20),('vt_ru_herisson',76.8,-3.6,70),('vt_ru_herisson',77.2,6.2,120),('vt_ru_herisson',76.9,-6.2,10),('vt_ru_bloc',69.6,3.3,90),('vt_ru_bloc',69.7,-3.4,86),('vt_ru_bloc',69.5,5.6,90),('vt_ru_bloc',69.6,-5.7,93),
 ('vt_ru_voiture3',13.,-2.7,3),('vt_ru_camionnette3',45.5,2.55,178),('vt_ru_pickup1',58.5,-2.6,-4)]
# facades du rez-de-chaussee, cote par cote (sud, est, nord, ouest pour un rectangle) : v vitrine, q vitrine cassee ou l'on passe, d porte, D grande ouverture, f fenetre, G verriere d'atelier, m mur habille
RDCF={}
# ---------- 29 DEC. : LA VILLE RESSERREE (batiments faits par nous, neufs_vt.py) ; trois couleurs : brique, pierre creme, vert bouteille ----------
def _face(u,v,fx,fy): return math.degrees(math.atan2(fx,-fy))
BAT['loft'].update(u=-88.5,v=19.);BAT['hotel'].update(u=-76.6);BAT['barre'].update(u=-50.,v=38.4,P=rc(-15,15,-12.6,6.5))      # la barre avance sur la place par sa terrasse (1,1 m plus haut)
# maisons : axe de rue (point, direction), cote (+1 a gauche, -1 a droite), recul de facade, largeur, profondeur
def _mais(p,q,s,rec,w,d):
    e=(q[0]-p[0],q[1]-p[1]);l=math.hypot(*e);e=(e[0]/l,e[1]/l);n=(-e[1]*s,e[0]*s);c=((p[0]+q[0])/2,(p[1]+q[1])/2);k=rec+d/2;return dict(u=c[0]+n[0]*k,v=c[1]+n[1]*k,a=round(math.degrees(math.atan2(-n[0],n[1])),2),P=rc(-w/2,w/2,-d/2,d/2),Z=H(4),g=None)
MAIS=dict(m1=((-60.9,-8.2),(-66.2,5.),1,5.4,13.,11.5),m2=((-76.9,36.4),(-78.4,47.),1,5.4,12.6,11.),m3=((-58.9,-33.),(-60.3,-48.),-1,5.6,14.,11.5),m4=((-60.2,-43.6),(-61.6,-55.6),1,5.5,13.,10.6),
 m5=((-36.,-38.4),(-19.,-37.8),-1,4.9,17.,11.),m6=((-14.,-37.4),(2.,-36.2),-1,4.9,15.6,11.),m7=((-31.,54.6),(-16.,48.7),1,5.5,16.,10.4),m8=((-51.,59.6),(-34.,55.4),1,5.4,17.,8.6),m9=((-20.6,26.),(-20.6,40.),-1,5.3,13.4,11.),m10=((-1.6,47.4),(12.6,46.),-1,5.6,14.4,11.))
for _n,_q in MAIS.items(): BAT[_n]=_mais(*_q)
NEUFS=('loft','hotel','rangee','barre','residence','marche','parking',*MAIS)
def portes(): return []
PLACE=[(-46,-13),(-14,-15.5),(-7,-9),(0,6),(-9,13),(-17,20),(-33,24),(-46,20),(-50,4)]
# rues : axe, demi-largeur de chaussee
RUES=[([(-62,-60),(-60,-42),(-58,-24),(-60,-6),(-66,8),(-73,22),(-78,42),(-70,56),(-52,60),(-32,55),(-18,49),(-2,47.5),(12,46.),(23,43)],3.2),
 ([(-50,2),(-60,-2)],3.),([(-5,1),TS(36,0),TS(68,0),TS(78,0)],3.7),([TS(36,0),TS(36,14),(24,32),(27,45),(36,50),(52,52),(69,60)],3.),([(-19,20),(-23,34),(-20,48)],2.7),
 ([(-59,-39.2),(-30,-38.4),(-4,-37),(12,-35.4),(21,-36)],2.3),
 ([TS(24,0),TS(24,-27),(21,-36),(34,-40.2),(50.8,-43.2),(54,-62),(58,-80),(63,-92)],2.8),([TS(68,0),(68,-6),(66,-26),(51.6,-42.6)],2.8),([(102,-55),(112,-52)],3.)]
SHOP_R=5.
# UN SEUL SOL (29 dec.) : SERRE : deux maisons a moins de 2x9 m = de la ville entre elles ; BAIES = stationnement ajoute a la chaussee ; PAVES = sols a paver en plus ; ZFIX = hauteurs choisies a la main
SERRE=9.;BAIES=[];PAVES=[];ZFIX=dict(m4=-1.7,m5=-1.,m6=-.75,rangee=-.5,m3=-.4,hotel=-.3,m1=-.15,loft=.7,m2=.8,r1=.45,r7=.45,r3=.45,m9=.85,m10=.85,parking=.65,marche=-1.3)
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
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']=='VERTIGE')['contour']]
# obstacles hauts (plus de 1,8 m) : nom -> demi-longueur, demi-largeur
HAUTS=dict(vt_bus=(6.,1.3),vt_camionnette=(2.7,1.05),vt_kiosque=(1.7,1.4),vt_colonne=(.8,.8),vt_haie=(1.9,.55),vt_etal=(1.5,1.1),vt_abribus=(2.2,.9),vt_palissade=(2.,.12),vt_panneau=(1.7,.2),vt_camion_glace=(2.6,1.1),vt_echaf=(3.,.7),vt_mur_vert=(2.4,.3),vt_wc=(1.2,.9),vt_mur3=(6.2,.3),vt_mur2=(4.1,.3),vt_haie3=(5.9,.6),vt_haie2=(3.9,.6),vt_etals=(3.4,1.1),vt_colonne2=(.8,.8),vt_mur2b=(4.1,.3),vt_mur3b=(6.2,.3),vt_claustra=(2.6,.3),vt_claustra2=(2.6,.3),vt_chantier=(3.3,.4),vt_chantier2=(3.3,.4),vt_totem=(.7,.4),vt_haut=(1.95,.6),vt_camionnette2=(2.7,1.05),vt_bus2=(6.,1.3),vt_velos=(2.4,1.3),vt_rideau=(4.4,.65),vt_rideau2=(4.4,.65),vt_affiche4=(4.45,.35))
def coeur(G,U,V):
    """the town itself: inside the road that goes round it (4 m off its axis), south of the rail"""
    P=max(routes(G),key=lambda P:sum(math.hypot(*p)<135 for p in P));P=[p for p in P if math.hypot(*p)<150];C=P+[(20,74),(-30,69),(-66,76),(-104,82),(-114,40),(-114,-20)];q=dedans(C,U,V);return q&(np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(P,P[1:])])>4)
def grille(pas=1.): u=np.arange(-128,128,pas);v=np.arange(-104,104,pas);return np.meshgrid(u,v)
def occupe(U,V,OBJ=(),m=0.):
    o=np.zeros(U.shape,bool)
    for n in BAT:
        if n=='halle': continue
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
GRANDS=['vt_haie3','vt_mur3','vt_etals','vt_haie2','vt_bus','vt_mur2','vt_kiosque','vt_haie3','vt_mur3','vt_camionnette','vt_haie2','vt_mur2','vt_abribus','vt_camion_glace','vt_colonne']
ORD=GRANDS or ['vt_bus','vt_kiosque','vt_haie','vt_camionnette','vt_etal','vt_mur_vert','vt_palissade','vt_colonne','vt_abribus','vt_haie','vt_camion_glace','vt_echaf','vt_panneau','vt_mur_vert']
def place(G,OBJ,nmax=230,cible=.10,graine=5):
    """the tall things that cut the long lines of fire: each one goes where most lines pass, across them"""
    U,V=grille();C=contour_l(G);De=dedans(C,U,V)&coeur(G,U,V);rt=routes(G);dr=np.minimum.reduce([dseg(U,V,a,b) for P in rt for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<170]);ru=drue(U,V);db=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT if n!='halle']);dp=np.minimum.reduce([np.hypot(U-a,V-b) for a,b in portes()]);sh=np.hypot(U+40,V+1);rg=np.random.default_rng(graine);k0=0
    for it in range(nmax):
        o=occupe(U,V,OBJ);lib=~o&De&(dr>3);st=np.zeros_like(lib);st[it%3::3,(it//3)%3::3]=True;n,LG,(ii,jj)=longues(o,lib&st,45,32,1.,lib);part=(LG>=45).any(0).mean()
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
                I=[(int(round(q[1]+104)),int(round(q[0]+128))) for q in Q]
                if any(db[q]<.25 or dp[q]<2.6 or dr[q]<4.6 or sh[q]<5.5 for q in I): continue
                if any(min(math.hypot(q[0]-c[1]-t_*math.cos(math.radians(c[3])),q[1]-c[2]-t_*math.sin(math.radians(c[3]))) for q in Q for t_ in np.linspace(-HAUTS[c[0]][0],HAUTS[c[0]][0],5))<(.9 if hy<.7 and HAUTS[c[0]][1]<.7 else 1.7+HAUTS[c[0]][1]*.6) for c in OBJ if math.hypot(c[1]-u,c[2]-v)<16): continue
                T_=OBJ+[[m,round(u,1),round(v,1),round(a%360,1)]]
                if route and not roule(U,V,T_,db,dr,ru): continue
                if not pied(U,V,T_,De): continue
                OBJ=T_;k0+=e+1;ok=True;break
            if ok: break
            P[max(0,i-1):i+2,max(0,j-1):j+2]=0
        if not ok: print('plus de place');break
    print('hauts',len(OBJ),'places avec vue longue %.3f'%part);return OBJ
def pied(U,V,OBJ,De):
    """everything stays joined on foot, no closed yard"""
    from scipy import ndimage as nd
    f=~occupe(U,V,OBJ,.3)&De;q,_=nd.label(f);c=np.bincount(q[q>0]);return f.sum()-c.max()<14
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
    if 'place' in sys.argv: json.dump(place(G,[]),open(D+'donnees/hauts.json','w'))
    try: OBJ=json.load(open(D+'donnees/hauts.json'))
    except Exception: OBJ=[]
    o=occupe(U,V,OBJ);lib=~o&dedans(C,U,V)&coeur(G,U,V);print('coeur de ville %d m2'%lib.sum());n,LG,_=longues(o,lib,zone=lib);print('part des places au sol avec une vue > 45 m : %.3f'%((n[lib]>0).mean()),'directions %.3f'%((LG>=45).mean()))
    k=5;im=Image.new('RGB',(256*k,208*k),(120,130,90));d=ImageDraw.Draw(im);p=lambda q:((q[0]+128)*k,(104-q[1])*k)
    d.polygon([p(q) for q in C],fill=(150,150,120))
    for P,w in RUES: d.line([p(q) for q in P],fill=(95,95,95),width=int(2*w*k))
    for P in R_: d.line([p(q) for q in P],fill=(60,60,70),width=7*k)
    d.polygon([p(q) for q in PLACE],fill=(215,200,170))
    A=np.asarray(im).copy();A=np.where(np.kron((n>0)[::-1],np.ones((k,k),bool))[...,None],(A*.6+np.array([255,60,40])*.4).astype('u1'),A);im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill=(235,170,90),outline=(0,0,0));d.text(p((BAT[m]['u']-4,BAT[m]['v'])),m,fill=(0,0,0))
    for q in OBJ: a,b=HAUTS.get(q[0],(1,1));d.polygon([p(z) for z in tourne(rc(-a,a,-b,b),q[1],q[2],q[-1])],fill=(40,90,200))
    im.save(D+'plan.png')
