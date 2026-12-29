"""profil.py : triangles de pres du manoir, fonction par fonction (hors fonctions appelees dedans)"""
import sys,collections
sys.argv=['x'];import manoir_ml as MM,meubles_ml as ME,lib_ml as LM,base27,kit31
C=collections.Counter();N=collections.Counter();P=[0];LU={}
def nt(B):
    s=0
    for k,v in B.T.items():
        i,c=LU.get(k,(0,0));c+=sum(len(a) for a in v[i:]);LU[k]=(len(v),c);s+=c
    return s
def en(n,f):
    def g(B,*a,**k):
        if not hasattr(B,'T'): return f(B,*a,**k)
        t=nt(B);P.append(0);r=f(B,*a,**k);d=nt(B)-t;C[n]+=d-P.pop();N[n]+=1;P[-1]+=d;return r
    return g
import lib_fs,lib_vt
S=set('fac cl brisis balus volees cage cage_comble esc grille_f lustre2 table2 chaise2 fauteuil biblio lit2 armoire2 commode2 bureau2 piano chem2 fourneau crochets horloge globe malle drap baignoire tonneaux rideaux lierre fen chemi_toit vase_j tapis2 casier_vin marches mur6 dalle_poly sale chandelier balustre image cheval perron trottoir voile_b bouquet touffe cous rev meuble combles dehors coque'.split())
for q in(LM,ME,MM,lib_fs,lib_vt,kit31,base27):
    for n in S:
        if callable(getattr(q,n,None)) and not getattr(getattr(q,n),'_v',0): g=en(n,getattr(q,n));g._v=1;setattr(q,n,g)
B=kit31.Kit(3,False,False);MM.manoir(B);print('total',nt(B));print(' '.join('%s:%d(%d)'%(n,c,N[n]) for n,c in C.most_common(34)))
