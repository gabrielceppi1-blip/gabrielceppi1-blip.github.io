"""essai.py : map d'avant + sol comme le chef + pose ; chiffres"""
import time,collections;from base import *;from cours_ch import comme_le_chef;import pose_chantiers
X=Map('avant/pret','avant/data');comme_le_chef(X);t=time.time();a={n:len(l) for n,l in X.C['inst'].items()};pose_chantiers.pose(X);print(round(time.time()-t,1),'s',len(X.neufs),'poses',len(X.refus),'refus')
[print(str(r)[:230]) for r in X.refus if ':' in str(r[0]) and 'mur:' not in r[0] and 'facade:' not in r[0] and r[1]=='']
vol=[n for n,l in X.C['inst'].items() for q in l[a.get(n,0):] if q[2]+X.DI[n][0][2]*q[4]>min(X.sol(*p) for p in coins(X.DI,n,q))+.05 and q[2]<X.sol(q[0],q[1])+1.5 and(X.route(q[0],q[1])[0]>0)];print('qui flottent',len(vol),collections.Counter(vol).most_common(12));print('ecart du pire',max([0]+[round(q[2]+X.DI[n][0][2]-min(X.sol(*p) for p in coins(X.DI,n,q)),2) for n,l in X.C['inst'].items() if n=='ch_trou_g' for q in l]));print('murs enterres des deux cotes',[sum(1 for m in('dt_mur_b','dt_mur_c','dt_mur_p','dt_mur_w','br_mur_brique','ca_muret_3') for q in I.get(m,[]) if q[2]<-100) for I in(X.C['inst'],X.PL['inst'])]);T_=[(p[0],p[1]) for p in((1,-184),(563,-319),(608,365))];print('sur une voie hors travaux',[(n,round(x),round(y)) for x,y,_,n in X.neufs if X.route(x,y)[0]<0 and min(math.dist((x,y),t) for t in T_)>85]);X.P,X.D='essai/pret/','essai/data/';X.ecris()
from carte import dessine
I=[];import os
for x,y,R in(eval(os.environ['VUES']) if 'VUES' in os.environ else ()): dessine(X,x,y,R,'/tmp/q.png',480);I.append(Image.open('/tmp/q.png').copy())
I and None;im=Image.new('RGB',(960,480*((len(I)+1)//2) or 10));[im.paste(q,((i%2)*480,(i//2)*480)) for i,q in enumerate(I)];im.save('apres.png')
