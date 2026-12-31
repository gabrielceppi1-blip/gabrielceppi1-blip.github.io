"""regles.py AVANT : toutes les listes de fautes de essai/ -> AVANT_fautes.json {genre:[[modele,x,y,z,tour,mesure…]]}"""
from mesure import *;import collections
nom=sys.argv[1];FI=json.load(open(nom+'.json'));T,K,OB=fait();c,L=range_(T);DE=np.isin(K,[i for i,(n,_) in enumerate(OB) if NAT.match(n)]);F={}
ACC=re.compile(r'^(nu_cadre|nu_horloge|dt_clim|nu_clim|dt_boitier|mo_affiche|dt_cadre|ca_affiche_mur|dt_bac$|nu_patere|nu_parabole|rp_parabole|dt_parabole)')
# 1a. accroche au mur : distance du corps au mur
A=[f for f in FI if ACC.match(f[0])];P=[];r=[]
for f in A:
    b0,b1=forme(f[0])[1:];u=np.linspace(0,1,5);g=np.array([[x,y,(b0[2]+b1[2])/2] for x in b0[0]+(b1[0]-b0[0])*u for y in(b0[1],b1[1])]);P.append(tourne(g,[f[1],f[2],f[3],f[4],f[5]]));r+=[len(P)-1]*len(g)
d,w=gene(np.concatenate(P),T,K,c,L,-.1,.1);m=np.full(len(A),9.);np.minimum.at(m,r,d)
# distance aussi aux murs qu'on voit sans solide : approchee par la boite, donc on liste
F['decroche']=[f[:5]+[f[8],round(float(v),2)] for f,v in zip(A,m) if v>.2 and f[9]>.08]
SUR=re.compile(r'^(vt_fils|vt_guir|mo_fils|entrepot_|pr_barque|mr_barque|lc_barque|ca_barque|mt_|ca_affiche|gu_trappe|gu_portail|gu_edicule|bf_crochet|gm_|id_canon|tf_passerelle|ev_|gu_passage|grue)')
F['flotte']=[f[:5]+[f[8],f[9],f[16]] for f in FI if f[9]>.08 and not ACC.match(f[0]) and not SUR.match(f[0])]
F['penche']=[f[:5]+[f[8],f[10],f[11]] for f in FI if f[9]<=.08 and f[10]>.3 and f[11]>.3 and not ACC.match(f[0]) and not SUR.match(f[0])]
def enf(f):      # part de la hauteur sous le sol du dehors ; une fondation (sous -30 cm) ne compte pas ; dans une cave ou le metro, l'objet a son propre plancher
    b0,b1=forme(f[0])[1:];a=max(b0[2],0) if b0[2]<-.3 else b0[2];h=(b1[2]-a)*f[5];e=f[15]-f[3]-a*f[5]
    return 0 if h<.12 or e>h+.3 and f[16] not in('','ROUTE') and f[9]<.12 or e>5 else e/h
F['enfonce']=[f[:5]+[f[8],round(enf(f),2),f[16]] for f in FI if enf(f)>.4 and not SUR.match(f[0]) and not ACC.match(f[0]) and not re.search('tertre|grille_arbre',f[0])]
F['mur']=[f[:5]+[f[8],f[13],f[14]] for f in FI if f[13]<.5 and not SUR.match(f[0]) and not ACC.match(f[0]) and not (f[14].startswith('entrepot') and re.match('ml_mb_|sf_m_',f[0])) and not re.search('palis|_mur|muret|breche|eboulis|trou_|_pil_|haie|cloture|herbe|br_bac|ru_sacs|bache_toit|tertre',f[0])]
F['sous_route']=[f[:5]+[f[8],round(-f[10],2)] for f in FI if f[16]=='ROUTE' and -f[10]>max(.05,.3*f[8]) and not SUR.match(f[0]) and not ACC.match(f[0]) and not re.search('grille_arbre|tertre',f[0])]
# 1d. eau
def dedans(c,x,y):
    c=np.array(c);a,b=c,np.roll(c,-1,0);m=(a[:,1]>y)!=(b[:,1]>y);return bool((x<(b[:,0]-a[:,0])*(y-a[:,1])/np.where(m,b[:,1]-a[:,1],1)+a[:,0])[m].sum()%2)
RI=np.array(C['riviere'],float)
def eau(x,y):
    h=0.;d=np.hypot(RI[:,0]-x,RI[:,1]-y);k=d.argmin()
    if d[k]<25: h=RI[k,2]
    for l in C['lacs']:
        if dedans(l['contour'],x,y): h=l['niveau']
    return h
