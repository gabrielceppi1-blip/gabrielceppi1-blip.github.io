import json,sys,numpy as np
from PIL import Image
def lis(D,k,q):
    im=Image.open(f"{D}/{k}_{q['d']:03d}.jpg" if isinstance(q['d'],int) else f"{D}/{k}_{q['d']}.jpg").convert('RGB');x0,y0,x1,y1=q['b'];w=x1-x0;h=y1-y0;return np.asarray(im.crop((round(x0),round(y0),round(x1),round(y1))).resize((240,int(240*h/w)//2*2),Image.LANCZOS),dtype=float)
for D in sys.argv[1:]:
    L=json.load(open(D+'/liste.json'));K={}
    for q in L:K.setdefault(q['k'],[]).append(q)
    for k,v in K.items():
        a=[lis(D,k,q) for q in v];h=min(x.shape[0] for x in a);r=[]
        for i in range(len(a)-1):
            A=a[i][:h];B=a[i+1][:h];best=1e9
            for dy in range(-3,4):
                for dx in range(-3,4):
                    m=np.abs(A[6:h-6,6:-6]-B[6+dy:h-6+dy,6+dx:240-6+dx]).mean();best=min(best,m)
            r.append((v[i+1]['d'],best))
        print(D.split('/')[-1],k,' '.join(f'{d}:{x:.1f}' for d,x in r))
