import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';W=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W'];D={w['nom']:w for w in W}
for n,f in [('p41',1),('milieu',1),('sud',1),('p10',1),('est',1),('p51',1)]:
    w=D[n];p=np.array(w['P'])*[1,-1];print(n,'ds',w['ds'],'fin',np.round(p[-7:],1).tolist(),'h',np.round(w['h'][-5:],1).tolist())
w=D['RAIL'];p=np.array(w['P'])*[1,-1];print('RAIL deb',np.round(p[:7],1).tolist());print('RAIL fin',np.round(p[-7:],1).tolist(),'h',np.round(w['h'][:3],1).tolist(),np.round(w['h'][-3:],1).tolist())
# distance du bout de chaque route a l'axe d'une autre
A=[(w['nom'],np.array(w['P'])*[1,-1],np.array(w['h']),w['l']) for w in W if w['nom']!='RAIL']
for n in ['p41','p10','p37','milieu','sud','entree_19_3','est','ecole','p7','p51','p23','p36','entree_4_2']:
    p=np.array(D[n]['P'])*[1,-1];r=[]
    for m,q,h,l in A:
        if m==n: continue
        d=np.hypot(*(q-p[-1]).T);i=d.argmin()
        if d[i]<12: r.append((m,round(float(d[i]),1),'dh',round(float(h[i]-D[n]['h'][-1]),2),l))
    print(n,sorted(r,key=lambda t:t[1])[:3])
