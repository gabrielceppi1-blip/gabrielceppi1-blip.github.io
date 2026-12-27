"""diag.py <dossier> <lieux…> : sol atteint dans les pieces d'origine (essai/base) et plus dans les neuves : par taches (surface, boite), le bord avec le sol atteint, les meubles pres du bord."""
import sys,re,os,json,io,contextlib,numpy as np
O=os.path.dirname(os.path.abspath(__file__));D=os.path.dirname(O);M=os.path.abspath(sys.argv[1]);L=sys.argv[2:];os.environ['SORTIE27']=M;sys.path.insert(0,O);sys.argv=['x']
import controle27 as c27,controle26 as ct
def marche(n,d):
    c27.MOD=ct.MOD=d
    with contextlib.redirect_stdout(io.StringIO()) as f: a,T,D_,G,I=ct.marche(n)
    m=re.search(r'loot (\d+)/(\d+)(.*)',f.getvalue());return a,np.asarray(I),m and m[0][:300],f.getvalue()
for l in L:
    a0,I0,b0,_=marche(l,D+'/essai/base');a,I,b,_=marche(l,M);cl=lambda I:{(round(x/.16),round(y/.16),round(z/.5)) for x,y,z in I[:,:3]}
    K1=cl(I)
    from mathutils import kdtree
    k_=kdtree.KDTree(len(I));[k_.insert(p,i) for i,p in enumerate(I[:,:3])];k_.balance();K0=cl(I0);P=cl(np.array([p for p in I0[:,:3] if k_.find(p)[2]>.2] or [(99,99,99)]))
    print('##',l,'cases',len(K0),len(K1),'| base',b0,'| neuf',b,flush=True)
    vus=set();T=[]
    for k in P:
        if k in vus: continue
        q=[k];vus.add(k);C=[k]
        while q:
            x,y,z=q.pop()
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    for dz in(-1,0,1):
                        n=(x+dx,y+dy,z+dz)
                        if n in P and n not in vus: vus.add(n);q.append(n);C.append(n)
        T.append(C)
    me=np.array([m[1:7] for m in a['meubles']],float).reshape(-1,6);nom=[m[0] for m in a['meubles']]
    for C in sorted(T,key=len,reverse=True)[:7]:
        if len(C)*.0256<1.: break
        X=np.array(C)*(.16,.16,.5);f=[c for c in C if any((c[0]+i,c[1]+j,c[2]+dz) in K1 for i in(-1,0,1) for j in(-1,0,1) for dz in(-1,0,1))];F=np.array(f or [(0,0,99)])*(.16,.16,.5)
        d=[]
        for i,m in enumerate(me):
            h=np.abs(X[:,2]-m[2])<.7
            if not h.any(): continue
            g=np.radians(m[3]);u,v=(X[h,0]-m[0]),(X[h,1]-m[1]);p,q=u*np.cos(g)+v*np.sin(g),-u*np.sin(g)+v*np.cos(g);r=np.hypot(np.maximum(abs(p)-m[4],0),np.maximum(abs(q)-m[5],0));n=(r<.30).sum()
            if n: d.append((int(n),nom[i],round(m[0],1),round(m[1],1)))
        c=sum(x[0] for x in d)
        print('  %.1f m2 z %.1f..%.1f x %.1f..%.1f y %.1f..%.1f couvert %.0f%%'%(len(C)*.0256,X[:,2].min(),X[:,2].max(),X[:,0].min(),X[:,0].max(),X[:,1].min(),X[:,1].max(),100*c/len(C)),'bord',len(f),np.round(F[::max(1,len(F)//4)][:4],1).tolist(),sorted(d,reverse=True)[:3])
