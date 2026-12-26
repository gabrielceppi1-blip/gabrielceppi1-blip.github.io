import json,numpy as np; from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad'; M=S+'/v2/menage'; P=M+'/etude/page/'; T=json.load(open(M+'/etude/tailles.json')); Z=json.load(open(M+'/etude/dims.json')); C={}
def g(n):
    if n not in C: C[n]=np.asarray(Image.open(P+n).convert('RGBA').resize((160,160),Image.BOX)).astype(np.float32)[...,:3]
    return C[n]
R=[]
for d,a,b in json.load(open(M+'/etude/pareilles.json')):
    if d>1.6: continue
    x,y=g(a),g(b); e=float(np.abs(x-y).mean()); hx=x-x.mean((0,1)); hy=y-y.mean((0,1)); c=float((hx*hy).sum()/np.sqrt((hx**2).sum()*(hy**2).sum()+1e-9))
    if c>.985 and e<2.5: R.append((min(T[a][0],T[b][0]),round(e,2),round(c,4),a,b))
R.sort(reverse=True); json.dump(R,open(M+'/etude/pareilles2.json','w'))
for k,e,c,a,b in R:
    if open(P+a,'rb').read()==open(P+b,'rb').read(): continue
    print(k//1000,e,c,a,Z[a][0],'|',b,Z[b][0])
