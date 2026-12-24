import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
from debug2 import mes
P,N,U,F,W,pt,ao,B,nm,PAR=corps(); m={n:i for i,n in enumerate(nm)}; mes(P,F,pt,B[m['LeftForeArm']],B[m['LeftHand']],-1,'elle liaison')
V,F0,F1,nm,PAR,Hd,part,_=PA.lit(); mes(V[:,:3],F0,part,Hd[m['LeftForeArm']],Hd[m['LeftHand']],-1,'lui liaison')
