import json,math,sys
I=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/data/m2_placements.json'))['inst']
def loc(q,u,w): a=math.radians(q[3]);return q[0]+u*math.cos(a)-w*math.sin(a),q[1]+u*math.sin(a)+w*math.cos(a)
N={};
for m in('g4_gare_p','g4_gare_b','g4_gare_w'):
    for q in I[m]: N['%s%d'%(m[-1],I[m].index(q))]=q
O=[]
V=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/train/ligne.json'))['voie']
for n in sys.argv[1:]:
    if n[0]=='m' and '>' in n:      # m670>780 : debout sur la voie au metre 670, regarde le metre 780
        a,b=map(int,n[1:].split('>'));O.append(f'm{a}|11|clair|{V[a][0]:.1f},{V[a][1]:.1f}|{V[b][0]:.1f},{V[b][1]:.1f},2.4|{V[a][2]+.15:.2f}');continue
    k,s=n[:2],n[2:];q=N[k];A,B={'c':((13,21),(-3,4)),'d':((-13,21),(3,4)),'q':((13,-8),(-6,0))}[s]
    x,y=loc(q,*A);u,v=loc(q,*B);O.append(f'{n}|11|clair|{x:.1f},{y:.1f}|{u:.1f},{v:.1f},1.6')
print(';'.join(O))
