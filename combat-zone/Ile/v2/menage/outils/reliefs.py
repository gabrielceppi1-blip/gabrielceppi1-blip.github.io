import sys,io,numpy as np; from PIL import Image,features
from concurrent.futures import ProcessPoolExecutor
P='etude/page/'; L=['heros_homme_a_n','heros_femme_a_n','heros_homme_b_n','heros_raid_b_n','heros_femme_b_n']
def nrm(i):
    a=np.asarray(i.convert('RGB')).astype(np.float32)/255*2-1; xy=a[...,:2]; z=np.sqrt(np.clip(1-(xy**2).sum(-1),.01,1)); return np.dstack([xy,z])
def f(n):
    i=Image.open(P+n+'.webp').convert('RGB'); r=i.resize((2048,2048),Image.LANCZOS); A=nrm(r); o=[]
    for q in (88,93,96):
        b=io.BytesIO(); r.save(b,'webp',quality=q,method=6); d=nrm(Image.open(io.BytesIO(b.getvalue()))); c=(A*d).sum(-1)/np.linalg.norm(A,axis=-1)/np.linalg.norm(d,axis=-1); e=np.degrees(np.arccos(np.clip(c,-1,1))); o.append((q,len(b.getvalue())//1000,round(float(e.mean()),2),round(float(np.percentile(e,95)),2)))
    return n,o
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:
        for r in p.map(f,L): print(*r)
