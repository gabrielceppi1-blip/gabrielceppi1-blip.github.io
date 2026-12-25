# picks, one at a time, where a stack of planks cuts the longest views
import sys,math,numpy as np;sys.path.insert(0,sys.path[0])
from cartes import *
c=moulin() if sys.argv[1]=='moulin' else fonderie();added=[]
for it in range(30):
    d,seg=sight(c)
    if d<=34.5: break
    a,b=np.array(seg[0]),np.array(seg[1]);M,X,Y=raster(c,0,2.6,.75);ok=None
    for t in (.5,.55,.45,.6,.4,.65,.35,.7,.3,.75,.25,.8,.2,.86,.14):
        p=a+(b-a)*t
        if not M[int((p[1]+Y)/.1),int((p[0]+X)/.1)] and abs(p[0])>2.6 and min(math.hypot(*(p-np.array(q))) for q in (c.k['A'],c.k['B'],*c.k['sites']))>2.5: ok=p;break
    if ok is None: print('rien pour',d,seg);break
    x,y=[round(float(v),1) for v in ok];yaw=round(math.degrees(math.atan2(*(b-a)[::-1]))+90)%180
    c.bx('x',x,y,0,2.4,1.1,2.1,yaw);added.append((x,y,yaw));print(it,round(d,1),(x,y,yaw))
print(added,sight(c)[0])
