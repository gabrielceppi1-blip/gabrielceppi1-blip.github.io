"""refaire_col.py [regex] : pour chaque modele fautif (hors batiments), boites simples calculees sur ce qu'on voit, gardees seulement si la mesure est meilleure -> cols.json {n:{taille,boites}}. Batiments : voir ajoute_col.py. Relancable."""
from mesure import *
GARDE=('rp_tente_a','rp_tente_b','rp_toboggan','id_phare','id_tour_garde','lc_saule','gf_ballons','gu_bache_toit','ch_trou_b','ch_trou_c','ch_trou_g')      # on y entre ou on y monte ; branches, ballons, bache en l'air ; trous de facade colles au mur
def boites(T,pas,amin):
    P,_,a=seme(T,min(.05,pas/5));w=P[:,2]>.05;P,a=P[w],a[w]
    if not len(P): return []
    o=P[:,:2].min(0)-.001;ix=np.floor((P[:,:2]-o)/pas).astype(int);k=ix[:,0]*100000+ix[:,1];s=np.lexsort((P[:,2],k));P,a,k,ix=P[s],a[s],k[s],ix[s]
    cut=np.where((np.diff(k)!=0)|(np.diff(P[:,2])>1.))[0]+1;R={}
    for q,b,c in zip(np.split(P,cut),np.split(a,cut),np.split(ix,cut)):
        if b.sum()<amin: continue
        f=np.cumsum(b)/b.sum();lo,hi=q[0,2],q[min(len(q)-1,np.searchsorted(f,.98)),2]
        if hi<.2: continue
        R[(int(c[0,0]),int(c[0,1]),round(lo/1.))]=(0. if lo<.6 else lo,hi,*[float(np.quantile(q[:,j],t)) for j in(0,1) for t in(.02,.98)])
    L=[]
    while R:
        a=min(R,key=lambda t:(t[2],t[0],t[1]));v=R[a];z=a[2]
        def ok(t):
            r=R.get(t);return r is not None and abs(r[0]-v[0])<.25 and abs(r[1]-v[1])<max(.15,.08*v[1])
        w=h=1
        while ok((a[0]+w,a[1],z)): w+=1
        while all(ok((a[0]+x,a[1]+h,z)) for x in range(w)): h+=1
        h2=w2=1      # l'autre sens, si la boite est plus grande
        while ok((a[0],a[1]+h2,z)): h2+=1
        while all(ok((a[0]+w2,a[1]+y,z)) for y in range(h2)): w2+=1
        if w2*h2>w*h: w,h=w2,h2
        q=np.array([R.pop((a[0]+x,a[1]+y,z)) for x in range(w) for y in range(h)]);L.append([q[:,2].min(),q[:,3].max(),q[:,4].min(),q[:,5].max(),q[:,0].min(),np.quantile(q[:,1],.75)])
    for b in L:      # rien de plus fin que 6 cm : un corps le traverserait
        for i in(0,2,4):
            if b[i+1]-b[i]<.06: m=(b[i]+b[i+1])/2;b[i],b[i+1]=m-.03,m+.03
    return [[round(float(x),2) for x in b] for b in L]
F_=np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]])
def tris(L): return np.concatenate([np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],float)[F_] for x0,x1,y0,y1,z0,z1 in L]) if L else np.zeros((0,3,3))
som=lambda r:(round(sum(q[0] for q in r['mur']),2),round(sum(q[0] for q in r['trav']),2))
def meilleur(n,nmax=int(os.environ.get('NMAX',70))):
    TV=vis(n);T=TV[0][np.array([not tendre(q) for q in TV[1]],bool)];av=som(etudie(n,TV=TV));B=None
    for pas in(.6,.45,.33,.25,.18):
        L=boites(T,pas,.35*pas*pas)
        if not L or len(L)>nmax: continue
        s=som(etudie(n,tris(L),TV));c=s[0]+s[1]+.012*len(L)
        if B is None or c<B[0]: B=(c,L,s,pas)
    return av,B
if __name__=='__main__':
    SO=ICI+'cols.json';O=json.load(open(SO)) if os.path.exists(SO) else {};M=json.load(open(ICI+'mesure_avant.json'));rx=re.compile(sys.argv[1] if len(sys.argv)>1 else '.');t0=time.time()
    for n,v in M.items():
        if not rx.search(n) or n not in INST or n.startswith(('entrepot','rocher','grue','cheminee','immeuble')) or MURS.get(n) or n in GARDE or re.search(SOUPLE,n): continue
        s=som(v)
        if n in O and sum(O[n]['apres'])<max(.6,.08*sum(O[n]['avant'])): continue
        if s[0]<.3 and s[1]<.4 or s[0]*v['nb']<1.5 and s[1]*v['nb']<1.5: continue
        if time.time()-t0>50: print('SUITE A',n);break
        av,B=meilleur(n)
        if B is None: print('RIEN',n,av);continue
        if n in O and sum(O[n]['apres'])+.012*len(O[n]['boites'])<=sum(B[2])+.012*len(B[1]): continue
        bon=sum(av)-sum(B[2])>.25 and sum(B[2])<.75*sum(av);bon and n not in O or print('%-22s x%d %s -> %s boites %d pas %.2f %s'%(n,v['nb'],av,B[2],len(B[1]),B[3],'' if bon else 'GARDE'))
        if bon: O[n]=dict(boites=B[1],taille=KIT[n][1]['assets'][n].get('taille'),avant=av,apres=B[2],nb=v['nb'])
        elif n in O: del O[n]
    json.dump(O,open(SO,'w'),separators=(',',':'));print(len(O),'modeles refaits',round(time.time()-t0),'s ; avant',np.round(sum(np.array(v['avant'])*v['nb'] for v in O.values())),'apres',np.round(sum(np.array(v['apres'])*v['nb'] for v in O.values())))
