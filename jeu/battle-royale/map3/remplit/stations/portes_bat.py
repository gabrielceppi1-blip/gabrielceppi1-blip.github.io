"""portes_bat.py noms... : ou s'ouvrent les batiments (repere du modele) : on marche tout droit de dehors vers dedans, a 0,5 et 1,2 m du sol"""
import sys,numpy as np
from numba import njit
E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=E_+'final/';NO=sys.argv[1:];sys.argv=['flotte',F+'etat/pret/','402,-60','60']
SRC=open(F+'flotte.py').read().split('\nIN=[')[0];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
@njit
def coupe(T,o,d,L):
    b=L
    for i in range(len(T)):
        a=T[i,0];e1=T[i,1]-a;e2=T[i,2]-a;p=np.cross(d,e2);t=(e1*p).sum()
        if abs(t)<1e-9: continue
        s=o-a;u=(s*p).sum()/t
        if u<0 or u>1: continue
        q=np.cross(s,e1);v=(d*q).sum()/t
        if v<0 or u+v>1: continue
        k=(e2*q).sum()/t
        if 0<k<b: b=k
    return b
for n in NO:
    T=g['col'](n);a,b=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);print(n,a.round(1),b.round(1))
    for co,ax,sg in(('-v',1,1),('+v',1,-1),('-u',0,1),('+u',0,-1)):
        o_=1-ax;S='';c=np.arange(a[o_]+.25,b[o_],.5)
        for x in c:
            l=[]
            for z in(.6,1.3):
                o=np.zeros(3);d=np.zeros(3);o[o_]=x;o[ax]=(a if sg>0 else b)[ax]-sg*.3;o[2]=z;d[ax]=sg;l.append(coupe(T,o,d,30.))
            S+='%x'%int(min(15,min(l)))
        print('  ',co,'de %.1f :'%c[0],S)      # chaque lettre = 0,5 m de facade ; chiffre = metres libres
