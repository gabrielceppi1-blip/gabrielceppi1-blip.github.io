import json,numpy as np
class Pack:
    def __init__(s,f):s.j=json.load(open(f+'.json'));s.b=open(f+'.bin','rb').read()
    def tri(s,nom,l='near',mat=None):
        "triangles in the axes of the game: x right, y up, front -z"
        R=[]
        for p in s.j['assets'][nom]['parts'][l]:
            if mat and mat not in p['m']:continue
            v=np.frombuffer(s.b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);v=np.stack([v[:,0],v[:,2],-v[:,1]],1);x=np.frombuffer(s.b,'<u4' if p['w'] else '<u2',p['i'],p['x']);R.append(v[x].reshape(-1,3,3))
        return np.concatenate(R)
def haut(T,x,z,ymax=99):
    "highest surface above (x,z) under ymax"
    a,b,c=T[:,0],T[:,1],T[:,2];d=(b[:,2]-c[:,2])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,2]-c[:,2]);d=np.where(abs(d)<1e-12,1e-12,d);u=((b[:,2]-c[:,2])*(x-c[:,0])+(c[:,0]-b[:,0])*(z-c[:,2]))/d;v=((c[:,2]-a[:,2])*(x-c[:,0])+(a[:,0]-c[:,0])*(z-c[:,2]))/d;k=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(abs(d)>1e-9);y=u*a[:,1]+v*b[:,1]+(1-u-v)*c[:,1];y=y[k];y=y[y<ymax];return y.max() if len(y) else np.nan
