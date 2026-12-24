#!/bin/bash
# feuille4.sh <id> <out> args of the bench… : pictures on one sheet (tmp/<out>.jpg) + darkness of each
id=$1; out=$2; shift 2; S=/tmp/claude-0/s/676820219990/scratchpad/v192; cd $S; mkdir -p cartes/$id/tmp; rm -f cartes/$id/vues/libre*.jpg; touch cartes/$id/tmp/t0
NODE_PATH=/opt/node22/lib/node_modules timeout ${T:-98} node outils/banc_b4/banc.cjs $id dehors=0 "$@" 2>&1 | grep -E "ERREURS|RATE|ABSENT|rror" | grep -v "Driver Message" | head -5
python3 - $id $out <<'P'
import sys,glob,re,os
from PIL import Image
import numpy as np
D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/';t0=os.path.getmtime(D+'tmp/t0');L=[f for f in glob.glob(D+'vues/*.jpg') if os.path.getmtime(f)>=t0-.01 and 'planche' not in f]
k=lambda f:(int((re.findall(r'libre(\d+)',f) or ['0'])[0]),f);L.sort(key=k);n=len(L);c=2;l=(n+1)//2;o=Image.new('RGB',(960*c,540*l))
for i,f in enumerate(L):
    im=Image.open(f).convert('RGB'); o.paste(im.resize((960,540),Image.LANCZOS),(i%c*960,i//c*540)); a=np.asarray(im.resize((480,270)),np.float32)/255; q=(a**2.2)@np.array([.2126,.7152,.0722],np.float32); print(f'{i} {os.path.basename(f):12s} sous .05 {(q<.05).mean()*100:4.0f} %  sous .012 {(q<.012).mean()*100:4.0f} %  moyenne {a.mean():.2f}')
o.save(D+f'tmp/{sys.argv[2]}.jpg',quality=86)
P
