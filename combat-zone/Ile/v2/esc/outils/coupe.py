"""python3 coupe.py <id> <x|y> <a> <b> : what a level line meets (o: the coordinate, + or - : the way the face looks); col = stops bodies, vue = what one sees (material)"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v2/esc/outils')
from col import *
def vue(i,src=None):
    D=src or S+f'v192/cartes/{i}/sortie/';J=json.load(open(D+f'plus_esc_{i}.json'));b=open(D+f'plus_esc_{i}.bin','rb').read();L=[];M=[]
    for p in J['parts']:
        P=np.frombuffer(b,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);X=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3);L.append(P[X]);M+=[p['c']+':'+p['m']]*len(X)
    return np.concatenate(L),np.array(M)
def ligne(T,ax,o):
    """ax: 0 the line goes east, 1 north, 2 up; o: the two other coordinates, in order"""
    u,v=[k for k in range(3) if k!=ax];a,b,c=T[:,0],T[:,1],T[:,2];d=(b[:,u]-a[:,u])*(c[:,v]-a[:,v])-(c[:,u]-a[:,u])*(b[:,v]-a[:,v]);ok=abs(d)>1e-9;d=np.where(ok,d,1);s=((o[0]-a[:,u])*(c[:,v]-a[:,v])-(c[:,u]-a[:,u])*(o[1]-a[:,v]))/d;t=((b[:,u]-a[:,u])*(o[1]-a[:,v])-(o[0]-a[:,u])*(b[:,v]-a[:,v]))/d;k=np.where(ok&(s>=0)&(t>=0)&(s+t<=1))[0];sg=-1 if ax==1 else 1
    return sorted((round(float(a[j,ax]+s[j]*(b[j,ax]-a[j,ax])+t[j]*(c[j,ax]-a[j,ax])),2),'+' if d[j]*sg>0 else '-',int(j)) for j in k)
if __name__=='__main__':
    i=sys.argv[1];J,b,T,B=lit(i);V,M=vue(i)
    for q in sys.argv[2:]:
        ax,*o=q.split(',');ax='xyz'.index(ax);o=[float(v) for v in o[:2]];r=[float(v) for v in q.split(',')[3:5]] or [-99,99]
        print(q,'\n  col',' '.join(f'{z}{s}' for z,s,_ in ligne(T,ax,o) if r[0]<=z<=r[1]),'\n  vue',' '.join(f'{z}{s}{M[j]}' for z,s,j in ligne(V,ax,o) if r[0]<=z<=r[1]))
