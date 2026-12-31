"""talus.py <dossier pret> : pente du sol devant la cour des urgences (repere du batiment, y de -14 a -36) et autour"""
import sys,json,math,numpy as np
import lieu_sf as LB,plan_sf as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);b=PB.BAT['urgences'];t=math.radians(b['a']);w=lambda x,y:PB.W(b['u']+x*math.cos(t)-y*math.sin(t),b['v']+x*math.sin(t)+y*math.cos(t))
for x in(-8,0,8): h=[sol(*w(x,y)) for y in np.arange(-8,-37,-1.)];print('x',x,'hauteurs',[round(v-h[0],2) for v in h[::2]],'pente la plus forte %.0f %%'%(100*max(abs(a-b_) for a,b_ in zip(h,h[1:]))))
