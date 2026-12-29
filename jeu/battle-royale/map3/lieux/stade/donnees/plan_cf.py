"""plan_cf.py : plan cote du stade COUP-FRANC, repere local (u, v) centre sur le lieu, tourne comme plan3 (u vers l'est du lieu, v vers le nord). `python3 plan_cf.py [place]` : distances aux routes, lignes de tir a plat (place = recalcule les ecrans), dessin plan.png.
 Memes fonctions que vertige/donnees/plan_vt.py (contour_b, dpoly, drue, coeur, longues, pied, roule) : une equipe qui copie lieu_vt / verifie_vt / pose les retrouve."""
import json,math,sys,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/stade/';NOM='COUP-FRANC'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM);O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# ---- la pelouse : terrain d'entrainement-spectacle, 72 x 46 m (pas 105 x 68 : trop long a tenir sous 45 m)
PELOUSE=rc(-42,30,-23,23);PISTE=rc(-47,35,-28,28)
# ---- corps batis : u, v, tour, contour au sol, Z = planchers jouables (le dernier est le toit ou le haut des gradins), genre
#  T = tribune (gradins vers la pelouse, coursive couverte dessous, salles derriere) ; B = batiment ; M = ouvrage ouvert
BAT={
 'honneur':dict(u=-61,v=2,a=90,g='T',Z=[0,4.8,8.4,12.36],P=rc(-29,29,-11,11),quoi="tribune d'honneur : vestiaires et tunnel au sol, coursive a 4,2, loges vitrees a 7,6, toit a haubans a 11,4"),
 'kop':dict(u=-7,v=42,a=3,g='T',Z=[0,4.0,9.08],P=rc(-27,27,-9.5,9.5),quoi="kop : une seule volee raide, coursive a buvettes dessous, passerelle en haut ; le bout est est un chantier de dalles"),
 'visiteurs':dict(u=47,v=4,a=-94,g='T',Z=[0,5.62],P=rc(-18,18,-8.5,8.5),quoi="tribune visiteurs, basse, cage de filets a demi demontee, sanitaires et poste de secours dessous"),
 'populaire':dict(u=-22,v=-41.5,a=178,g='T',Z=[0,5.3],P=rc(-19,19,-9,9),quoi="tribune populaire en bois et acier, plus courte : le reste est ouvert sur le parvis"),
 'gymnase':dict(u=77,v=41,a=9,g='B',Z=[0,4.4],P=rc(-15,15,-11,11),quoi="gymnase : salle de basket, galerie de musculation a 4,4, toit en vagues a 8,8"),
 'club':dict(u=26,v=-51,a=-11,g='B',Z=[0,3.8,7.0,10.2],P=[(-9,-8),(9,-8),(9,8),(-4,8),(-9,3)],quoi="maison du club : boutique, billetterie, musee du club, bureaux, toit-terrasse"),
 'halle_t':dict(u=76,v=-35,a=-14,g='B',Z=[0,2.9],P=rc(-15,15,-9,9),quoi="halle technique : cars, tondeuses, atelier, mezzanine a 2,8 ; deux grandes portes"),
 'piscine':dict(u=-88,v=46,a=-20,g='B',Z=[0,3.4],P=rc(-9,9,-12,12),quoi="centre de soins : bassin vide carrele, salle de kine, solarium a 4, toit"),
 'internat':dict(u=-88,v=-46,a=12,g='B',Z=[0,3.6,6.7,9.8],P=[(-8,-13),(8,-13),(8,10),(2,13),(-8,13)],quoi="internat des jeunes : cantine, chambres, balcons, toit"),
 'foot5':dict(u=-34,v=80,a=5,g='B',Z=[0],P=rc(-15,15,-8,8),quoi="foot a cinq couvert : charpente de bois en arc, toile claire, petite tribune, coursive a 2,8"),
 'gardien':dict(u=16,v=81,a=-9,g='B',Z=[0,3.4,6.4],P=rc(-9,9,-6,6),quoi="maison du gardien et buvette d'ete, en L, treille"),
 'dojo':dict(u=62,v=78,a=16,g='B',Z=[0,2.8],P=rc(-11,11,-8,8),quoi="dojo : tatamis, vestiaire, toit-jardin"),
 'serre':dict(u=-80,v=84,a=-8,g='B',Z=[0],P=rc(-13,13,-5,5),quoi="serre a gazon : tables de semis, passerelle de vitrier"),
 'chaufferie':dict(u=-111,v=4,a=14,g='B',Z=[0,2.9],P=rc(-7,7,-7,7),quoi="chaufferie de brique, cheminee, cuves, passerelle"),
 'guinguette':dict(u=-58,v=-68,a=6,g='B',Z=[0,3.4],P=rc(-9,9,-6,6),quoi="guinguette de bois, terrasse a l'etage sous les tilleuls"),
 'poste':dict(u=94,v=8,a=-8,g='B',Z=[0,3.6,6.8],P=rc(-6,6,-10,10),quoi="poste de controle et de premiers secours"),
 'scene':dict(u=16,v=0,a=-84,g='M',Z=[1.5],P=rc(-14.8,14.8,-5,5.5),quoi="scene de concert en montage : plateau a 1,5, fond d'echafaudage de 8 m, coulisses, tours de levage"),
 'regie':dict(u=-14,v=-3,a=10,g='M',Z=[0,2.8],P=rc(-3.5,3.5,-2.7,2.7),quoi="tour de regie : deux planchers, bache, echelles des deux cotes"),
 'mat_n':dict(u=33,v=39,a=0,g='M',Z=[0,10.5],P=rc(-3.6,3.6,-3.8,3.4),quoi="pied de mat d'eclairage habitable, echelle, nid a 14"),
 'mat_s':dict(u=-52,v=-40,a=0,g='M',Z=[0,10.5],P=rc(-3.6,3.6,-3.8,3.4),quoi="second mat")}
