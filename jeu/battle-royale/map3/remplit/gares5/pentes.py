"""leger (pas de Map) : profil des chemins cour -> route, sur essai/H.npy"""
import sys;sys.path[:0]=['.'];from terrasses4 import *;import shapely as sh
H=np.load('essai/H.npy',mmap_mode='r');M=json.load(open('essai/mis.json'))
def sol(x,y): u,v=x+1280,1280-y;i,j=int(v),int(u);f,g=v-i,u-j;return float((H[i,j]*(1-g)+H[i,j+1]*g)*(1-f)+(H[i+1,j]*(1-g)+H[i+1,j+1]*g)*f)
for g,c in M['ch'].items(): l=sh.LineString(c);z=[sol(*l.interpolate(s).coords[0]) for s in np.arange(0,l.length,3.)];print(g,round(l.length),'m',[round(v,1) for v in z],'droit',round(math.dist(c[0],c[-1])))
