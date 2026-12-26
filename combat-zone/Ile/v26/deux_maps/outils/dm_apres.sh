#!/bin/bash
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; rm -f $D/atelier/log/mouD.log
until grep -q FINI $D/log/photos.txt; do sleep 3; done
SANSVUES=1 bash $D/outils/dm_tout.sh moulin mouD
