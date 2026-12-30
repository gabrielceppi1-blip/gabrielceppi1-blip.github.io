"""butin_route.py <pret> <data> : le butin et les coffres poses sur une chaussee ou un trottoir etaient a la hauteur de la TERRE (6 a 33 cm sous le bitume, donc caches) ; on les remonte sur la voie. A lancer APRES butin_lieux.py et coffres_fixes.py. Relancable."""
import sys,json,os,numpy as np
from voies_t import voies
P,D=[a.rstrip('/')+'/' for a in sys.argv[1:3]];V,_=voies(P,('chaussee','bordure','dalle','platelage'));V=V.astype(float);PL=json.load(open(D+'m2_placements.json'))
A=list(PL.get('coffres_fixes',[]))+[q for v in PL.get('butin_m',{}).values() for k in('coffres','butin') for q in v.get(k,[])]
G=2.;cases={}
lo,hi=np.floor(V[:,:,:2].min(1)/G).astype(int),np.floor(V[:,:,:2].max(1)/G).astype(int)
for t in np.nonzero(((hi-lo)<40).all(1))[0]:
    for i in range(lo[t,0],hi[t,0]+1):
        for j in range(lo[t,1],hi[t,1]+1): cases.setdefault((i,j),[]).append(t)
n=0;pire=0
for q in A:
    x,y,z=q[:3];c=cases.get((int(x//G),int(y//G)))
    if not c: continue
    a,b,e=V[c][:,0],V[c][:,1],V[c][:,2];d=(b[:,1]-e[:,1])*(a[:,0]-e[:,0])+(e[:,0]-b[:,0])*(a[:,1]-e[:,1]);d=np.where(abs(d)<1e-9,np.nan,d)
    u=((b[:,1]-e[:,1])*(x-e[:,0])+(e[:,0]-b[:,0])*(y-e[:,1]))/d;v=((e[:,1]-a[:,1])*(x-e[:,0])+(a[:,0]-e[:,0])*(y-e[:,1]))/d;w=1-u-v
    with np.errstate(invalid='ignore'): h=(u*a[:,2]+v*b[:,2]+w*e[:,2])[(u>=-.01)&(v>=-.01)&(w>=-.01)]
    h=h[(h>z+.03)&(h<z+.5)]
    if len(h): pire=max(pire,h.max()-z);q[2]=round(float(h.max())+.01,2);n+=1
f=D+'m2_placements.json'
with open(f+'.tmp','w',encoding='utf8') as o: json.dump(PL,o,ensure_ascii=False,separators=(',',':'))
os.replace(f+'.tmp',f);print('butin et coffres remontes sur la voie',n,'sur',len(A),'pire %.2f m'%pire)
