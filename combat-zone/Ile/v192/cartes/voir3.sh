#!/bin/bash
# voir3.sh <id> <out> args… : pictures (libreN) then one sheet of 2 columns
id=$1; out=$2; shift 2; S=/tmp/claude-0/s/676820219990/scratchpad/v192; cd $S; rm -f cartes/$id/vues/libre*.jpg
NODE_PATH=/opt/node22/lib/node_modules timeout 170 node outils/banc/banc.cjs $id "$@" 2>&1 | grep -E "RATE|ABSENT|rror" | grep -v 'GL Driver' | head -5
python3 - $id $out <<'P'
import sys,glob,re
from PIL import Image
import numpy as np
V=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/';L=sorted(glob.glob(V+'vues/libre*.jpg'),key=lambda f:int(re.findall(r'libre(\d+)',f)[0]));n=len(L);l=(n+1)//2
o=Image.new('RGB',(1920,540*l))
for k,f in enumerate(L):
    i=Image.open(f).convert('RGB');o.paste(i.resize((960,540),Image.LANCZOS),(k%2*960,k//2*540));a=np.asarray(i.resize((480,270)),np.float32)/255;q=((a**2.2)*[.2126,.7152,.0722]).sum(2);print(k+1,'sous 0,05 : %.0f %%'%((q<.05).mean()*100),'moyenne ecran %.2f'%a.mean())
o.save(V+f'tmp/{sys.argv[2]}.jpg',quality=88)
P
