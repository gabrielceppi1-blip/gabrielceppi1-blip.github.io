"""range_lieux.py : le rangement des lieux (joueur, 28 dec., 13 h 10 : « tu surcharges trop le terrain, ca fait trop brouillon »). Appele par chaque pose.py juste apres la lecture de ses objets : ote les objets semes pour couper la vue, garde peu d'objets, repose le reste en lignes.
REGLES[lieu] = ote : modeles retires (expression) ; max : combien on en garde, bien espaces ; si : condition de garde (n,u,v,z,a,PB) ; plus : objets ranges a la main (n,u,v,z,a) ; clot : condition de garde de la cloture ; r : demi-cotes des objets de plus."""
import re,math
R0={'vt_bus':(6.1,1.4),'vt_camion':(2.8,1.3),'vt_abribus':(2.8,1.),'pr_remorque':(6.2,1.4),'pr_tracteur':(5.7,1.4),'pr_cabane':(6.7,1.6),'pr_bateau':(5.3,1.8),'pr_filets':(3.1,.6),'tf_conteneur':(3.1,1.3),'gm_banc':(1.,.4)}
def demi(n): return next((v for k,v in R0.items() if n.startswith(k)),(1.,1.))
def dans(q,u,v,m=0.):
    l,w=demi(q[0]);a=math.radians(q[4]);x,y=u-q[1],v-q[2];return abs(x*math.cos(a)+y*math.sin(a))<l+m and abs(-x*math.sin(a)+y*math.cos(a))<w+m
def espace(L,k):
    """k of them, as far from each other as can be; the first is the first of the list"""
    if len(L)<=k: return L
    K=[L[0]]
    while len(K)<k: K.append(max((q for q in L if q not in K),key=lambda q:min(math.hypot(q[1]-p[1],q[2]-p[2]) for p in K)))
    return K
def port_plus():
    P=[]
    for i in range(8): P.append((('pr_remorque','pr_remorque2')[i%2],-50+5.2*i,9.,None,90))       # le parking des camions : huit remorques cote a cote
    for i in range(3): P.append((('pr_tracteur','pr_tracteur2')[i%2],-6+5.2*i,9.,None,-90))
    for i in range(5): P.append(('pr_cabane',-34+16.*i,31.,None,0))                                 # le village des pecheurs : deux rangs de cabanes, une allee au milieu
    for i in range(4): P.append(('pr_cabane',-34+16.*i,47.,None,180))
    P+=[('pr_filets',-45.5,31.,None,90),('pr_filets',-45.5,47.,None,90),('pr_bateau',55.,-50.,None,90),('pr_bateau2',55.,-36.,None,90)]   # deux bateaux en reparation, a cote de la cale
    return P
PORT_ON=[(-45,-51),(-17,-51),(8,-50),(-31,-33),(-3,-33),(19.5,-32),(-44,-15),(9,-14.5),(-89,-62)]
def port_si(n,u,v,z,a,PB):
    if n.startswith('tf_conteneur'): return v<-70 or any(abs(u-x)<10.5 and abs(v-y)<8 for x,y in PORT_ON) or v<-90
    if n.startswith('tf_escalier'): return v<-70 or any(abs(u-x)<13 and abs(v-y)<9 for x,y in PORT_ON)
    return True
VT=r'vt_(haie|mur|rideau|affiche|totem|claustra|chantier|travaux|bac\b|haut|poubelles)|tf_|bf_|auto2_'
FOUILLIS=('tf_','bf_','auto2_')
def nettoie_map(C,garde=()):
    """toute la map : les 12 000 caisses, epaves, tas et bouts de chantier semes entre les lieux s'en vont ; restent la nature, les routes et ce que chaque lieu pose lui-meme."""
    n0=n1=0
    for n in list(C['inst']):
        if not n.startswith(FOUILLIS): continue
        L=C['inst'][n];K=[q for q in L if any(math.hypot(q[0]-x,q[1]-y)<r for x,y,r in garde)];n0+=len(L);n1+=len(K)
        if K: C['inst'][n]=K
        else: del C['inst'][n]
    print('MAP NETTOYEE',n0,'objets semes ->',n1);return C
