"""croise.py : 4. objets de la nuit l'un dans l'autre, objets de la nuit dans un batiment ; 5. fils electriques. -> croise.json, fils.json. Matiere pleine par cases de 6 cm (trous de moins de 35 cm bouches)."""
from mesure import *;import collections
MOL=re.compile(r'gravat|eboulis|caisse|carton|tas|terre|sable|debris|pneus|ferraille|tapis|herbe|feuilles|flaque|lierre|affiche|chiffon|bache|egout|grille|epars|farine|fils|guirlande|buisson|haricot|roseau|plante|_ble|sac|buches|bois|trappe|places|plaque|fleche|marelle|tertre|haut_|trou|tranchee|cable|tole|planche|palette|barbel|frise|filet|cadre|linge|enseigne|panneau_mur|fleurs|bac$|table|chaise|parasol|velo|boitier|descente|clim')
AV=json.load(open(E+'remplit/routes/base/m2_carte.json'))['inst'];VX={(n,round(q[0],1),round(q[1],1)) for n,L in AV.items() for q in L}
neuf=lambda n,q:(n,round(q[0],1),round(q[1],1)) not in VX
BAT=('entrepot','immeuble','grue','cheminee','hautes','gratte');v_=.06;_M={}
def plein(n):
    """(grille pleine, coin) du modele, et ses points pleins"""
    if n not in _M:
        T,m=vis(n);T=T[np.array([not mou(q) for q in m],bool)] if len(T) else T
        if not len(T): _M[n]=None;return None
        P,_,_=seme(T,v_*.7);o=P.min(0)-v_;s=tuple((np.ptp(P,0)/v_).astype(int)+3)
        if np.prod(s)>3e7: _M[n]=None;return None
        g=np.zeros(s,bool);i=((P-o)/v_).astype(int);g[i[:,0],i[:,1],i[:,2]]=1;g=nd.binary_closing(np.pad(g,((0,0),(0,0),(6,6))),np.ones((1,1,7)))[...,6:-6]|g;p=np.argwhere(g)*v_+o+v_/2;_M[n]=(g,o,p if len(p)<9000 else p[np.random.default_rng(0).choice(len(p),9000,False)])
    return _M[n]
def inverse(P,q):
    g=math.radians(q[3]);s=q[4] if len(q)>4 and q[4] else 1;c,d=math.cos(g)/s,math.sin(g)/s;x,y=P[:,0]-q[0],P[:,1]-q[1];return np.stack([x*c+y*d,-x*d+y*c,(P[:,2]-q[2])/s],-1)
OB=[];
for n,L in INST.items():
    if n in KIT and not re.match(r'arbre|sapin|buisson|rocher|souche|lc_|vt_fils|mo_fils',n) and not n.startswith(BAT):
        t=KIT[n][1]['assets'][n].get('taille')
        if t is None: continue
        r=math.hypot(max(-t[0],t[3]),max(-t[1],t[4]))
        for q in L: s=(q[4] if len(q)>4 and q[4] else 1);OB.append((n,q,r*s,q[2]+t[2]*s,q[2]+t[5]*s,neuf(n,q)))
X=np.array([[o[1][0],o[1][1]] for o in OB]);kd=cKDTree(X);rm=np.array([o[2] for o in OB]);R=[];vu=0
for i,o in enumerate(OB):
    if not o[5] or o[2]<.2: continue
    for j in kd.query_ball_point(X[i],o[2]+12):
        p=OB[j]
        if j==i or p[5] and j<i or math.dist(X[i],X[j])>o[2]+p[2] or o[4]<p[3]+.25 or p[4]<o[3]+.25: continue
        if MOL.search(o[0]) and MOL.search(p[0]) or MOL.search(o[0]) and o[4]-o[3]<1.2 or MOL.search(p[0]) and p[4]-p[3]<1.2: continue
        A,B=plein(o[0]),plein(p[0]);vu+=1
        if A is None or B is None: continue
        if len(A[2])>len(B[2]): A,B,a,b=B,A,p,o
        else: a,b=o,p
        w=tourne(A[2],a[1]);l=inverse(w,b[1]);k=((l-B[1])/v_).astype(int);d=((k>=0)&(k<np.array(B[0].shape))).all(1)&(l>=B[1]).all(1);d[d]=B[0][tuple(k[d].T)]
        if d.sum()<8: continue
        z=np.sort(np.ptp(np.quantile(l[d],[.03,.97],axis=0),0) if False else np.quantile(l[d],.97,axis=0)-np.quantile(l[d],.03,axis=0))[::-1]
        if z[1]>.25: R.append([round(float(z[1]),2),round(float(d.mean()),2),o[0],*[round(c,1) for c in o[1][:3]],p[0],*[round(c,1) for c in p[1][:3]],int(p[5])])
R.sort(key=lambda r:-r[0]);json.dump(R,open(ICI+'croise.json','w'));c=collections.Counter((r[2],r[6]) for r in R);print('neufs',sum(o[5] for o in OB),'paires regardees',vu,'croisees',len(R),c.most_common(25))
