"""applique.py <pret> <data> : reduit la map a la zone de jeu (15 grands lieux, 18 petits). Relancable. A appeler dans pose_lieux.py juste AVANT butin_lieux.py.
Le cercle est lu dans m2j_base.js (JEU), la seule place ou il est ecrit ; JEU_BASE=chemin pour en donner un autre."""
import sys,os,re,json,math,gzip,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';ICI=os.path.dirname(os.path.abspath(__file__))+'/'
P=sys.argv[1].rstrip('/')+'/';D=sys.argv[2].rstrip('/')+'/'
for f in(os.environ.get('JEU_BASE',''),S+'final/jeu/battle-royale/code/m2j_base.js',ICI+'code/m2j_base.js',S+'reduit/code/m2j_base.js'):
    m=f and os.path.exists(f) and re.search(r'export const JEU=\{x:(-?[\d.]+),z:(-?[\d.]+),r:([\d.]+)',open(f,encoding='utf8').read())
    if m: break
else: sys.exit('JEU introuvable : poser d’abord le programme (pose_code.py)')
X0,Y0,R=float(m[1]),-float(m[2]),float(m[3])
GRANDS="VERTIGE,CENT-MARCHES,MORTE-LUNE,VENT-DEBOUT,SANG-FROID,DERNIER-RANG,GRAND-FRISSON,BÉTON-FRAIS,PORT-ROUILLE,FORT-SILENCE,BRAISE-NOIRE,GARE-MINUIT,COUP-FRANC,HAUTE-TENSION,TÔLE-FROIDE".split(',')
PETITS="BOIS-DEBOUT,BOTTE-D'OR,CLAIR-ALLÉE,BONNE-AFFAIRE,MARÉE-BASSE,PLEIN-PHARE,PIERRE-FENDUE,LA BERGERIE,LA CITERNE,LE PONT CASSÉ,LE VIEUX MOULIN,L'ANTENNE,LE TERRAIN VAGUE,LA CASSE,LE KIOSQUE,LE POTAGER,LE TRANSFO,LES TUYAUX".split(',')
GARDE=set(GRANDS+PETITS);assert len(GRANDS)==15 and len(PETITS)==18 and len(GARDE)==33
PLUS=['LE LAC','LES GÉANTES','LE VIEIL AQUEDUC',"L'OBSERVATOIRE",'LE GRAND ÉCRAN'];SCENES={'CAMPAGNE','GUERRE','EVASION'}   # 29 dec., demandes du joueur : gardes s'ils sont poses
lis=lambda f:json.load(open(f,encoding='utf8'));d=lambda x,y:math.hypot(x-X0,y-Y0);dedans=lambda x,y,m=0:d(x,y)<=R-m
def ecris(f,o):
    t=f+'.tmp';json.dump(o,open(t,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));os.replace(t,f)
F={'jeu':P+'m2_jeu.json','pcarte':P+'m2_carte.json','place':D+'m2_placements.json','carte':D+'m2_carte.json'};O={k:lis(f) for k,f in F.items()};PL=O['place']
PLUS=[n for n in PLUS if n in {q[0] for q in PL['noms']}];PETITS+=PLUS;GARDE|=set(PLUS);print('en plus :',PLUS)
manque=GARDE-{n[0] for n in PL['noms']}
if manque: sys.exit('LIEUX ABSENTS DES DONNÉES : '+', '.join(sorted(manque)))
B={}
def compte(k,a,b): B.setdefault(k,[a,b])
def filtre(o,cle,ok):
    if cle in o: a=o[cle];o[cle]=[q for q in a if ok(q)];compte(cle,len(a),len(o[cle]))
