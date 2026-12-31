import json,numpy as np
B='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes/base/'
W=json.load(open(B+'m2_reseau.json'))['W'];print(list(W[0].keys()))
for w in W:
    p=np.array(w['P'])*[1,-1];L=np.hypot(*np.diff(p,axis=0).T).sum();f=''.join(w['f']) if isinstance(w['f'],list) else w['f'];print(w['nom'],'l',w['l'],'rail' if w['rail'] else '','L',round(L),p[0].round().astype(int).tolist(),p[len(p)//2].round().astype(int).tolist(),p[-1].round().astype(int).tolist(),{c:f.count(c) for c in set(f)})
