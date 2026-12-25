#!/bin/bash
# dm_photos.sh <folder under vues/> <map…> : one drawn page per map with the whole pictures, tried again (4 times at most) when the machine killed it; says it in log/photos.txt
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; : > $D/log/photos.txt; export SOUS=$1; shift; mkdir -p $D/vues/$SOUS; C=$CAT
for K in "$@"; do for n in 1 2 3 4; do rm -f $D/vues/$SOUS/$( [ $K = fonderie ] && echo '[f]?.jpg' || echo '[m]?.jpg') $D/vues/$SOUS/carte_$K.jpg
 CAT=$C QUOI=$K bash $S/v25/tour.sh ${GO:-8} bash $D/outils/dm_vues.sh
 m=$(python3 -c "
from PIL import Image;import numpy as np,glob
L=glob.glob('$D/vues/$SOUS/'+'$K'[0]+'[0-9].jpg');print(int(min([np.asarray(Image.open(f).convert('L'),float).mean() for f in L] or [0])))")
 echo "$(date -u +%H:%M) $K essai $n : photo la plus sombre $m $(grep -o 'prêt.*' $D/atelier/log/vues.log | cut -c1-1500)" >> $D/log/photos.txt; [ "$m" -gt 32 ] && break; done; C=; done; echo FINI >> $D/log/photos.txt
