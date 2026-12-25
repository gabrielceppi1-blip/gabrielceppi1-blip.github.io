"""Around every piece: how high the ground lies against its foot (offline, on the files): a gap = the foot of the wall ends above the ground; buried = the ground comes over the floor. And the trees: whose trunk or crown touches a wall."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/outils')
from monde import *
D=S+'v26/fermes/essai/data/';pl,H,A=lire(D);I=pl['inst'];INV=json.load(open(S+'v26/maisons/inventaire_v26.json'))['maisons']
h=lambda x,y:(lambda i,j,a,b:(H[i,j]*(1-b)+H[i,j+1]*b)*(1-a)+(H[i+1,j]*(1-b)+H[i+1,j+1]*b)*a)(int(448-y),int(x+448),448-y-int(448-y),x+448-int(x+448))
for k in INV:
    for v in I.get(k,[]):
        g=math.radians(v[3]);b=INV[k]['pied'];bas=INV[k]['taille'][2];L=[]
        for t in np.linspace(0,1,40):
            for u,w in((b[0]+t*(b[2]-b[0]),b[1]),(b[0]+t*(b[2]-b[0]),b[3]),(b[0],b[1]+t*(b[3]-b[1])),(b[2],b[1]+t*(b[3]-b[1]))):L.append(h(v[0]+u*math.cos(g)-w*math.sin(g),v[1]+u*math.sin(g)+w*math.cos(g))-v[2])
        # just outside the doors
        P=[h(v[0]+(q[0]+dx*t)*math.cos(g)-(q[1]+dy*t)*math.sin(g),v[1]+(q[0]+dx*t)*math.sin(g)+(q[1]+dy*t)*math.cos(g))-v[2] for q in INV[k]['portes'] for dx,dy in [{'s':(0,-1),'n':(0,1),'e':(1,0),'w':(-1,0)}[q[2]]] for t in(.8,1.6,2.4)]
        dit=min(L)<bas+.15 or max(L)>.3 or P and(min(P)<-.5 or max(P)>.35)
        if dit:print('ATTENTION',k,'pied du mur',round(min(L),2),'..',round(max(L),2),'fondation',bas,'devant les portes',[round(q,2) for q in P])
print('vu')
