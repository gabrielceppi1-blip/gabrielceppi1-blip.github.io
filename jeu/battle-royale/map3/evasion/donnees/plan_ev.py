"""plan_ev.py : les 4 scenes de l evasion : places, transformation du bateau penche, points de bots, coffres, controles, objets poses autour"""
import math,numpy as np
_r,_p=math.radians(10),math.radians(2)
ROT=np.array([[math.cos(_p),0,-math.sin(_p)],[0,1,0],[math.sin(_p),0,math.cos(_p)]])@np.array([[1,0,0],[0,math.cos(_r),-math.sin(_r)],[0,math.sin(_r),math.cos(_r)]]);DEC=np.array([0,0,-1.7])
def nav(x,y,z): return tuple(round(float(q),3) for q in ROT@np.array([x,y,z],float)+DEC)        # repere du bateau droit (x proue, y babord, z depuis la quille) -> repere de l objet
ZF,ZD,ZP,ZG=1.15,4.6,7.22,6.0      # cale, pont, passerelle de pilotage, gaillard
# cabane : arbre 1 en (0, 0), plateforme a 5 m ; arbre 2, plateforme a 7 m
A1,A2=(0.,0.),(15.9,1.3);HA,HB_=5.,7.;PA=3.9;PBX=(9.6,18.2);PBY=(-4.,4.);CAB=(11.7,17.1,-2.5,2.6)
# ballon
NZ_=2.5
