"""trie_lods.py : garde un solide « dessin simple » s'il ote un mur invisible mesure (marche_avant), ou s'il ne coute presque rien (< 3000 triangles en plus sur la map)"""
from marche import *;import glob,collections
A=json.load(open('marche_avant.json'));c=collections.Counter();[c.update({r[1]:r[0]}) for r in A['invisibles']];L={}
for f in glob.glob('lods_[0-9].json'): L.update(json.load(open(f)))
n=lambda m,l:sum(p['i']//3 for p in KIT[m][1]['assets'][m]['parts'][l]);G={};non=[]
for m,v in L.items():
    d=(n(m,v['lod'])-len(col(m)))*len(INST[m])
    if d<3000 or c[m]*400>d: G[m]=v
    else: non.append((d,c[m],m))
json.dump(G,open('lods_0.json','w'));[os.remove(f'lods_{i}.json') for i in(1,2)]
print('gardes',len(G),'contacts invisibles',sum(c[m] for m in G),'laisses',sorted(non)[::-1][:40]);print('plus gros restes hors lods',[x for x in c.most_common(60) if x[0] not in G][:45])
