import sys;sys.argv=['x','0','1']
from verif2 import *
W,H=640,400;I=[]
for x,y,u,v,z in [C['vie']['linge'][i] for i in(4,1,5)]:
    c=np.array([(x+u)/2,(y+v)/2,z]);d=np.array([u-x,v-y,0]);l=np.linalg.norm(d);d/=l;e=np.array([-d[1],d[0],0]);R=[INST[k][:2] for k in voisins(*c[:2],l) if not re.match('arbre|buisson',INST[k][0])];SC=scene(None,R)
    P=[];
    for t in np.linspace(-.7,l+.7,40): p=np.array([x,y,z])+d*t;P+=[[p-[0,0,.04],p+d*.3-[0,0,.04],p+[0,0,.04]],[p+[0,0,.04],p+d*.3-[0,0,.04],p-[0,0,.04]]]
    P=np.array(P);SC.append(({'teinte':[1,0,0]},np.concatenate([P,np.zeros((len(P),3,2)),np.tile([3.,0,0],(len(P),3,1))],-1)));I.append(np.hstack([rendu(SC,c+e*s*4+[0,0,-3.],c,95) for s in(1,-1)]))
Image.fromarray((np.vstack(I)*255).astype('u1')).save(I5+'img/corde.jpg',quality=80)
