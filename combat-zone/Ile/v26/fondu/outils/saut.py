"""saut.py <folder>… : for each walk, how much the house changes from one picture to the next. The house is cut out where it stands and brought to one size: 60 x 40 cells. Mean of the whole, and mean over the cells."""
import json,sys,numpy as np
from PIL import Image
for D in sys.argv[1:]:
    L=json.load(open(D+'/liste.json'));K={}
    for q in L:
        im=Image.open(f"{D}/{q['k']}_{q['d']:03d}.jpg").convert('RGB');x0,y0,x1,y1=q['b'];a=np.asarray(im.crop((round(x0),round(y0),round(x1),round(y1))).resize((60,40),Image.BOX),dtype=float);K.setdefault(q['k'],[]).append((q['d'],a,q['tri'],q['app']))
    for k,v in K.items():
        s=[(v[i][0],v[i+1][0],np.abs(v[i][1].mean((0,1))-v[i+1][1].mean((0,1))).max(),np.abs(v[i][1]-v[i+1][1]).mean()) for i in range(len(v)-1)]
        m=max(s,key=lambda t:t[2]);c=max(s,key=lambda t:t[3]);med=np.median([t[3] for t in s]);print(D.split('/')[-1],k,f"plus grand saut de couleur moyenne {m[2]:.1f} ({m[0]}→{m[1]} m) ; par case {c[3]:.1f} ({c[0]}→{c[1]} m), d'habitude {med:.1f} ; triangles {np.mean([x[2] for x in v])/1e6:.2f} M, dessins {np.mean([x[3] for x in v]):.0f}")
