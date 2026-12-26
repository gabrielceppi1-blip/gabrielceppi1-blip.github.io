import json,numpy as np,sys
i,m,x0,x1,y0,y1,z0,z1=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:9]);D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{i}/sortie/plus_esc_{i}'
J=json.load(open(D+'.json'));b=open(D+'.bin','rb').read()
for p in J['parts']:
    if p['m']!=m or 'k' not in p: continue
    P=np.frombuffer(b,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);N=np.frombuffer(b,np.int8,p['n']*4,p['r']).reshape(-1,4)[:,:3]/127;K=np.frombuffer(b,np.uint8,p['n']*4,p['k']).reshape(-1,4)[:,:3];X=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3)
    for t in X:
        c=P[t].mean(0)
        if x0<c[0]<x1 and y0<c[1]<y1 and z0<c[2]<z1: print(P[t].round(2).tolist(),N[t[0]].round(1),K[t].max(1))
