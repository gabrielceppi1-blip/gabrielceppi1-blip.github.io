"""pente.py : hauteur du terrain sous chaque vehicule pose (essai/pret2) : relief sur sa longueur et sa largeur"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pylib')
import json,math,numpy as np,lieu_sf as LB,plan_sf as PB
P='../essai/pret2/';C=json.load(open(P+'m2_carte.json'));H,_=LB.lis_sol(P+'m2_sol.bin.gz',C);s=lambda x,y:float(LB.nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]) if hasattr(LB,'nd') else float(H[int(round(LB.R_-y)),int(round(x+LB.R_))])
for n,L in (('sf_ambulance',2.4),('vt_bus',5.6),('vt_bus2',4.7),('fourgon',2.4)):
    for q in C['inst'].get(n,[]):
        u,v=PB.L(q[0],q[1])
        if abs(u)>99 or abs(v)>85: continue
        a=math.radians(q[3]);h=[s(q[0]+t*L*math.cos(a)-w*math.sin(a),q[1]+t*L*math.sin(a)+w*math.cos(a)) for w in(-.9,.9) for t in(-1,-.5,0,.5,1)];print(n,'u,v %.1f %.1f'%(u,v),'z %.2f'%q[2],'tour',q[3],'terrain - z :',[round(k-q[2],2) for k in h])
b=PB.BAT['urgences'];print('urgences',{k:b[k] for k in b if k in 'uva'},'sol',18.88+LB.ZB['urgences'],'contour',[tuple(round(k,1) for k in p) for p in b.get('P',[])][:8])
