"""ajoute_col.py [regex] : batiments : ce qu'on voit et qu'on traverse (cheminees, garde-corps, meubles fixes) -> petites boites ajoutees ; battants ouverts et tissus laisses -> ajouts.json {n:{taille,boites}}. VOIR=1 : dit seulement."""
import mesure;from mesure import *;from refaire_col import tris,som;import collections
def points_boites(P,a,z0,pas):
    o=P[:,:2].min(0)-.001;ix=np.floor((P[:,:2]-o)/pas).astype(int);k=ix[:,0]*10000+ix[:,1];L=[]
    for q in np.unique(k):
        w=k==q
        if a[w].sum()<.03: continue
        p=P[w];lo,hi=np.quantile(p[:,2],[.01,.99]);b=[*np.quantile(p[:,0],[.02,.98]),*np.quantile(p[:,1],[.02,.98]),z0 if lo<z0+.65 else lo,hi+(.3 if hi>z0+2. else 0)]
        for i in(0,2,4):
            if b[i+1]-b[i]<.08: m=(b[i]+b[i+1])/2;b[i],b[i+1]=m-.04,m+.04
        L.append([round(float(x),2) for x in b])
    return L
def battant(P,z0):
    c=P[:,:2]-P[:,:2].mean(0);u,s,_=np.linalg.svd(c.T@c);q=c@u;t=np.quantile(np.abs(q[:,1]-np.median(q[:,1])),.9);l=np.ptp(q[:,0]);return t<.09 and .55<l<1.7 and np.quantile(P[:,2],.02)<z0+.65 and np.quantile(P[:,2],.98)>z0+1.7
if __name__=='__main__':
    rx=re.compile(sys.argv[1] if len(sys.argv)>1 else '.');M=json.load(open(ICI+'mesure_avant.json'));SO=ICI+'ajouts.json';O=json.load(open(SO)) if os.path.exists(SO) else {};t0=time.time();CC=collections.Counter()
    for n,v in M.items():
        if not n.startswith(('entrepot','cheminee','grue')) or n not in INST or not rx.search(n) or not v['trav'] or n in O and os.environ.get('SUITE'): continue
        if time.time()-t0>float(os.environ.get('FIN',48)): print('SUITE A',n);break
        TV=vis(n);mesure.FAUTE=[];av=som(etudie(n,TV=TV));L=[];q_=collections.Counter()
        for _,z0,P,a,it in mesure.FAUTE:
            m=collections.Counter(TV[1][it]).most_common(1)[0][0];d=battant(P,z0)
            if d: q_['BATTANT']+=round(float(a.sum()),1);continue
            if re.search('(?i)toile|enseigne|affiche|eau$',m): continue
            q_[str(m)]+=round(float(a.sum()),1);L+=points_boites(P,a,z0,.45)
        mesure.FAUTE=None
        if q_: print(n,'x%d'%v['nb'],av,len(L),dict((k,round(c)) for k,c in q_.most_common(5)))
        O[n]=dict(boites=L,taille=KIT[n][1]['assets'][n].get('taille'),avant=av,battants=q_['BATTANT'],nb=v['nb'])
    json.dump(O,open(SO,'w'),separators=(',',':'));print(len(O),round(time.time()-t0),'s')