# murs d'enceinte et murs de cour (2,6 m, crepi, grilles pleines, fresques, lierre) : a, b, place du portillon (0 a 1, None = plein), largeur du portillon ; une rue qui les coupe y ouvre un portail
MURS=[((-51,30),(-37,38),.5,3.2),((15,41),(26,38),None,0),((29,36),(40,27),.45,3.),((39,-13),(33,-31),.35,3.2),((33,-31),(5,-34),.3,3.4),((-48,-29),(-42,-34),None,0),
 ((-37,50),(-46,73),.55,3.),((11,52),(14,69),.4,3.),((35,42),(54,76),.75,3.),((-97,49),(-104,14),.5,3.),((-72,8),(-104,8),.3,3.),((-72,-20),(-81,-34),.5,3.),((-72,27),(-81,37),.4,3.),((-43,-47),(-50,-61),.5,3.),((-6,-50),(17,-58),.7,3.2),((35,-52),(59,-42),.5,3.4),((56,16),(88,13),.6,3.),((57,-14),(61,-25),.4,3.),((-19,80),(6,78),.5,3.),((28,78),(51,80),.4,3.),((-67,82),(-49,78),.5,3.),((-80,-58),(-68,-66),.5,3.),((-49,-68),(-28,-60),.3,3.2),((77,53),(74,76),.5,3.),((88,-38),(100,-30),.4,3.),((-88,-60),(-90,-74),.5,2.8),((90,18),(91,32),.5,3.),((40,-62),(72,-68),.4,3.4),((-103,-6),(-97,-34),.45,3.),((-62,78),(-60,96),None,0)]
def murs():
    o=[]
    for a,b,g,w in MURS:
        a,b=np.array(a,float),np.array(b,float);n=np.hypot(*(b-a))
        if g is None: o.append((a,b));continue
        o+=[(a,a+(b-a)*max(0,g-w/2/n)),(a+(b-a)*min(1,g+w/2/n),b)]
    return o
