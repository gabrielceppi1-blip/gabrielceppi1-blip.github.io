from controle import *
import vues as VU
from vues import ob,tr,ab,occ,V,P_,ax
from elements import ARBRES,ABRIS,TYRO,SNIPE,neige,h
mer=np.array([any(not terre[min(max(int(round(y+t*d*math.sin(a)))-Y0,0),H_-1),min(max(int(round(x+t*d*math.cos(a)))-X0,0),W-1)] for t in np.linspace(.1,.9,24)) for d,x,y,a in ax])
R['vues']=dict(points=len(P_),mediane_par_direction=float(np.median(V)),p90=float(np.percentile(V,90)),pct_directions_plus_300m=round(float((V>300).mean()*100),1),pct_points_avec_une_vue_plus_400m=round(float((V.max(1)>400).mean()*100),1),part_des_longues_vues_par_dessus_la_mer=round(float(mer.mean()*100)),pires_a_terre=[(int(d),x,y,round(math.degrees(a))) for (d,x,y,a),m in sorted(zip(ax,mer),reverse=True) if not m][:6])
R['vues_sniper']={}
ECH={}
for q in Q:
    u=unary_union([b['poly'] for b in BAT if b['lieu']==q['id']]).convex_hull.buffer(4);r=np.random.default_rng(3);L=[]
    while len(L)<70:
        x,y=r.uniform(u.bounds[0],u.bounds[2]),r.uniform(u.bounds[1],u.bounds[3]);i,j=int(round(x))-X0,int(round(y))-Y0
        if u.contains(Point(x,y)) and 0<=j<H_ and terre[j,i] and not occ[j,i] and not tr[j,i]: L.append((x,y,z[j,i]+1.3))
    ECH[q['id']]=L
def voit(e,c,lib):
    n=max(int(math.dist(e[:2],c[:2])/2),2);t=np.linspace(0,1,n)[1:-1];i=np.round(e[0]+(c[0]-e[0])*t).astype(int)-X0;j=np.round(e[1]+(c[1]-e[1])*t).astype(int)-Y0
    zz_=e[2]+(c[2]-e[2])*t;k=(t*n*2>lib)&((1-t)*n*2>3);return not (ob[j,i][k]>zz_[k]).any()
for s in SNIPE:
    dur=s['n'] in('Donjon','Toit du Belvédère','Le Phare')
    if dur: yeux=[(s['x'],s['y'],s['z']+1.7)]
    else: yeux=[(s['x']+d_*math.cos(a_),s['y']+d_*math.sin(a_),float(lire(z,[(s['x']+d_*math.cos(a_),s['y']+d_*math.sin(a_))])[0])+1.2) for d_ in(5,12) for a_ in np.arange(0,6.28,.785)]
    vus={}
    for q,L in ECH.items():
        D_=math.dist((s['x'],s['y']),C_[q])
        if D_>430: continue
        f_=np.mean([any(voit(e,c,26 if dur else 0) for e in yeux) for c in L])
        if f_>=.15: vus[q]=f"{round(f_*100)} % a {round(D_)} m"
    R['vues_sniper'][s['n']]=dict(voit=vus)
co=tr|ab|occ;dc=edt(~co);r_=sec&(pen<40)&masque(cote.buffer(-15));R['distance_a_un_abri']=dict(mediane=round(float(np.median(dc[r_])),1),p95=round(float(np.percentile(dc[r_],95)),1),max=round(float(dc[r_].max()),1),ou=[int(gx[r_][dc[r_].argmax()]),int(gy[r_][dc[r_].argmax()])])
# ---- croisements rail / route
PN=[];LRa=LineString(np.vstack([RP,RP[:1]]))
for v in VOIES:
    I=LineString(v['P']).intersection(LRa)
    for g in getattr(I,'geoms',[I]):
        if g.is_empty or g.geom_type!='Point': continue
        k=int(np.hypot(RP[:,0]-g.x,RP[:,1]-g.y).argmin());i=int(np.hypot(v['P'][:,0]-g.x,v['P'][:,1]-g.y).argmin());PN.append(dict(voie=v['n'],x=round(g.x,1),y=round(g.y,1),z_rail=round(float(RZ[k]),2),z_voie=round(float(v['z'][i]),2),genre='tunnel, la voie passe au-dessus' if TUN[k] else 'la voie passe sous le viaduc' if RZ[k]-v['z'][i]>3.2 else 'passage a niveau',ecart=round(abs(float(RZ[k]-v['z'][i])),2)))
