"""normales_br.py : repare dans pret/ les normales nulles (un pixel sans normale peut noircir toute l'image). A relancer apres kit_br.py ou bat_br.py ; sans effet la 2e fois."""
import json,glob,os,numpy as np
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/pret/';t=0
for f in sorted(glob.glob(P+'*.json')):
    j=json.load(open(f));
    if 'assets' not in j: continue
    b=bytearray(open(f[:-5]+'.bin','rb').read());k=0
    for a in j['assets'].values():
        for ps in a['parts'].values():
            for p in ps:
                N=np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4).copy();z=np.nonzero(np.abs(N[:,:3].astype(int)).sum(1)<40)[0]
                if not len(z): continue
                V=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);X=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3);w=np.cross(V[X[:,1]]-V[X[:,0]],V[X[:,2]]-V[X[:,0]]);s=set(z.tolist())
                for i in z: N[i,:3]=(0,0,127)
                for q,n in zip(X,w):
                    for i in q:
                        l=np.linalg.norm(n)
                        if i in s and l>1e-9: N[i,:3]=np.round(n/l*127)
                b[p['r']:p['r']+p['n']*4]=N.tobytes();k+=len(z)
    if k: open(f[:-5]+'.bin','wb').write(b);t+=k
print('normales reparees',t)
