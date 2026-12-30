"""gabarit.py : solides de batiments dans le gabarit du train (1,75 m de chaque cote, de 0,5 a 4,9 m au-dessus du rail), + le voyageur debout (jusqu'a 4 m)"""
import json,math,numpy as np
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/';V=np.array(json.load(open(P+'../../train/ligne.json'))['voie']);I=json.load(open(P+'data/m2_placements.json'))['inst'];K=json.load(open(P+'pret/m2_paquets.json'));J={};B={}
from scipy.spatial import cKDTree
t=np.gradient(V[:,:2],axis=0);t/=np.linalg.norm(t,axis=1)[:,None];KD=cKDTree(V[:,:2]);O={}
for n in I:
    k=K.get(n,[None])[0]
    if not k: continue
    if k not in J:
        try: J[k]=json.load(open(P+'pret/'+k+'.json'))['assets'];B[k]=np.memmap(P+'pret/'+k+'.bin',np.uint8,'r')
        except Exception: J[k]={}
    a=J[k].get(n)
    if not a or not (a.get('col') or {}).get('n'): continue
    c=a['col'];T=None
    for q in I[n]:
        if q[2]<-100: continue
        b=a.get('taille') or [-6,-6,0,6,6,6];r=max(abs(v) for v in(b[0],b[1],b[3],b[4]))*1.42*(q[4] if len(q)>4 else 1)
        if KD.query(q[:2])[0]>r+2: continue
        if T is None:
            raw=B[k][c['p']:c['p']+c['n']*36].tobytes()
            if len(raw)<c['n']*36: break
            T=np.frombuffer(raw,'<f4').reshape(-1,3,3).astype(float)
        w=math.radians(q[3]);s=q[4] if len(q)>4 else 1;p=T*s;W=np.stack([q[0]+p[...,0]*math.cos(w)-p[...,1]*math.sin(w),q[1]+p[...,0]*math.sin(w)+p[...,1]*math.cos(w),q[2]+p[...,2]],-1)
        u=np.random.default_rng(1).dirichlet((1,1,1),24);S=np.einsum('sk,tkc->tsc',u,W).reshape(-1,3);S=np.concatenate([S,W.reshape(-1,3)]);d,i=KD.query(S[:,:2],distance_upper_bound=2.5);g=np.isfinite(d);S,i=S[g],i[g]
        lat=abs((S[:,0]-V[i,0])*-t[i,1]+(S[:,1]-V[i,1])*t[i,0]);h=S[:,2]-V[i,2];z=(lat<1.75)&(h>.55)&(h<4.9)
        if z.any(): O[(n,round(q[0]),round(q[1]))]=(int(z.sum()),'metres %d-%d'%(i[z].min(),i[z].max()),'haut %.1f-%.1f'%(h[z].min(),h[z].max()),'cote %.2f'%lat[z].min())
for k,v in sorted(O.items(),key=lambda t:-t[1][0]): print(k,v)
