"""lien.py [dossier du lien fini] : pose m2.js et les fichiers de la map 2 dans un lien ; jeu.js n'est pas touche (verifie a l'octet pres). Sans dossier : fait le lien d'essai S/web/m2 a partir de web/lien26 (liens durs)."""
import json,os,re,sys,hashlib,shutil,zlib
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/dedans/jeu/";essai=len(sys.argv)<2;OUT=S+"web/m2d" if essai else os.path.abspath(sys.argv[1])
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
J=json.load(open(OUT+"/f/liste.json",encoding="utf8"));J["f"]=[e for e in J["f"] if not(len(e)>6 and e[6]==1 and e[3].startswith("m2"))];noms={e[0] for e in J["f"]};Z=M+"data/z/";os.makedirs(Z,exist_ok=True);tot=0;gardes=set()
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
t=open(OUT+"/index.html",encoding="utf8").read();t=re.sub(r"liste\.json\?\w+","liste.json?"+hl,t);t=re.sub(r"\(window\.M2_ICI\?'m2\.js\?\w+':('jeu\.js\?\w+')\)",r"\1",t);t=t.replace("<script>window.M2_ICI=1</script>","")
t=re.sub(r"<script id=m2ici>.*?</script>","",t);n=len(re.findall(r"'jeu\.js\?\w+'",t));assert n>=1
t=re.sub(r"'jeu\.js\?\w+'",lambda m:"(window.M2_ICI?'m2.js?%s':%s)"%(h,m.group(0)),t)
t=t.replace("<head>","<head><script id=m2ici>try{window.M2_ICI=/^#m2/.test(location.hash)||sessionStorage.cz_m2==='1'}catch(e){window.M2_ICI=/^#m2/.test(location.hash)}</script>",1);ecris(OUT+"/index.html",t.encode())
assert hashlib.sha1(open(OUT+"/jeu.js","rb").read()).hexdigest()==avant
print(OUT,"m2.js",len(js)//1000,"Ko ; fichiers de la map 2 :",round(tot/1e6,1),"Mo ; jeu.js inchange",avant[:10],"; programme demande",n,"fois")
