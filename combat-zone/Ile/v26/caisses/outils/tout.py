"""python3 tout.py : every model that holds loot → tmp/places.json {model: {n: how many, a: m², L: [[x,y,z,degrees,floor,note]…]}}. In 3 processes."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
from multiprocessing import Pool
bu=json.load(open(D+'butin_2.json'))
def un(k):
    try:
        O=[];aire=0;log=[]
        if k not in modeles() or not len(col(k)):return k,None
        for z,pts in etages(k,bu=bu):
            s=Salle(k,z,pts);aire+=float(s.va.sum())*PQ*PQ;P=places(s) or places(s,bord=True,most=4);log.append((round(z,2),len(pts),len(P)));O+=[[*q[:2],round(z,3),q[2],round(z,2),round(q[3],2)] for q in P]
        return k,dict(a=round(aire,1),L=O,log=log)
    except Exception as e:return k,dict(err=repr(e))
if __name__=='__main__':
    L=sys.argv[1:] or sorted(bu)
    with Pool(3) as p:R=dict(p.imap_unordered(un,L,chunksize=2))
    f=S+'v26/caisses/tmp/places.json'
    if sys.argv[1:] and os.path.exists(f):R={**json.load(open(f)),**R}
    json.dump(R,open(f,'w'));print(len(R),'modèles');print('erreurs',{k:v['err'] for k,v in R.items() if v and 'err' in v});print('sans place',[k for k,v in R.items() if not v or not v.get('L')])
