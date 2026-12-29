"""controle.py : nos objets touchent-ils le sol ? (dessous de l'objet contre le sol le plus bas sous ses coins) et le kit est-il complet"""
import sys,json,math;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit');from outil import *
I=S+'remplit/idees/';A=Map(I+'base/pret',I+'base/data');B=json.load(open(I+'essai/pret/m2_carte.json'));A.DI.update(json.load(open(I+'dims_id.json')));n=0
for m,l in B['inst'].items():
    for q in l[len(A.C['inst'].get(m,[])):]:
        n+=1;a,b=A.DI[m][:2];c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));h=[A.sol(q[0]+u*c-v*s,q[1]+u*s+v*c) for u in(a[0],b[0]) for v in(a[1],b[1])];g=q[2]+a[2]-min(h)
        if g>.4: print('haut',m,[round(x,1) for x in q[:4]],'ecart au coin le plus bas',round(g,2),'au centre',round(q[2]+a[2]-A.sol(*q[:2]),2))
print('objets controles',n,'eoliennes sur la map',len(B['inst'].get('rp_eolienne',[])),'rp deja poses',sum(len(v) for k,v in A.C['inst'].items() if k.startswith('rp_')),'scenes: radar',len(A.C['inst'].get('rp_radar',[])))
