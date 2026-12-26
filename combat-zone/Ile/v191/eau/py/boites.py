"""the box (metres, x east y north z up) of every kind of object of the map"""
from lire import *
import glob,os
BX={}
for f in sorted(glob.glob(F+'*.json')):
    n=os.path.basename(f)
    if os.path.getsize(f)<200 or n.startswith(('placements','butin','portes','heros','perso','anim')): continue
    try: d=json.load(open(f))
    except Exception: continue
    if not isinstance(d,dict) or 'assets' not in d: continue
    for k,a in d['assets'].items():
        p=a.get('parts',{}).get('near') or a.get('parts',{}).get('far')
        if not p: continue
        q=[x for x in p if 'mn' in x]
        if not q: continue
        mn=np.min([x['mn'] for x in q],0); mx=np.max([np.array(x['mn'])+x['sz'] for x in q],0); BX.setdefault(k,(mn.tolist(),mx.tolist()))
if __name__=='__main__':
    print(len(BX)); miss=[k for k in PL['inst'] if k not in BX]; print('sans boite',miss)
    for k in('digue','tunnel','quai','jetee','cargo','viaduc','pile','maison','mat_tyro','grillage','muret','palissade','cloture_bois'): print(k,[[round(v,1) for v in q] for q in BX.get(k,[[],[]])])
    for k in('helis','shops','duel','vehicules','cibles','fils','grues','quads','dalles','mouettes','demi'): print(k,str(PL[k])[:260])
