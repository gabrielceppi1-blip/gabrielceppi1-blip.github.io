"""Ce qui se calcule : hauteur des tours, arbres, rochers, abris, tyroliennes, tireurs, butin, robots."""
from plan import *
for b in BAT:
    if b['lieu'] in('TOURS','EAU-QUI-DORT',"L'ANTENNE") and not b['mer']: b['z']=round(float(np.median(lire(z,np.array(b['poly'].exterior.coords)))),2)
    if b['n']=='loge_ile': b['z']=round(float(lire(z,[(b['x'],b['y'])])[0]),2)
r27=np.random.default_rng(2)
tout=unary_union([b['poly'] for b in BAT]).buffer(2.5);voie=unary_union([LineString(v['P']).buffer(v['l']/2+1.8) for v in VOIES]+[LineString(RP[i:i+2]).buffer(4.5) for i in range(len(RP)-1) if not TUN[i]]+[LineString(riv).buffer(8)]+LAC)
plats=unary_union([p.buffer(1) for p,h,t in PLATS if h is not None]);bloque=masque(tout)|masque(voie)|~masque(cote.buffer(-9))
pg=np.gradient(z);pen=np.degrees(np.arctan(np.hypot(pg[0],pg[1])))
CLAIR=[(c[1],c[2]) for c in COLLINES if c[0] not in('Butte Barbue','Motte-Verte')]
def libre(x,y,p=52):
    if any((x-a)**2+(y-b)**2<24**2 for a,b in CLAIR): return False
    j,i=int(round(y))-Y0,int(round(x))-X0;return not bloque[j,i] and pen[j,i]<p
neige=lambda x,y:1/(1+np.exp(-(np.minimum((x-186)*.8,y-232)+9*np.sin(x/23)+8*np.sin(y/17))/11))
ARBRES=[]
for (n,pts,k) in BOIS:
    P=Polygon(spline(pts,True,4));a,b,c,d_=P.bounds;pas=6.6/math.sqrt(k)
    for x in np.arange(a,c,pas):
        for y in np.arange(b,d_,pas):
            u,v=x+r27.uniform(-.42,.42)*pas,y+r27.uniform(-.42,.42)*pas
            if P.contains(Point(u,v)) and libre(u,v): ARBRES.append((round(u,1),round(v,1),'sapin' if neige(u,v)>.4 or r27.random()<(.55 if v>300 else .2) else 'feuillu',round(r27.uniform(.8,1.25),2)))
for _ in range(1500):
    u,v=r27.uniform(-590,590),r27.uniform(-520,560)
    if cote.contains(Point(u,v)) and libre(u,v,35) and not plats.contains(Point(u,v)): ARBRES.append((round(u,1),round(v,1),'sapin' if neige(u,v)>.4 else 'feuillu',round(r27.uniform(.7,1.2),2)))
# arbres dans les quartiers, entre les maisons
for q in Q:
    k={'residentiel':46,'ville':22,'village':10,'manoir':30,'lac':16,'chateau':16,'buildings':18,'gare':10,'neige':24,'stade':26}.get(q['g'],8);c=0
    for _ in range(900):
        if c>=k: break
        u,v=q['c'][0]+r27.uniform(-1,1)*q['r'][0],q['c'][1]+r27.uniform(-1,1)*q['r'][1]
        if libre(u,v): ARBRES.append((round(u,1),round(v,1),'sapin' if q['g']=='neige' else 'feuillu',.7));c+=1
