# text plan of what is reached from A (A), from B (B), both (#), standable but not reached (.) at a height band
import numpy as np,sys
id=sys.argv[1];z0,z1=float(sys.argv[2]),float(sys.argv[3]);D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{id}/tmp/'
n=np.load(D+'niv.npy');a={(int(r[0]),int(r[1]),round(r[2],3)) for r in np.load(D+'da.npy')};b={(int(r[0]),int(r[1]),round(r[2],3)) for r in np.load(D+'db.npy')}
g={}
for i,j,h in n:
    if z0<=h<=z1: k=(int(i),int(j),round(h,3)); g[int(i),int(j)]='#' if k in a and k in b else 'A' if k in a else 'B' if k in b else '.'
I=[k[0] for k in g];J=[k[1] for k in g];X=float(sys.argv[4]) if len(sys.argv)>4 else 99
for j in range(max(J),min(J)-1,-1): print('%6.2f '%(-56+(j+.5)*.35)+''.join(g.get((i,j),' ') for i in range(min(I),max(I)+1)  if -56+(i+.5)*.35<X))
print('x de',-56+(min(I)+.5)*.35)
