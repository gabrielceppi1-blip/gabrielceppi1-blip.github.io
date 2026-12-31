"""comp.py : morceaux (sommets relies ou confondus) d'une piece d'un modele"""
import sys;sys.argv=['x','/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret','/x']+sys.argv[1:];sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/dessin4']
from uv import *
import json;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
AP='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/'
def ouvre(n): f=AP+json.load(open(AP+'m2_paquets.json'))[n][0];return json.load(open(f+'.json'))['assets'][n],np.memmap(f+'.bin',np.uint8,'r')
def morceaux(B,k,pas=.004):
    I=rangs(B,k);p=place(B,k);_,g=np.unique(np.round(p/pas).astype(int),axis=0,return_inverse=True);g=g.ravel();e=g[I];n=g.max()+1;c=connected_components(coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(n,n)))[1];return p,I,c[g]
