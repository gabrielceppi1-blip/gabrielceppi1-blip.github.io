"""nuls.py <dossier> : normales nulles, UV ou couleurs folles (un seul point NaN noircit toute l'image du jeu)"""
import json,glob,sys,numpy as np
for f in sorted(glob.glob(sys.argv[1]+'/*tf_*.json')):
    if 'marque' in f: continue
    j=json.load(open(f));b=open(f[:-5]+'.bin','rb').read()
    for n,a in j['assets'].items():
        for c,P in a['parts'].items():
            for p in P:
                r=np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4)[:,:3].astype(int);u=np.frombuffer(b,'<f4',p['n']*2,p['u']);z=int((abs(r).sum(1)==0).sum());x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x'])
                if z or not np.isfinite(u).all() or x.max()>=p['n'] or min(p['sz'])<0 or not np.isfinite(p['sz']+p['mn']).all(): print(f.split('/')[-1],n,c,p['m'],'normales nulles',z,'uv folles',int((~np.isfinite(u)).sum()),p['sz'])
