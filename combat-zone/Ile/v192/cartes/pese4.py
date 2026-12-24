# pese4.py <id>: where the triangles of 'menu' are: inside the ground, near, far
import sys,json,numpy as np
D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/sortie/plus_esc_{sys.argv[1]}'; J=json.load(open(D+'.json')); b=open(D+'.bin','rb').read(); L=np.array(J['carte']['lim']); x0,y0=L.min(0); x1,y1=L.max(0); tot=[0,0]
for p in J['parts']:
    P=np.frombuffer(b,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']); X=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3); c=P[X].mean(1); d=np.maximum(np.maximum(x0-c[:,0],c[:,0]-x1),np.maximum(y0-c[:,1],c[:,1]-y1)); far=(d>1.5)|(c[:,2]<-3.2); tot[0]+=len(X); tot[1]+=far.sum()
    if len(X)>900: print(p['c'],p['m'],len(X),'tri, dehors',int(far.sum()),'; points',p['n'])
print(tot,len(b))
