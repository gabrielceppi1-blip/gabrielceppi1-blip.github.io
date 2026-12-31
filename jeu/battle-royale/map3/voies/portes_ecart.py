"""portes_ecart.py : a chaque porte de ville, la route neuve est-elle bien en face de la rue de la ville ? (ecart en m, angle)"""
import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';W=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W'];PO=json.load(open('portes.json'));NE={w['nom'] for w in json.load(open('neuf.json'))}
V=[(w['nom'],np.array(w['P'])*[1,-1],np.array(w['h']),w['l']) for w in W if w['nom'] not in NE and not w['rail']];N=[(w['nom'],np.array(w['P'])*[1,-1],np.array(w['h']),w['l']) for w in W if w['nom'] in NE and not w['rail']]
def ang(u,v): return round(abs(np.degrees(np.arctan2(u[0]*v[1]-u[1]*v[0],u@v))))
B=[]
for g in PO:
    c=np.array([g['x'],g['y']]);b=min(((np.hypot(*(p[e]-c)),n,e,p,h,l) for n,p,h,l in V for e in(0,-1)),key=lambda t:t[0]);a=min(((np.hypot(*(p[e]-c)),n,e,p,h,l) for n,p,h,l in N for e in(0,-1)),key=lambda t:t[0])
    if b[0]>12: b=min(((np.hypot(*(p-c).T).min(),n,int(np.hypot(*(p-c).T).argmin()),p,h,l) for n,p,h,l in V),key=lambda t:t[0])
    p=b[3] if b[2]==0 else b[3][::-1] if b[2]==-1 else b[3];q=a[3] if a[2]==0 else a[3][::-1]
    hv=b[4][b[2]];hn=a[4][a[2]];k=lambda p,i:p[min(i,len(p)-1)]
    dv=k(p,3)-k(p,14);dn=k(q,14)-k(q,3);cr=max([ang(p[i+1]-p[i],p[i+5]-p[i+4]) for i in range(min(12,len(p)-6))]+[0]);B.append((round(float(np.hypot(*(p[0]-q[0]))),1),ang(dv,dn),cr,round(float(hn-hv),2),b[1],a[1],g['lieu'],round(g['x']),round(g['y']),round(a[0],1)))
B.sort(key=lambda t:-(t[0]*12+t[1]+t[2]*.6));print('ecart m, angle rue/route, crochet de la rue, marche');[print(*b) for b in B if b[0]>1.5 or b[1]>45 or b[2]>45 or abs(b[3])>.25];print(len(B),'portes')
