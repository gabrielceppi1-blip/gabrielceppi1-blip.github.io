"""dessous.py [dossier] : no building may bring its own ground (rule 11). Lists what faces up between -0.5 and +0.5 m outside the walls (0.35 m allowed), building by building"""
import json,os,sys,numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees');A=sys.argv[1:];sys.argv=['x'];import plan_cm as PB;sys.path.insert(0,D+'../vertige/pylib');import shapely as sh
for n in PB.BAT:
    f=(A[0] if A else D+'pret/')+'entrepot_cm_'+n;j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read();P=sh.Polygon(PB.BAT[n]['P']).buffer(.35);R={};bas=9.
    for p in j['assets']['entrepot_cm_'+n]['parts']['near']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3).astype(int);T=q[x];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(N,axis=1)/2;c=T.mean(1);bas=min(bas,q[:,2].min())
        k=(N[:,2]/(2*a+1e-12)>.8)&(abs(c[:,2])<.5)&~sh.contains_xy(P,c[:,0],c[:,1])
        if a[k].sum()>.05: R[p['m']]=(round(float(a[k].sum()),2),[round(float(v),2) for v in c[k][np.argmax(a[k])]])
    print(n,'bas %.2f'%bas,R or 'rien')
