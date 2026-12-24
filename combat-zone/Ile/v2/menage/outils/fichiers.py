import json,os,re,glob,collections,hashlib
S='/tmp/claude-0/s/676820219990/scratchpad'; P=S+'/v2/menage/etude/page/'; T=json.load(open(S+'/v2/menage/etude/tailles.json')); SRC=S+'/v2/Tout192/'
code='\n'.join(open(f,encoding='utf8').read() for f in sorted(glob.glob(SRC+'*.js')))+open(SRC+'page.html',encoding='utf8').read()
par=collections.defaultdict(list); allj={}
for f in os.listdir(P):
    if f.endswith('.json'):
        t=open(P+f,encoding='utf8').read(); allj[f]=t
        for m in set(re.findall(r'"([^"]+\.(?:webp|bin|mp3))"',t)): par[m].append(f)
lit=set(re.findall(r"[`'\"/(]([^`'\"$]{1,80}\.(?:webp|bin|mp3|json|glb|webm|woff2))[`'\")]",code))
tem=[re.split(r'\$\{[^}]*\}',m) for m in re.findall(r"`([^`]{1,120}\.(?:webp|bin|mp3|json|glb|webm|woff2))`",code) if '${' in m]
tem=[(re.compile('.*'.join(map(re.escape,q))),q) for q in tem if any(len(x)>4 for x in q[:-1])]
mots=set(re.findall(r"[A-Za-z0-9_]+",code))
G=collections.defaultdict(list)
for n,(z,b) in T.items():
    if n in lit: G['dit'].append(n); continue
    if n in par: G['matiere'].append(n); continue
    q=[t for r,t in tem if r.fullmatch(n)]
    b0=n.rsplit('.',1)[0]
    if q: G['gabarit '+str(q[0])].append(n); continue
    if b0 in mots: G['mot'].append(n); continue
    G['RIEN'].append(n)
for k,L in sorted(G.items(),key=lambda x:-sum(T[n][0] for n in x[1])): print(k,len(L),round(sum(T[n][0] for n in L)/1e6,2),'' if k=='matiere' else ' '.join(f"{n}:{T[n][0]//1000}" for n in sorted(L,key=lambda n:-T[n][0]))[:2600 if k=='RIEN' else 900])
H=collections.defaultdict(list)
for n in T: H[hashlib.md5(open(P+n,'rb').read()).hexdigest()].append(n)
D=[v for v in H.values() if len(v)>1]; print('DOUBLES',len(D),round(sum(T[v[0]][0]*(len(v)-1) for v in D)/1e6,2),'Mo')
for v in sorted(D,key=lambda v:-T[v[0]][0]*(len(v)-1))[:60]: print(' ',T[v[0]][0]//1000,'Ko x',len(v),' '.join(v)[:230])
