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
# What the readers found. Two of them may have corrected the same line: the first one is right, the second is left out when it says the same thing (or is in the list of those already judged).
ORDRE=['zombies_multi','packs_comptes','eau_quad_vue','br_carte_film','assemblage_poids','habits','poignet','montagnes','moi'];JUGE=json.load(open(S+'v17/final/juge.json')) if __import__('os').path.exists(S+'v17/final/juge.json') else []
norm=lambda s:''.join(s.split())
for k in ORDRE:
    for j in [S+'v17/final/corr_%s.json'%k]:
        if not __import__('os').path.exists(j): continue
        for f,o,x in json.load(open(j,encoding='utf8')):
            p=R+f.split('/')[-1];s=open(p,encoding='utf8').read();n=s.count(o)
            if len(x)>len(o) and norm(x) in norm(s): print('déjà fait',k,f,o[:70].replace('\n','⏎'));continue
            if n==1: open(p,'w',encoding='utf8').write(s.replace(o,x));continue
            if n==0 and norm(x) in norm(s): print('déjà fait',k,f,o[:70].replace('\n','⏎'));continue
            if [k,f,o[:60]] in JUGE: print('jugé',k,f,o[:70].replace('\n','⏎'));continue
            print('À REPRENDRE',k,f,n,'fois :',o[:160].replace('\n','⏎'))
