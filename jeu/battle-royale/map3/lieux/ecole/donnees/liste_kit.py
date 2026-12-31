"""liste_kit.py fichier.json… : nom, triangles pres/moyen/loin, boite x0..x1 y0..y1 z0..z1, matieres"""
import json,sys
import numpy as np
for f in sys.argv[1:]:
    j=json.load(open(f));print('==',f.split('/')[-1],'butin' , str(j['butin'])[:60])
    for n,a in j['assets'].items():
        P=a['parts'];mn=np.full(3,9e9);mx=-mn
        for p in P.get('near',[])+P.get('in',[]):
            mn=np.minimum(mn,p['mn']);mx=np.maximum(mx,np.array(p['mn'])+p['sz'])
        t=lambda l:sum(p['i'] for p in P.get(l,[]))//3
        print(n,'/'.join(str(t(l)) for l in P),'%.2f..%.2f %.2f..%.2f %.2f..%.2f'%(mn[0],mx[0],mn[1],mx[1],mn[2],mx[2]),[k for k in a if k!='parts'] if n==list(j['assets'])[0] else '')
