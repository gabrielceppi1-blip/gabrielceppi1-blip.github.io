import json,numpy as np
from scipy.spatial import cKDTree
C=json.load(open('essai/pret/m2_carte.json'));DI=json.load(open('../plein/dims.json'));pi=np.load('../voies/tenu_exact.npz')['pieds'];L=np.array(json.load(open('ligne.json'))['voie']);K=cKDTree(L[:,:2]);R={1:[],-1:[],0:[]}
F=[(b['n'],b['x'],b['y'],b['z'],b['tour']) for b in C['bat']]+[(n,*q[:4]) for n,l in C['inst'].items() if n.startswith('entrepot') for q in l if q[2]>-100]
for n,x,y,z,a in F:
    if n not in DI or min(np.array(DI[n][1][:2])-DI[n][0][:2])<5 or a%90<8 or a%90>82: continue
    A,B=DI[n][:2];g=np.stack(np.meshgrid(np.linspace(A[0],B[0],15),np.linspace(A[1],B[1],15)),-1).reshape(-1,2)
    for s in R: c,t=np.cos(np.radians(a*s)),np.sin(np.radians(a*s));i=np.round(1280-(y+g[:,0]*t+g[:,1]*c)).astype(int).clip(0,2560);j=np.round(x+g[:,0]*c-g[:,1]*t+1280).astype(int).clip(0,2560);R[s].append(pi[i,j].mean())
print('sens de la boite',{s:round(float(np.mean(v)),2) for s,v in R.items()},len(R[1]))
for m in(320,326,693,709,1135,1880,1900,2689,2740): o=sorted((round(float(np.hypot(q[1]-L[m,0],q[2]-L[m,1])),1),q[0],round(q[3]-L[m,2],1),round(q[4])) for q in [(n,*q[:4]) for n,l in C['inst'].items() for q in l if q[2]>-100 and not n.startswith(('buisson','sapin','arbre','dt_herbe','rocher','ca_buis'))]+[f for f in F] if abs(q[1]-L[m,0])<45 and abs(q[2]-L[m,1])<45);print(m,[t for t in o if t[0]<14 or t[1].startswith('entrepot')][:7],'pieds a moins de 2,5 m :',int(sum(pi[int(round(1280-y)),int(round(x+1280))] for x in np.arange(L[m,0]-2.5,L[m,0]+2.6) for y in np.arange(L[m,1]-2.5,L[m,1]+2.6))))
