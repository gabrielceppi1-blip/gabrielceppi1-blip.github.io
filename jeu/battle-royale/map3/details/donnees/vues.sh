#!/bin/bash
# vues.sh SORTIE "LIEU|vue" … : avant / apres, meme endroit, une ligne par vue
O=$1;shift;rm -f ../essai/vv_*.jpg;i=0;for q in "$@";do i=$((i+1));bash ../../rue29/donnees/py.sh voir_dt.py /tmp/claude-0/s/676820219990/scratchpad/equipes/details/essai/pret "${q%%|*}" ../essai/vv_$(printf %02d $i).jpg "${q##*|}" 2>&1 | tail -4 | cut -c1-260;done
python3 -c "
import glob;from PIL import Image,ImageDraw
F=sorted(glob.glob('../essai/vv_*.jpg'));I=[Image.open(f) for f in F];w,h=I[0].size;o=Image.new('RGB',(w*2,h*-(-len(I)//2)));[o.paste(q,(k%2*w,k//2*h)) for k,q in enumerate(I)];o.save('$O',quality=86);print(o.size)"
