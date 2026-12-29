"""compte.py : ou sont les points de bots (batiments, etages, avions)"""
import json,math,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees')
import plan_vd as P,numpy as np
p=json.load(open(D+'donnees/bots_vd.json'))['points'];n={}
for q in p:
    for k,b in P.BAT.items():
        if float(P.dpoly(np.array(q[0]),np.array(q[1]),P.contour_b(k)))<0: n.setdefault(k,[0,0]);n[k][q[2]>b['zf']+2.]+=1
for o in P.SOL_OBJ:
    if o[0] in P.ENTRE: t=math.radians(o[4]);lx,ly=P.ENTRE[o[0]][:2];n.setdefault(o[0],[0,0])[0]+=sum(abs((q[0]-o[1])*math.cos(t)+(q[1]-o[2])*math.sin(t))<lx and abs(-(q[0]-o[1])*math.sin(t)+(q[1]-o[2])*math.cos(t))<ly for q in p)
print('points',len(p),'[rdc, en haut]',n,'en haut',sum(v[1] for v in n.values()))
