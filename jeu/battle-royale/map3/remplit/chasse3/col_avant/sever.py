"""sever.py : 3. pour chaque batiment pose et chaque niveau : la place libre (corps de 35 cm) du batiment SEUL, puis avec tous les autres objets. Un morceau de plus de 1,5 m2 coupe du reste = porte, couloir ou palier bouche. -> bouches.json [[batiment,x,y,z,m2 coupes,modele coupable,cx,cy]]"""
from monde import *;from mesure import niveaux;from scipy import ndimage as nd;from scipy.spatial import cKDTree;import time,collections
G_=.1;R=float(os.environ.get('RAYON',.35));t0=time.time();BA=[(n,q) for n,L in INST.items() if n in KIT and n.startswith(('entrepot','immeuble','grue','ca_cabane')) for q in L]
AU=[];
for n,L in INST.items():
    if n in KIT and not n.startswith(('entrepot','immeuble','rocher')) and len(col(n)):
        T=col(n);d=np.ptp(T.reshape(-1,3),0)
        if T[...,2].max()<.4 and T[...,2].min()>-.15 and min(d[:2])<1: continue
        for q in L: AU.append((n,q,float(np.abs(T[...,:2]).max())*1.42))
AV_=json.load(open(E+'remplit/routes/base/m2_carte.json'))['inst'];VX={(n,round(q[0],1),round(q[1],1)) for n,L in AV_.items() for q in L};neuf=lambda n,q:(n,round(q[0],1),round(q[1],1)) not in VX
XY=np.array([a[1][:2] for a in AU]);kd=cKDTree(XY);O=[];nb=0
def carte(P,o,s):
    m=np.zeros(s,bool);i=np.floor((P[:,:2]-o)/G_).astype(int);w=((i>=0)&(i<np.array(s))).all(1);m[i[w,0],i[w,1]]=1;return m
for n,q in BA:
    T=tourne(col(n),q)
    if not len(T): continue
    a,b=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);o=a[:2]-1.5;s=tuple(((b-a)[:2]/G_+30).astype(int))
    if s[0]*s[1]>4e6: continue
    V=[(AU[i],tourne(col(AU[i][0]),AU[i][1])) for i in kd.query_ball_point((a[:2]+b[:2])/2,math.dist(a[:2],b[:2])/2+6)];V=[v for v in V if (v[1].reshape(-1,3)[:,:2].max(0)>o).all() and (v[1].reshape(-1,3)[:,:2].min(0)<b[:2]+1.5).all()]
    if not V: continue
    S,_,_=seme(T,.09);W=[seme(t,.09)[0] for _,t in V];k=np.repeat(np.arange(len(W)),[len(w) for w in W]);W=np.concatenate(W)
    for z0 in niveaux(tourne(col(n),[0,0,0,0])):
        z=q[2]+z0;lo,hi=z+.45,z+1.8;f=lambda P:(P[:,2]>lo)&(P[:,2]<hi);ms=carte(S[f(S)],o,s);w=W[f(W)];kw=k[f(W)]
        if not len(w): continue
        nb+=1;A=(nd.distance_transform_edt(~ms)*G_>R) if ms.any() else np.ones(s,bool)
        if z0>0: A&=nd.binary_dilation(carte(S[np.abs(S[:,2]-z)<.3],o,s),iterations=2)
        B=A&(nd.distance_transform_edt(~(ms|carte(w,o,s)))*G_>R);la,na=nd.label(A);lb,nb_=nd.label(B);ta=np.bincount(lb.ravel())*G_*G_
        if nb_<2: continue
        pa=nd.maximum(la,lb,np.arange(nb_+1)).astype(int)
        for u in np.unique(pa[1:]):
            c=[x for x in range(1,nb_+1) if pa[x]==u];
            if len(c)<2: continue
            g=max(c,key=lambda x:ta[x])
            for x in c:
                if x==g or ta[x]<1.5: continue
                dx=nd.distance_transform_edt(lb!=x);reste=np.isin(lb,[y for y in c if y!=x and ta[y]>=1.5 or y==g]);dr=nd.distance_transform_edt(~reste);d=np.where(A,dx+dr,1e9);i=np.unravel_index(np.argmin(d),d.shape);p=o+(np.array(i)+.5)*G_
                if d[i]*G_>3.5: continue
                e=np.hypot(w[:,0]-p[0],w[:,1]-p[1]);j=int(np.argmin(e));co=V[kw[j]][0];ce=o+(np.argwhere(lb==x)+.5)*G_;tb=V[kw[j]][1].reshape(-1,3)
                if (((ce>tb[:,:2].min(0)-.1)&(ce<tb[:,:2].max(0)+.1)).all(1)).mean()>.6 or re.match(r'gm_(voiture|auto|couvert|plat|tomb|loco|taxi)|gf_(lisse|wagon)|br_wagon',co[0]): continue
                O.append([n,round(float(p[0]),1),round(float(p[1]),1),round(z,1),round(float(ta[x]),1),co[0],round(co[1][0],2),round(co[1][1],2),round(float(e[j]),2),neuf(co[0],co[1])])
O.sort(key=lambda r:-r[4]);SO=os.environ.get('SORTIE','bouches.json');json.dump(O,open(SO,'w'));print('batiments',len(BA),'niveaux regardes',nb,'morceaux coupes',len(O),round(time.time()-t0),'s');[print(' ',*r) for r in sorted(O,key=lambda r:(-r[-1],-r[4]))[:int(os.environ.get('MAX',30))]]
print(collections.Counter(r[5] for r in O).most_common(20))
