"""what floats or is buried after the change, that was not before"""
import os,sys
from lire import *
OU=os.environ.get('OU',F); H=H0(); G=np.fromfile(OU+'hauteur_2.bin','<u2').reshape(N,N)/65535*160-16; P=json.load(open(OU+'placements_2.json'))['inst']; A=PL['inst']
from scipy import ndimage as nd
at=lambda M,x,y:float(nd.map_coordinates(M,[[448-y],[x+448]],order=1,mode='nearest')[0])
old={k:{(q[0],q[1]):q for q in L} for k,L in A.items()}; bad=[]; n=0
for k,L in P.items():
    for q in L:
        if max(abs(q[0]),abs(q[1]))>447: continue
        o=old.get(k,{}).get((q[0],q[1])); g=at(G,q[0],q[1]); n+=1
        if o is None: 
            if abs(q[2]-g)>1.2: bad.append((k,round(q[0]),round(q[1]),'neuf',round(q[2]-g,2)))
            continue
        a=o[2]-at(H,q[0],q[1]); b=q[2]-g
        if abs(a-b)>.35: bad.append((k,round(q[0]),round(q[1]),round(a,2),round(b,2)))
print(n,'objets,',len(bad),'dont la hauteur au-dessus du sol a change :',bad[:40])
