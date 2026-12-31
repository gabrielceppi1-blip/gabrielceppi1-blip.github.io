"""routes.py SORTIE : geometrie des voies (rayon, angle, largeur, bouts) et largeur libre"""
from mesure import *;import collections
from scipy.spatial import cKDTree
RS=json.load(open(DA+'m2_reseau.json'));W=RS['W'];T,K,OB=fait();c,L=range_(T);A=[];XY=np.concatenate([np.array(v['P'])*[1,-1] for v in W]);ID=np.concatenate([np.full(len(v['P']),i) for i,v in enumerate(W)]);KT=cKDTree(XY)
for iv,v in enumerate(W):
    p=np.array(v['P'],float)*[1,-1];z=np.array(v['h'],float);ds=v['ds']
    # rayon sur une corde de 6 m
    k=max(1,round(3/ds))
    if len(p)>2*k+1:
        a,b,e=p[:-2*k],p[k:-k],p[2*k:];s=abs((b-a)[:,0]*(e-a)[:,1]-(b-a)[:,1]*(e-a)[:,0])/2;R=np.linalg.norm(b-a,axis=1)*np.linalg.norm(e-b,axis=1)*np.linalg.norm(e-a,axis=1)/np.maximum(4*s,1e-6);i=0;q=R<7
        while i<len(q):
            if q[i]:
                j=i
                while j<len(q) and q[j]: j+=1
                m=i+int(R[i:j].argmin());A.append(['VIRAGE',v['nom'],*p[m+k].round(1).tolist(),round(float(R[m]),1),v['l']]);i=j
            i+=1
    t=np.degrees(abs((np.diff(np.unwrap(np.arctan2(*np.diff(p,axis=0).T[::-1]))))))
    for i in np.nonzero(t>25)[0]: A.append(['ANGLE',v['nom'],*p[i+1].round(1).tolist(),round(float(t[i])),v['l']])
    g=abs(np.diff(z))/np.maximum(np.linalg.norm(np.diff(p,axis=0),axis=1),.05)
    for i in np.nonzero(g>.28)[0][:1]: A.append(['PENTE',v['nom'],*p[i].round(1).tolist(),round(float(g.max()),2),int((g>.28).sum())])
    # bouts : a quoi touchent-ils ?
    if not v['rail'] and np.linalg.norm(p[0]-p[-1])>3:
        for e,q in(('debut',p[0]),('fin',p[-1])):
            d,k_=KT.query(q,400);o=ID[k_]!=iv;dv=float(d[o].min()) if o.any() else 99.
            if dv>v['l']/2+4:
                bt=min(((max(abs(b['x']-q[0]),0)**2+(b['y']-q[1])**2)**.5,b['n']) for b in C['bat']);A.append(['BOUT',v['nom'],*q.round(1).tolist(),'voie a %.0f m'%dv,'%s a %.0f m'%(bt[1],bt[0]),v['L'] and round(v['L'])])
    # largeur libre au vrai niveau
    l=v['l']/2;S=np.arange(-l+.2,l-.19,.35);tn=np.gradient(p,axis=0);tn/=np.maximum(np.linalg.norm(tn,axis=1),1e-9)[:,None];no=np.stack([-tn[:,1],tn[:,0]],-1)
    if v['rail']: S=np.array([0.])
    d,w=gene(np.concatenate([np.c_[p+no*s,z] for s in S]),T,K,c,L,.5,1.5);d=d.reshape(len(S),-1);w=w.reshape(len(S),-1);mx=d.max(0);q=mx<(1.2 if not v['rail'] else 1.3);i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            m=i+int(mx[i:j].argmin());A.append(['SERRE',v['nom'],*p[m].round(1).tolist(),round(2*float(mx[m]),1),v['l'],collections.Counter(OB[x][0] for x in w[:,i:j].ravel() if x>=0).most_common(3)]);i=j
        i+=1
# largeurs : deux voies bout a bout de largeurs differentes
for iv,v in enumerate(W):
    if v['rail']: continue
    for q in(v['P'][0],v['P'][-1]):
        for iw in range(iv+1,len(W)):
            u=W[iw]
            if u['rail']: continue
            for r in(u['P'][0],u['P'][-1]):
                if math.dist(q,r)<3 and abs(u['l']-v['l'])>1.4: A.append(['LARGEUR',v['nom']+'/'+u['nom'],round(q[0],1),round(-q[1],1),v['l'],u['l']])
json.dump(A,open(sys.argv[1]+'_routes.json','w'));print(collections.Counter(a[0] for a in A),len(W),'voies')
for g in('ANGLE','VIRAGE','SERRE','PENTE','LARGEUR','BOUT'):
    l=[a for a in A if a[0]==g];l.sort(key=lambda a:a[4] if g in('VIRAGE','SERRE') else -a[4] if isinstance(a[4],(int,float)) else 0);print(g,l[:26])
