"""revenir.py <commit de main> "message" : remet en ligne tout le dossier combat/ d'une publication d'avant, en version normale (l'île seule, sans adresse cachée). À n'utiliser que si la version en ligne empêche de jouer."""
import hashlib,os,re,subprocess,sys,tempfile
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def git(*c,e=None,entre=None): return subprocess.run(['git','-C',R,*c],check=True,capture_output=True,env={**os.environ,**(e or {})},input=entre).stdout
git('fetch','--depth=8','--filter=blob:none','origin','main');BASE=git('rev-parse','FETCH_HEAD').decode().strip();V=git('rev-parse',sys.argv[1]).decode().strip()
t=git('show',V+':combat/index.html').decode();js=git('show',V+':combat/m2.js');h=hashlib.sha1(js).hexdigest()[:10]
t=t.replace('v2.6','v2.7');t,n=re.subn(r'<script id=m2ici>.*?</script>','<script id=m2ici>window.M2_OUVERTE=window.M2_ICI=1</script>',t);assert n==1
t=re.sub(r'<link rel="preload" as="script" href="(jeu|m2)\.js\?\w+">','<link rel="preload" as="script" href="m2.js?%s">'%h,t);t=re.sub(r"\(window\.M2_ICI\?('m2\.js\?\w+'):'jeu\.js\?\w+'\)",r'\1',t);assert "'jeu.js" not in t
x=tempfile.mktemp();e={'GIT_INDEX_FILE':x};git('read-tree',BASE,e=e);git('rm','-r','-q','--cached','--sparse','combat',e=e);git('read-tree','--prefix=combat/',V+':combat',e=e)
if b'combat/jeu.js' in git('ls-files','combat/jeu.js',e=e): git('update-index','--force-remove','combat/jeu.js',e=e)
git('update-index','--add','--cacheinfo','100644,'+git('hash-object','-w','--stdin',entre=t.encode()).decode().strip()+',combat/index.html',e=e)
T=git('write-tree','--missing-ok',e=e).decode().strip();c=git('commit-tree',T,'-p',BASE,'-m',sys.argv[2]).decode().strip();os.unlink(x)
d=git('diff-tree','-r','--name-only',BASE,c).decode().split();assert d and all(p.startswith('combat/') for p in d),d[:5]
print(len(d),'fichiers changent ;',re.findall(r"m2ici>[^<]*|s\.src='[^']*'|liste\.json\?\w+",t)[:4])
if '--essai' in sys.argv: sys.exit()
git('push','origin',c+':refs/heads/main');print('ENVOYÉ',c[:9])