R['passages']=PN
# ---- butin, robots
NIV={'buildings':('fort',5),'base':('fort',5),'port':('fort',5),'chateau':('fort',4),'fonderie':('moyen',4),'ville':('moyen',5),'stade':('moyen',4),'gare':('moyen',4),'village':('moyen',4),'neige':('moyen',4),'manoir':('moyen',3),'entrepots':('moyen',4),'residentiel':('doux',4),'fermes':('doux',3),'lac':('doux',1)}
GROS=('immeuble','stade_sud','stade_nord','hotel_de','gare_c','supermarche','hall_','usine','hangar','cargo','navire','chateau_logis','chateau_ouest','eglise','maison_man','caserne')
qs=[];rob=[]
for q in Q:
    B=[b for b in BAT if b['lieu']==q['id']];M=[b for b in B if b['n'] not in SOLS and b['h']>3.6 and not b['n'].startswith(('grue','cheminee','tuyaux','citerne','conteneur_ind','fontaine','guet','mitoyenne_f','porche','stade_e','stade_o','concasseur','silos','poste_radar','mirador','heliport','tente'))]
    cof=sum(4 if b['n'].startswith(GROS) else 2 for b in M);n=NIV[q['g']];u=unary_union([b['poly'] for b in B]);hull=u.convex_hull
    r=np.random.default_rng(len(rob)+1);pts=[]
    for _ in range(4000):
        if len(pts)>=n[1]: break
        x,y=r.uniform(hull.bounds[0],hull.bounds[2]),r.uniform(hull.bounds[1],hull.bounds[3]);i,j=int(round(x))-X0,int(round(y))-Y0
        if hull.buffer(6).contains(Point(x,y)) and u.distance(Point(x,y))<16 and terre[j,i] and sec[j,i] and not occ[j-2:j+3,i-2:i+3].any() and pen[j,i]<25 and all(math.dist(p[:2],(x,y))>16 for p in pts): pts.append([round(x,1),round(y,1),round(float(z[j,i]),1)])
    rob+=[dict(quartier=q['id'],x=p[0],y=p[1],z=p[2]) for p in pts]
    qs.append(dict(nom=q['id'],genre=q['g'],vie=q['vie'],couleurs=q['coul'],taille=q['t'],centre=[round(v,1) for v in C_[q['id']]]+[round(float(np.median([b['z'] for b in B])),1)],etendue=[round(v,1) for v in hull.bounds],contour=[[round(a,1),round(b_,1)] for a,b_ in hull.simplify(2).exterior.coords],butin=dict(niveau=n[0],coffres=cof,legendaires=3 if n[0]=='fort' else 2),batiments=[{k:b[k] for k in('n','x','y','z','tour','lieu')}|dict(etat='a_modeliser' if b['neuf'] else 'pret')|(dict(en_attendant=NEUF[b['n']][3]) if b['neuf'] else {}) for b in B]))
R['robots']=len(rob)
# la zone qui se referme suit l'ile : bord = la cote elargie de 45 m ; centres permis selon le rayon
bordP=grande.buffer(120).buffer(-75).simplify(6);cc=np.array([(x,y) for x in range(-600,640,60) for y in range(-540,600,60)]);ZT=[]
import shapely
cer=shapely.minimum_bounding_circle(cote);r0=float(shapely.minimum_bounding_radius(cote));c0=cer.centroid
for r_,part in ((520,.62),(360,.74),(230,.82),(130,.88),(60,.92),(25,.95)):
    ZT.append(dict(rayon=r_,part_de_terre_mini=part,centres=[[int(x),int(y)] for x,y in cc if grande.contains(Point(x,y)) and Point(x,y).buffer(r_,16).intersection(cote).area>part*math.pi*r_*r_]))