# haies et alignements le long des routes de campagne : abris tous les 30 a 40 m quand rien d'autre n'est pres
TA=np.array([(a[0],a[1]) for a in ARBRES]);ABRIS=[];batu=unary_union([b['poly'] for b in BAT if b['n'] not in SOLS])
genres=['rocher','muret','voiture','bottes','rondins','conteneur']
for v in VOIES:
    P=v['P']
    for i in range(6,len(P)-6,15):
        p=P[i]
        if v['pont'][i]: continue
        if batu.distance(Point(*p))<14 or any(np.hypot(a[0]-p[0],a[1]-p[1])<16 for a in ABRIS): continue
        t=P[i+1]-P[i-1];t/=np.hypot(*t);nrm=np.array([-t[1],t[0]])
        for s_ in ((1,-1) if i%2 else (-1,1)):
            u=p+nrm*s_*(v['l']/2+r27.uniform(4.5,8))
            if libre(*u,40): ABRIS.append((round(float(u[0]),1),round(float(u[1]),1),genres[int(r27.integers(0,4))] if v['g']!='chemin' else genres[int(r27.choice([0,1,3,4]))],round(math.degrees(math.atan2(t[1],t[0])))));break
# les trous restants, au milieu des champs : rocher ou muret a moins de 26 m
xs=np.arange(-580,580,26)
for x in xs:
    for y in np.arange(-510,550,26):
        if not cote.buffer(-14).contains(Point(x,y)): continue
        u,v=x+r27.uniform(-6,6),y+r27.uniform(-6,6)
        if not libre(u,v,38): continue
        pr=np.hypot(TA[:,0]-u,TA[:,1]-v).min();pa=min((math.hypot(a[0]-u,a[1]-v) for a in ABRIS),default=99)
        if min(pr*1.3,pa,batu.distance(Point(u,v)))>17: ABRIS.append((round(u,1),round(v,1),genres[int(r27.choice([0,0,1,4]))],int(r27.integers(0,180))))
def h(x,y): return round(float(lire(z,[(x,y)])[0]),1)
def toit(n,l): b=[b for b in BAT if b['n']==n and b['lieu']==l][0];return b['x'],b['y'],round(b['z']+b['h'],1)
A1,V1,B1=[toit(k,'VERTIGE') for k in('immeuble_arcades','immeuble_vollaire','immeuble_belvedere')]
TYRO=[dict(n="Montée de l'Aiguille",de=[452,408,h(452,408)+7],a=[478,456,h(478,456)+4],sens='monte'),
dict(n='Montée du Piton',de=[176,-304,h(176,-304)+7],a=[206,-256,h(206,-256)+4],sens='monte'),
dict(n='Saut du Piton',de=[204,-246,h(204,-246)+4],a=[100,-206,h(100,-206)+3],sens='descend'),
dict(n='Belvédère > Vollaire',de=list(B1),a=list(V1),sens='descend'),dict(n='Vollaire > Arcades',de=list(V1),a=list(A1),sens='descend'),
dict(n='Descente du Guet',de=[-338,30,h(-338,30)+4],a=[-374,-50,h(-374,-50)+3],sens='descend'),
dict(n='Descente des Buses',de=[-306,256,h(-306,256)+4],a=[-196,284,h(-196,284)+3],sens='descend'),
dict(n='Plongeon du Barrage',de=[262,284,h(262,284)+4],a=[292,200,h(292,200)+3],sens='descend')]
for t in TYRO: t['long']=round(math.dist(t['de'],t['a']));t['pente_deg']=round(math.degrees(math.atan2(t['a'][2]-t['de'][2],math.dist(t['de'][:2],t['a'][:2]))))
SNIPE=[dict(n=c[0],x=c[1],y=c[2],z=h(c[1],c[2])) for c in COLLINES if c[0] not in('Butte Barbue','Motte-Verte')]
d_=[b for b in BAT if b['n']=='chateau_ouest'][0];cx,cy=d_['poly'].centroid.coords[0];SNIPE+=[dict(n='Donjon',x=round(cx),y=round(cy),z=round(d_['z']+20)),dict(n='Toit du Belvédère',x=B1[0],y=B1[1],z=B1[2])]
p_=[b for b in BAT if b['n']=='phare_pet'][0];SNIPE.append(dict(n='Le Phare',x=p_['x'],y=p_['y'],z=p_['z']+19))
