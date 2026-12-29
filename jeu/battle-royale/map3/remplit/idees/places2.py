import json,math,numpy as np;from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';o=np.load(S+'remplit/idees/occupe.npy');H=np.load(S+'serre/sol_neuf.npz')['H'];C=json.load(open(S+'remplit/idees/base/pret/m2_carte.json'));B=[(q['x'],q['y'],q['lieu']) for q in C['bat']]
W=json.load(open(S+'remplit/idees/base/pret/m2_reseau.json'))['W'];R=[(p[0],-p[1],w['nom'],w['l']) for w in W for p in w['P']];RA=np.array([r[:2] for r in R])
d=nd.distance_transform_edt(~o).astype('f4');m=nd.uniform_filter(H.astype('f4'),241)
print('libre max',d.max())
SC=[(-1)]
L=[]
while len(L)<62:
    k=np.unravel_index(d.argmax(),d.shape);r=float(d[k]);x,y=int(k[1])-1280,1280-int(k[0])
    if r<9: break
    q=H[k[0]-8:k[0]+9:4,k[1]-8:k[1]+9:4];l=min(B,key=lambda b:math.hypot(b[0]-x,b[1]-y));j=np.hypot(*(RA-[x,y]).T).argmin()
    L.append((x,y,round(r),'h%.0f'%H[k],'saillie%+.0f'%(H[k]-m[k]),'denivele%.1f'%np.ptp(q),l[2],round(math.hypot(l[0]-x,l[1]-y)),'voie',round(float(np.hypot(*(RA[j]-[x,y])))),R[j][2]));a=int(max(r*1.3,20));d[max(0,k[0]-a):k[0]+a,max(0,k[1]-a):k[1]+a]=0
for q in L: print(*q)
rail=[w for w in W if 'rail' in w['nom'].lower() or 'fer' in w['nom'].lower()];print([w['nom'] for w in rail],{w['f'][:3] for w in W})
print(C['riviere'][::25] if isinstance(C['riviere'],list) else 0)
print({k:(v if not isinstance(v,(list,dict)) else (type(v).__name__,len(v))) for k,v in C.items() if k in('details31','vie','nature31','lacs')})