def contour_pres(n,u,v,z,a,PB):
    """la cloture du chantier : seulement les longues lignes d'un seul tenant (16 panneaux au moins), pas les bouts ni les couloirs"""
    c=contour_pres
    if getattr(c,'fait',None) is not c.L:
        c.fait=c.L;c.bon=set();P=[(i,q) for i,q in enumerate(c.L) if q[0].startswith('bf_palis')];vu=set()
        for i,q in P:
            if i in vu: continue
            F=[(i,q)];vu.add(i);k=0
            while k<len(F):
                for j,w in P:
                    if j not in vu and math.hypot(w[1]-F[k][1][1],w[2]-F[k][1][2])<3.3 and abs((w[4]-F[k][1][4]+90)%180-90)<24: vu.add(j);F.append((j,w))
                k+=1
            if len(F)>=16: c.bon|={(w[0],w[1],w[2]) for _,w in F}
    return (n,u,v) in c.bon
def trie_temoin(L):
    """les entrepots : la cour de conteneurs reste, le petit bazar est divise par trois"""
    M={'tf_caisse_g':12,'tf_planches':8,'tf_sacs':8,'tf_bloc':8,'tf_muret':6,'tf_caisse_p':8,'tf_bidons_bleus':6,'tf_bidons_uses':5,'tf_palette':6,'tf_bobine':3,'tf_mur_':0,'tf_benne':3}
    n0=len(L);L=list(L)
    for m,k in M.items():
        Q=[q for q in L if q[0].startswith(m) and q[0]!='tf_muret_x'];K=espace(Q,k) if k else [];L=[q for q in L if q not in Q or q in K]
    print('RANGE temoin',n0,'->',len(L));return L
def le_long(rue,d,cote,ecart):
    """place garee le long d'une rue : d = metres depuis son debut, cote = +1 gauche, -1 droite, ecart = metres depuis l'axe. Rend u,v,angle de la rue."""
    P=rue[0]
    for (x,y),(X,Y) in zip(P,P[1:]):
        l=math.hypot(X-x,Y-y)
        if d<=l or (X,Y)==tuple(P[-1]): t=d/l;c,s_=(X-x)/l,(Y-y)/l;return x+(X-x)*t-s_*cote*ecart,y+(Y-y)*t+c*cote*ecart,math.degrees(math.atan2(s_,c))
        d-=l
def ville_plus(PB):
    """les vehicules de la ville : gares le long du trottoir, dans le sens de la rue ; un bus a chaque arret. JAMAIS en travers (joueur, 28 dec., 13 h 50 : « des bus en travers sur la route tout le temps, c'est abominable »)"""
    R=PB.RUES;O=[]
    for n,i,d,c in(('vt_bus',0,34.,-1),('vt_bus2',0,166.,-1),('vt_camionnette',0,8.,-1),('vt_camionnette2',2,50.,-1),('vt_camionnette',3,22.,1),('vt_camionnette2',5,20.,-1)):
        w=R[i][1];u,v,a=le_long(R[i],d,c,w-1.32);O.append((n,round(u,2),round(v,2),None,round(a,1)))
    for i,d,c in((0,34.,-1),(0,166.,-1)): u,v,a=le_long(R[i],d,c,R[i][1]+1.5);O.append(('vt_abribus',round(u,2),round(v,2),None,round(a+(0 if c<0 else 180),1)))
    O.append(('vt_camion_glace',-30.,-10.5,None,-5.));return O
def ville_si(n,u,v,z,a,PB): return not n.startswith(('vt_bus','vt_camionnette','vt_camion_glace','vt_abribus')) or n.startswith('vt_camionnette') and 64<u<98 and -76<v<-50
BLOCS_BR=((-33,-18,12,12),(100,-76,12,12),(-63,-28,12,8),(73,-67,9,8))
def braise_si(n,u,v,z,a,PB):
    if n.startswith(('tf_conteneur','br_camion')): return any(abs(u-x)<l and abs(v-y)<w for x,y,l,w in BLOCS_BR)
    if n.startswith('br_tubes'): return -20<u<50 and -30<v<-8 or 40<u<52 and -75<v<-60
    return True
