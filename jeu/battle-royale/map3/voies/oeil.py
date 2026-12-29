import json,numpy as np
d=json.load(open('neuf.json'));print(type(d),list(d.keys())[:10] if isinstance(d,dict) else len(d))
L=d if isinstance(d,list) else d.get('voies') or d.get('W') or list(d.values())[0]
for w in L:
    n=w.get('nom') or w.get('n')
    if n in ('p41','milieu','RAIL'):
        p=np.array(w.get('P') or w.get('p') or w.get('pts'));print(n,list(w.keys()),len(p),'deb',np.round(p[:4],1).tolist(),'fin',np.round(p[-4:],1).tolist())
