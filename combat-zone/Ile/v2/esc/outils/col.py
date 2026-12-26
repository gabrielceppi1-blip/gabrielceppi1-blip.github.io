"""The shapes that stop bodies in one place, as its builder left them. x east, y north, z up from the main floor."""
import json,sys,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/'
def lit(i,src=None):
    D=src or S+f'v192/cartes/{i}/sortie/';J=json.load(open(D+f'plus_esc_{i}.json'));b=open(D+f'plus_esc_{i}.bin','rb').read();c=J['col'];q=np.frombuffer(b,np.uint16,c['n']*9,c['p']).reshape(-1,3,3)/65535*np.array(c['sz'])+np.array(c['mn']);return J,b,q[:c['n']-c['bord']],q[c['n']-c['bord']:]
def hauteurs(T,x,y):
    """every height where the vertical line at x, y meets the shapes: (z, up or down)"""
    a,b,c=T[:,0],T[:,1],T[:,2];d=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]);ok=abs(d)>1e-9;d=np.where(ok,d,1);u=((x-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(y-a[:,1]))/d;v=((b[:,0]-a[:,0])*(y-a[:,1])-(x-a[:,0])*(b[:,1]-a[:,1]))/d;k=ok&(u>=0)&(v>=0)&(u+v<=1);z=a[:,2]+u*(b[:,2]-a[:,2])+v*(c[:,2]-a[:,2]);return sorted((round(float(z[j]),2),'^' if d[j]>0 else 'v') for j in np.where(k)[0])
def pres(T,x,y,r):
    lo,hi=T.min(1),T.max(1);return T[(lo[:,0]<x+r)&(hi[:,0]>x-r)&(lo[:,1]<y+r)&(hi[:,1]>y-r)]
if __name__=='__main__':
    i,x,y,r,p=sys.argv[1],*map(float,sys.argv[2:6]);J,b,T,B=lit(i);T=pres(T,x,y,r+.2);print(i,len(T),'triangles, bord',len(B))
    Y=np.arange(y+r,y-r-.01,-p);X=np.arange(x-r,x+r+.01,p)
    for yy in Y: print('%6.2f '%yy+' '.join('%-11s'%('/'.join(('%.1f'%z).replace('0.','.')+s for z,s in hauteurs(T,xx+.003,yy+.003) if z<2.2)[:11] or '.') for xx in X))
    print('       '+' '.join('%-11.2f'%xx for xx in X))
