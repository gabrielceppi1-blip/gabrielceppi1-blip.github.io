"""lien_essai.py <fichiers.json> : comme publier.py --normal --liste, mais sans git : prend index.html et f/liste.json dans le cache du serveur d'essai (ou sur le site) et range le résultat dans jeu/sortie/lien."""
import hashlib,json,os,re,shutil,sys,urllib.request,zlib
J=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/jeu/sortie/';L=J+'lien/';SITE='https://gabrielceppi1-blip.github.io/combat/'
montre=lambda p:urllib.request.urlopen(SITE+p,timeout=60).read()
sha=lambda b,n:hashlib.sha1(b).hexdigest()[:n]
shutil.rmtree(os.path.normpath(L),ignore_errors=True);os.makedirs(L+'f')
j=json.loads(montre('f/liste.json'));E={e[0]:e for e in j['f']};M=json.load(open(sys.argv[1]));la={n for n,_,_ in M};j['f']=[e for e in j['f'] if not e[0].startswith(('m2_','m2p_')) or e[0] in la];c=[]
for n,p,_ in M:
    b=open(p,'rb').read();z=int(n.endswith('.bin'));b=zlib.compress(b,7) if z else b;h=sha(b,14)
    if n in E and E[n][3]==h: continue
    if n in E: e=E[n];e[1:4]=[len(b),z,h];del e[7:]
    else: j['f'].append([n,len(b),z,h,0,0,1])
    open(L+'f/'+h,'wb').write(b);c.append([n,len(b)])
b=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();open(L+'f/liste.json','wb').write(b);t=montre('index.html').decode();t=re.sub(r'liste\.json\?\w+','liste.json?'+sha(b,10),t)
C=json.load(open(next(p for n,p,_ in M if n=='m2_carte.json')))['N'];t,n=re.subn(r'(<script id=m2ici>)(?:window\.M2_COTE=\d+;)?',lambda m:m[1]+'window.M2_COTE=%d;'%C,t);assert n==1
open(L+'index.html','w').write(t);print('côté',C,'changés',c)
