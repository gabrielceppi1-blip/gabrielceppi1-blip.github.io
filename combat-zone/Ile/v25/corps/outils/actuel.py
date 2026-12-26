import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
import json,numpy as np,pickle
from PIL import Image
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'
DT=np.dtype([('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('_','u1')])
import glob
for s,n,X in(('h','soldat','/tmp/claude-0/s/676820219990/scratchpad/v191/corps/f/'),('f','femme','/tmp/claude-0/s/676820219990/scratchpad/plus192/')):
    g=glob.glob(X+f'heros_{n}.json') or glob.glob('/tmp/claude-0/s/676820219990/scratchpad/v191/femme/**/heros_femme.json',recursive=True);X=g[0].rsplit('/',1)[0]+'/';d=json.load(open(X+f'heros_{n}.json'));b=open(X+f"perso_heros_{n if n=='femme' else 'soldat2'}.bin",'rb').read();print({k:v for k,v in d.items() if k not in('g','os','inv','tete')} if len(str(d))<9e9 else 0);L=[]
    for k,g in enumerate(d['g']):
        a=np.frombuffer(b,DT,g['nv'],g['v']);f=np.frombuffer(b,'<u4' if g['big'] else '<u2',g['ni'],g['i']).reshape(-1,3).astype(int);P=a['p']/32767*2.5;t=a['t']/65535.;pg='ab'[k];im=Image.open(X+f'heros_{n}_{pg}_c.webp').convert('RGBA');im.save(C+f'sortie/act_{s}_{pg}.png');Q=np.stack([-P[:,0],P[:,2],P[:,1]],1);t=np.stack([t[:,0],1-t[:,1]],1);L.append(dict(nom='act',P=Q.astype('f4'),F=[list(x) for x in f[:,::-1]],UV=t[f[:,::-1]].reshape(-1,2),mat=dict(genre='image',img=C+f'sortie/act_{s}_{pg}.png',alpha=1),lisse=False))
    pickle.dump(L,open(C+f'sortie/act_{s}.pkl','wb'));print(s,X,sum(len(l['F']) for l in L),[l['P'].min(0).round(2).tolist()+l['P'].max(0).round(2).tolist() for l in L])
