"""lien.py [dossier du lien fini] [--normal] : --normal = ce programme pour tout le monde, sans rien dans l'adresse, Montambre 2 au choix (sans --normal : seulement aux adresses #m2 et #g2, et tout redevient comme avant). Enleve les fichiers de l'ile d'avant qui ne servent plus.
Pose m2.js et les fichiers de la map 2 dans un lien ; jeu.js n'est pas touche (verifie a l'octet pres). Sans dossier : fait le lien d'essai S/web/m2 a partir de web/lien26 (liens durs)."""
import json,os,re,sys,hashlib,shutil,zlib
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/dedans/jeu/";ARG=[a for a in sys.argv[1:] if not a.startswith("--")];NORMAL="--normal" in sys.argv;essai=not ARG;OUT=S+"web/m2d" if essai else os.path.abspath(ARG[0])
if essai:
    L=S+"web/lien26"
    if os.path.basename(OUT)=="m2d" and os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT+"/f")
    for f in os.listdir(L+"/f"):
        if f!="liste.json": os.link(L+"/f/"+f,OUT+"/f/"+f)
    os.link(L+"/jeu.js",OUT+"/jeu.js");shutil.copyfile(L+"/f/liste.json",OUT+"/f/liste.json");shutil.copyfile(L+"/index.html",OUT+"/index.html")
avant=hashlib.sha1(open(OUT+"/jeu.js","rb").read()).hexdigest()
def ecris(p,b):
    open(p+".neuf","wb").write(b);os.replace(p+".neuf",p)
J=json.load(open(OUT+"/f/liste.json",encoding="utf8"));VIEUX={x for e in J["f"] if len(e)>7 and e[7]=="m2" for x in e if isinstance(x,str) and len(x)==14};vm=json.load(open(S+"v27/tout/data/fichiers.json"));base={e[0] for e in json.load(open(S+"web/lien26/f/liste.json",encoding="utf8"))["f"]};anc=[e for e in J["f"] if e[0] not in base];VIEUX={e[3] for e in anc};J["f"]=[e for e in J["f"] if e[0] in base];noms={e[0] for e in J["f"]};Z=M+"data/z/";os.makedirs(Z,exist_ok=True);tot=0;gardes=set()
for n,p,_ in json.load(open(M+"data/fichiers.json")):
    if n in noms: continue
    d=open(p,"rb").read();h=hashlib.sha1(d).hexdigest()[:12];plie=0
    if n.endswith(".bin"):
        z=Z+h
        if not os.path.exists(z): ecris(z,zlib.compress(d,7))
        d=open(z,"rb").read();plie=1;h=hashlib.sha1(d).hexdigest()[:12]
    gardes.add(z.split("/")[-1] if plie else "");nom=hashlib.sha1(d).hexdigest()[:14];q=OUT+"/f/"+nom
    if not os.path.exists(q): ecris(q,d)
    J["f"].append([n,len(d),plie,nom,0,0,1]);tot+=len(d)
for f in os.listdir(Z):
    if f not in gardes: os.unlink(Z+f)
# les entrees de la map 2 se reconnaissent par leur nom : liste a part, pour pouvoir les retirer
b=json.dumps(J,ensure_ascii=False,separators=(",",":")).encode();ecris(OUT+"/f/liste.json",b);hl=hashlib.sha1(b).hexdigest()[:10]
js=open(M+"m2.min.js","rb").read();ecris(OUT+"/m2.js",js);h=hashlib.sha1(js).hexdigest()[:10]
t=open(OUT+"/index.html",encoding="utf8").read();t=re.sub(r"liste\.json\?\w+","liste.json?"+hl,t);t=re.sub(r"\(window\.M2_ICI\?'m2\.js\?\w+':('jeu\.js\?\w+')\)",r"\1",t);t=t.replace("<script>window.M2_ICI=1</script>","");sert={e[3] for e in J["f"]}|{e[8] for e in J["f"] if len(e)>8 and isinstance(e[8],str)};otes=[f for f in VIEUX-sert if os.path.exists(OUT+"/f/"+f)];po=sum(os.path.getsize(OUT+"/f/"+f) for f in otes);[os.unlink(OUT+"/f/"+f) for f in otes];print("fichiers de l ile d avant enleves :",len(otes),round(po/1e6,1),"Mo")
t=re.sub(r"<script id=m2ici>.*?</script>","",t);n=len(re.findall(r"'jeu\.js\?\w+'",t));assert n>=1
t=re.sub(r"'jeu\.js\?\w+'",lambda m:"(window.M2_ICI?'m2.js?%s':%s)"%(h,m.group(0)),t)
t=re.sub(r'<link rel="preload" as="script" href="(jeu|m2)\.js\?\w+">',lambda m:'<link rel="preload" as="script" href="m2.js?%s">'%h if NORMAL else '<link rel="preload" as="script" href="jeu.js?%s">'%re.search(r"'jeu\.js\?(\w+)'",t).group(1),t)
ici="window.M2_OUVERTE=window.M2_ICI=1" if NORMAL else "try{window.M2_ICI=/^#(m2|g2)/.test(location.hash)||sessionStorage.cz_m2==='1'}catch(e){window.M2_ICI=/^#(m2|g2)/.test(location.hash)}"
t=t.replace("<head>","<head><script id=m2ici>"+ici+"</script>",1);ecris(OUT+"/index.html",t.encode())
assert hashlib.sha1(open(OUT+"/jeu.js","rb").read()).hexdigest()==avant
print(OUT,"m2.js",len(js)//1000,"Ko ; fichiers de la map 2 :",round(tot/1e6,1),"Mo ; programme pour","TOUT LE MONDE" if NORMAL else "#m2 et #g2","; jeu.js inchange",avant[:10],"; programme demande",n,"fois")
