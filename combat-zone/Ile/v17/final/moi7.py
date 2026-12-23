# What the assembly of the V1.7 adds by itself: the version everywhere, and what the last readings find (corr_*.json).
import sys,re,glob,json; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1];S='/tmp/claude-0/s/676820219990/scratchpad/'
n=0
for f in glob.glob(R+'*.js')+glob.glob(R+'page.html')+glob.glob(R+'*.json')+glob.glob(R+'*.py'):
    t=open(f,encoding='utf8').read();u=re.sub(r'(?<![0-9.])([vV])1\.6(?![0-9.])',r'\g<1>1.7',t)
    u=u.replace("+'-6'","+'-7'")
    if u!=t: open(f,'w',encoding='utf8').write(u);n+=1;print('version',f.split('/')[-1])
assert n
for j in sorted(glob.glob(S+'v17/final/corr_*.json')):
    par={}
    for f,o,x in json.load(open(j,encoding='utf8')): par.setdefault(f,[]).append((o,x))
    for f in par: ed(R+f,par[f])
