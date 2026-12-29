import sys,json,math,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit');from outil import *
from scipy import ndimage as nd
I=S+'remplit/idees/';X=Map(I+'base/pret',I+'base/data');print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in X.C.items()});print('W',{w['nom'] for w in X.W if len(w['P'])>5 and ('ail' in w['nom'] or 'riv' in w['nom'])}, X.C['bat'][0])
g=np.zeros((N,N),bool);yy,xx=np.mgrid[0:N,0:N];wx=xx-R_;wy=R_-yy
eau=(X.E>X.H+.02)|(X.H<.5);lab,n=nd.label(~eau);s=nd.sum(np.ones_like(lab),lab,range(1,n+1))
for k in np.argsort(-s)[:12]:
    m=lab==k+1;print('terre',int(s[k]),'centre',round(wx[m].mean()),round(wy[m].mean()),'haut',round(float(X.H[m].max()),1))
def disque(x,y,r):
    r=max(r,.7);i0,i1=int(R_-y-r),int(R_-y+r)+2;j0,j1=int(x+R_-r),int(x+R_+r)+2;return slice(max(i0,0),i1),slice(max(j0,0),j1)
o=eau|(np.hypot(wx-JX,wy-JY)>JR-6)
for x,y,r,nm in X.O:
    a,b=disque(x,y,min(r,14));o[a,b]|=np.hypot(wx[a,b]-x,wy[a,b]-y)<=min(r,14)
for v in X.V:
    a,b=disque(v[0],v[1],v[2]+2);o[a,b]|=np.hypot(wx[a,b]-v[0],wy[a,b]-v[1])<=v[2]+2
np.save(I+'occupe.npy',o);d=nd.distance_transform_edt(~o)
vides=[(p['x'],p['y'],p['r']) for p in json.load(open(S+'remplit/vides.json'))] if __import__('os').path.exists(S+'remplit/vides.json') else []
L=[]
while len(L)<60:
    k=np.unravel_index(d.argmax(),d.shape);r=float(d[k]);x,y=int(wx[k]),int(wy[k])
    if r<11: break
    L.append((x,y,round(r,1),round(X.sol(x,y),1),round(X.pente(x,y,6),2),X.route(x,y)[0].__round__()));a,b=disque(x,y,max(r*1.5,22));d[a,b]=0
for q in L: print(q)
