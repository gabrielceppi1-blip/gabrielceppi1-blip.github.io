import json,numpy as np,sys
D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/sortie/plus_esc_{sys.argv[1]}'
J=json.load(open(D+'.json'));b=open(D+'.bin','rb').read()
for p in J['parts']:
    P=np.frombuffer(b,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);X=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3);T=P[X]
    e=np.max(np.ptp(T,axis=1),axis=1);w=e>20
    print(p["c"],p["m"],"min",P.min(0).round(1).tolist(),"max",P.max(0).round(1).tolist()) if p["m"].startswith(("cimes","def_","tun_")) else 0
