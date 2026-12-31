import sys;sys.argv=['x','../essai/pret3']
from verifie_pr import *
Q=nuage('entrepot_pr_phare');V=np.zeros((60,60,80),bool);I=np.floor((Q+[7.5,7.5,1.])/.25).astype(int);w=((I>=0)&(I<[60,60,80])).all(1);V[tuple(I[w].T)]=True
for z in(.45,.95,1.45,1.95): k=int((z+1)/.25);print('z',z);[print(''.join('#' if V[i,j,k] else '.' for i in range(12,50))) for j in range(43,16,-1)]
