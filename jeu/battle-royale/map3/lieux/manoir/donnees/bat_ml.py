"""bat_ml.py : py.sh bat_ml.py [vite] [noms] -> pret/entrepot_ml_<nom>.json/.bin"""
import resource
from manoir_ml import *
F={'entrepot_ml_manoir':manoir}
exec(open(D+'donnees/facade_ml.py',encoding='utf8').read())
if os.path.exists(D+'donnees/autres_ml.py'): exec(open(D+'donnees/autres_ml.py',encoding='utf8').read())
if __name__=='__main__':
    vite='vite' in sys.argv;L_=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in L_:
        n=n if n in F else 'entrepot_ml_'+n
        try:
            BATT.pop(n,None);MEUB.clear();P=Paquet();fab(P,n,F[n],5 if vite else 14);u=[];[u.append(q) for q in BATT.get(n,[]) if q not in u];u and P.assets[n].update(battants=u);P.assets[n]['meubles']=[list(q) for q in MEUB];u and fab(P,'tf_porte',KIT['tf_porte'],8);[q.pop('vieux',None) for q in P.assets.values()];ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-1500:],flush=True)
    print('memoire',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo')
