import json,numpy as np
W=json.load(open('test/pret/m2_reseau.json'))['W']
for w in W:
    p=np.array(w['P'])*[1,-1]
    if np.hypot(*(p-[620,606]).T).min()<6: print(w['nom'],w['genre'],w['l'],len(p),p[0].round(),p[-1].round())
for w in W:
    if w['nom'].startswith('entree'): p=np.array(w['P'])*[1,-1];print(w['nom'],w['l'],len(p),p[0].round(),p[-1].round())
print([ (r['nom'],r['l'],r['genre'],len(r['pts'])) for r in json.load(open('neuf.json')) if r['nom'] in('p37','p56','p8','p31')])
