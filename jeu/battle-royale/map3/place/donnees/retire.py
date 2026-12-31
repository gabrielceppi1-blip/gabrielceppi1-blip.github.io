"""retire.passe(j, blob, pose) : ôte de la liste du site (j = f/liste.json lue) ce que a_retirer.json nomme, refait les paquets touchés. blob(h) : octets d'un fichier de f/ ; pose(chemin, octets) : écrit un fichier neuf. Rend {ancien paquet: nouveau}.
Garde-fous : un modèle posé aujourd'hui par m2_placements.json reste ; un fichier « refait dans Montambre 2 » reste si m2_modeles.json ne le refait plus ; une image encore citée par une matière reste."""
import hashlib,json,os,re,zlib
from recoupe import recoupe
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
def passe(j,blob,pose,dit=print):
    R=json.load(open(ICI+'a_retirer.json'));E={e[0]:e for e in j['f']};OU={}
    for p in j['p']:
        o=0
        for h,t in zip(p[1][::2],p[1][1::2]): OU[h]=(p[0],o,t);o+=t
    PB={}
    def brut(h):
        if h not in OU: return blob(h)
        p,o,t=OU[h]
        if p not in PB: PB[p]=blob(p)
        return PB[p][o:o+t]
    def lire(n): b=brut(E[n][3]);return zlib.decompress(b) if E[n][2] else b
    inst=set(json.loads(lire('m2_placements.json'))['inst']);MM=json.loads(lire('m2_modeles.json'));refaits={k for D in MM['paquets'].values() for k in D['assets']}
    pris=inst-refaits;ote=set()
    for n,w in R['fichiers'].items():
        b=n.rsplit('.',1)[0];L=R['modeles'].get(b,[b[4:]] if b.startswith('lum_') else [])
        if set(L)&pris or w.startswith('modèles refaits') and not set(L)<=refaits: dit('GARDÉ (sert de nouveau) :',n);continue
        ote.add(n)
    change={};garde=set(R['garde_mats'])
    for b,L in R['recoupe'].items():
        L=set(L)-pris
        if b+'.bin' not in E or not L: continue
        D,r=recoupe(json.loads(lire(b+'.json')),lire(b+'.bin'),L,garde)
        for n,x in((b+'.json',json.dumps(D,ensure_ascii=False,separators=(',',':')).encode()),(b+'.bin',r)):
            x=zlib.compress(x,9) if E[n][2] else x
            if len(x)<E[n][1]: change[n]=x
            elif n.endswith('.json'): change.pop(n,None)
    cite=set()
    for n in E:
        if n.endswith('.json') and n not in ote:
            t=change.get(n);t=(zlib.decompress(t) if E[n][2] else t) if t else lire(n)
            cite|=set(re.findall(rb'[\w. -]+\.webp',t))
    ote|={n for n in R['images'] if n in E and n.encode() not in cite};ote&=set(E)
    avant=len(j['f']);nh={}
    for n,x in change.items():
        e=E[n];h=hashlib.sha1(x).hexdigest()[:14];nh[e[3]]=(h,x);e[1]=len(x);e[3]=h;del e[7:]
    j['f']=[e for e in j['f'] if e[0] not in ote];sert={e[3] for e in j['f']}|{e[8] for e in j['f'] if len(e)>8};neufs={}
    for p in list(j['p']):
        l=list(zip(p[1][::2],p[1][1::2]));k=[(nh.get(h,(h,))[0],h) for h,_ in l if nh.get(h,(h,))[0] in sert]
        if len(k)==len(l) and all(a==b for a,b in k): continue
        if not k: neufs[p[0]]=None;j['p'].remove(p);continue
        T=[(a,nh[b][1] if b in nh else brut(b)) for a,b in k];x=b''.join(t for _,t in T);h='p'+hashlib.sha1(x).hexdigest()[:13];pose('f/'+h,x);neufs[p[0]]=h;p[0]=h;p[1]=[v for a,t in T for v in(a,len(t))]
    dans={h for p in j['p'] for h in p[1][::2]}
    for h,x in nh.values():
        if h not in dans: pose('f/'+h,x)
    dit('ôtés de la liste',avant-len(j['f']),'; recoupés',len(change),'; paquets refaits',len(neufs));return neufs
def sert(j):
    """Les fichiers de f/ que le jeu demande encore : un fichier qui est dans un paquet n'est jamais demandé seul."""
    dans={h for p in j['p'] for h in p[1][::2]};return {p[0] for p in j['p']}|{h for e in j['f'] for h in([e[3]]+([e[8]] if len(e)>8 else [])) if h not in dans}|{'liste.json'}
def page(t,neufs):
    """index.html : les nouveaux paquets, et un fichier de paquet redemandé au paquet (jamais seul) quand le coffre du navigateur le rend mal."""
    for a,b in neufs.items(): t=t.replace('<link rel="preload" as="fetch" crossorigin href="f/%s">'%a,'<link rel="preload" as="fetch" crossorigin href="f/%s">'%b if b else '')
    v="const r=await demande('f/'+x.f);if(!r.ok)throw 0;";n="if(PAQ.has(x.f)){ici.delete(x.f);return lit(x)}"
    if n not in t: assert t.count(v)==1;t=t.replace(v,n+v)
    return t
