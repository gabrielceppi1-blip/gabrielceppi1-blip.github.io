import sys,os,shutil,time;I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[I,I+'..']
E=I+'../../final/etat/'
if 'neuf' in sys.argv: [shutil.copy(E+'pret/'+f,I+'essai/pret/'+f) for f in('m2_carte.json','m2_reseau.json','m2_voies.json','m2_voies.bin.gz')];shutil.copy(E+'data/m2_placements.json',I+'essai/data/')
from outil import *;import pose_geantes3 as G
t=time.time();X=Map(I+'essai/pret','%sessai/data'%I);G.pose(X);X.ecris();print(len(X.neufs),'objets',round(time.time()-t,1),'s');[print(k,v) for k,v in X.rap.items()];print('refus',X.refus)
