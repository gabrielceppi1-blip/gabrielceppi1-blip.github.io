"""pres.py modele x y z [r] : triangles solides et visibles d'un batiment pres d'un point du monde (metres), sur final/etat"""
import sys,json,math,numpy as np
P='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/';n=sys.argv[1];w=np.array([float(v) for v in sys.argv[2:5]]);r=float(sys.argv[5]) if len(sys.argv)>5 else 1.
K=json.load(open(P+'pret/m2_paquets.json'))[n][0];A=json.load(open(P+'pret/'+K+'.json'))['assets'][n];b=open(P+'pret/'+K+'.bin','rb').read();I=json.load(open(P+'data/m2_placements.json'))['inst'][n]
q=min(I,key=lambda q:np.hypot(q[0]-w[0],q[1]-w[1]));a=math.radians(q[3]);d=w-np.array(q[:3]);l=np.array([d[0]*math.cos(a)+d[1]*math.sin(a),-d[0]*math.sin(a)+d[1]*math.cos(a),d[2]]);print('local',l.round(2),'col',A['col'])
def pres(T,nom):
    c=np.clip(l,T.min(1),T.max(1));e=np.linalg.norm(c-l,axis=1);k=np.where(e<r)[0];print(nom,len(T),'pres',len(k))
    for i in k[np.argsort(e[k])][:12]:
        t=T[i];N=np.cross(t[1]-t[0],t[2]-t[0]);s=np.linalg.norm(N);print('  ',e[i].round(2),'min',t.min(0).round(2),'max',t.max(0).round(2),'n',(N/(s+1e-9)).round(1))
c=A['col']
T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);T=np.stack([T[...,0],-T[...,2],T[...,1]],-1) if '--y' in sys.argv else T;pres(T,'solide')
V=[]
for p in A['parts']['near']+A['parts'].get('in',[]):
    if 'mn' not in p: continue
    q_=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3] if p.get('w') is not None else None
    ix=np.frombuffer(b,'<u4' if p.get('w') else '<u2',p['i'],p['x']);v=q_/65535.*np.array(p['sz'])+np.array(p['mn']);V.append(v[ix].reshape(-1,3,3))
pres(np.concatenate(V),'visible')