# passages traversants au rez-de-chaussee des tribunes (vomitoires, tunnel) : corps, x, y de deux points, largeur
PASSAGES=[(n,(x,-9.5 if n=='kop' else -11 if n=='honneur' else -8.5 if n=='visiteurs' else -9),(x,9.5 if n=='kop' else 11 if n=='honneur' else 8.5 if n=='visiteurs' else 9),w,q) for n,x,w,q in(('honneur',-22,2.4,'vomitoire'),('honneur',0,3.4,'tunnel'),('honneur',20,2.4,'vomitoire'),('kop',-13,2.6,'vomitoire'),('kop',9,3.2,'buvettes'),('visiteurs',-9,2.6,'vomitoire'),('visiteurs',8,2.6,'secours'),('populaire',-9,2.8,'vomitoire'),('populaire',9,3.2,'grande porte'))]
PLACE=[(-2,-70),(8,-40),(12,-33),(38,-34),(50,-42),(52,-66),(30,-74)]    # parvis
RUES=[([(-30,-86),(-26,-68),(-6,-62),(4,-52),(5,-36),(-2,-27)],3.2),([(-104,-20),(-92,-18),(-78,-24)],3.),([(108,-10),(92,-10),(66,-14),(58,-20)],3.4),([(66,-14),(66,2),(61.5,12),(60.5,23),(49,35),(41,32)],3.),([(-94,14),(-86,24),(-74,36),(-46,37)],3.),([(49,35),(47,58),(38,72)],3.),([(-74,36),(-63,59),(-49,67),(-34,67),(-20,60.5),(-6,60.5),(8,69),(22,69),(34,60.5),(47,58)],2.8)]
HAUTS=dict(cf_car=(6.,1.35),cf_semi=(7.2,1.3),cf_tv=(7.2,1.3),cf_mobile=(3.7,2.),cf_rouleaux=(2.8,.8),cf_but=(3.7,1.),cf_tente=(2.7,2.7),cf_guichets=(4.5,1.4),cf_fresque=(6.5,.3),cf_fresque2=(4.9,.3),cf_mur=(4.1,.3),cf_palis=(4.1,.45),cf_palis2=(4.1,.45),cf_haie=(3.1,.4),cf_rideau=(4.4,.65),cf_rideau2=(4.4,.65),cf_panneaux=(3.1,.3),cf_mur2=(3.1,.3),cf_mur_tir=(4.3,.25),cf_pub=(3.7,.8),cf_ecran=(6.3,1.3),cf_portique=(9.,.7),cf_ballon=(2.7,2.7),cf_drapeaux=(4.8,.3),cf_banc=(3.3,.6),cf_son=(1.95,.55),cf_caisses=(2.1,.55),cf_barrieres=(3.5,.35),cf_terre=(4.2,2.4),cf_tunnel=(4.3,1.35),vt_rideau=(4.4,.65),vt_rideau2=(4.4,.65),vt_etals=(3.4,1.1),vt_kiosque=(1.7,1.4),vt_camionnette=(2.7,1.05),vt_camionnette2=(2.7,1.05),vt_camion_glace=(2.7,1.1),vt_haie2=(3.9,.6),vt_bac=(1.,.6),vt_velos=(2.4,1.3),vt_terrasse=(1.5,1.5))
HAUTS.update({k+q:HAUTS[k] for k in('cf_car','cf_semi','cf_mobile','cf_tente','cf_pub') for q in('2','3')})
RDCF={'club':['vdvDv','fdf','vfv','v','dv'],'internat':['fdf','fffdf','ff','fd','fdfffdf'],'gardien':['fdf','fd','fdf','ff'],'poste':['fd','GfG','df','fGf']}
def portes():
    o=[]
    for n,F in RDCF.items():
        P=contour_b(n)
        for (p,q),c in zip(zip(P,P[1:]+P[:1]),F):
            for j,k in enumerate(c):
                if k in 'dD': t=(j+.5)/len(c);o.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    return o+[tuple(p) for ab,w in passages() for p in ab]
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def mini(it):
    "running minimum: never keeps more than two grids in memory (the list version took 7.9 GB)"
    r=None
    for a in it: r=a if r is None else np.minimum(r,a)
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=mini(dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1]));return np.where(dedans(C,U,V),-d,d)
def drue(U,V,avec=RUES): return mini(mini(dseg(U,V,a,b) for a,b in zip(P,P[1:]))-w for P,w in avec)
def donnees(f=S+'equipes/final/pret3/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def passages(): return [(tourne([a,b],*[BAT[n][k] for k in 'uva']),w) for n,a,b,w,_ in PASSAGES]
def grille(pas=1.): return np.meshgrid(np.arange(-132,132,pas),np.arange(-108,108,pas))
def occupe(U,V,OBJ=(),m=0.,passe=True):
    o=np.zeros(U.shape,bool)
    for n in BAT: o|=dpoly(U,V,contour_b(n))<m
    if passe:
        for (a,b),w in passages(): o&=~(dseg(U,V,a,b)<w/2-m)
    if passe: ru=drue(U,V);o|=(np.minimum.reduce([dseg(U,V,a,b) for a,b in murs()])<.72+m)&(ru>.4)
    for q in OBJ: a,b=HAUTS[q[0]];g=math.radians(q[-1]);x,y=(U-q[1])*math.cos(g)+(V-q[2])*math.sin(g),-(U-q[1])*math.sin(g)+(V-q[2])*math.cos(g);o|=(abs(x)<max(a,.5)+m)&(abs(y)<max(b,.5)+m)
    return o
def longues(o,libre,portee=45,nd_=48,zone=None):
    """for each free cell: how many directions stay open beyond `portee`, to another place of the zone"""
    N0,N1=o.shape;ii,jj=np.nonzero(libre);LG=[];z=libre if zone is None else zone
    for k in range(nd_):
        t=2*math.pi*k/nd_;c,s=math.cos(t),math.sin(t);viv=np.ones(len(ii),bool);lo=np.zeros(len(ii))
        for r in np.arange(1.,150.):
            i=np.round(ii+s*r).astype(int);j=np.round(jj+c*r).astype(int);ok=(i>=0)&(j>=0)&(i<N0)&(j<N1);b=np.ones(len(ii),bool);b[ok]=o[i[ok],j[ok]];viv&=~b;w=viv.copy();w[ok]&=z[i[ok],j[ok]];lo[w]=r
            if not viv.any(): break
        LG.append(lo)
    return np.array(LG),(ii,jj)
_CO=[]
def coeur(G,U,V):
    """the place itself: less than 13 m from a wall or on the pitch, inside the road that goes round (4 m off its axis)"""
    if np.ndim(U)==0:      # one point: read in the grid of one metre, worked out once
        if not _CO: _CO.append(coeur(G,*grille()))
        i,j=int(round(float(V)+108)),int(round(float(U)+132));return np.array(0<=i<216 and 0<=j<264 and bool(_CO[0][i,j]))
    d=np.minimum(mini(dpoly(U,V,contour_b(n)) for n in BAT),dpoly(U,V,PISTE));dr=mini(dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190);q=dedans(contour_l(G),U,V)&(dr>4);l,_=nd.label(q);g=q&(l==l[108,132]);return g&(nd.binary_closing(d<13,iterations=6))
def zones(G):
    U,V=grille();De=coeur(G,U,V);dr=np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190]);return U,V,De,dr
