"""linge.py : cordes a linge entre deux facades (rayons contre les vraies collisions) -> linge.json [x0,y0,x1,y1,z,batiment a,batiment b]"""
import sys;sys.path.insert(0,'.')
from cuire import *
VOIE=next(np.array([p[:2] for p in v],float) for v in json.load(open(S+'train/ligne.json')).values() if isinstance(v,list) and len(v)>3000);TV=cKDTree(VOIE);DEJA=[((l[0]+l[2])/2,(l[1]+l[3])/2) for l in C['vie']['linge']]
rng=np.random.default_rng(44);O=[];par={};t=time.time()
LO=[b for b in C['bat'] if re.search(r'_(vt|cm|er|ml|br|mr|ca|bf|ba|cf|gm|sf)_',b['n']) and math.hypot(b['x']-165,b['y']-70)<800 and b['z']>-50];rng.shuffle(LO)
for b in LO:
    if len(O)>=18 or time.time()-t>45: break
    if par.get(b.get('lieu'),0)>=3: continue
    V=[k for k in voisins(b['x'],b['y'],34) if len(col(INST[k][0]))];T=[];W=[]
    for k in V: c=tourne(col(INST[k][0]),INST[k][1]);T.append(c);W+=[k]*len(c)
    if not T: continue
    T=np.concatenate(T);W=np.array(W);ok=False
    for _ in range(70):
        a,r=rng.random()*6.2832,8+rng.random()*22;x,y=b['x']+r*math.cos(a),b['y']+r*math.sin(a);z=float(sol(np.array([x]),np.array([y]))[0])+5.7+rng.random()*.8
        if TV.query((x,y))[0]<28 or any(math.hypot(x-u,y-v)<16 for u,v in DEJA): continue
        m=((T.max(1)>[x-11,y-11,z-1.8])&(T.min(1)<[x+11,y+11,z+.6])).all(1);Q=T[m];w=W[m]
        if not len(Q): continue
        d=lambda p,u:rayon_mur(Q,np.array(p,float),np.array(u,float),10.5)
        if rayon_mur(T,np.array([x,y,z]),np.array([0.,0.,1.]),30.)<30: continue       # dehors, a ciel ouvert
        for th in np.arange(8)*math.pi/8:
            ux,uy=math.cos(th),math.sin(th);A_,B_=d((x,y,z),(ux,uy,0)),d((x,y,z),(-ux,-uy,0));l=A_+B_
            if not 4<l<10: continue
            f=lambda s,e,h:d((x-uy*e,y+ux*e,z+h),(s*ux,s*uy,0))
            if any(abs(f(1,e,h)-A_)>.16 or abs(f(-1,e,h)-B_)>.16 for e,h in((.45,0),(-.45,0),(0,-.7),(0,-1.45),(.3,-1.45),(0,.35))): continue
            qui=[]
            for s,D_ in((1,A_),(-1,B_)):
                h=np.array([x+s*ux*D_,y+s*uy*D_,z]);k=w[np.argmin(np.where((Q.min(1)<=h+.05).all(1)&(Q.max(1)>=h-.05).all(1),0,1))];qui.append(INST[k])
            if not all(q[0].startswith('entrepot_') for q in qui): continue
            O.append([*(round(float(v),2) for v in(x-ux*B_,y-uy*B_,x+ux*A_,y+uy*A_,z)),*[[q[0],round(q[1][0],2),round(q[1][1],2)] for q in qui]]);DEJA.append((x,y));par[b.get('lieu')]=par.get(b.get('lieu'),0)+1;ok=True;break
        if ok: break
json.dump(O,open('linge.json','w'));print(len(O),'cordes',par,round(time.time()-t),'s')
