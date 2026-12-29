import sys;sys.path.insert(0,'..');sys.path.insert(0,'.')
from outil import *
import pose_routes as R,importlib.util
X=Map('essai/pret','essai/data');s=R.A(X);sp=importlib.util.spec_from_file_location('tm',S+'mobilier/donnees/textes_mo.py');sys.path.insert(0,S+'mobilier/donnees');T=importlib.util.module_from_spec(sp);sp.loader.exec_module(T)
s.PD=json.load(open(S+'mobilier/donnees/poteaux.json'));s.T_=T;s.NO={q[0]:q[1:3] for q in json.load(open(S+'final/etat/pret/m2_jeu.json'))['noms']}
print('lieux absents',[l for l in T.LIEUX if l not in s.NO],'fleches',[len(P['L']) for P in s.PD])
for i,q in enumerate(s.NO): pass
K=[k for k in s.bords(14,5.4) if 4<s.vlieu(*k[0]['p'][k[1]])<120];print(len(K))
for td in((66,22,.4),(75,26,.5),(66,22,9)):
    R.TD[:]=td;b=[s.fleches(tuple(w['p'][i]),[(w['th'][i],),(w['th'][i]+180,)]) for w,i,c in K];b=[x for x in b if x];print(td,len(b),len({x[1] for x in b}))
