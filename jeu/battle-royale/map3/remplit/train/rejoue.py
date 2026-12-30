"""rejoue.py : pose_train sur la map d'essai, en memoire : rien n'est ecrit. Les objets deja enterres par l'essai reprennent la hauteur du sol."""
import sys,json;sys.path.insert(0,'../remplit');from outil import Map
import pose_train as Q
X=Map('essai/pret','essai/data');n=0
for I in(X.C['inst'],X.PL['inst'],X.C['details31']):
    for m,L in I.items():
        for q in L:
            if len(q)>3 and q[2]==-500.: q[2]=round(X.sol(q[0],q[1]),3);n+=1
s=lambda I:sum(q[2]==-500. for L in I.values() for q in L if len(q)>3)
Q.pose(X);print('releves',n,'; enterres : carte',s(X.C['inst']),'details',s(X.C['details31']),'placements',s(X.PL['inst']))
i=[(m,round(q[0]),round(q[1])) for m,L in X.C['inst'].items() if not m.startswith(('buisson','arbre','sapin','rocher','souche','ca_buisson','dt_herbe')) for q in L if len(q)>3 and q[2]==-500.];print(len(i),i[:40])
