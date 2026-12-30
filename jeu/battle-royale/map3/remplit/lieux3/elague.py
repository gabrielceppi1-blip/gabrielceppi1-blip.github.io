"""elague.py : note dans morts.json les scenes qui ne trouvent aucune place (elles coutent la moitie du temps) ; tables_lieux3.py les saute. A effacer si la map change."""
import sys,os;sys.path[:0]=['..','.'];os.path.exists('morts.json') and os.remove('morts.json')
from outil import *
import pose_lieux3
X=Map('avant/pret','avant/data');pose_lieux3.pose(X);json.dump([r[:2] for r in X.refus if len(r)==3 and r[0] in pose_lieux3.LX],open('morts.json','w'),ensure_ascii=False);print(len(X.refus))
