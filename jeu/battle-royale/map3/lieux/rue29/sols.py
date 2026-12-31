"""sols.py : height of the ground floor and the doors of each building, read in the finished models -> portes.json {building: dict(sol, portes=[[x, y, half width]])} local to the building"""
import json,sys,numpy as np
sys.argv=['x'];import plan_vt as PB;sys.path.insert(0,PB.D+'pylib');import shapely as sh
R={}
for n,B in PB.BAT.items():
    f=PB.D+'pret/entrepot_vt_'+n;j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read();a=j['assets']['entrepot_vt_'+n];P=sh.Polygon(B['P']);T=[]
    for k in a['parts']:
        if k in('far','moyen'): continue
        for p in a['parts'][k]:
            q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3).astype(int);T.append(q[x])
    T=np.concatenate(T);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1)/2;c=T.mean(1);k=(N[:,2]>1.8*A)&(c[:,2]>-.4)&(c[:,2]<.6)&(A>.3);h={}
    for z,s in zip(c[k][:,2],A[k]): h[round(float(z),2)]=h.get(round(float(z),2),0)+float(s)
    print(n,list(a.keys()) if n in('m1','r1') else '',{z:round(s,1) for z,s in sorted(h.items(),key=lambda t:-t[1])[:4]},'| portes',str(a.get('portes',a.get('ouv')))[:330])
