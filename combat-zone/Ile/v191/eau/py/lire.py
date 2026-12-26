import numpy as np, json, os
from PIL import Image
F='/tmp/claude-0/s/676820219990/scratchpad/v191/eau/f/'
AV_='/tmp/claude-0/s/676820219990/scratchpad/v191/eau/avant/'          # the files of the 1.9, never written
N=897
def H0(): return (np.fromfile(AV_+'hauteur_2.bin','<u2').reshape(N,N).astype(np.float64)/65535*(144+16)-16)
PL=json.load(open(AV_+'placements_2.json'))
