"""plan_cf.py : plan cote du stade COUP-FRANC, repere local (u, v) centre sur le lieu, tourne comme plan3 (u vers l'est du lieu, v vers le nord). `python3 plan_cf.py [place]` : distances aux routes, lignes de tir a plat (place = recalcule les ecrans), dessin plan.png.
 Memes fonctions que vertige/donnees/plan_vt.py (contour_b, dpoly, drue, coeur, longues, pied, roule) : une equipe qui copie lieu_vt / verifie_vt / pose les retrouve."""
import json,math,sys,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/stade29/';NOM='COUP-FRANC'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM);O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# ---- 29 dec. : vieux stade de quartier. Style et couleurs : brique, pierre creme, bleu passe, une pointe de jaune sur les sieges.
def _arrondi(x0,x1,y0,y1,r,n=7): return [(cx+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)) for i in range(n+1)]
PELOUSE=rc(-42,30,-23,23);PISTE=_arrondi(-48,36,-29,29,17)
VR,VT,VN,VD,VH,VP=30.,36.,7,.85,.36,1.6      # virage : rayon du premier rang, demi-ouverture, rangs, profondeur, hauteur, promenade
_arc=lambda r,s=1:[(r*math.sin(math.radians(t*s)),r*math.cos(math.radians(t*s))-VR) for t in np.linspace(-VT,VT,9)]
_vir=_arc(VR)[::1]+_arc(VR+VN*VD+VP,-1)
BAT={
 'honneur':dict(u=-6,v=-38.5,a=180,g='T',Z=[0,4.98],P=[(-30,-8),(30,-8),(30,8),(7.5,8),(7.5,9.4),(-7.5,9.4),(-7.5,8),(-30,8)],quoi="grande tribune : arcades, fronton a horloge, vestiaires et couloir dessous, promenade et salon a l'etage"),
 'bois':dict(u=-6,v=36.5,a=0,g='T',Z=[0,4.2],P=rc(-22,22,-6,6),quoi="tribune d'en face en bois peint, toit a pignon"),
 'virage_o':dict(u=-53.5,v=0,a=90,g='T',Z=[0,2.52],P=_vir,quoi="virage ouest, gradins de pierre"),
 'virage_e':dict(u=41.5,v=0,a=-90,g='T',Z=[0,2.52],P=_vir,quoi="virage est, gradins de pierre"),
 'club':dict(u=-52,v=-58,a=131.6,g='B',Z=[.15,3.95],P=rc(-10,10,-8.6,6),quoi="club-house de brique, galerie de bois et terrasse dessus"),
 'gymnase':dict(u=88,v=26,a=0,g='B',Z=[.15],P=rc(-15,15,-11,11),quoi="gymnase de brique, toit cintre"),
 'bar':dict(u=46,v=-62,a=0,g='B',Z=[.15,4.2],P=rc(-7,7,-6,6),quoi="maison d'angle a tourelle, bar des supporters au rez-de-chaussee")}
MURS=[((500,500),(501,500),None,0)]
def murs():
    o=[]
    for a,b,g,w in MURS:
        a,b=np.array(a,float),np.array(b,float);n=np.hypot(*(b-a))
        if g is None: o.append((a,b));continue
        o+=[(a,a+(b-a)*max(0,g-w/2/n)),(a+(b-a)*min(1,g+w/2/n),b)]
    return o
# passages traversants au rez-de-chaussee des tribunes (vomitoires, tunnel) : corps, x, y de deux points, largeur
PASSAGES=[('honneur',(-19.1,-8),(-19.1,8),2.4,'v'),('honneur',(0,-8),(0,9.4),4.,'tunnel'),('honneur',(19.1,-8),(19.1,8),2.4,'v'),('bois',(-12,-6),(-12,6),2.6,'v'),('bois',(12,-6),(12,6),2.6,'v')]
PLACE=[(-38,-46),(28,-46),(55,-44),(55,-80),(30,-83),(-24,-83),(-36,-76),(-52,-62),(-46,-48)]    # parvis
RUES=[([(-78,-22),(-80,0),(-76,24),(-66,44),(-48,55),(-6,57),(38,55),(56,44),(64,24),(66,0),(66,-16)],3.2),([(-78,-22),(-78,-38),(-72.5,-54.5),(-57.5,-73),(-38.5,-81.2),(-30.5,-86),(-29,-87.5)],3.2),([(109.5,-10),(92,-10),(76,-13),(66,-16),(62,-34),(60,-56),(58,-72),(58,-85),(58.6,-87.5)],3.2)]
HAUTS=dict(cf_car=(6.,1.35),cf_car2=(6.,1.35),cf_car3=(6.,1.35),cf_but=(3.7,1.),cf_banc=(3.3,.8),cf_pubbas=(2.45,.35),cf_pubbas2=(2.45,.35),cf_rouleau=(1.3,.65),cf_tondeuse=(1.25,.75),cf_mat=(1.3,1.3),cf_tableau=(5.4,.9),cf_grille=(3.05,.3),cf_ballon=(2.7,2.7),cf_drapeaux=(5.,.4),tv_citadine=(2.1,.95),break_bleu=(2.4,1.),gm_voiture=(2.3,1.),vt_camionnette=(2.6,1.1),vt_banc=(1.,.4),vt_bac=(1.,.5),vt_terrasse=(1.6,1.6),vt_poubelles=(.9,.5),vt_velos=(1.6,.7))
for _n in('cf_car','cf_car2','tv_citadine','break_bleu','gm_taxi','fourgon','vt_camionnette'): _t=json.load(open(S+'equipes/transport/pret/tv_kit.json'))['assets'][_n]['taille'];HAUTS[_n]=(round(max(-_t[0],_t[3]),2),round(max(-_t[1],_t[4]),2))
RDCF={}
def portes_b(): return [tourne([q],*[BAT[n][k] for k in 'uva'])[0] for n,q in(('club',(0,-8.6)),('club',(0,6)),('gymnase',(-15,0)),('gymnase',(9,11)),('bar',(-7,0)),('bar',(0,6)),('honneur',(30,5.7)),('honneur',(-30,5.7)))]
def portes():
    o=[]
    for n,F in RDCF.items():
        P=contour_b(n)
        for (p,q),c in zip(zip(P,P[1:]+P[:1]),F):
            for j,k in enumerate(c):
                if k in 'dD': t=(j+.5)/len(c);o.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    return o+portes_b()+[tuple(p) for ab,w in passages() for p in ab]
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
FIXES=[]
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
