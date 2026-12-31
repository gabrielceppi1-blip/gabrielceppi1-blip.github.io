"""dents29.py : marche sur le toit de la halle (collisions) : quelles dents sont atteintes depuis le palier de l'escalier ouest, et depuis la derniere dent vers la premiere"""
import json,numpy as np,collections
P='../pret/entrepot_br_halle';a=json.load(open(P+'.json'))['assets']['entrepot_br_halle'];c=a['col'];T=np.frombuffer(open(P+'.bin','rb').read(),'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float)
E=.1;X0,Y0=-26.,-15.;NX,NY=500,300;S=collections.defaultdict(set)
for t in T:
    if t[:,2].max()<9.5: continue
    l=max(np.linalg.norm(t[i]-t[i-1]) for i in range(3));m=int(l/.07)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=i+j<=m;q=t[0]+i[w][:,None]/m*(t[1]-t[0])+j[w][:,None]/m*(t[2]-t[0]);q=q[q[:,2]>9.5]
    for x,y,z in np.unique(np.round(np.c_[(q[:,0]-X0)/E,(q[:,1]-Y0)/E,q[:,2]/.05]).astype(int),axis=0): S[(x,y)].add(z*.05)
def sols(k):
    z=sorted(S.get(k,()));return [v for i,v in enumerate(z) if all(not(v+.45<w<v+1.75) for w in z)]
C={k:sols(k) for k in S}
def va(d,chute=0.6):
    vu={d};f=[d]
    while f:
        x,y,z=f.pop()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            for v in C.get((x+dx,y+dy),()):
                k=(x+dx,y+dy,round(v,2))
                if -chute<=v-z<=.45 and k not in vu: vu.add(k);f.append(k)
    return vu
for nom,(x,y,h) in dict(palier=(-24.2,-12.2,10.65),derniere=(17.,8.,12.)).items():
    k=(round((x-X0)/E),round((y-Y0)/E));d=(*k,round(min(C[k],key=lambda v:abs(v-h)),2));v=va(d);n=collections.Counter(int((p[0]*E+X0+23)//11.5) for p in v if 0<=p[0]*E+X0+23<46);print(nom,'m2 par dent',{i:round(q*E*E) for i,q in sorted(n.items())})
