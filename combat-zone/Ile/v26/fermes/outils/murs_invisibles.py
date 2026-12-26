"""What stops people against what one sees, model by model: points of the collision between 0.35 and 1.8 m, how far the nearest drawn surface is (doors shut included). Also the glazing: walls one sees and walks through."""
import json,glob,sys
import numpy as np
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/v26/maisons/pret/';PL=json.load(open(S+'../../fermes/places.json'));INV=json.load(open(S+'../inventaire_v26.json'))
L=[p['neuf'] for e in PL['ensembles'] for p in INV['ensembles'][e['e']]]+[e[0] for e in PL['echanges']]
def seme(T,pas):
    n=np.clip((np.linalg.norm(np.ptp(T,1),axis=1)/pas).astype(int)+1,1,80);O=[]
    for m in np.unique(n):
        u,w=[q.ravel() for q in np.meshgrid(np.linspace(0,1,m+1),np.linspace(0,1,m+1))];k=u+w<=1.0001;u,w=u[k],w[k];q=T[n==m];O.append((q[:,None,0]+u[None,:,None]*(q[:,None,1]-q[:,None,0])+w[None,:,None]*(q[:,None,2]-q[:,None,0])).reshape(-1,3))
    return np.concatenate(O)
tot=[]
MB=json.load(open(S+'../../../plus26/plus_dedans_meubles.json'))['assets'];MBB=open(S+'../../../plus26/plus_dedans_meubles.bin','rb').read();import math
def tris(a,B,ls):
    V=[]
    for l in ls:
        for p in a['parts'].get(l) or []:
            q=np.frombuffer(B,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(B,'<u4' if p['w'] else '<u2',p['i'],p['x']);V.append(q[x].reshape(-1,3,3))
    return np.concatenate(V) if V else np.zeros((0,3,3))
MT={}
for k in L:
    a=json.load(open(S+k+'.json'))['assets'][k];B=open(S+k+'.bin','rb').read();V=[]
    for l in('near','meuble'):
        for p in a['parts'].get(l) or []:
            q=np.frombuffer(B,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(B,'<u4' if p['w'] else '<u2',p['i'],p['x']);T=q[x].reshape(-1,3,3);T=T[(T[:,:,2].min(1)<2.2)&(T[:,:,2].max(1)>0)];V.append(T)
    V.append(tris(a,B,['in']))
    for it in (a.get('garni') or {}).get('l',[]):
        if it[0] not in MB:print('meuble inconnu',it[0]);continue
        if it[0] not in MT:MT[it[0]]=tris(MB[it[0]],MBB,['near'])
        g=math.radians(it[4]);s=it[5:8];T=MT[it[0]]*np.array(s);V.append(np.stack([T[...,0]*math.cos(g)-T[...,1]*math.sin(g)+it[1],T[...,0]*math.sin(g)+T[...,1]*math.cos(g)+it[2],T[...,2]+it[3]],-1))
    c=a['col'];C=np.frombuffer(B,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);C=C[(C[:,:,2].min(1)<1.8)&(C[:,:,2].max(1)>.35)];P=seme(C,.2);P=P[(P[:,2]>.35)&(P[:,2]<1.8)];v=seme(np.concatenate(V),.12);d=cKDTree(v).query(P,distance_upper_bound=3)[0]
    b=a['pied'];hors=(P[:,0]<b[0]-.05)|(P[:,0]>b[2]+.05)|(P[:,1]<b[1]-.05)|(P[:,1]>b[3]+.05) if not k.startswith(('cour','parc')) else np.ones(len(P),bool)
    f=d>.35;G={}
    for q,e in zip(P[f],d[f]):G.setdefault((round(q[0]),round(q[1])),[]).append(min(e,9))
    big=sorted(((max(e),len(e),p) for p,e in G.items() if len(e)>3),reverse=True)[:5];tot.append(f.mean())
    print(f'{k:15} points {len(P):6} à plus de 35 cm du visible {f.mean()*100:5.2f} %, dehors {(f&hors).sum()/max(1,hors.sum())*100:5.2f} %, au plus {np.minimum(d,9).max():.2f} m',' '.join(f'({p[0]},{p[1]}) {m:.2f}' for m,n,p in big))
print('moyenne',round(float(np.mean(tot))*100,2),'%')
