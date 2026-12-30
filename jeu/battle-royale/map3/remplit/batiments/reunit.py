"""reunit.py : tirage_*.json -> poses.json (ce que pose_batiments.py applique) et le compte"""
import json,glob,collections
R=[];[R.extend(json.load(open(f))) for f in sorted(glob.glob('essai/tirage_*.json'),key=lambda f:int(f.split('_')[1][:-5]))]
B=collections.OrderedDict()
for n,q,g,o in R: B.setdefault((n,*q),[]).append([g[0]+(g.split()[-1] if g[0]=='p' else ''),o])
json.dump([[list(k),v] for k,v in B.items()],open('poses.json','w'),separators=(',',':'))
C=json.load(open('essai/pret/m2_carte.json'));li={(b['n'],round(b['x'],2)):b.get('lieu') for b in C['bat']};G=collections.Counter();M=collections.Counter();L=collections.defaultdict(collections.Counter)
for n,q,g,o in R:
    G[g]+=len(o);L[li.get((n,round(q[0],2)))][g.split()[0]]+=len(o)
    for m in o: M[m[0]]+=1
print(sum(M.values()),'objets,',len(B),'batiments',dict(G));print(dict(M.most_common(70)))
for k,v in sorted(L.items(),key=lambda a:-sum(a[1].values())): print(k,sum(v.values()),dict(v),end=' | ')
print()
