"""publier.py [--fichiers NOM…] [--liste fichiers.json] [--normal [--retirer DOSSIER]] [--jeu CHEMIN] [--en-ligne "message"]
Prépare la mise à jour du jeu dans jeu/sortie/lien (serveur.py la sert tout de suite, pour l'essayer) : jeu/sortie/m2.js, index.html, et les fichiers nommés (déjà rangés par fichiers.py ranger).
--liste : tous les fichiers de Montambre 2 refaits par donnees_m2.py (seuls ceux qui changent partent).
--normal : la V2.7 pour tout le monde, Montambre 2 à la place de l'ancienne. Sans lui : seulement aux adresses #m2 et #g2.
--version 2.9 : nouveau grand numéro (sinon le suivant tout seul : 2.8.1, 2.8.2…). --en-ligne : l'envoie vraiment sur le site (branche main, dossier combat/ seulement). À ne faire qu'après une vraie partie finie sans erreur. --jeu : une réparation du jeu normal (jeu.js), essayée avant par `tot` et une partie entière ; sans lui, jeu.js ne peut pas bouger."""
import hashlib,json,os,re,shutil,subprocess,sys,tempfile
import fichiers as FI
O=FI.O;R=FI.R;J=O+'../sortie/';L=J+'lien/';a=sys.argv[1:];NORMAL='--normal' in a;VRAI='--en-ligne' in a
noms=[];k=a.index('--fichiers')+1 if '--fichiers' in a else len(a)
while k<len(a) and not a[k].startswith('--'): noms.append(a[k]);k+=1
def git(*c,e=None,entre=None): return subprocess.run(['git','-C',os.environ.get('CZ_DEPOT',R),*c],check=True,capture_output=True,env={**os.environ,**(e or {})},input=entre).stdout
git('fetch','--depth=1','--filter=blob:none','origin','main');BASE=git('rev-parse','FETCH_HEAD').decode().strip()
montre=lambda p: git('show',BASE+':combat/'+p)
shutil.rmtree(os.path.normpath(L),ignore_errors=True);os.makedirs(L+'f');neufs={}
def pose(p,b): open(L+p,'wb').write(b);neufs[p]=b
sha=lambda b,n: hashlib.sha1(b).hexdigest()[:n]
j=json.loads(montre('f/liste.json'));av=json.dumps(j);E={e[0]:e for e in j['f']}
for n in noms:
    p=R+'fichiers/'+FI.OU[n]+'/'+n;z=not os.path.exists(p);b=open(p+'.z' if z else p,'rb').read();h=sha(b,14)
    if n in E: e=E[n];e[1:4]=[len(b),int(z),h];del e[7:]
    else: j['f'].append([n,len(b),int(z),h,0,0,1])
    pose('f/'+h,b)
if '--liste' in a:
    import zlib
    M=json.load(open(a[a.index('--liste')+1]));la_={n for n,_,_ in M};j['f']=[e for e in j['f'] if not e[0].startswith(('m2_','m2p_')) or e[0] in la_];E={e[0]:e for e in j['f']}
    for n,p,_ in M:
        b=open(p,'rb').read();z=int(n.endswith('.bin'));b=zlib.compress(b,7) if z else b;h=sha(b,14)
        if n in E and E[n][3]==h: continue
        if n in E: e=E[n];e[1:4]=[len(b),z,h];del e[7:]
        else: j['f'].append([n,len(b),z,h,0,0,1])
        pose('f/'+h,b)
        if VRAI: FI.ranger(p,FI.OU.get(n) or ('photos' if n.endswith('.webp') else 'modeles-3d')+'/montambre-2')
NEUFS={}
if '--retirer' in a: # ce qui ne sert plus depuis que Montambre 2 est l'île de tous (a_retirer.json)
    assert NORMAL,'--retirer va avec --normal : la V2.6 se sert encore de ces fichiers'
    sys.path.insert(0,os.path.abspath(a[a.index('--retirer')+1]));import retire
    NEUFS=retire.passe(j,lambda h: neufs.get('f/'+h) or montre('f/'+h),pose)
t=montre('index.html').decode()
if json.dumps(j)!=av: b=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();pose('f/liste.json',b);t=re.sub(r'liste\.json\?\w+','liste.json?'+sha(b,10),t)
js=open(J+'m2.js','rb').read();h=sha(js,10)
if js!=montre('m2.js'): pose('m2.js',js)
t,n=re.subn(r"'m2\.js\?\w+'","'m2.js?%s'"%h,t);assert n>=1
JEU=a[a.index('--jeu')+1] if '--jeu' in a else None
if JEU:
    b=open(JEU,'rb').read();pose('jeu.js',b);t,n=re.subn(r'jeu\.js\?\w+','jeu.js?'+sha(b,10),t);assert n>=1
COTE=int((re.search(r'M2_COTE=(\d+)',t) or [0,1537])[1])  # côté de la map en points : lu dans m2_carte.json, dit à la page avant le jeu (commun27.js)
if '--liste' in a: COTE=json.load(open(next(p for n,p,_ in M if n=='m2_carte.json')))['N']
if NORMAL:
    t,n=re.subn(r'<script id=m2ici>.*?</script>','<script id=m2ici>window.M2_OUVERTE=window.M2_ICI=1</script>',t);assert n==1
    t=re.sub(r'<link rel="preload" as="script" href="(jeu|m2)\.js\?\w+">','<link rel="preload" as="script" href="m2.js?%s">'%h,t)
    t=re.sub(r"\(window\.M2_ICI\?('m2\.js\?\w+'):'jeu\.js\?\w+'\)",r'\1',t);assert not re.search(r"'jeu\.js",t)
