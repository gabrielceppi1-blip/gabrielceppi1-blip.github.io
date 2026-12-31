import json,math,re,numpy as np,gzip
import sys;sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/pylib')
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'campagne/';N,R_=2561,1280
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);exec('def ecrit_sol'+_t.split('def ecrit_sol')[1].split('\n')[0])
from scipy import ndimage as nd
def haut(H,x,y):
    x=np.asarray(x,float);r=nd.map_coordinates(H,[R_-np.atleast_1d(np.asarray(y,float)),np.atleast_1d(x)+R_],order=1,mode='nearest');return r if x.ndim else float(r[0])