MER=re.compile(r'(barque|bateau|cargo|chalutier|bouee|ponton|jetee|quai|phare|epave_mer|roseau|nenuphar|voilier|canot|zodiac|yacht|passerelle|entrepot|pilot|rame|filet|pont|digue|conteneur|^mt_|^gu_edic|^mo_|^ch_)')
F['eau']=[f[:5]+[f[8],round(eau(f[1],f[2])-f[3],2),f[16]] for f in FI if not MER.search(f[0]) and f[15]<eau(f[1],f[2])-.15 and f[3]<eau(f[1],f[2])-.1 and f[3]>-15]
# 1e. sur la chaussee
from voies_t import voies
V,_=voies(PR,('chaussee',));cv,Lv=range_(V);KV=np.zeros(len(V),np.int32);PF=np.array([f[1:4] for f in FI]);PF[:,2]+=.5;hv,wv=dessous(PF,-1,V,KV,cv,Lv,1.)
F['route']=[f[:5]+[f[8],round(float(f[3]-h),2)] for f,h in zip(FI,hv) if h>f[3]-1 and f[8]>.35 and not SUR.match(f[0])]
W=[w for w in json.load(open(DA+'m2_reseau.json'))['W'] if not w['rail']];XY=np.concatenate([np.array(w['P'])*[1,-1] for w in W]);HW=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W]);HZ=np.concatenate([w['h'] for w in W]);NM=sum([[w['nom']]*len(w['P']) for w in W],[])
from scipy.spatial import cKDTree
KT=cKDTree(XY);R=[];SCENE=re.compile(r'^(rp_(fut_route|phare|barriere_rouge|cone_grand|ciment|generateur|pelle|groupe)|bf_|nu_(terre|rouleau|pave|pelle)|gu_(auto|frise)|vt_ru_heri)')      # chantiers et barrages voulus, avec passage
for f in F['route']:
    d,k=KT.query([f[1],f[2]],12);d=np.hypot(*(XY[k]-[f[1],f[2]]).T);e=HW[k]-d;j=int(e.argmax())
    if e[j]>.35 and abs(HZ[k[j]]-f[3])<1.5 and not SCENE.match(f[0]): R.append(f[:6]+[round(float(e[j]),2),NM[k[j]],round(2*float(HW[k[j]]),1)])
F['route']=R
# 1f. devant une porte
O=[]
for i,(n,q) in enumerate(OB):
    if n not in KIT: continue
    for p in KIT[n][1]['assets'][n].get('battants') or []:
        a=math.radians(p['a']);v=p.get('v');u=np.array([-math.sin(a),math.cos(a)]);P=np.array([[p['d'][0]+u[0]*s*e,p['d'][1]+u[1]*s*e,p['z']] for s in(-1,1) for e in(.4,.65,.9,1.15)]);d,w=gene(tourne(P,q),T,K,c,L,.45,1.7,i)
        for k in range(8):
            if d[k]<.25 and w[k]>=0: o=OB[w[k]];O.append([o[0],*o[1][:3],o[1][3] if len(o[1])>3 else 0,n,k//4,[.4,.65,.9,1.15][k%4],round(float(d[k]),2)])
vu={}
for o in O: vu.setdefault((o[0],o[1],o[2]),o)
F['porte']=list(vu.values())
# 2. repetitions
RG=re.compile(r'^(gf_|er_|sf_m|sf_amb|pp_pompe|cm_terr|vt_terr|ba_gue|cf_rou|br_cuve|pk_|pt_auge|ml_urne|dt_urne|rp_charge|rp_moto|bf_wc|nu_wc|nu_algeco|nu_laveuse|nu_lavabo|nu_vieux|nu_extr|ml_mb|cm_bac|pf_bloc|vt_velos|tf_conten)|(haricots|pupitre|gm_banc|solaire|botte|transat|chevet|parasol|mur|muret|clot|barr|sac|cone|haie|chaise|caisse|palis|grill|glissiere|voie|rail|arbre|affiche|cadre|fils|guir|entrepot|tunnel|tole|planche|rack|etag|gradin|siege|banc_e|poteau|lampad|borne|pave|dalle|colonne|cloture|pierre|barbele|pont|quai|bottes?_|palette|casier|table|bureau|lit|fut|bidon|tonneau|pneus|tuyau|ble|mais|salade|tournesol|vigne|rang|herbe|plot|poutre|pilier|tombe|croix|stele|gravats|eboulis|debris|panneau|vitre|roseau|treteau)')
G2=collections.defaultdict(list)
for f in FI:
    if not RG.search(f[0]) and not ACC.match(f[0]) and max(f[6:9])<14 and f[8]>.12: G2[f[0]].append(f)
D=[]
for n,l in G2.items():
    for i in range(len(l)):
        for j in range(i+1,len(l)):
            a,b=l[i],l[j];d=math.hypot(a[1]-b[1],a[2]-b[2])
            if d<4 and abs(a[3]-b[3])<2.5 and abs((a[4]-b[4]+180)%360-180)<=15: D.append([n,a[1],a[2],a[3],a[4],b[1],b[2],b[3],b[4],round(d,2)])
F['double']=D
json.dump(F,open(nom+'_fautes.json','w'))
for k,v in F.items(): print('==',k,len(v),' '.join('%s:%d'%t for t in collections.Counter(o[0] for o in v).most_common(40)))
