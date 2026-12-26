# pictures that are the same to the eye under two names
import json,os,sys,collections; from PIL import Image; import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad'; M=S+'/v2/menage'; P=M+'/etude/page/'; T=json.load(open(M+'/etude/tailles.json')); Z=json.load(open(M+'/etude/dims.json'))
from concurrent.futures import ProcessPoolExecutor
def f(n):
    i=Image.open(P+n); i.draft('RGB',(64,64)); a=np.asarray(i.convert('RGBA').resize((32,32),Image.BOX)).astype(np.int16); return n,a
L=[n for n in T if n.endswith('.webp') and T[n][0]>6000]
with ProcessPoolExecutor(4) as p: A=dict(p.map(f,L,chunksize=16))
N=list(A); X=np.stack([A[n] for n in N]).reshape(len(N),-1).astype(np.float32); B=X[:, ::16]
out=[]
for i in range(len(N)):
    d=np.abs(X[i+1:]-X[i]).mean(1); 
    for j in np.nonzero(d<3.0)[0]:
        a,b=N[i],N[i+1+j]
        if X[i].reshape(32,32,4)[...,:3].std()<3: continue
        out.append((round(float(d[j]),2),a,b))
json.dump(out,open(M+'/etude/pareilles.json','w')); print(len(out))
for d,a,b in sorted(out,key=lambda q:-min(T[q[1]][0],T[q[2]][0])):
    if d>0: print(d,a,Z[a],T[a][0]//1000,'|',b,Z[b],T[b][0]//1000)
