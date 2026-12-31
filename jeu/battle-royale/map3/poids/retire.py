"""Se branche comme celui de place/donnees : `publier.py … --retirer ../poids` (à la place de `--retirer ../place/donnees`, dont il refait tout le travail d'abord).
1. place/donnees/retire.py avec sa liste ; 2. la même chose avec plus/a_retirer.json (mêmes garde-fous) ; 3. allege.py (fichiers mieux rangés, sans rien perdre, et reliefs plus légers).
Rien d'inutile n'est écrit : seuls les fichiers que la liste finale demande partent."""
import importlib.util,json,os,sys
ICI=os.path.dirname(os.path.abspath(__file__))+'/';P=os.path.normpath(ICI+'../place/donnees')+'/'
sys.path.insert(0,P);_s=importlib.util.spec_from_file_location('retire_place',P+'retire.py');V=importlib.util.module_from_spec(_s);_s.loader.exec_module(V);sys.path.insert(0,ICI)
import allege
sert,page=V.sert,V.page
def poids(j):
    d={h for p in j['p'] for h in p[1][::2]};return round((sum(sum(p[1][1::2]) for p in j['p'])+sum({x:t for e in j['f'] for x,t in([(e[3],e[1])]+([(e[8],e[7])] if len(e)>8 else [])) if x not in d}.values()))/1e6,1)
def matieres(j,blob,pose,suit,dit):
    """Ôte des .json de modèles les matières de plus/a_retirer.json (mats_morts) qu'aucun modèle d'aujourd'hui ne porte : leurs images deviennent libres."""
    import hashlib,zlib
    mort=set(json.load(open(ICI+'plus/a_retirer.json'))['mats_morts']);OU={};PB={};L={};porte=set()
    for p in j['p']:
        o=0
        for h,t in zip(p[1][::2],p[1][1::2]): OU[h]=(p[0],o,t);o+=t
    def brut(h):
        if h not in OU: return blob(h)
        p,o,t=OU[h];PB.setdefault(p,None)
        if PB[p] is None: PB[p]=blob(p)
        return PB[p][o:o+t]
    for e in j['f']:
        if e[0].endswith('.json'):
            b=brut(e[3]);X=json.loads(zlib.decompress(b) if e[2] else b)
            if not isinstance(X,dict): continue
            if 'paquets' in X or 'assets' in X:
                if 'mats' in X: L[e[0]]=(e,X)
                porte|={p['m'] for D_ in(X['paquets'].values() if 'paquets' in X else [X]) for a in D_['assets'].values() for P_ in a['parts'].values() for p in P_}
    mort-=porte;nh={}
    for n,(e,X) in L.items():
        if n=='m2_modeles.json' or not mort&set(X['mats']): continue
        X['mats']={k:v for k,v in X['mats'].items() if k not in mort};x=json.dumps(X,ensure_ascii=False,separators=(',',':')).encode();x=zlib.compress(x,9) if e[2] else x
        h=hashlib.sha1(x).hexdigest()[:14];nh[e[3]]=(h,x);e[1]=len(x);e[3]=h
    N={}
    for p in j['p']:
        k=[(nh[h][0] if h in nh else h,nh[h][1] if h in nh else None,h) for h in p[1][::2]]
        if all(b is None for _,b,_ in k): continue
        t=[(a,b if b is not None else brut(h)) for a,b,h in k];x=b''.join(v for _,v in t);q='p'+hashlib.sha1(x).hexdigest()[:13];pose('f/'+q,x);N[p[0]]=q;p[0]=q;p[1]=[v for a,c in t for v in(a,len(c))]
    dans={h for p in j['p'] for h in p[1][::2]}
    for h,x in nh.values():
        if h not in dans: pose('f/'+h,x)
    dit('matières mortes ôtées de',len(nh),'fichiers');suit(N)
def manque(j,blob):
    """Ce que le Battle Royale demande et que la liste n'a pas : modèles posés sans formes, images citées par une matière (le jeu prépare d'office TOUTES les matières des .json, monde.js l. 165)."""
    import re,zlib
    OU={};PB={};L={e[0] for e in j['f']};A=set();m=set()
    for p in j['p']:
        o=0
        for h,t in zip(p[1][::2],p[1][1::2]): OU[h]=(p[0],o,t);o+=t
    for e in j['f']:
        n=e[0]
        if not re.match(r'(m2_modeles|m2_placements|batiments|objets|lieux|village|rues\d|train|armes2?|soins|machines|plus_\w+)\.json$',n): continue
        h=e[3]
        if h in OU:
            p,o,t=OU[h]
            if p not in PB: PB[p]=blob(p)
            b=PB[p][o:o+t]
        else: b=blob(h)
        X=json.loads(zlib.decompress(b) if e[2] else b)
        if n=='m2_placements.json': inst=set(X['inst']);continue
        for D_ in(X['paquets'].values() if 'paquets' in X else [X]): A|=set(D_.get('assets',()))
        if 'mats' in X: m|={v[k] for v in X['mats'].values() for k in('couleur','relief','rugosite_metal') if v.get(k)}
    return {'modèle '+n for n in inst-A}|{x for x in m-L}
def passe(j,blob,pose,dit=print):
    T={};lit=lambda h:T.get('f/'+h) or blob(h);av=manque(j,blob);ecrit=T.__setitem__;N={}
    def suit(n):
        for a in N:
            if N[a] in n: N[a]=n.pop(N[a])
        N.update(n)
    V.ICI=ICI+'plus28/';suit(V.passe(j,lit,ecrit,dit))
    dit('après la liste du 28 déc. :',poids(j),'Mo')
    if os.path.exists(ICI+'plus/a_retirer.json'): V.ICI=ICI+'plus/';suit(V.passe(j,lit,ecrit,dit));matieres(j,lit,ecrit,suit,dit);suit(V.passe(j,lit,ecrit,lambda *x:0));V.ICI=P;dit('après modèles et images morts :',poids(j),'Mo')
    suit(allege.passe(j,lit,ecrit,dit));S=sert(j);dit('après rangement :',poids(j),'Mo')
    ap=manque(j,lit)
    if ap: dit('ATTENTION, images citées par le Battle Royale et absentes du site :',sorted(ap)[:20])
    assert ap<=av,('image retirée à tort',sorted(ap-av))
    for p,b in T.items():
        if p[2:] in S: pose(p,b)
    g=getattr(pose,'__globals__',{}).get('neufs')  # publier.py : ses propres versions lourdes, remplacées ici, ne partent pas
    if isinstance(g,dict):
        for p in [p for p in g if p.startswith('f/') and p[2:] not in S]: del g[p]
    return N