# --- places plates et libres pour un helico ou un shop reste dehors
_sol=None
def libre(x,y,pris):
    """la place la plus proche de (x, y) : dans le cercle, au sec, plate, loin des objets, des arbres, des routes et du rail, la ou un bot marche"""
    global _sol
    if _sol is None:
        C=O['pcarte'];N=2561;b=np.frombuffer(gzip.open(P+'m2_sol.bin.gz').read(),'u1');n=N*N;h=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);H=(np.cumsum(h,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']
        nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere');dur=np.array([q[:2] for k,L in C['inst'].items() if not k.startswith(nat) for q in L],float);vert=np.array([q[:2] for k,L in C['inst'].items() if k.startswith(nat) for q in L],float)
        voie=np.array([q[:2] for L in PL['routes'] for q in L]+[q[:2] for q in PL['rail']['voie']]+[q[:2] for q in C['riviere']],float);_sol=H,dur,vert,voie,np.array([q[:3] for q in PL['bots']['points']],float)
    H,dur,vert,voie,bots=_sol;z=lambda a,b:H[int(round(1280-b)),int(round(a+1280))];mini=lambda T,a,b:np.hypot(T[:,0]-a,T[:,1]-b).min()
    for r in range(0,700,6):
        for i in range(max(1,int(r*.8))):
            g=i*2*math.pi/max(1,int(r*.8));a,b=x+math.cos(g)*r,y+math.sin(g)*r
            if not dedans(a,b,45) or any(math.hypot(a-u,b-v)<40 for u,v in pris): continue
            h=[z(a+u,b+v) for u in(-8,-4,0,4,8) for v in(-8,-4,0,4,8)]
            if min(h)<1.6 or max(h)-min(h)>.7 or mini(dur,a,b)<24 or mini(voie,a,b)<14 or mini(vert,a,b)<12: continue
            w=np.hypot(bots[:,0]-a,bots[:,1]-b);k=w.argmin()
            if w[k]<9 and abs(bots[k,2]-z(a,b))<1: return round(a,1),round(b,1),round(float(z(a,b)),3)
    sys.exit('AUCUNE PLACE LIBRE près de %d,%d'%(x,y))
dep=[]
for q in PL['helis']:
    if not dedans(*q[:2],20): a,b,_=libre(q[0],q[1],[h[:2] for h in PL['helis'] if h is not q]+[s[:2] for s in PL['shops']]);dep.append(('hélico',[round(v) for v in q[:2]],[round(a),round(b)],round(d(a,b))));q[:2]=[a,b]
for q in PL['shops']:
    if not dedans(*q[:2],20):
        a,b,h=libre(q[0],q[1],[s[:2] for s in PL['shops'] if s is not q]+[k[:2] for k in PL['helis']]);dep.append(('shop',[round(v) for v in q[:2]],[round(a),round(b)],round(d(a,b))))
        for o in(PL,O['pcarte']):
            for e in o.get('inst',{}).get('shop_etal',[]):
                if math.hypot(e[0]-q[0],e[1]-q[1])<1.5: e[:3]=[a,b,h]
        q[:3]=[a,b,h]
O['jeu']['helis']=[list(q) for q in PL['helis']];O['jeu']['shops']=[list(q) for q in PL['shops']]
# --- noms, quartiers, panneaux, coffres, vehicules, buttes, tyroliennes, departs
nom=lambda q:q['nom'] in GARDE;tete=lambda q:q[0] in GARDE
for k in('place','jeu'):
    o=O[k];filtre(o,'quartiers',nom);filtre(o,'petits',nom);filtre(o,'noms',tete);filtre(o,'or27',tete)
    for q in o['quartiers']:
        if q['nom'] in PETITS: q['petit']=1
    filtre(o,'vehicules',lambda q:dedans(q[1],q[2],10));filtre(o,'quads',lambda q:dedans(q[0],q[1],10));filtre(o,'snipers',lambda q:dedans(q[0],q[1]));filtre(o,'departs',lambda q:dedans(q[0],q[1],10));filtre(o,'tyroliennes',lambda t:dedans(*t['de'][:2]) and dedans(*t['a'][:2]))
    if o.get('fins'): filtre(o,'fins',lambda q:dedans(q[0],q[1]))
    # points de bots : ceux du dehors, puis ceux que cela isole ; les liens suivent
    b=o['bots'];V,L=b['points'],b['liens'];ok=[dedans(q[0],q[1],5) for q in V];av=set(i for l in L for i in l[:2]);L2=[l for l in L if ok[l[0]] and ok[l[1]]];ap=set(i for l in L2 for i in l[:2]);ok=[a and (i in ap or i not in av) for i,a in enumerate(ok)];N={};[N.setdefault(i,len(N)) for i,a in enumerate(ok) if a]
    b['points']=[q for q,a in zip(V,ok) if a];b['liens']=[[N[l[0]],N[l[1]],*l[2:]] for l in L2];compte('bots.points',len(V),len(N));compte('bots.liens',len(L),len(L2))
    n=len(N);assert all(0<=i<n for l in b['liens'] for i in l[:2]);assert all(dedans(*q[:2]) for q in b['points'])
    o['zone']['jeu']={'x':X0,'y':Y0,'rayon':R}
O['jeu']['zone']['depart']={'x':X0,'y':Y0,'rayon':R};O['jeu']['avion'].update(centre=[X0,Y0],rayon=R+90)
for o in O.values(): filtre(o,'coffres',lambda q:q[4] in GARDE|SCENES and dedans(q[0],q[1]));filtre(o,'panneaux',tete)
M=PL.get('butin_m')
if M is not None:
    a=sum(len(v['coffres'])+len(v['butin']) for v in M.values())
    for k in[k for k in M if k not in GARDE]: del M[k]
    for v in M.values():
        for c in('coffres','butin'): v[c]=[q for q in v[c] if dedans(q[0],q[1])]
    compte('butin_m (coffres+butin)',a,sum(len(v['coffres'])+len(v['butin']) for v in M.values()))
assert len(PL['helis'])==2 and len(PL['shops'])==9 and all(dedans(*q[:2]) for q in PL['helis']+PL['shops'])
assert {n[0] for n in PL['noms']}==GARDE and len(PL['quartiers'])+len(PL['petits'])>=33
for k,f in F.items(): ecris(f,O[k])
print('== map réduite : cercle',X0,Y0,'rayon',R)
for k,(a,b) in B.items(): print('  %-26s %6d -> %6d'%(k,a,b))
print('  hélicos',len(PL['helis']),'shops',len(PL['shops']),'déplacés',dep or 'aucun')
