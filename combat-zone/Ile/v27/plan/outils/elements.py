"""Ce qui se calcule : hauteur des tours, arbres, rochers, abris, tyroliennes, tireurs, butin, robots."""
from plan import *
r27=np.random.default_rng(2)
tout=unary_union([b['poly'] for b in BAT]).buffer(2.5);voie=unary_union([LineString(v['P']).buffer(v['l']/2+1.8) for v in VOIES]+[LineString(RP[i:i+2]).buffer(4.5) for i in range(len(RP)-1) if not TUN[i]]+[LineString(riv).buffer(8)]+LAC)
bloque=masque(tout)|masque(voie)|~masque(cote.buffer(-7))
pg=np.gradient(z);pen=np.degrees(np.arctan(np.hypot(pg[0],pg[1])))
CLAIR=[(c[1],c[2]) for c in COLLINES]+[(14,184),(-368,-52)]
def libre(x,y,p=52):
    e=min((x-a)**2+(y-b)**2 for a,b in CLAIR)
    if e<20**2 or e<46**2 and (int(x*7)*31+int(y*7)*17)%10<7: return False
    j,i=int(round(y))-Y0,int(round(x))-X0;return 0<=j<H_ and 0<=i<W and not bloque[j,i] and pen[j,i]<p
zlisse=gf(z,6);nb=bru(18)
NEI=1/(1+np.exp(-(np.minimum((zlisse-45+nb*3.2)/2.2,(gx*.75+gy-300+nb*14)/14))))
def neige(x,y):
    if np.ndim(x)==0: return float(NEI[min(max(int(round(y))-Y0,0),H_-1),min(max(int(round(x))-X0,0),W-1)])
    return map_coordinates(NEI,[np.clip(np.asarray(y)-Y0,0,H_-1),np.clip(np.asarray(x)-X0,0,W-1)],order=1)
nf=bru(22)*.75+bru(9)*.45;DENS=np.zeros(z.shape)
for (x,y,a,b,t,k) in BOIS:
    c,s_=math.cos(math.radians(t)),math.sin(math.radians(t));u,v=gx-x,gy-y;r=np.sqrt(((u*c+v*s_)/a)**2+((-u*s_+v*c)/b)**2);DENS=np.maximum(DENS,k*np.clip((1.12-r+.30*nf)*3.2,0,1))
ARBRES=[];pas=6.2
def essence(u,v): return 'sapin' if neige(u,v)>.4 or r27.random()<.12+.6*np.clip((z[int(round(v))-Y0,int(round(u))-X0]-22)/22,0,1) else 'feuillu'
for x in np.arange(X0+20,X1-20,pas):
    for y in np.arange(Y0+20,Y1-20,pas):
        u,v=x+r27.uniform(-.45,.45)*pas,y+r27.uniform(-.45,.45)*pas;j,i=int(round(v))-Y0,int(round(u))-X0
        if terre[j,i] and r27.random()<DENS[j,i]*.95+.012*(nf[j,i]>-.2) and libre(u,v): ARBRES.append((round(u,1),round(v,1),essence(u,v),round(r27.uniform(.78,1.25),2)))
for q in Q:
    k={'residentiel':60,'ville':26,'village':16,'manoir':30,'lac':22,'chateau':10,'buildings':26,'gare':10,'neige':22,'stade':24}.get(q['g'],8);c=0;B=[b['poly'].centroid for b in BAT if b['lieu']==q['id']]
    for _ in range(1500):
        if c>=k: break
        p=B[int(r27.integers(0,len(B)))];u,v=p.x+r27.normal(0,20),p.y+r27.normal(0,20)
        if libre(u,v): ARBRES.append((round(u,1),round(v,1),'sapin' if neige(u,v)>.4 else 'feuillu',.7));c+=1
