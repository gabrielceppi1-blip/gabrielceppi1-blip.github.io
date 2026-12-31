"""mesure.py [regex] : 1. MUR INVISIBLE (m2 de solide a l'air libre, atteignable, sans rien de visible a 25 cm) et 2. ON TRAVERSE (m2 de visible haut de 60 cm et large de 50 sans rien de solide a 25 cm), par modele et par niveau. -> mesure.json {n:{mur:[[m2,part,z0,x,y]...],trav:[...]}}"""
import re,sys;from lire import *;from scipy import ndimage as nd;from scipy.spatial import cKDTree;import time
G=.1;ND_=float(os.environ.get('SEUIL',.25))
NAT=re.compile(r'^(arbre|sapin|buisson|souche)')
SOUPLE=r'buisson|haricots|tournesol|_ble$|lierre|roseau|plante|herbe|fleurs|linge|feuilles|velos|affiche|guirlande|fils|arrosoir'
MOU=re.compile(r'(?i)vitr|verre|glass|feuill|leaf|leaves|twig|herbe|lierre|fil_|cable|corde|filet|grillage|bache|tissu|rideau|linge')
VIT=re.compile(r'(?i)vitr|verre|glass|feuill|leaf|leaves|twig');mou=lambda m:bool((VIT if m.startswith('ind_') else MOU).search(m))
tendre=lambda m:mou(m) and not re.search(r'(?i)vitr|verre|glass',m)      # ce qu'un corps traverse vraiment : la vitre d'une voiture, non
def edt(m): return nd.distance_transform_edt(~m)*G if m.any() else np.full(m.shape,99.)
def carte(P,o,s):
    m=np.zeros(s,bool);i=np.floor((P[:,:2]-o)/G).astype(int);m[i[:,0],i[:,1]]=1;return m
def niveaux(T):
    """[(z du sol, masque utile ?)] : 0 = dehors, puis chaque etage solide de plus de 6 m2"""
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(N,axis=1)/2;h=(np.abs(N[:,2])>1.9*a)&(a>.02);z=T[h].mean(1)[:,2];L=[0.]
    if not h.any(): return L
    k=np.round(z/.1).astype(int);u=np.unique(k);w=np.array([a[h][k==q].sum() for q in u]);
    for q in np.argsort(-w):
        if w[q]>8 and u[q]*.1>1.2 and all(abs(u[q]*.1-l)>1.6 for l in L): L.append(float(u[q]*.1))
    return sorted(L)[:24]
def peau(P,o,s,lo,hi):
    """vrai pour les points sur la peau du solide (les cloisons entre deux boites collees ne genent personne)"""
    V=np.zeros((*s,int((hi-lo)/G)+3),bool);i=np.floor((P[:,:2]-o)/G).astype(int);k=np.floor((P[:,2]-lo)/G).astype(int)+1;V[i[:,0],i[:,1],k]=1
    for q in range(V.shape[2]): V[...,q]=nd.binary_fill_holes(nd.binary_closing(np.pad(V[...,q],2),iterations=1)[2:-2,2:-2]|V[...,q])
    V[...,0]=V[...,1];V[...,-1]=V[...,-2];return ~nd.binary_erosion(V,np.ones((3,3,3)))[i[:,0],i[:,1],k]
