import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';W=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W']
B=json.load(open(S+'serre/bords.json')) if 0 else None
out=[]
for w in W:
    p=np.array(w['P'],float);h=np.array(w['h'],float);ds=w['ds']
    if len(p)<6: continue
    t=np.unwrap(np.arctan2(*np.diff(p,axis=0).T[::-1]));k=max(1,int(round(6/ds)))
    if len(t)<=k: continue
    a=np.abs(t[k:]-t[:-k]);i=0
    while i<len(a):
        if a[i]>np.radians(50):
            j=i
            while j<len(a) and a[j]>np.radians(50): j+=1
            m=i+int(a[i:j].argmax());q=p[min(len(p)-1,m+k//2)];out.append((round(np.degrees(a[i:j].max())),w['nom'],round(m*ds),round(w['L']) if w.get('L') else 0,round(float(q[0])),round(float(-q[1]))));i=j
        else: i+=1
out.sort(reverse=True);print(len(out),'coudes de plus de 50 degrés sur 6 m');[print(o) for o in out]