ZONE=dict(bord=[[round(a),round(b)] for a,b in bordP.exterior.coords],bord_ancien_jeu='bord 434 etait un carre : ici un contour',depart=dict(x=round(c0.x),y=round(c0.y),rayon=round(r0)+20),etapes=ZT)
R['zone']=[(e['rayon'],len(e['centres'])) for e in ZT]
cell=[box(x,y,x+10,y+10) for x in range(X0,X1,10) for y in range(Y0,Y1,10) if neige(x+5,y+5)>.5 and terre[min(y+5-Y0,H_-1),min(x+5-X0,W-1)]]
ng=max(getattr(unary_union(cell),'geoms',[unary_union(cell)]),key=lambda g:g.area).simplify(8)
ar=lambda P,Z=None,p=2:[[round(float(a[0]),1),round(float(a[1]),1)]+([round(float(Z[i]),2)] if Z is not None else []) for i,a in list(enumerate(P))[::p]]
hz=np.clip((z+16)/(150+16)*65535,0,65535).astype('<u2');hz.tofile(D+'hauteur27.bin')
J=dict(nom='MONTAMBRE 2',repere="metres ; x = est, y = nord, z = hauteur, tour en degres sens inverse des aiguilles vu d'en haut, comme placements.json. three.js : X=x, Y=z, Z=-y",
taille=dict(surface_m2=round(cote.area),rapport_a_montambre=round(cote.area/868**2,3),boite=[round(v) for v in cote.bounds],montambre_m2=868**2),
relief=dict(fichier='hauteur27.bin',format='u16 petit-boutiste, ligne 0 = sud (y = y0), 1 point par metre',largeur=W,hauteur=H_,x0=X0,y0=Y0,bas=-16,haut=150,grille_20m=[[round(float(v),1) for v in l] for l in z[::20,::20]],collines=[dict(nom=c[0],x=c[1],y=c[2],z=h(c[1],c[2]),genre=c[7]) for c in COLLINES]),
cote=ar(grande.exterior.coords),ilots=[dict(nom=n,contour=ar(P.exterior.coords)) for (n,_),P in zip(ILOTS,ILOT)],zone=ZONE,cretes=[dict(nom=n,pts=[list(p) for p in L]) for n,L in CRETES],falaises=[list(f) for f in FALAISES],eau=dict(mer=0,riviere=ar(riv,rz,3),lacs=[dict(nom=l['n'],niveau=l['z'],gele=bool(l.get('gel')),contour=ar(P.exterior.coords)) for l,P in zip(LACS,LAC)],ile=ar(ILE.exterior.coords)),neige=ar(ng.exterior.coords,None,1),
bois=[dict(zip(('x','y','rx','ry','tour','densite'),b)) for b in BOIS],
routes=[dict(nom=v['n'],genre=v['g'],largeur=v['l'],pts=ar(v['P'],v['z']),ponts=[[ar(v['P'][[i,j]],v['z'][[i,j]],1)] for i,j in troncons(v['pont'],v['P'])]) for v in VOIES],
rail=dict(longueur=len(RP)*2,pts=ar(RP,RZ,1),gares=[dict(nom=n,x=x,y=y) for n,x,y in GARES],tunnels=[ar(RP[i:j+1],RZ[i:j+1],4) for i,j in troncons(TUN,RP)],ponts=[ar(RP[i:j+1],RZ[i:j+1],4) for i,j in troncons(PR,RP)],croisements=PN),
quartiers=qs,petits_lieux=[dict(nom=q['id'],batiments=[{k:b[k] for k in('n','x','y','z','tour')} for b in BAT if b['lieu']==q['id']]) for q in LIEUX],
modeles_a_faire={n:dict(boite=v[0],hauteur=v[1],quoi=v[2],en_attendant=v[3],combien=sum(b['n']==n for b in BAT)) for n,v in NEUF.items() if any(b['n']==n for b in BAT)},
tyroliennes=TYRO,snipers=[s|R['vues_sniper'][s['n']] for s in SNIPE],grues=[{k:b[k] for k in('n','x','y','z','tour','lieu')} for b in BAT if b['n'].startswith('grue')],tours=[{k:b[k] for k in('n','x','y','z','tour')} for b in BAT if b['n'].startswith(('guet','belvedere_b','mirador','controle'))],
robots=rob,abris=ABRIS,arbres=ARBRES,champs=json.load(open(D+'outils/champs.json')) if __import__('os').path.exists(D+'outils/champs.json') else [])
f=lambda o:o.item() if hasattr(o,'item') else str(o)
json.dump(J,open(D+'plan27.json','w'),ensure_ascii=False,default=f,separators=(',',':'));json.dump(R,open(D+'controle27.json','w'),ensure_ascii=False,default=f,indent=1)
print(json.dumps({k:R[k] for k in('vues','vues_sniper','distance_a_un_abri','robots','poches')},ensure_ascii=False,default=f)[:3300]);print([(p['voie'],p['genre'][:8],p['ecart']) for p in PN])
print([(q['nom'],q['butin']['coffres'],len(q['batiments'])) for q in qs],sum(q['butin']['coffres'] for q in qs));print({n:v['combien'] for n,v in J['modeles_a_faire'].items()},len(BAT))
