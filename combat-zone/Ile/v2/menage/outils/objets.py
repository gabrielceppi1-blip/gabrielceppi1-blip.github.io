# every object of the packs: is its name said anywhere (code, places, sheets)? and what would go with it
import json,os,re,glob
S='/tmp/claude-0/s/676820219990/scratchpad'; P=S+'/v2/menage/etude/page/'; T=json.load(open(S+'/v2/menage/etude/tailles.json')); SRC=S+'/v2/Tout192/'
packs={}
for f in sorted(os.listdir(P)):
    if f.endswith('.json'):
        d=open(P+f,'rb').read()
        if d.startswith(b'{"assets"'): packs[f[:-5]]=json.loads(d)
code='\n'.join(open(f,encoding='utf8').read() for f in glob.glob(SRC+'*.js'))+open(SRC+'page.html',encoding='utf8').read()
data={f:open(P+f,encoding='utf8').read() for f in sorted(os.listdir(P)) if f.endswith('.json') and f[:-5] not in packs}
cw=set(re.findall(r'[A-Za-z0-9_\-]+',code)); dw={f:set(re.findall(r'[A-Za-z0-9_\-]+',t)) for f,t in data.items()}
import collections
A=collections.OrderedDict()
for p,j in packs.items():
    for n,a in j['assets'].items(): A.setdefault(n,[]).append(p)
print(len(packs),'packs',len(A),'objets; doubles:',{n:p for n,p in A.items() if len(p)>1})
# weight of each asset in its bin
def poids(p,a):
    s=0
    for l in a['parts'].values():
        for q in l:
            if not isinstance(q,dict): continue
            s+=q.get('n',0)*(8+4+8)+(q.get('n',0)*8 if 'l' in q else 0)+(q.get('n',0)*4 if 'k' in q else 0)+q.get('i',0)*(4 if q.get('w') else 2)
    s+=a.get('col',{}).get('n',0)*36 if isinstance(a.get('col'),dict) else 0
    return s
R=[]
for n,pp in A.items():
    ou=[f for f in dw if n in dw[f]]; c=n in cw
    if not c and not ou: R.append((pp[-1],n,round(poids(pp[-1],packs[pp[-1]]['assets'][n])/1e6,3)))
print('jamais dits',len(R)); by=collections.defaultdict(list)
for p,n,w in R: by[p].append(f'{n}:{w}')
for p,l in by.items(): print(p,len(l),'/',len(packs[p]['assets']),' '.join(l)[:1500])
print('fiches',{f:len(t) for f,t in data.items()})
json.dump([ (p,n) for p,n,w in R],open(S+'/v2/menage/etude/jamais_dits.json','w'))
