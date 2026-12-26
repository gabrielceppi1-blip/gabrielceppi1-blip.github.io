import sys
from clips import *
from os22 import image
n=int(sys.argv[2]) if len(sys.argv)>2 else 10
D=globals()[sys.argv[1]]();c=float(sys.argv[3]) if len(sys.argv)>3 else .3
planche(D,[D.T*k/(n-1) for k in range(n)],f'../vues/v_{D.nom}.png',(((3.7,1.35,c+.5),(0,.72,c)),((-1.9,1.9,c+3.2),(0,.70,c))),w=184,h=230,fov=36)
print(D.nom,bilan(D));print('   ',contacts(D))
