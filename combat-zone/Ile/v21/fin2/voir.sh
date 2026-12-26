#!/bin/bash
# bash voir.sh debout,essaim [0.18,0.5,0.85] : builds, puts the film into the open bench, takes the pictures, one sheet vues/v.jpg (one row a shot)
cd /tmp/claude-0/s/676820219990/scratchpad/v21/fin2; bash monte.sh | grep -v OK; M=${2:-0.18,0.5,0.85}; curl -s localhost:9900/recharge | cut -c1-900; curl -s "localhost:9900/vues?plans=$1&m=$M" | tee log/vues.txt | cut -c1-300
python3 - "$1" "$M" <<'P'
import sys
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v21/fin2/vues/';P=sys.argv[1].split(',');M=[round(float(x)*100) for x in sys.argv[2].split(',')]
R=[]
for p in P:
    r=[]
    for m in M:
        try: im=Image.open(D+f'ligne/{p}_{m}.jpg'); w,h=im.size; r.append(im.crop((0,int(h*.115),w,int(h*.885))))
        except Exception as e: print(e)
    R.append(r)
w,h=R[0][0].size; n=len(M); W=w*n
s=Image.new('RGB',(W,h*len(R)))
for j,r in enumerate(R):
    for i,im in enumerate(r): s.paste(im,(i*w,j*h))
s.save(D+'v.jpg',quality=88); print(s.size)
P
