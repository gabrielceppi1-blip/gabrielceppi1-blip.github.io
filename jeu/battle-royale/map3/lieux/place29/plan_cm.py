"""plan_cm.py : plan cote de CENT-MARCHES, repere local (u est, v nord) centre et tourne comme plan3. `python3 plan_cm.py` : mesures, lignes de tir AVEC le relief, dessin ../plan.png
 La colline : 4 niveaux de 3,4 m (place 0, rue du Lavoir 3,4, rue Haute 6,8, parvis 10,2). Trois murs de terrasse en chevron ; les rangees de maisons s'adossent aux murs, porte devant au niveau k, porte derriere au niveau k+1."""
import json,math,sys,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/place29/';NOM='CENT-MARCHES'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM);O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
HE=3.4;VL=(-8.,13.,33.);UO,UE=1.,22.;GA=16.;TG=math.tan(math.radians(GA));AXE=8.           # niveau, lignes des murs, ailes ouest / est, angle, axe des marches
s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
ligne=lambda k,u:VL[k]-TG*np.maximum(0,np.maximum(UO-u,u-UE))                  # v du mur k a l'abscisse u
def F(f,k,x,y):
    """wing frame -> local: x along the wall, y uphill from wall k (O west, E east)"""
    a=math.radians(GA if f=='O' else -GA);o=(UO if f=='O' else UE,VL[k]);return (o[0]+x*math.cos(a)-y*math.sin(a),o[1]+x*math.sin(a)+y*math.cos(a))
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
BAT={}
def aile(n,f,k,x0,x1,d,Z,quoi,P=None,g='M',y1=0.):
    u,v=F(f,k,(x0+x1)/2,y1-d/2);BAT[n]=dict(u=u,v=v,a=GA if f=='O' else -GA,k=k,z=HE*k,g=g,Z=Z,P=P or rc(-(x1-x0)/2,(x1-x0)/2,-d/2,d/2),quoi=quoi)
