"""python3 lien.py <dossier du lien fini> [sources Final26] : builds the program of the address #m2 and lays it beside the other one. The link itself keeps its program byte for byte; its page only learns to ask for the other program when the address ends with #m2.
Without a folder: makes the trial link S/web/m2 out of web/lien26 (hard links, nothing copied)."""
import json,os,re,subprocess,sys,hashlib,shutil
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v27/multi/";essai=len(sys.argv)<2;OUT=S+"web/g2" if essai else os.path.abspath(sys.argv[1]);SRC=os.path.abspath(sys.argv[2]) if len(sys.argv)>2 else S+"v26/Final26"
D=M+"code/";shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
def pose(f,d=None):
    shutil.copyfile(f,D+(d or os.path.basename(f)))
for f in os.listdir(SRC):
    if f.endswith((".js",".json")): pose(SRC+"/"+f)
for d in("v26/beaute/neuf","v26/voirie/neuf","v26/saut/neuf"):
    for f in os.listdir(S+d): pose(S+d+"/"+f)
for f in os.listdir(M+"neuf"): pose(M+"neuf/"+f)
rate=0
for nom in(S+"v26/beaute/corr.json",M+"corr.json"):
    for f,a,b in json.load(open(nom,encoding="utf8")):
        t=open(D+f,encoding="utf8").read();n=t.count(a)
        if n!=1:
            if b in t: continue
            print("RATÉ",os.path.basename(os.path.dirname(nom)),f,n,a[:90]);rate+=1;continue
        open(D+f,"w",encoding="utf8").write(t.replace(a,b))
if rate: sys.exit("%d retouches ratées"%rate)
PLUS={n:hashlib.sha1(open(M+"data/"+n,"rb").read()).hexdigest()[:14] for n in os.listdir(M+"data")};t=open(D+"lieu_m2.js",encoding="utf8").read();assert "/*EN_PLUS*/{}" in t;open(D+"lieu_m2.js","w",encoding="utf8").write(t.replace("/*EN_PLUS*/{}",json.dumps(PLUS)))
E=S+"web/npm/node_modules/.bin/esbuild";env={**os.environ,"NODE_PATH":S+"view/node_modules:"+S+"net/node_modules"}
r=subprocess.run([E,D+"jeu.js","--bundle","--minify","--format=iife","--outfile="+M+"g2.min.js","--log-level=warning"],env=env)
if r.returncode: sys.exit(1)
if os.environ.get("DEV"): subprocess.run([E,D+"jeu.js","--bundle","--format=iife","--outfile="+M+"g2.dev.js","--log-level=error"],env=env)
if os.environ.get('SEUL'): sys.exit('programme seul')  # the page of the trial keeps its folder (another page may be reading it)
if essai:
    L=S+"web/lien26";shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+"/f")
    for f in os.listdir(L+"/f"): os.link(L+"/f/"+f,OUT+"/f/"+f)
    for f in("jeu.js",): os.link(L+"/"+f,OUT+"/"+f)
    page=open(L+"/index.html",encoding="utf8").read()
else: page=open(OUT+"/index.html",encoding="utf8").read()
for n in os.listdir(M+"data"):
    d=open(M+"data/"+n,"rb").read();p=OUT+"/f/"+PLUS[n];os.path.exists(p) or open(p,"wb").write(d)
js=open(M+"g2.min.js","rb").read();h=hashlib.sha1(js).hexdigest()[:10];open(OUT+"/m2.js","wb").write(js)
page=re.sub(r"\(/\^#[^/]*/\.test\(location\.hash\)\?'m2\.js\?\w+':('jeu\.js\?\w+')\)",r"\1",page)
n=len(re.findall(r"'jeu\.js\?\w+'",page));assert n>=1,("la page demande son programme %d fois"%n)
page=re.sub(r"'jeu\.js\?\w+'",lambda m:"(/^#(m2|g2)/.test(location.hash)?'m2.js?%s':%s)"%(h,m.group(0)),page)
p=OUT+"/index.html.neuf";open(p,"w",encoding="utf8").write(page);os.replace(p,OUT+"/index.html");print(OUT,"m2.js",len(js)//1000,"Ko")
