"""verif_scenes.py : modeles inconnus et objets qui se touchent dans les scenes neuves (sans rien poser)"""
import json,math,itertools;from scenes_routes import *
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=json.load(open(S+'plein/dims.json'))
def R(o):
    a,b=((-.7,-.7),(.7,.7)) if o[0].startswith('arbre') else D[o[0]][:2];s=o[4].get('s',1) if len(o)>4 else 1;t=math.radians(o[3]);c,d=math.cos(t),math.sin(t)
    ce=((a[0]+b[0])/2*s,(a[1]+b[1])/2*s);return (o[1]+ce[0]*c-ce[1]*d,o[2]+ce[0]*d+ce[1]*c),((c,d),(-d,c)),((b[0]-a[0])/2*s,(b[1]-a[1])/2*s)
def ch(p,q):
    for ax in p[1]+q[1]:
        if abs((p[0][0]-q[0][0])*ax[0]+(p[0][1]-q[0][1])*ax[1])>=sum(h*abs(u[0]*ax[0]+u[1]*ax[1]) for P in(p,q) for u,h in zip(P[1],P[2])): return 0
    return 1
for nom,s in list((k,v['o']) for k,v in N.items())+list(AB.items()):
    for o in s:
        if o[0] not in D and not o[0].startswith('arbre'): print('INCONNU',nom,o[0])
    s=[o for o in s if o[0] in D or o[0].startswith('arbre')]
    for a,b in itertools.combinations(s,2):
        if ch(R(a),R(b)) and not any(len(q)>4 and q[4].get('sur') for q in(a,b)): print('SE TOUCHENT',nom,a[:4],b[:4],[round(D[q[0]][1][i]-D[q[0]][0][i],1) for q in(a,b) if q[0] in D for i in(0,1)])
