import json,numpy as np,tisse as TS
W=json.load(open('etat_31/pret/m2_reseau.json'))['W'];o=[];T=[]
for w in W:
    p=np.array(w['P'])*[1,-1]
    if len(p)<8: continue
    t=np.gradient(p,axis=0);t/=np.hypot(*t.T)[:,None];n=np.stack([-t[:,1],t[:,0]],1);h=w['l']/2;a=np.stack(TS.T(*(p+n*h).T),1);b=np.stack(TS.T(*(p-n*h).T),1);r=np.hypot(*(a-b).T)/w['l'];q=np.stack(TS.T(*p.T),1);d=np.hypot(*(q-[165,70]).T)<822;r=r[d]
    if len(r): o.append((round(float(np.percentile(r,5)),2),round(float((r<.8).mean()),2),w['nom'],len(r)));T.append(r)
o.sort();T=np.concatenate(T);print('largeur gardee : part sous 80 %',round(float((T<.8).mean()),3),'sous 60 %',round(float((T<.6).mean()),3));print(o[:22])
