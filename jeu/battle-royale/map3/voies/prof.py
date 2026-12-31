import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';d=json.load(open(S+'voies/o/m2_reseau.json'));D={w['nom']:w for w in d['W']};z=np.load('base.npz');H=z['H']
for n in ['p24','p71','p47','passage']:
    w=D[n];p=np.array(w['P'])*[1,-1];h=np.array(w['h']);print(n,'L',w['L'],[round(v,1) for v in h[::5]],'sol',[round(float(H[int(round(1280-y)),int(round(x+1280))]),1) for x,y in p[::5]])
    print('  croix',[(c['a'],c['b'],round(c['ka']),round(c['kb'])) for c in d['croix'] if n in (c['a'],c['b'])]);
    for m,q in D.items():
        if m==n: continue
        P=np.array(q['P'])*[1,-1];dd=np.hypot(P[:,None,0]-p[None,:,0],P[:,None,1]-p[None,:,1]);i,j=np.unravel_index(dd.argmin(),dd.shape)
        if dd[i,j]<3: print('  touche',m,'a',j,'m, hauteur',round(q['h'][i],1))