def seul(n,u,v,a,k,P,Z,quoi,g='S'): BAT[n]=dict(u=u,v=v,a=a,k=k,z=HE*k,g=g,Z=Z,P=P,quoi=quoi)
e=HE
aile('banque','O',0,-19.5,-5.5,12,[0,e,2*e,3*e+.9],"Credit des Marches : guichets, coffre-fort, bureaux ; arcades sur la place")
aile('librairie','O',0,-29.5,-19.5,11,[0,e,2*e,3*e+.5],"librairie sur deux niveaux, logement du libraire")
aile('boulangerie','O',0,-39.5,-29.5,10.5,[0,e,2*e+.9],"boulangerie, fournil, chambres au-dessus")
aile('garage','E',0,5.,21.,12,[0,e],"garage voute sous les terrasses : pont, etabli, deux portes ; son toit est le belvedere de la rue du Lavoir",g='G')
aile('biblio','E',0,24.4,40.4,13,[0,e,2*e,3*e+.9],"bibliotheque : rayons, salle de lecture, galerie")
aile('corail','O',1,-16.5,-5.5,11,[0,e,2*e,3*e+.9],"maison corail : mercerie, appartements")
aile('theatre','O',1,-39.5,-19.9,12,[0,e,2*e+1.2],"petit theatre : scene, gradins, balcon, coupole",g='T')
aile('pension','E',1,5.,16.6,11,[0,e,2*e,3*e+.9],"pension : salle a manger, chambres")
aile('luthier','E',1,19.6,30.,10,[0,e,2*e+.9],"luthier : atelier, reserve, logement")
aile('horloger','O',2,-16.,-5.,10.5,[0,e,2*e+.9],"horloger, logement")
aile('jaune','O',2,-30.,-19.,10,[0,e,2*e+.5],"ecole de musique")
aile('dispensaire','E',2,5.,17.,10.5,[0,e,2*e+.9],"cabinet du docteur, logement")
seul('mairie',AXE,54.6,0,3,rc(-14,14,-6.5,6.5),[1.92,1.92+3.8,1.92+7.6],"hotel de ville a beffroi : grand escalier, salle des mariages, beffroi ou l'on monte (coupole blanche a 25 m)",'H')
seul('atelier',36.,47.,-16,3,rc(-5.5,5.5,-5,5),[0,e,2*e+.9],"maison du peintre, verriere",'S')
seul('cafe',-35.5,-45.,0,0,[(-7,-6),(7,-6),(7,3.4),(4.4,6),(-7,6)],[0,e,2*e,3*e+.9],"cafe de la Place : zinc, billard, chambres",'S')
seul('poste',39.5,-45.,0,0,rc(-7.5,7.5,-6,6),[0,e,2*e+.9],"la poste : guichets, tri, logement du receveur",'S')
seul('gare',18.4,-25.8,0,0,rc(-4.1,4.1,-3.4,3.4),[0,e+.3],"gare basse du funiculaire : guichet, salle d'attente, toit-terrasse",'S')
seul('bains',22.6,-53.6,0,0,rc(-6,6,-4.6,4.6),[0,e,2*e+.5],"bains-douches et salon de coiffure, logement",'S')
seul('halle',-10.,-55.,0,0,rc(-11,11,-5,5),[0],"marche aux fleurs : halle de bois et de fer, etals",'O')
# ruelles en escalier entre deux maisons (montent d'un niveau) : aile, mur, x0, x1, longueur
RUEL=[('O',0,-43.,-39.9,11.),('E',0,21.2,24.2,11.),('O',1,-19.7,-16.7,11.),('E',1,16.8,19.4,11.),('O',2,-18.8,-16.2,10.5),('E',2,1.2,4.6,10.5)]
# passages couverts (maison-pont) par-dessus une rue : aile, mur de la rue (k = mur du bas), x, largeur, y0, y1
PASS=[('O',0,-9.2,3.6,0.,9.2),('O',1,-9.1,3.4,0.,8.7),('E',1,9.7,3.4,0.,8.7)]
FUN=dict(u=19.5,w=1.75,v0=-17.,v1=33.)                                        # funiculaire : voie en rampe unique, passages a niveau a la hauteur des rues
zfun=lambda v:3*HE*(np.asarray(v,float)-FUN['v0'])/(FUN['v1']-FUN['v0'])
MA=(1.,15.);VOL=[(-17.,-8.),(4.,13.),(24.,33.)]                               # les grandes marches : 3 volees de 28 (la 2e en deux bras autour de la cascade) + 16 au perron = 100
VOLU=[[(3.,13.)],[(.4,3.6),(12.4,15.6)],[(3.,13.)]]                          # u de chaque bras
PLACE=[(-52,-60),(-46,-36),(-14,-26),(1,-17),(22,-17),(38,-27),(62,-33),(58,-42),(51,-50),(38,-62),(20,-64),(-34,-62)]
ROND=(-47.5,-33.8)
RUES=[([(-64.6,-43.),(-54,-36.5),ROND],2.6),([(67.,-48.6),(58.6,-39.6),(50.,-36.6),(41.,-34.1)],2.6),([ROND,(-47.2,-33.7)],5.4)]      # west: a turning circle; east: along the library, into the yard of the post office
COUR=(48.6,51.9,-45.9,-37.)      # yard of the post office: the street goes in
JARDIN=(-24.98,-13.6,42.8,59.4);ALLEE=(-21.4,-13.,48.4,51.6)
NORD=[(-31,50),(-24,64),(42,64),(52,50)]                                      # rempart nord
# objets du plan : nom, u, v, tour (z : au sol)
LAMPE='cm_lampe'
HAUTS=dict(cm_statue=(2.4,2.4),cm_kiosque=(1.5,1.5),cm_fontaine=(2.7,2.7),cm_etal=(1.6,1.2),cm_etal2=(1.6,1.2),cm_oranger=(.6,.6),cm_morris=(.7,.7),cm_charrette=(1.5,.8),cm_terrasse=(1.35,1.35),cm_banc=(1.,.4),cm_lampe=(.25,.25),cm_scooter=(.9,.35),cm_lavoir=(3.2,1.9),cm_treille=(2.6,1.7),cm_puits=(1.1,1.1),cm_bac=(1.,.4),cm_livres=(1.2,.5),cm_auto=(1.9,.85),cm_auto2=(1.9,.85),vt_camionnette=(2.5,1.2),vt_fontaine=(2.7,2.7),vt_banc=(1.,.47),vt_kiosque=(2.,.75),gm_taxi=(2.3,.91),tv_citadine=(2.2,.86),gm_taxi2=(2.3,.91),break_bleu=(2.2,.95))
HAUTS.setdefault(LAMPE,(.25,.25))
# objets poses A LA MAIN, ranges et alignes : la place et les marches restent vides (ordre du joueur). nom, u, v, tour
_a=lambda n,f,k,x,y,t=0:(n,*F(f,k,x,y),(GA if f=='O' else -GA)+t)
# 29 dec. : place vide et symetrique autour de AXE ; noms vt_ / gm_ / tv_ / break_ = vrais modeles gratuits de transport/pret/tv_kit
OBJ=[('vt_fontaine',AXE,-36.,0)]+[('vt_banc',AXE+s*6.6,v,-90*s) for s in(-1,1) for v in(-33.,-39.)]                 # le coeur : la fontaine, quatre bancs tournes vers elle
OBJ+=[('vt_banc',AXE+s*14.,v,-90*s) for s in(-1,1) for v in(-36.5,-42.5)]                                            # sous les deux rangs d'arbres
OBJ+=[('vt_kiosque',-20.,-37.,90)]+[('cm_terrasse',*tourne([(x,8.4)],-35.5,-45.,0)[0],0) for x in(-4.4,-1.2,2.)]      # le marchand de cafe ; la terrasse du cafe
OBJ+=[("vt_camionnette",50.3,-42.9,90),('gm_taxi',44.4,-33.5,-15.5),('tv_citadine',50.4,-35.2,-17.),('gm_taxi2',-48.5,-30.2,16)]   # cour de la poste ; voitures garees au bout des deux rues
OBJ+=[('vt_banc',AXE+s*5.4,v,-90*s) for s in(-1,1) for v in(-1.6,18.8)]     # paliers des grandes marches
OBJ+=[_a('cm_lavoir','O',0,-41.4,6.2)]    # rue du Lavoir, rue Haute
OBJ+=[('vt_banc',-8.,46.2,0),('vt_banc',24.,46.2,0),('vt_banc',-20.,51.,0)]          # parvis et jardin
ARBRES=[(AXE+s*14.,v) for s in(-1,1) for v in(-33.5,-39.5,-45.5)]+[(-24.,-61.6),(31.5,-57.)]+[(AXE+s*d,41.) for s in(-1,1) for d in(13.,20.)]+[(-22.6,45.2),(-22.6,57.),(30.,57.)]      # deux rangs de trois sur la place, quatre alignes sur le parvis, l'entree, le jardin
# murets de pierre : la limite sud avec son entree dans l'axe des marches, la cour de la poste, le jardin de l'hotel de ville. u1,v1,u2,v2,hauteur
_BAS=[(13.4,-63.4),(18.,-63.2),(24.,-62.7),(29.6,-61.9),(33.4,-60.7),(37.6,-58.6),(41.2,-56.3),(44.4,-54.),(47.6,-51.8),(52.6,-48.8)]      # low retaining wall, 5.4 m from the axis of the road
MURETS=[(-28.,-63.4,2.6,-63.4,1.1)]+[(*a,*b,1.1) for a,b in zip(_BAS,_BAS[1:])]+[(52.6,-48.8,52.6,-42.4,2.2),(-25.2,42.6,-25.2,59.6,1.1),(-25.2,59.6,-13.4,59.6,1.1),(-13.4,59.6,-13.4,51.6,1.1),(-13.4,48.4,-13.4,42.6,1.1),(-13.4,42.6,-25.2,42.6,1.1)]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def mini(it):
    r=None
    for a in it: r=a if r is None else np.minimum(r,a)
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=mini(dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1]));return np.where(dedans(C,U,V),-d,d)
def portes_sol():
    """doors of the ground floor and of the back: (house, level, u, v, outward normal)"""
    import re,ast;o=[];T=open(D+'donnees/bat_cm.py',encoding='utf8').read()
    for n,m in re.findall(r'^ (\w+)=dict\(_d.*?mo=(\[\[.*?\]\])',T,re.M):
        b=BAT[n];C=contour_b(n);mo=ast.literal_eval(m)
        for k,cotes in((0,range(4 if b['g']!='M' and len(b['P'])==4 else len(b['P']))),(1,(2,) if b['g']=='M' else ())):
            for i in cotes:
                if len(mo)<=k or i>=len(mo[k]): continue
                p,q=np.array(C[i]),np.array(C[(i+1)%len(C)]);e=(q-p)/np.hypot(*(q-p))
                for j,c in enumerate(mo[k][i]):
                    if c in 'dDb' : o.append((n,b['k']+k,*(p+(q-p)*(j+.5)/len(mo[k][i])),e[1],-e[0]))
    return o
