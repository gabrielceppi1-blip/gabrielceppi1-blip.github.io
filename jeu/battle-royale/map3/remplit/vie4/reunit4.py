"""reunit4.py : t_*.json -> poses.json, connus.json (la map d'avant nous) et le compte"""
import json,glob,collections as K
B=K.OrderedDict();T=K.Counter();RE=[];mx=0;M=K.Counter()
F=sorted(glob.glob('t_*.json'),key=lambda f:int(f[2:-5]))
for f in F:
    R,t,m,r=json.load(open(f));T.update(t);mx=max(mx,m);RE+=r
    for n,q,g,o in R: B.setdefault((n,*q),[]).append(['p'+g.split()[-1],o]);M.update(a[0] for a in o)
json.dump([[list(k),v] for k,v in B.items()],open('poses.json','w'),separators=(',',':'))
C=json.load(open('essai/pret/m2_carte.json'));json.dump({n:[[round(q[0],1),round(q[1],1)] for q in l] for n,l in C['inst'].items()},open('connus.json','w'),separators=(',',':'))
print(len(F),'parts',dict(T),'triangles au plus par batiment',mx);print(sum(M.values()),'objets',len(M),'modeles',M.most_common(12));print('restent vides',K.Counter((r[0][9:],'large %.0f'%r[3]) for r in RE).most_common(14))
