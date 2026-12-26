#!/bin/bash
# essai_asm.sh [parts] : do my texts fit with those of everybody (nothing is left behind)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26; timeout 150 python3 assemble26.py essai=1 avec=${1:-fluide,fondu,armes,beaute,valbrune,deux_maps} out=Final26.fl data=plus26.fl 2>&1 | grep -A30 "fluide\|fondu\|REPRENDRE\|CHOC" | cut -c1-260 | grep "fluide\|fondu\|REPRENDRE\|CHOC\|corrections"