FAUTE=None      # si une liste : les points fautifs de chaque endroit (ajoute_col.py)
def etudie(n,Tc=None,TV=None):
    Tv,m=TV or vis(n);Tc=col(n) if Tc is None else Tc;R={'mur':[],'trav':[]}
    if not len(Tv): return R
    A=np.concatenate([Tv.reshape(-1,3),Tc.reshape(-1,3)]);o=A[:,:2].min(0)-1.2;s=tuple((np.ptp(A[:,:2],0)/G+26).astype(int));dur=np.array([not mou(q) for q in m])
    haut=A[:,2].max()>3.6 and (s[0]*s[1]*G*G)>30 and len(Tc)
    for z0 in (niveaux(Tc) if haut else [0.]):
        lo,hi=z0+.3,z0+2.
        def tranche(T,a,b): w=(T[...,2].max(1)>a)&(T[...,2].min(1)<b);return T[w],w
        def pts(T,pas,a,b): P,i,ar=seme(T,pas);k=(P[:,2]>a)&(P[:,2]<b);return P[k],i[k],ar[k]
        tv,wv=tranche(Tv,lo-.3,hi+.3);tc,_=tranche(Tc,lo-.3,hi+.3)
        V,iv,av=pts(tv,.08,lo-.3,hi+.3);S,_,sa=pts(tc,.08,lo-.3,hi+.3)
        kv=(V[:,2]>lo)&(V[:,2]<hi);ks=(S[:,2]>lo)&(S[:,2]<hi)
        if z0>0:
            f,_=tranche(Tc,z0-.3,z0+.3);F,_,_=pts(f,.08,z0-.3,z0+.3);fl=nd.binary_dilation(carte(F,o,s),iterations=2) if len(F) else np.zeros(s,bool)
        def libre(P):
            L=edt(carte(P,o,s))>.35
            if z0>0: L&=fl
            l,k=nd.label(L)
            if z0==0: b=np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]]));return np.isin(l,b[b>0])
            c=np.bincount(l.ravel());g=c*G*G>1.;g[0]=0;return g[l]
        if len(S) and ks.any():
            RV=edt(libre(V[kv]));P=S[ks];a=sa[ks];d=cKDTree(V).query(P,distance_upper_bound=1.)[0] if len(V) else np.full(len(P),9.);i=np.floor((P[:,:2]-o)/G).astype(int);w=(d>ND_)&(RV[i[:,0],i[:,1]]<.55)
            if not haut: w&=peau(P,o,s,lo,hi)
            if a[w].sum()>.15: c=np.median(P[w],0);R['mur'].append([round(float(a[w].sum()),2),round(float(a[w].sum()/a.sum()),2),round(z0,1),*np.round(c,1).tolist()])
        if kv.any() and dur.any():
            k=kv&dur[wv][iv] if len(iv) else kv;P=V[k];a=av[k]
            if not len(P): continue
            RS=edt(libre(S[ks]) if ks.any() else (np.ones(s,bool) if z0==0 else fl));d=cKDTree(S).query(P,distance_upper_bound=1.)[0] if len(S) else np.full(len(P),9.);i=np.floor((P[:,:2]-o)/G).astype(int);w=(d>ND_)&(RS[i[:,0],i[:,1]]<.35)
            if not w.any(): continue
            P,a,i=P[w],a[w],i[w];zx=np.full(s,-99.);zn=np.full(s,99.);np.maximum.at(zx,(i[:,0],i[:,1]),P[:,2]);np.minimum.at(zn,(i[:,0],i[:,1]),P[:,2]);h=(nd.maximum_filter(zx,3)-nd.minimum_filter(zn,3)>=.6)&(zx>-90);l,q=nd.label(h,np.ones((3,3)))
            t=l[i[:,0],i[:,1]];
            for r in np.unique(t[t>0]):
                e=t==r
                if np.hypot(*np.ptp(P[e][:,:2],0))>=.5 and a[e].sum()>.25: FAUTE is not None and FAUTE.append((n,z0,P[e],a[e],np.where(wv)[0][iv][k][w][e]));R['trav'].append([round(float(a[e].sum()),2),round(float(np.hypot(*np.ptp(P[e][:,:2],0))),1),round(z0,1),*np.round(np.median(P[e],0),1).tolist()])
    R['trav'].sort(key=lambda r:-r[0]);return R
if __name__=='__main__':
    rx=re.compile(sys.argv[1] if len(sys.argv)>1 else '.');SO=os.environ.get('SORTIE',ICI+'mesure.json');O=json.load(open(SO)) if os.path.exists(SO) and len(sys.argv)>1 else {};t0=time.time();FIN=float(os.environ.get('FIN',1e9))
    for n in sorted(INST):
        if n not in KIT or not rx.search(n) or NAT.search(n) or not INST[n] or (n in O and os.environ.get('SUITE')): continue
        t=time.time();r=etudie(n);O[n]={**r,'nb':len(INST[n]),'t':round(time.time()-t,1)}
        if time.time()-t0>FIN: break
    json.dump(O,open(SO,'w'));print(len(O),'modeles',round(time.time()-t0),'s',n)
