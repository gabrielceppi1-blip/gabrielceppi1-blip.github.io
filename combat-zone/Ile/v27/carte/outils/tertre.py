# tertre.py: after assise.mjs. What stands on the mound of the castle is set on the mound itself (the model chateau_cour), not on the plain hidden under it; flags and fires line its path up to the gate. Changes only m2_carte.json.
import sys,math;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v27/carte/outils')
from modeles import *
x0,y0,z0,t=J['inst']['chateau_cour'][0][:4];c,s=math.cos(math.radians(t)),math.sin(math.radians(t));TR=[]
for m,q,u,x in morceaux('chateau_cour'):
    for a in x:
        p,b,e=q[a];nz=(b[0]-p[0])*(e[1]-p[1])-(b[1]-p[1])*(e[0]-p[0])
        if abs(nz)>1e-4: TR.append((p,b,e,nz,m))
def haut(u,v):
    r=None
    for a,b,e,nz,m in TR:
        if not(min(a[0],b[0],e[0])<=u<=max(a[0],b[0],e[0]) and min(a[1],b[1],e[1])<=v<=max(a[1],b[1],e[1])): continue
        f=((u-a[0])*(e[1]-a[1])-(v-a[1])*(e[0]-a[0]))/nz;w=((b[0]-a[0])*(v-a[1])-(b[1]-a[1])*(u-a[0]))/nz
        if f<0 or w<0 or f+w>1: continue
        z=a[2]+f*(b[2]-a[2])+w*(e[2]-a[2])
        if r is None or z>r[0]: r=(z,m)
    return r
n=ote=0;BN=set(b['n'] for b in J['bat'])
for k,L in J['inst'].items():
    if k in BN: continue
    G=[]
    for p in L:
        X,Y=p[0]-x0,p[1]-y0;u,v=X*c+Y*s,-X*s+Y*c
        if -33<u<33 and -42.2<v<21:
            h=haut(u,v)
            if h is None or 'herbe' not in h[1] or v>-21 and abs(u)<26: ote+=1;continue
            if k!='drapeau': p[2]=round(z0+h[0]-(.25 if k.startswith('rocher') else .03),2)
            n+=1
        G.append(p)
    J['inst'][k]=G
for u,v,k,e in[(q*sg,v,k,e) for sg in(-1,1) for q,v,k,e in((4.6,-38,'mat_drapeau',1),(4.6,-31,'mat_drapeau',1),(4.6,-24.5,'mat_drapeau',1),(3.9,-34.5,'rue_jardiniere',1.25),(3.9,-27.7,'rue_jardiniere',1.25),(3.6,-21.8,'l13_brasero',1.2))]:
    h=haut(u,v)
    if h is None: print('rien sous',u,v);continue
    x,y,z=round(x0+u*c-v*s,2),round(y0+u*s+v*c,2),round(z0+h[0]-.02,2);J['inst'].setdefault(k,[]).append([x,y,z,(t+90)%360,e,0])
    if k=='mat_drapeau': J['inst'].setdefault('drapeau',[]).append([x,y,round(z+7.5,2),35,1.25,0])
J['inst']={k:L for k,L in J['inst'].items() if L}
json.dump(J,open(PR+'m2_carte.json','w'),separators=(',',':'),ensure_ascii=False);print('tertre : poses',n,'otes',ote)
