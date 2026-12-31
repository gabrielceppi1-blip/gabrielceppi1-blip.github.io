"""dessus.py <pret> x,y rayon sortie.png [px/m] : le lieu vu du ciel, chaque modele a sa couleur (collisions triangulees). Sert a voir d'un coup d'oeil si c'est range."""
import sys,json,zlib,colorsys,numpy as np
from PIL import Image,ImageDraw
A=sys.argv[:];S='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/flotte.py';SRC=open(S).read().split('\nout=[]')[0].replace('@njit(cache=True)','@njit')
sys.argv=['f',A[1],A[2],A[3]];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g);cx,cy=map(float,A[2].split(','));R=float(A[3]);k=float(A[5]) if len(A)>5 else 5
W=int(2*R*k);I=Image.new('RGB',(W,W),(196,186,160));d=ImageDraw.Draw(I);L=[]
def co(n):
    h=zlib.crc32(n.encode())%1000/1000
    if n.startswith(('arbre','sapin','pin','buisson')): return (70,130,60)
    if n.startswith('entrepot'): return (235,235,235)
    return tuple(int(255*v) for v in colorsys.hsv_to_rgb(h,.75,.85))
import collections;N=collections.Counter()
for n,q in g['IN']:
    if abs(q[0]-cx)>R or abs(q[1]-cy)>R: continue
    t=g['tourne'](g['CO'][n],q);N[n]+=1;c=co(n)
    for v in t:
        z=v[:,2].max();u=np.cross(v[1]-v[0],v[2]-v[0]);s=abs(u[2])/(np.linalg.norm(u)+1e-9);L.append((z,[((p[0]-cx+R)*k,(cy+R-p[1])*k) for p in v],tuple(int(w*(.62+.38*s)) for w in c)))
L.sort(key=lambda e:e[0])
for _,p,c in L: d.polygon(p,fill=c)
I.save(A[4]);print(sum(N.values()),'objets',N.most_common(22))