def drue(U,V,avec=RUES): return mini(mini(dseg(U,V,a,b) for a,b in zip(P,P[1:]))-w for P,w in avec)
def donnees(f=S+'equipes/final/pret3/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def grille(pas=1.): return np.meshgrid(np.arange(-100,100,pas),np.arange(-100,100,pas))
def ruelles(): return [[F(f,k,x,y) for x,y in((x0,-l),(x1,-l),(x1,.2),(x0,.2))] for f,k,x0,x1,l in RUEL]
MARGE=1.1
def relief(u,v,dr,dc,marge=MARGE):
    """height of the hill above the square: three terraces; dr distance to the roads, dc depth inside the outline. The step hides under the paving 0 to 2.6 m behind each wall"""
    WL,EL=(-57,-47,-31),(73,60,50);h=np.zeros(np.shape(u))
    for k in range(3): h=h+HE*np.clip((v-ligne(k,u)-marge)/1.,0,1)*s01((u-WL[k]+9)/10)*s01((EL[k]+9-u)/10)
    dn=dpoly(u,v,[(-60,-90)]+[(-60,50)]+NORD+[(90,50),(90,-90)]);cr=np.where(dn<0,1.,0.);h=np.where(dn>-.0,np.minimum(h,6.0)*(1-s01((dn-1.)/17.)),h);return h*s01((dr-5)/11)*s01(dc/9.)
def coeur(G,U,V):
    if np.ndim(U)==0:
        if not _CO: _CO.append(coeur(G,*grille()))
        i,j=int(round(float(V)+100)),int(round(float(U)+100));return bool(0<=i<200 and 0<=j<200 and _CO[0][i,j])
    d=mini([mini(dpoly(U,V,contour_b(n)) for n in BAT),dpoly(U,V,PLACE)]);dr=mini(dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190);q=dedans(contour_l(G),U,V)&(dr>6.5);l,_=nd.label(q);g=q&(l==l[np.unravel_index(np.argmin(np.hypot(U-8,V+30)),U.shape)]);return g&nd.binary_closing(d<12,iterations=int(6/abs(U[0,1]-U[0,0]) if abs(U[0,1]-U[0,0])>0 else 6))&(V<66)
_CO=[]
def portes():
    """threshold points to keep clear: front and back of every house, foot and head of the lanes"""
    o=[]
    for n,b in BAT.items():
        y0,y1=min(p[1] for p in b['P']),max(p[1] for p in b['P']);x0,x1=min(p[0] for p in b['P']),max(p[0] for p in b['P'])
        o+=[tourne([q],b['u'],b['v'],b['a'])[0] for q in((0,y0),(0,y1),(x0*.5,y0),(x1*.5,y0))]
    for f,k,x0,x1,l in RUEL: o+=[F(f,k,(x0+x1)/2,-l),F(f,k,(x0+x1)/2,1.)]
    return o
def marche(U,V,h):
    """the walking surface: hill + great steps + lanes + track"""
    t=h.copy()
    for i,(a,b) in enumerate(VOL): t=np.where(np.any([(U>c)&(U<d) for c,d in VOLU[i]],0)&(V>=a)&(V<=b),HE*(i+(V-a)/(b-a)),t)
    for f,k,x0,x1,l in RUEL:
        C=[F(f,k,x,y) for x,y in((x0,-l),(x1,-l),(x1,.2),(x0,.2))];a=math.radians(GA if f=='O' else -GA);o=(UO if f=='O' else UE,VL[k]);y=-(U-o[0])*math.sin(a)+(V-o[1])*math.cos(a);t=np.where(dedans(C,U,V),HE*(k+np.clip((y+l)/l,0,1)),t)
    return np.where((abs(U-FUN['u'])<FUN['w'])&(V>FUN['v0'])&(V<FUN['v1']),zfun(V),t)
WAG=[(-5.,2.2),(23.6,30.8)]                                                  # les deux voitures du funiculaire, arretees : v bas, v haut
def zones(G,pas=1.):
    U,V=grille(pas);De=coeur(G,U,V);dr=mini(dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190);dc=np.maximum(0,-dpoly(U,V,contour_l(G)));return U,V,De,dr,relief(U,V,dr,dc)
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    G=donnees();U,V,De,dr,h=zones(G);h=marche(U,V,h);R_=routes(G);CO=contour_l(G);PO=portes();RU=ruelles()
    for n in BAT:
        Q=contour_b(n);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) for u,v in Q);vo=min((float(dpoly(np.array(p[0]),np.array(p[1]),contour_b(m))),m) for m in BAT if m!=n for p in Q);(d<8 or vo[0]<2.5) and print('%-11s route %.0f voisin %.1f %s'%(n,d,*vo))
    K_=[tourne(rc(-HAUTS[q[0]][0],HAUTS[q[0]][0],-HAUTS[q[0]][1],HAUTS[q[0]][1]),q[1],q[2],q[3]) for q in OBJ];st=[rc(MA[0]-1,MA[1]+1,a-1.2,b+1.2) for a,b in VOL]+[rc(17,22,-18,34)]
    for i,q in enumerate(OBJ):
        A,B=np.array([[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,5)] for a,b in zip(K_[i],K_[i][1:]+K_[i][:1])]).reshape(-1,2).T
        x=[n for n in BAT if dpoly(A,B,contour_b(n)).min()<.3]+['ruelle' for r in RU if dpoly(A,B,r).min()<.8]+['marches' for r in st if dpoly(A,B,r).min()<0]+[OBJ[j][0] for j in range(len(OBJ)) if j!=i and dpoly(A,B,K_[j]).min()<.4]+(['porte'] if min(math.hypot(q[1]-a,q[2]-b) for a,b in PO)<1.9 else []);x and print('  A REVOIR',q[0],round(q[1],1),round(q[2],1),x)
    ba=np.zeros(U.shape,bool)
    for n in BAT: ba|=dpoly(U,V,contour_b(n))<0
    ob=np.zeros(U.shape,bool)
    for k in K_: ob|=dpoly(U,V,k)<.3
    so=De&~ba;print(len(BAT),'batiments,',len(OBJ),'objets a la main,',len(ARBRES),'arbres ; sol libre hors batiments : %.0f %%'%(100*(so&~ob).sum()/so.sum()),'; batiments %.0f %% du lieu'%(100*(ba&De).sum()/De.sum()))
    k=4;p=lambda q:((q[0]+80)*k,(80-q[1])*k);im=Image.new('RGB',(170*k,160*k),(120,150,92));d=ImageDraw.Draw(im);T=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11);col=np.stack([150+h*8,170+h*5,120+h*8],-1).clip(0,255);im.paste(Image.fromarray(np.kron(col[20:180][::-1][:,20:190],np.ones((k,k,1))).astype('u1')),(0,0))
    d.polygon([p(q) for q in PLACE],fill=(222,208,180))
    for P in R_: d.line([p(q) for q in P],fill=(70,70,80),width=26)
    for kk in range(3): d.line([p((u,float(ligne(kk,u)))) for u in np.arange(-56,72,1.)],fill=(120,60,40),width=3)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill={'M':(236,170,110),'S':(230,200,120),'G':(170,170,180),'T':(220,120,110),'H':(245,240,230),'O':(200,220,170)}[BAT[m]['g']],outline=(40,30,20));d.text(p((BAT[m]['u'],BAT[m]['v'])),m,fill=(20,20,20),font=T,anchor='mm')
    for r in RU: d.polygon([p(q) for q in r],fill=(250,240,210),outline=(90,80,60))
    for i,(a,b) in enumerate(VOL): [d.polygon([p(q) for q in rc(*c,a,b)],fill=(252,248,236),outline=(90,80,60)) for c in VOLU[i]]
    for f,q,x,w,y0,y1 in PASS: d.polygon([p(F(f,q,x+a,c)) for a,c in((-w/2,y0),(w/2,y0),(w/2,y1),(-w/2,y1))],outline=(200,40,30))
    d.line([p((FUN['u'],FUN['v0'])),p((FUN['u'],FUN['v1']))],fill=(60,60,70),width=8);d.line([p(q) for q in NORD],fill=(120,60,40),width=4);[d.line([p(m[:2]),p(m[2:4])],fill=(110,80,60),width=3) for m in MURETS];[d.polygon([p(q) for q in K],fill=(40,90,200)) for K in K_];[d.ellipse([p((u-2,v+2)),p((u+2,v-2))],outline=(30,100,40),width=2) for u,v in ARBRES]
    im.save(D+'plan.png')
