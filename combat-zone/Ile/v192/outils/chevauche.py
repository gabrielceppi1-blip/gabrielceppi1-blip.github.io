# Do two faces share a place in the light picture? python -I chevauche.py <folder sortie> <id>
import json,sys,numpy as np
D,I=sys.argv[1:3];J=json.load(open(f'{D}/plus_esc_{I}.json'));b=open(f'{D}/plus_esc_{I}.bin','rb').read()
from PIL import Image
im=Image.open(f'{D}/esc_{I}_lum.webp');W,H=im.size;N=np.zeros((H,W),np.uint16);who={}
for q,p in enumerate(J['parts']):
    if 'l' not in p: continue
    l=np.frombuffer(b,np.uint16,p['n']*2,p['l']).reshape(-1,2)/65535*[W,H];x=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3);T=l[x];c=0
    for t in T:
        x0,y0=np.floor(t.min(0)).astype(int);x1,y1=np.ceil(t.max(0)).astype(int)
        if x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,min(x1,W))+.5,np.arange(y0,min(y1,H))+.5);a,b_,c_=t;d=lambda u,v:(v[0]-u[0])*(Y-u[1])-(v[1]-u[1])*(X-u[0]);e=[d(a,b_),d(b_,c_),d(c_,a)];m=(e[0]>1e-6)&(e[1]>1e-6)&(e[2]>1e-6)|(e[0]<-1e-6)&(e[1]<-1e-6)&(e[2]<-1e-6);N[y0:y0+m.shape[0],x0:x0+m.shape[1]]+=m;c+=m.sum()
    print(p['m'],len(T),int(c))
print('taille',W,H,'couvert',(N>0).mean().round(3),'partagé',(N>1).sum(),'max',N.max())
