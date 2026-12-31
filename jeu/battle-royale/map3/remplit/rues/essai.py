import sys,time,shutil,os;sys.path[:0]=['..','.']
from outil import *
for f in('pret/m2_carte.json','pret/m2_reseau.json','pret/m2_voies.json','pret/m2_voies.bin.gz','pret/m2_jeu.json','data/m2_placements.json'): shutil.copyfile('avant/'+f,'essai/'+f)
import pose_rues;X=Map('essai/pret','essai/data');t=time.time();pose_rues.pose(X);print(round(time.time()-t,1),'s',len(X.neufs),'objets');X.ecris();json.dump([[n,p.tolist(),h] for n,p,h in X._mis],open('mis.json','w'))
for k,v in X.rap.items(): print(k,*(v if k=='shops' else [v]),sep='\n  ' if k=='shops' else ' ')

