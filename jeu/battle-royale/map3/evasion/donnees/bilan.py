import json,math,numpy as np,os
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/evasion/';z=np.load(D+'essai/dist.npz');PL=json.load(open(D+'PLACES.json'));R=1280
for p in PL: print(p['nom'],(p['x'],p['y']),{k:round(float(z[k][R-p['y'],p['x']+R])) for k in z.files},'centre du cercle',round(math.hypot(p['x']-120,p['y']-50)))
q=json.load(open(D+'../reperes/PLACES.json'))
for p in PL: print(p['nom'],min((round(math.hypot(p['x']-a['x'],p['y']-a['y'])),a['nom']) for a in q))
P=D+'essai/etat/pret/';M=json.load(open(P+'ev_marque.json'))['inst'];PQ=json.load(open(P+'m2_paquets.json'));T={}
for n,L in M.items():
    k=PQ[n][0];a=json.load(open(P+k+'.json'))['assets'][n]['parts']
    for l in a: T[l]=T.get(l,0)+sum(x['i'] for x in a[l])//3*len(L)
    if not n.startswith('ev_'): print(n,k,sum(x['i'] for x in a['near'])//3,end=' ; ')
print('\ntriangles',T,'modele ev_kit %.2f Mo'%(os.path.getsize(D+'pret/ev_kit.bin')/1e6),'images ev %.2f Mo'%(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('webp'))/1e6))
F={x[0] for x in json.load(open(D+'essai/etat/data/fichiers.json'))};j=json.load(open(D+'pret/ev_kit.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};need={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v};print('images absentes de fichiers.json',sorted(need-F))
