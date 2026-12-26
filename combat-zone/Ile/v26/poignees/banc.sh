#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/poignees; for d in /tmp/claude-0/s/676820219990/scratchpad/v26/armes/data data; do for x in $(ls $d); do ln -sfn $(realpath $d)/$x essai/f/$x; done; done
W=1920 H=1080 ARMES='["AK-47","M4A1","SVD","Glock 19","VSS Vintorez","M16A4","Thompson","M249"]' nice -n 5 node banc/banc.cjs apres @$PWD/banc/cas.json vues > log/banc.log 2>&1
