#!/bin/bash
# dm_photos.sh <map…> : one drawn page per map, tried again (4 times at most) when the machine killed it; says it in log/photos.txt
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; : > $D/log/photos.txt
for K in "$@"; do for n in 1 2 3 4; do
 QUOI=$K bash $S/v25/tour.sh ${GO:-10} bash $D/outils/dm_vues.sh
 m=$(python3 -c "
from PIL import Image;import numpy as np
print(int(min(np.asarray(Image.open('$D/vues/'+f+'.jpg').convert('L'),float).mean() for f in dict(fonderie=['carte_fonderie','f_coulee'],moulin=['carte_moulin','m_est','m_pont','m_grenier'])['$K'])))")
 echo "$(date -u +%H:%M) $K essai $n : photo la plus sombre $m $(grep -o '[0-9.]* k triangles' $D/atelier/log/vues.log)" >> $D/log/photos.txt; [ "$m" -gt 32 ] && break; done; done; echo FINI >> $D/log/photos.txt
