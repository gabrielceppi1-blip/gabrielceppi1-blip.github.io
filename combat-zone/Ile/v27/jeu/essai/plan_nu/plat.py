import plan as P,numpy as np
from shapely import contains_xy
bad=[]
for b in P.BAT:
    if b['mer'] or b['n'].startswith(('chateau','tuyaux','barrage')): continue
    m=P.masque(b['poly'].buffer(-.3));v=P.z[m]
    if len(v) and v.max()-v.min()>.6: bad.append((b['n'],b['lieu'],round(float(v.max()-v.min()),1)))
print('sol pas plat sous :',bad)
