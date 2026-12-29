import json,math,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f4');EA=np.load(S+'voies/base.npz')['eau'];C=json.load(open(S+'remplit/idees/base/pret/m2_carte.json'));W=json.load(open(S+'remplit/idees/base/pret/m2_reseau.json'))['W'];o=np.load(S+'remplit/idees/occupe.npy')
D=json.load(open(S+'plein/dims.json'));print('gm_voie',D['gm_voie'],[[round(a,2) for a in q[:4]]+[round(float(H[int(1280-q[1]),int(q[0]+1280)]),2)] for q in C['inst'].get('gm_voie',[])[:3]],'rouille gm_loco',D['gm_loco'][:2])
h=lambda x,y:float(H[int(round(1280-y)),int(round(x+1280))]);e=lambda x,y:float(EA[int(round(1280-y)),int(round(x+1280))])
def carte(n,x0,x1,y1,y0,p):
    print('##',n,'x',list(range(x0,x1+1,p)))
    for y in range(y1,y0-1,-p): print(y,' '.join('%5.1f%s'%(h(x,y),'~' if e(x,y)>h(x,y) or h(x,y)<.3 else '#' if o[int(1280-y),x+1280] else ' ') for x in range(x0,x1+1,p)))
carte('pont rail',236,320,486,426,6);carte('camion',302,350,752,696,6);carte('peniche',-160,-90,-150,-222,6);carte('plage',220,300,-660,-744,8);carte('chateau',693,741,247,199,6)
R=[w for w in W if w['nom']=='RAIL'][0];Q=np.array(R['P'])*[1,-1];B=[]
for k in range(30,len(Q)-30,8):
    t=Q[k+4]-Q[k-4];t/=np.hypot(*t);n=np.array([-t[1],t[0]])
    for c in(-1,1):
        for g in(9,12):
            P=[Q[k]+n*c*g+t*u+n*v for u in range(-24,25,3) for v in(-3,0,3)];z=[h(*p) for p in P]
            if any(o[int(1280-p[1]),int(p[0]+1280)] and math.hypot(*(Q-p).T.min(1))>8 for p in P) : continue
            if any(o[int(1280-p[1]),int(p[0]+1280)] for p in P[1::3]): continue
            c0=Q[k]+n*c*g;B.append((round(float(np.ptp(z)),2),round(R['h'][k]-float(np.mean(z)),1),*c0.round().astype(int).tolist(),round(math.degrees(math.atan2(t[1],t[0])))))
print('voie de garage',sorted(B)[:16])
