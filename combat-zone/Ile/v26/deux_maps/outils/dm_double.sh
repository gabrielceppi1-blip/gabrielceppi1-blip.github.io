#!/bin/bash
# dm_double.sh : in one place of the queue, one page at a time: what is missing of the old version, then the new one
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps
if [ ! -s $D/vues/avant/m4.jpg ]; then SRC=$D/sauve SOUS=avant QUOI=moulin VUES=m4 bash $D/outils/dm_vues.sh; cp $D/atelier/log/vues.log $D/atelier/log/vues_avant.log; fi
SOUS=apres QUOI=${QUOI2:-fonderie,moulin} bash $D/outils/dm_vues.sh; cp $D/atelier/log/vues.log $D/atelier/log/vues_apres.log; echo FINI > $D/log/double.txt
