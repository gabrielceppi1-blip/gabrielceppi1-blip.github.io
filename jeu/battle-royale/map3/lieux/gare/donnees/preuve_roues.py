"""preuve_roues.py <pret pose> : chaque essieu de chaque wagon a un rail dessous, la roue (bas a 0,35) sur le rail (dessus a 0,35)"""
import sys,json,math
C=json.load(open(sys.argv[1]+'/m2_carte.json'))['inst'];V=[(q[0],q[1],q[2],math.radians(q[3])) for q in C['gm_voie']];BO=dict(gm_auto=16.8,gm_voiture=16.8,gm_voiture2=16.8,gm_loco=13.4);n=mal=0;pz=0.
for m in('gm_auto','gm_voiture','gm_voiture2','gm_loco','gm_couvert','gm_couvert2','gm_plat','gm_plat2','gm_tomb','gm_citerne'):
    L=BO.get(m,11.2 if m=='gm_citerne' else 12.);X=[s*(L/2-2.4)+u for s in(-1,1) for u in((-.95,.95) if m in BO else (0,))]
    for q in C.get(m,[]):
        a=math.radians(q[3])
        for x in X:
            px,py=q[0]+x*math.cos(a),q[1]+x*math.sin(a);b=None
            for vx,vy,vz,t in V:
                u=(px-vx)*math.cos(t)+(py-vy)*math.sin(t);v=-(px-vx)*math.sin(t)+(py-vy)*math.cos(t)
                if abs(u)<=8.05 and abs(math.sin(t-a))<.01: e=max(abs(v),abs(vz-q[2]));b=min(b,e) if b is not None else e
            n+=1
            if b is None or b>.03: mal+=1;print('HORS RAIL',m,q[:4],x,b)
            else: pz=max(pz,b)
print('essieux',n,'hors rail',mal,'; pire ecart %.3f m'%pz)
