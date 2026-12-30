import sys,time,shutil;sys.path[:0]=['..','.']
from outil import *
for f in('pret/m2_carte.json','data/m2_placements.json'): shutil.copyfile('avant/'+f,'essai/'+f)
import pose_rues3;X=Map('essai/pret','essai/data');t=time.time();pose_rues3.pose(X);print(round(time.time()-t,1),'s',len(X.neufs),'objets');X.ecris();json.dump([[n,p.tolist(),h] for n,p,h in X._mis],open('mis.json','w'))
import collections;print(dict(collections.Counter(n for n,_,_ in X._mis)))
for k,v in X.rap.items(): print(k,str(v)[:900])