REGLES={'fort':dict(ote=r'fs_(pan|mur_haut|coin|tas|blocs|herbes)|tf_(caisse_p|bidons|palette|bobine)|bf_',max={'tf_caisse_g':3,'tf_sacs':4,'fs_tente':3}),
'braise':dict(ote=r'br_(tuyaux_bas|tuyaux_passe)',si=braise_si,max={'sapin_':30}),
'beton':dict(clot=contour_pres,max={'bf_parpaings':7,'bf_briques':5,'bf_gros_sacs':4,'bf_buse$':4,'bf_etabli':3,'bf_dalles':4,'bf_gravats':2,'bf_ferraille':2,'bf_banche':2,'tf_caisse_g':3,'tf_planches':3,'bf_treillis':2,'bf_betonniere':2,'bf_benne_beton':2,'bf_tas_sable':2,'bf_tubes_gris':2,'tf_sacs':1,'tf_benne':2,'tf_caisse_p':0,'tf_palette':1,'tf_bobine':1,'bf_buses_pile':2}),
'stade':dict(ote=r'cf_(rideau|fresque|pub|mur|mobile|rouleaux|caisses|terre|barrieres|tv)|vt_(haie|bac\b|mur|rideau)',max={'cf_car':4,'cf_semi':1}),
'centrale':dict(ote=r'ht_(haie|bosquet|mur|barrage|chantier|remorque)|tf_',max={'ht_bois':3,'ht_camion':2}),
'gare':dict(ote=r'gm_(ecran|pub|traverses)|vt_(haie|mur|rideau|affiche|totem|bac\b|haut|poubelles|colonne|kiosque|bus)|tf_|bf_',max={'gm_banc':14,'gm_bagages':5,'gm_kiosque':3,'gm_salle':3,'gm_(couvert|plat|citerne|tomb)':8,'vt_terrasse':2}),
'vertige':dict(ote=VT,si=ville_si,plus=ville_plus,max={'vt_camionnette':4,'vt_kiosque':3,'vt_colonne':5,'vt_etals':4}),
'port':dict(ote=r'pr_(remorque|tracteur|cabane|bateau|mur|filets)',si=port_si,plus=port_plus())}
def fais(lieu,B,aj,PB=None):
    r=REGLES.get(lieu)
    if not r: return B,aj
    n0=len(B['garde'])+len(aj)+len(B['cloture']);ot0=[list(q) for q in B['garde']]+[list(q) for q in B['cloture']];G=[list(q) for q in B['garde'] if not(r.get('ote') and re.match(r['ote'],q[0]))];si=r.get('si')
    if si: G=[q for q in G if si(*q,PB)]
    for m,k in (r.get('max') or {}).items():
        L=[q for q in G if re.match(m,q[0])];K=espace(L,k);G=[q for q in G if q not in L or q in K]
    pl=r.get('plus') or [];P=[list(q) for q in (pl(PB) if callable(pl) else pl)];G=[q for q in G if not any(dans(p,q[1],q[2],.9) for p in P)]
    B['garde']=G+P;c=r.get('clot');contour_pres.L=B['cloture'];B['cloture']=[q for q in B['cloture'] if c is None or c and c(*q,PB)]
    if P:                                                                       # plus de point de bot dans un objet neuf
        bon=[i for i,q in enumerate(B['points']) if not any(p[3] is None and dans(p,q[0],q[1],.45) for p in P)];re_={i:k for k,i in enumerate(bon)}
        B['points']=[B['points'][i] for i in bon];B['liens']=[[re_[a],re_[b]] for a,b in B['liens'] if a in re_ and b in re_]
    # des liens neufs entre voisins la ou un objet est parti, jamais a travers ce qui reste
    ot=[q for q in ot0 if q not in G];pts=B['points'];case={}
    for i,q in enumerate(pts): case.setdefault((int(q[0]//4),int(q[1]//4)),[]).append(i)
    deja={tuple(sorted(l)) for l in B['liens']};neuf=0;plein=[q for q in B['garde'] if demi(q[0])!=(1.,1.) or q[0].startswith(('gm_','tf_','br_','bf_','cf_','ht_','fs_'))]
    for (cx,cy),I in list(case.items()):
        pres=[q for q in ot if abs(q[1]-cx*4-2)<11 and abs(q[2]-cy*4-2)<11]
        if not pres: continue
        ici=[q for q in plein if abs(q[1]-cx*4-2)<14 and abs(q[2]-cy*4-2)<14];V=[j for dx in(-1,0,1) for dy in(-1,0,1) for j in case.get((cx+dx,cy+dy),[])]
        for i in I:
            for j in V:
                if j<=i or (i,j) in deja: continue
                p,q=pts[i],pts[j];d=math.hypot(p[0]-q[0],p[1]-q[1])
                if d>4.6 or abs(p[2]-q[2])>.4: continue
                T=[(p[0]+(q[0]-p[0])*t/6,p[1]+(q[1]-p[1])*t/6) for t in range(7)]
                if any(dans(o,x,y,.35) for x,y in T for o in ici) or not any(dans(o,x,y,1.2) for x,y in T for o in pres): continue
                deja.add((i,j));B['liens'].append([i,j]);neuf+=1
    print('RANGE liens neufs',neuf);print('RANGE',lieu,n0,'objets ->',len(B['garde'])+len(B['cloture']));return B,[]
