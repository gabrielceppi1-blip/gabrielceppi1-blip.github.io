import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';M=json.load(open(S+'final/etat/data/m2_modeles.json'));o={}
for p in M['paquets'].values():
    for n,a in p['assets'].items():
        L=a['parts'].get('near') or a['parts'].get('moyen') or next(iter(a['parts'].values()),[])
        if L and 'mn' in L[0]: mn=np.min([l['mn'] for l in L],0);mx=np.max([np.add(l['mn'],l['sz']) for l in L],0);o[n]=[[round(float(v),2) for v in mn],[round(float(v),2) for v in mx],bool(a.get('col'))]
json.dump(o,open('dims.json','w'));print(len(o),len(M['ou']))
