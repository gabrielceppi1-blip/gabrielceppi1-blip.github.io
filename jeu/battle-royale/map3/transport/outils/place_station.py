import json,math,numpy as np
from scipy import ndimage as nd
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=Q+'final/etat/pret/';C=json.load(open(P+'m2_carte.json'));J=json.load(open(P+'m2_jeu.json'));RS=json.load(open(P+'m2_reseau.json'))
_t=open(Q+'beton/donnees/lieu_bf.py',encoding='utf8').read();import gzip;N,R_=2561,1280;exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);H,_=lis_sol(P+'m2_sol.bin.gz',C)
W=RS['W'];print(len(W),{k:type(v).__name__ for k,v in W[0].items()},[ (w.get('l'),w.get('t'),w.get('rail')) for w in W[:4]])
occ=np.zeros((N,N),bool);I=lambda x,y:(int(round(R_-y)),int(round(x+R_)))
for n,L in C['inst'].items():
    if n.startswith(('arbre','sapin','buisson','rocher','souche')): continue
    r=14 if n.startswith('entrepot') else 4
    for q in L: i,k=I(q[0],q[1]);occ[max(0,i-r):i+r+1,max(0,k-r):k+r+1]=1
rt=np.zeros((N,N),bool);tg=[]
for w in W:
    A=np.array([(p[0],-p[1]) for p in w['P']])
    for a,b in zip(A,A[1:]):
        m=max(1,int(np.hypot(*(b-a))))
        for t in range(m): p=a+(b-a)*t/m;i,k=I(*p);rt[min(max(i,0),N-1),min(max(k,0),N-1)]=1;w.get('rail') or tg.append((*p,*((b-a)/(np.hypot(*(b-a))+1e-9)),w.get('l') or 0))
dr=nd.distance_transform_edt(~rt);do=nd.distance_transform_edt(~occ);O=[]
for x,y,tx,ty,l in tg[::3]:
    if math.hypot(x-106,y+95)>420: continue
    for s in(1,-1):
        nx,ny=-ty*s,tx*s;cx,cy=x+nx*17.5,y+ny*17.5;G=[(cx+nx*a+tx*b,cy+ny*a+ty*b) for a in range(-11,14,3) for b in range(-15,16,3)];Z=np.array([H[I(*g)] for g in G]);ii=[I(*g) for g in G]
        if min(dr[i] for i in ii)<5 or min(do[i] for i in ii)<3: continue
        zr=H[I(x,y)];e=np.ptp(Z)+1.5*abs(np.median(Z)-zr);O.append((round(float(e),2),round(cx,1),round(cy,1),round(math.degrees(math.atan2(ny,nx)),1),round(float(np.median(Z)),2),round(float(zr),2),l,round(math.hypot(x-106,y+95))))
O.sort();v=[]
for o in O:
    if all(math.hypot(o[1]-q[1],o[2]-q[2])>30 for q in v): v.append(o)
print(len(O));[print(o) for o in v[:12]]