t,n=re.subn(r'(<script id=m2ici>)(?:window\.M2_COTE=\d+;)?',lambda m:m[1]+'window.M2_COTE=%d;'%COTE,t);assert n==1
t=t.replace('((navigator.hardwareConcurrency||4)>5&&!window.CZ_TEL?3:2)','1')  # un seul ouvrier d'ouverture des fichiers (processeur du joueur, 28 déc.) ; presse.js en a 3
def suivante(v):  # règle du joueur (28 déc.) : 2.8 → 2.8.1 … 2.8.9 → 2.8.9.1 … ; le grand numéro ne change que par --version
    q=v.split('.')
    if len(q)==2 and int(q[0])>=3 and q[1]!='9': return q[0]+'.'+str(int(q[1])+1)  # V3 (29 déc., joueur) : 3.0 → 3.1 … 3.9 → 3.9.1
    return v+'.1' if len(q)==2 or q[-1]=='9' else '.'.join(q[:-1]+[str(int(q[-1])+1)])
t=t.replace('if(x.plie&&x.z>2e5&&/^(batiments|','if(x.plie&&x.z>1e5&&/^(m2p_(?!objets|nature)\\w+|batiments|');assert '|batiments|objets|' in t  # les formes de la map : ouvertes quand on les lit, refermées 15 s après (reserve.js), 400 Mo de moins ; les deux paquets lus sans arrêt restent ouverts
t=t.replace('BATTLE ROYALE · ZOMBIES · MULTIJOUEUR · ','BATTLE ROYALE · ')  # 29 dec. : les vieux modes sont partis
V0=re.search(r'<title>Combat Zone v([\d.]+)</title>',t)[1];V=a[a.index('--version')+1] if '--version' in a else suivante(V0)
t=re.sub(r'\bv'+re.escape(V0)+r'(?![\d.]*\d)','v'+V,t);t,n=re.subn(r'(<script id=m2ici>)(?:window\.CZ_V=\'[^\']*\';)?',lambda m:m[1]+"window.CZ_V='v%s';"%V,t);assert n==1 and 'v'+V in t;print('VERSION',V0,'→',V)
if '--retirer' in a: t=retire.page(t,NEUFS)
if t.encode()!=montre('index.html'): pose('index.html',t.encode())
sert={e[3] for e in j['f']}|{e[8] for e in j['f'] if len(e)>8}|{p[0] for p in j['p']}|{'liste.json'}
if '--retirer' in a: sert=retire.sert(j)
la=[x.split('\t')[1] for x in git('ls-tree','-r',BASE,'combat/f/').decode().splitlines()];vieux=[p for p in la if p.split('/')[-1] not in sert] if 'f/liste.json' in neufs else []
if NORMAL and b'combat/jeu.js' in git('ls-tree','--name-only',BASE,'combat/'): vieux.append('combat/jeu.js')
seuls=set(la)-set(vieux);po={p[0]:sum(p[1][1::2]) for p in j['p']};dans={x for p in j['p'] for x in p[1][0::2]}
for e in j['f']:
    if e[3] not in dans or 'combat/f/'+e[3] in seuls: po[e[3]]=e[1]
    if len(e)>8 and (e[8] not in dans or 'combat/f/'+e[8] in seuls): po[e[8]]=e[7]
print('à changer :',{p:len(b) for p,b in neufs.items()} or 'rien','; à enlever :',len(vieux),'; site environ',round((sum(po.values())+13e6)/1e6),'Mo sur 1000')
open(J+'retires.txt','w').write('\n'.join(p.split('/f/')[-1] for p in vieux if '/f/' in p))  # le serveur d'essai refuse ces fichiers (serveur.py), comme le vrai site après l'envoi
if not VRAI: print('PRÉPARÉ SEULEMENT, rien en ligne. Essayer avec essai.sh, puis --en-ligne "message".');sys.exit()
if not neufs: sys.exit()
m=a[a.index('--en-ligne')+1];x=tempfile.mktemp();e={'GIT_INDEX_FILE':x};git('read-tree',BASE,e=e)
for p in vieux: git('update-index','--force-remove',p,e=e)
for p,b in neufs.items(): git('update-index','--add','--cacheinfo','100644,'+git('hash-object','-w','--stdin',entre=b).decode().strip()+',combat/'+p,e=e)
T=git('write-tree','--missing-ok',e=e).decode().strip();c=git('commit-tree',T,'-p',BASE,'-m',m).decode().strip();os.unlink(x)
d=git('diff-tree','-r','--name-only',BASE,c).decode().split();assert all(p.startswith('combat/') and (JEU or NORMAL or p!='combat/jeu.js') for p in d),d
if '--garder' in a: git('update-ref','refs/garde/v'+V,c);print('GARDÉ',c[:9],'version',V,': rien en ligne ; pour envoyer : git push origin refs/garde/v'+V+':refs/heads/main');sys.exit()  # prête, sous clé, en attendant le mot du joueur
git('push','origin',c+':refs/heads/main');print('ENVOYÉ',c[:9],len(d),'fichiers. En ligne dans 2 à 3 minutes : vérifier avec  curl -s https://gabrielceppi1-blip.github.io/combat/m2.js | md5sum  (attendu',hashlib.md5(js).hexdigest()+')')
