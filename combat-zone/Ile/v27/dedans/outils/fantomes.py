"""fantomes.py <dossier> <pieces…> : arrets invisibles (bloc de collision de la taille d'un meuble, sans rien de dessine dedans) et inversement meubles sans arret."""
import sys,os,json,io,contextlib,numpy as np
O=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,O);M=os.path.abspath(sys.argv[1]);L=sys.argv[2:];os.environ['SORTIE27']=M;sys.argv=['x']
import controle27 as c27,controle26 as ct
c27.MOD=ct.MOD=M
def comp(T):
    k=np.round(T.reshape(-1,3),2);u,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.reshape(-1,3);par=np.arange(len(u))
    def f(i):
        while par[i]!=i: par[i]=par[par[i]];i=par[i]
        return i
    for a,b,c in inv:
        a,b,c=f(a),f(b),f(c);par[b]=a;par[c]=a
    return np.array([f(i) for i in inv[:,0]])
if __name__=='__main__':
    for n in L:
        with contextlib.redirect_stdout(io.StringIO()): _,a,T,Dr=ct.lit(n)
        g=comp(T);S=(Dr.min(1),Dr.max(1));F=[]
        for i in np.unique(g):
            q=T[g==i].reshape(-1,3);lo,hi=q.min(0),q.max(0);d=hi-lo
            if d[2]<.25 or d[2]>2.4 or max(d[:2])>2.8 or min(d[:2])<.08 or len(q)<18: continue
            v=((S[1]>lo-.03)&(S[0]<hi+.03)).all(1);c=Dr[v].reshape(-1,3) if v.any() else np.zeros((0,3));h=c[:,2].max()-lo[2] if len(c) else 0;w=((c>lo-.06)&(c<hi+.06)).all(1).sum() if len(c) else 0
            if w<4: F.append([round(float(x),2) for x in (*((lo+hi)/2)[:2],lo[2],*d)])
        print(n,'composants',len(np.unique(g)),'fantomes',len(F),F[:12],flush=True)
