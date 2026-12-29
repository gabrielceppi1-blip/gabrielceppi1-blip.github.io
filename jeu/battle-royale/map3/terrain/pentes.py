"""pentes.py : pentes des routes et profil du rail, lus dans pret/m2_reseau.json"""
import json,numpy as np,os
P=os.path.dirname(os.path.abspath(__file__))+'/../pret/';J=json.load(open(P+'m2_reseau.json'));tot={};L=[]
for w in J['W']:
    h=np.array(w['h']);p=np.array(w['P']);d=np.hypot(*np.diff(p,axis=0).T);s=np.abs(np.diff(h))/np.maximum(d,1e-6);g=w['genre'];t=tot.setdefault(g,np.zeros(5));t+=[d.sum(),d[s>.09].sum(),d[s>.12].sum(),d[s>.15].sum(),d[s>.2].sum()]
    # la plus longue suite au-dessus de 9 %
    m=c=0
    for a,b in zip(s,d): c=c+b if a>.0905 else 0;m=max(m,c)
    if g!='rail' and s.max()>.092: L.append((round(float(s.max()*100)),round(float(m)),w['nom'],g,round(float(d.sum()))))
    if g=='rail':
        f=np.array([int(c) for c in w['f']])[:len(d)];print('rail',{k:round(float(d[f==k].sum())) for k in range(4)},'ponts',[round((b-a)*w['ds']) for a,b in w['ponts']],'tunnels',[round((b-a)*w['ds']) for a,b in w['tunnels']],'pente max %.3f'%s.max())
for g,t in tot.items(): print(g,'long %d m ; plus de 9 %% : %d ; 12 : %d ; 15 : %d ; 20 : %d'%tuple(t))
print(len(L),'routes au-dessus de 9 %',sorted(L,reverse=True)[:40])
