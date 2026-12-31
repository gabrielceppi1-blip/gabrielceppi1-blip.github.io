"""murets.py [fichier reseau] : un mur de pont coupe-t-il une route ? (segments solides contre axes des voies)"""
import json,sys,numpy as np
R=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'o/m2_reseau.json'));W=R['W'];so=np.array([a[:4] for a in R['solides']],float);hs=[a[4:] for a in R['solides']];print(len(so),hs[0]);n=0
for w in W:
    p=np.array(w['P'],float);h=np.array(w['h']);a,b=p[:-1],p[1:]
    for i,s in enumerate(so):
        c,d=s[:2],s[2:]
        if min(np.hypot(*(p-c).T).min(),np.hypot(*(p-d).T).min())>14: continue
        r=b-a;q=d-c;den=r[:,0]*q[1]-r[:,1]*q[0];den=np.where(abs(den)<1e-9,1e-9,den);t=((c-a)[:,0]*q[1]-(c-a)[:,1]*q[0])/den;u=((c-a)[:,0]*r[:,1]-(c-a)[:,1]*r[:,0])/den;k=np.flatnonzero((t>=0)&(t<=1)&(u>=-.02)&(u<=1.02))
        for j in k: n+=1;print(w['nom'],'a',j,'/',len(p),[round(float(p[j][0])),round(float(-p[j][1]))],'route',round(float(h[j]),1),'mur',hs[i],'long',round(float(np.hypot(*q)),1))
print(n,'coupes')
