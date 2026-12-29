import json,glob,os,collections
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vite/tout31/pret/'
C=json.load(open(P+'m2_carte.json'))['inst'];K={}
ex=None
for f in glob.glob(P+'*.json'):
    if os.path.basename(f).startswith(('m2_','entrepot_')): continue
    try:j=json.load(open(f))
    except Exception: continue
    if not isinstance(j,dict) or not isinstance(j.get('assets'),dict): continue
    for n,a in j['assets'].items():
        K[n]=(os.path.basename(f)[:-5],a)
        if ex is None and 'near' in a['parts']: ex=(n,a,list(j['mats'].items())[:2])
print(json.dumps(ex)[:900]);G=collections.defaultdict(list)
for n,(f,a) in sorted(K.items()):
    if n.startswith(('entrepot','mo_','arbre','sapin')): continue
    t=a.get('taille');
    if not t: continue
    w=[round(t[3+i]-t[i],1) for i in range(3)]
    if max(w)>6: continue
    tr=sum(p.get('ni',p.get('n',0)) for p in a['parts'].get('near',[]))//3
    G[f].append('%s %gx%gx%g t%d n%d'%(n,*w,tr,len(C.get(n,[]))))
for f,L in G.items(): print('['+f+']',' ; '.join(L))
