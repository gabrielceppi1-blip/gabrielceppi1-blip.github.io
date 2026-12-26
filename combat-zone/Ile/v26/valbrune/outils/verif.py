import json,sys,os
S='/tmp/claude-0/s/676820219990/scratchpad/'
C=json.load(open(S+'v26/valbrune/corr.json'))
for B in (S+'v25/Final25/',S+'v26/Final26/'):
    print(B[-16:],[(f,a[:40],n) for f,a,b in C for n in [open(B+f,encoding='utf8').read().count(a)] if n!=1] or 'tous une fois',len(C))
