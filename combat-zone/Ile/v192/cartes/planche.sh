#!/bin/bash
# planche.sh <id> <out> [petit] view1 view2 …: pictures on one sheet
id=$1; out=$2; shift 2; S=/tmp/claude-0/s/676820219990/scratchpad/v192; a=(); for v in "$@"; do a+=("$v"); done
cd $S; rm -f cartes/$id/vues/libre*.jpg; NODE_PATH=/opt/node22/lib/node_modules timeout 98 node outils/banc/banc.cjs $id "${a[@]}" 2>&1 | grep -E "ERREURS|RATE|ABSENT|rror" | head -5
python3 - $id $out <<'P'
import sys,glob,re
from PIL import Image
V=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/';L=sorted(glob.glob(V+'vues/libre*.jpg'),key=lambda f:int(re.findall(r'libre(\d+)',f)[0]));n=len(L);c=2;l=(n+1)//2
o=Image.new('RGB',(960*c,540*l))
for k,f in enumerate(L): o.paste(Image.open(f).convert('RGB').resize((960,540),Image.LANCZOS),(k%c*960,k//c*540))
o.save(V+f'tmp/{sys.argv[2]}.jpg',quality=88)
P
