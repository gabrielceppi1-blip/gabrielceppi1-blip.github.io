#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/armes
for f in data/*; do ln -sfn $PWD/$f essai/f/$(basename $f); done
W=1200 H=225 ARMES='["KS7","SPAS-12","Saiga-12","Five-seveN","USP45","M14","VSS Vintorez","MG42","Thompson","AKS-74U"]' nice -n 5 node banc/banc.cjs apres @$PWD/banc/dix.json vues > log/banc.log 2>&1
