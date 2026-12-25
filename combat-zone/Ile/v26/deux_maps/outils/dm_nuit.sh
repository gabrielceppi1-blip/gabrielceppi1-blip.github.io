#!/bin/bash
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps
QUOI=fonderie,moulin SANSMATCH=1 bash $D/outils/dm_tout.sh fonderie fonC
SANSVUES=1 bash $D/outils/dm_tout.sh fonderie fonC
SANSVUES=1 bash $D/outils/dm_tout.sh moulin mouC
