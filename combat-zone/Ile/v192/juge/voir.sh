#!/bin/bash
# voir.sh <id> <out> views…: pictures at chosen places (libre*), one sheet juge/essai/<out>.jpg
id=$1; out=$2; shift 2; S=/tmp/claude-0/s/676820219990/scratchpad/v192; V=$S/juge/f/${id}_$out; mkdir -p $V $S/juge/f/$id; T=$S/juge/f/$id/x_$out; 
NODE_PATH=/opt/node22/lib/node_modules nice -n 4 timeout 300 node $S/juge/banc/banc.cjs $id "$@" w=1280 h=720 2>&1 | grep -E "RATE|ABSENT|ERREURS [1-9]" | cut -c1-300
mv $S/juge/f/$id/libre*.jpg $V/; cd $S/juge; python3 - $id $out <<'Q'
import sys,glob,re
from PIL import Image
import numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/v192/juge/';L=sorted(glob.glob(D+f'f/{sys.argv[1]}_{sys.argv[2]}/libre*.jpg'),key=lambda f:int(re.findall(r'libre(\d+)',f)[0]));n=len(L);c=2 if n>1 else 1;o=Image.new('RGB',(960*c,540*((n+c-1)//c)))
for k,f in enumerate(L):
    i=Image.open(f).convert('RGB');o.paste(i.resize((960,540),Image.LANCZOS),(k%c*960,k//c*540));a=np.asarray(i.resize((480,270)),np.float32)/255;q=(a**2.2)@np.array([.2126,.7152,.0722]);print(k+1,'sous .05 %.0f %%'%((q<.05).mean()*100),'moy %.2f'%a.mean())
o.save(D+f'essai/{sys.argv[1]}_{sys.argv[2]}.jpg',quality=88)
Q
