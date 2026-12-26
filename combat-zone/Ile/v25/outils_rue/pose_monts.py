"""python3 monts/pose_monts.py : puts the houses of M that are delivered in the valley. Reads remplace.json and pret/, never writes in plus21.
Gives monts/sortie/ : placements_2.json, butin_2.json, portes_2.json, plus_<maison>.json/.bin (hard links for the big ones), lum_*.webp. Can be run again each time houses arrive."""
import json,os,shutil,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';P=S+'v22/pret/';O=S+'v22/rue/monts/sortie/';D=S+'plus21/'
os.makedirs(O,exist_ok=True);J=lambda f:json.load(open(f,encoding='utf8'))
R=J(S+'v22/maisons/remplace.json');pl=J(D+'placements_2.json');bu=J(D+'butin_2.json');po=J(D+'portes_2.json')
lieux=set(sys.argv[1:]);pret={f[:-5] for f in os.listdir(P) if f.endswith('.json') and os.path.exists(P+f[:-5]+'.bin')}
fait=[r for r in R if r['neuf'] in pret and(not lieux or r['lieu'] in lieux)];ote={};neuf=set()
for r in fait:
    q=list(pl['inst'][r['vieux']][r['i']]);assert abs(q[0]-r['x'])<.05 and abs(q[1]-r['y'])<.05,r
    q[0]+=r['dx'];q[1]+=r['dz'];q[3]+=r['tour'];pl['inst'].setdefault(r['neuf'],[]).append(q);ote.setdefault(r['vieux'],set()).add(r['i']);neuf.add(r['neuf'])
for v,I in ote.items():pl['inst'][v]=[q for i,q in enumerate(pl['inst'][v]) if i not in I]
def noms(mats):
    # the names of the pictures, settled once: _col, _nor, _arm
    for k,d in mats.items():
        if k.startswith('kit_') and k!='kit_vitre':d.update(couleur=k+'_col.webp',relief=k+'_nor.webp',rugosite_metal=k+'_arm.webp')
    return mats
poids=0
for n in sorted(neuf):
    j=J(P+n+'.json');noms(j['mats']);bu.update(j.get('butin') or {});po.update(j.get('portes') or {})
    json.dump(j,open(O+'plus_'+n+'.json','w'),ensure_ascii=False);f=O+'plus_'+n+'.bin'
    if os.path.exists(f):os.remove(f)
    os.link(P+n+'.bin',f);poids+=os.path.getsize(f)
    for k in j['assets']:
        l='lum_'+k+'.webp'
        if os.path.exists(P+l):shutil.copy(P+l,O+l)
json.dump(pl,open(O+'placements_2.json','w'));json.dump(bu,open(O+'butin_2.json','w'));json.dump(po,open(O+'portes_2.json','w'))
from collections import Counter
t=Counter(r['lieu'] for r in R);c=Counter(r['lieu'] for r in fait)
print(len(fait),'maisons posées sur',len(R),'|',len(neuf),'modèles,',round(poids/1e6),'Mo |',', '.join(f'{k} {c[k]}/{t[k]}' for k in t if c[k]))
