import sys;sys.path[:0]=['.'];from terrasses4 import *;from scipy import ndimage as nd
H1=np.load(S+'serre/sol_neuf.npz')['H'].astype(float);H=np.load('essai/H.npy').astype(float);d=H-H1;l,n=nd.label(abs(d)>.05);W=json.load(open('essai/pret/m2_reseau.json'))['W']
for k in range(1,n+1):
    i,j=np.nonzero(l==k)
    if len(i)<4: continue
    x,y=j-1280.,1280.-i;m,v=mv(np.c_[x,y]);q=d[i,j];w=abs(q).argmax();print(len(i),'m2 metre',round(m.min()),round(m.max()),'v',round(v.min(),1),round(v.max(),1),'ecart',round(q.min(),1),round(q.max(),1),'pire a',x[w],y[w],'m',round(m[w]),'v',round(v[w],1),'avant',round(H1[i[w],j[w]],1),'apres',round(H[i[w],j[w]],1),'rail',round(float(V[int(m[w]),2]),1))