def pied(U,V,OBJ,De): f=~occupe(U,V,OBJ,.3)&De;q,_=nd.label(f);c=np.bincount(q[q>0]);return f.sum()-c.max()
def roule(U,V,OBJ,ru):
    """a car (3.2 m free) from the end of each street to the other end"""
    li=nd.distance_transform_edt(~occupe(U,V,OBJ,0.,False))>1.6;li&=ru<2.6;q,_=nd.label(li,np.ones((3,3)));r=[]
    for P,w in RUES:
        t=[set(q[(np.hypot(U-u,V-v)<4)])-{0} for u,v in(P[0],P[-1])];r.append(bool(t[0]&t[1]))
    return r
FIXES=[('cf_rouleaux',-33,-14,20),('cf_rouleaux',-27,9,105),('cf_tas_terre',-35,14,30),('cf_banc_touche',-22,26.4,0),('cf_banc_touche',-2,26.6,0),('cf_mur_son',6,14,80),('cf_mur_son',7,-13,96),('cf_ecran',-4,-17,12),('cf_semi_scene',29,-17,64),('cf_caisses_scene',27,15,20),('cf_caisses_scene',2,5,70),('cf_guichets',20,-70,8),('cf_guichets',44,-58,70),('cf_car',92,-14,82),('cf_car',-56,-62,10),('cf_mur_fresque',-40,-66,-6),('cf_filet',-6,14,60)]
def place(G,cible=.07,nmax=170):
    U,V,De,dr=zones(G);ru=drue(U,V);db=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT]);dp=np.minimum.reduce([dseg(U,V,a,b) for (a,b),_ in passages()]);dv=np.minimum.reduce([np.minimum(np.hypot(U-a[0],V-a[1]),np.hypot(U-b[0],V-b[1])) for (a,b),_ in passages()]);OBJ=json.load(open(D+'donnees/hauts_cf.json')) if 'plus' in sys.argv else [list(q) for q in FIXES];ORD=['cf_allee','cf_talus','cf_rideau','cf_mur_fresque','cf_allee','cf_haie','cf_mur_fresque','cf_rideau','cf_palissade','cf_haie','cf_tente','cf_mur_fresque','cf_camionnette','cf_rideau','cf_caisses_scene','cf_guichets','cf_haie','cf_mur_fresque','cf_car','cf_palissade','cf_tente','cf_filet'];JEU=['cf_ecran','cf_mur_son','cf_palissade','cf_semi_scene','cf_rouleaux','cf_tente','cf_caisses_scene','cf_palissade','cf_ecran','cf_tas_terre'];rg=np.random.default_rng(3);k0=0;pel=dpoly(U,V,PISTE)<0
    for it in range(nmax):
        o=occupe(U,V,OBJ);lib=~o&De&(dr>3);st=np.zeros_like(lib);st[it%3::3,(it//3)%3::3]=True;LG,(ii,jj)=longues(o,lib&st,45,48,lib);part=(LG>=45).any(0).mean()
        if it%10==0: print('ecrans',len(OBJ),'places avec vue longue %.3f'%part,flush=True)
        if part<cible: break
        P=np.zeros(U.shape);X=P.copy();Y=P.copy()
        for k in range(48):
            t=2*math.pi*k/48;w=LG[k]>=45
            if w.any():
                for f in np.linspace(.15,.85,16): i=np.round(ii[w]+math.sin(t)*LG[k][w]*f).astype(int);j=np.round(jj[w]+math.cos(t)*LG[k][w]*f).astype(int);np.add.at(P,(i,j),1);np.add.at(X,(i,j),math.cos(2*t));np.add.at(Y,(i,j),math.sin(2*t))
        P,X,Y=[nd.uniform_filter(q,5) for q in(P,X,Y)];P=P*(.35+.65*np.hypot(X,Y)/(P+1e-9))*(lib&(dr>5)&(db>.8)&(dv>2.8))*rg.uniform(.9,1.1,P.shape);ok=False
        for _ in range(600):
            i,j=np.unravel_index(np.argmax(P),P.shape)
            if P[i,j]<=0: break
            u,v=float(U[i,j]),float(V[i,j]);a=math.degrees(.5*math.atan2(Y[i,j],X[i,j]))+90+float(rg.uniform(-12,12));Q_=JEU if pel[i,j] else ORD
            for e in range(len(Q_)):
                m=Q_[(k0+e)%len(Q_)];hx,hy=HAUTS[m];q=[(u+x*math.cos(math.radians(a))-y*math.sin(math.radians(a)),v+x*math.sin(math.radians(a))+y*math.cos(math.radians(a))) for x in np.linspace(-hx,hx,9) for y in(-hy,0,hy)];I=[(int(np.clip(round(b+108),0,215)),int(np.clip(round(c+132),0,263))) for c,b in q]
                if any(db[z]<.3 or dv[z]<2.6 or dr[z]<4.4 or ru[z]<.4 or o[z] for z in I) or any(c[0]==m and math.hypot(c[1]-u,c[2]-v)<((12 if m not in('cf_rideau','cf_allee') else 8) if 'plus' not in sys.argv else 6) for c in OBJ): continue
                T_=OBJ+[[m,round(u,1),round(v,1),round(a%360,1)]]
                if pied(U,V,T_,De)>60: continue
                OBJ=T_;k0+=e+1;ok=True;break
            if ok: break
            P[max(0,i-2):i+3,max(0,j-2):j+3]=0
        if not ok: print('plus de place');break
    return OBJ
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    G=donnees();U,V,De,dr=zones(G);R_=routes(G);ru=drue(U,V)
    for n in BAT:
        Q=contour_b(n);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) for u,v in Q);vo=sorted((round(float(np.min(dpoly(np.array([p[0] for p in Q]),np.array([p[1] for p in Q]),contour_b(m)))),1),m) for m in BAT if m!=n)[0];print('%-10s'%n,'route %.1f m'%d,'rue %.1f'%min(float(drue(np.array(u),np.array(v))) for u,v in Q),'voisin',vo,'' if all(dedans(contour_l(G),np.array(u),np.array(v)) for u,v in Q) else 'DEHORS')
    if 'place' in sys.argv: json.dump(place(G),open(D+'donnees/hauts_cf.json','w'))
    try: OBJ=json.load(open(D+'donnees/hauts_cf.json'))
    except Exception: OBJ=[list(q) for q in FIXES]
    o=occupe(U,V,OBJ);lib=~o&De&(dr>3);LG,(ii,jj)=longues(o,lib,45,72,lib);n=np.zeros(U.shape,int);n[ii,jj]=(LG>=45).sum(0);ab=nd.distance_transform_edt(~occupe(U,V,OBJ,0.));print('libre %d m2, ecrans %d ; places qui voient a plus de 45 m : %.3f, directions %.4f, pire %.0f m'%(lib.sum(),len(OBJ),(n[lib]>0).mean(),(LG>=45).mean(),LG.max()));p_=lib&(dpoly(U,V,PELOUSE)<0);print('sur la pelouse : %.3f'%(n[p_]>0).mean(),'; abri haut le plus proche : moyenne %.1f m, pire %.1f m'%(ab[lib].mean(),ab[lib].max()),'; m2 coupes du reste a pied :',int(pied(U,V,OBJ,De)),'; rues ouvertes aux voitures :',roule(U,V,OBJ,ru))
    k=5;ab=0;im=Image.new('RGB',(264*k,216*k),(120,140,92));d=ImageDraw.Draw(im);p=lambda q:((q[0]+132)*k,(108-q[1])*k);F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
    d.polygon([p(q) for q in contour_l(G)],fill=(160,166,128));d.polygon([p(q) for q in PLACE],fill=(222,205,172));d.polygon([p(q) for q in PISTE],fill=(196,120,84));d.polygon([p(q) for q in PELOUSE],fill=(104,170,82))
    for P,w in RUES: d.line([p(q) for q in P],fill=(118,118,122),width=int(2*w*k),joint='curve')
    for P in R_: d.line([p(q) for q in P],fill=(70,70,80),width=28)
    A=np.asarray(im).copy();A=np.where(np.kron((n>0)[::-1],np.ones((k,k),bool))[...,None],(A*.55+np.array([255,60,40])*.45).astype('u1'),A);im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill={'T':(222,160,92),'B':(236,196,120),'M':(150,150,170)}[BAT[m]['g']],outline=(40,30,20))
    for a,b in murs(): d.line([p(a),p(b)],fill=(150,70,50),width=4)
    for (a,b),w in passages(): d.line([p(a),p(b)],fill=(250,240,220),width=int(w*k))
    for q in OBJ: a,b=HAUTS[q[0]];d.polygon([p(z) for z in tourne(rc(-a,a,-b,b),q[1],q[2],q[-1])],fill=(40,90,200))
    for m in BAT: x,y=p((BAT[m]['u'],BAT[m]['v']));d.text((x,y),m,fill=(20,20,20),font=F,anchor='mm')
    im.save(D+'plan.png')
