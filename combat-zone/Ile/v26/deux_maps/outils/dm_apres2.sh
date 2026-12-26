#!/bin/bash
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps
until grep -q FINI $D/atelier/log/mouD.log; do sleep 3; done
GO=8 bash $D/outils/dm_photos.sh moulin