# bosquets poses la ou une vue rasante filait trop loin (bosquets.json, calcule par controle.py)
import os
for (x,y) in (json.load(open(D+'outils/bosquets.json')) if os.path.exists(D+'outils/bosquets.json') else []):
    for _ in range(26):
        a_=r27.uniform(0,6.28);d_=abs(r27.normal(0,7.5));u,v=x+d_*math.cos(a_),y+d_*math.sin(a_)
        if libre(u,v): ARBRES.append((round(u,1),round(v,1),essence(u,v),round(r27.uniform(.8,1.2),2)))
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
xs=np.arange(-740,750,26)
for x in xs:
    for y in np.arange(-620,630,26):
        if not cote.buffer(-14).contains(Point(x,y)): continue
        u,v=x+r27.uniform(-6,6),y+r27.uniform(-6,6)
        if not libre(u,v,38): continue
        pr=np.hypot(TA[:,0]-u,TA[:,1]-v).min();pa=min((math.hypot(a[0]-u,a[1]-v) for a in ABRIS),default=99)
        if min(pr*1.3,pa,batu.distance(Point(u,v)))>17: ABRIS.append((round(u,1),round(v,1),genres[int(r27.choice([0,0,1,4]))],int(r27.integers(0,180))))
def h(x,y): return round(float(lire(z,[(x,y)])[0]),1)
def toit(n,l): b=[b for b in BAT if b['n']==n and b['lieu']==l][0];return b['x'],b['y'],round(b['z']+b['h'],1)
A1,V1,B1=[toit(k,'VERTIGE') for k in('immeuble_arcades','immeuble_vollaire','immeuble_belvedere')]
CO={c[0]:(c[1],c[2]) for c in COLLINES}
def ty(n,p,q,sens,hp=4,hq=3): return dict(n=n,de=[round(p[0]),round(p[1]),round(h(*p)+hp,1)],a=[round(q[0]),round(q[1]),round(h(*q)+hq,1)],sens=sens)
ch,pi,ai,br=CO['La Chaîne'],CO['LE PITON'],CO["L'AIGUILLE"],CO['Butte Rousse']
TYRO=[ty("Montée de l'Aiguille",(330,452),(ai[0]-8,ai[1]-6),'monte',7,4),ty('Montée du Piton',(-66,-68),(pi[0]-5,pi[1]+3),'monte',7,4),ty('Saut du Piton',(pi[0]+4,pi[1]+5),(30,-46),'descend'),
dict(n='Belvédère > Vollaire',de=list(B1),a=list(V1),sens='descend'),dict(n='Vollaire > Arcades',de=list(V1),a=list(A1),sens='descend'),
ty('Descente de la Plage',(-10,190),(-58,196),'descend') if 0 else ty('Saut du Cap',(-600,40),(-548,-34),'descend'),
ty('Plongeon du Barrage',(214,298),(196,196),'descend'),ty('Descente Rousse',(br[0]-4,br[1]+4),(-404,330),'descend')]
for t in TYRO: t['long']=round(math.dist(t['de'],t['a']));t['pente_deg']=round(math.degrees(math.atan2(t['a'][2]-t['de'][2],math.dist(t['de'][:2],t['a'][:2]))))
SNIPE=[dict(n=c[0],x=round(c[1]),y=round(c[2]),z=h(c[1],c[2])) for c in COLLINES if c[0] not in('Dune aux Goélands',)]
SNIPE.append(dict(n='Crête du Creux',x=14,y=184,z=h(14,184)));SNIPE.append(dict(n='Crête Ouest',x=-368,y=-52,z=h(-368,-52)))
d_=[b for b in BAT if b['n']=='chateau_ouest'][0];cx,cy=d_['poly'].centroid.coords[0];SNIPE+=[dict(n='Donjon',x=round(cx),y=round(cy),z=round(d_['z']+20)),dict(n='Toit du Belvédère',x=B1[0],y=B1[1],z=B1[2])]
p_=[b for b in BAT if b['n']=='phare_pet'][0];PHARE=dict(n='Le Phare',x=p_['x'],y=p_['y'],z=p_['z']+19)
