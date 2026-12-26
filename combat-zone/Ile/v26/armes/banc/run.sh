#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/armes
W=1200 H=1690 ARMES='["KS7","SPAS-12","Saiga-12","Five-seveN","USP45","M14","VSS Vintorez","MG42","Thompson","AKS-74U"]' nice -n 5 node banc/banc.cjs apres @$PWD/banc/dix.json vues > log/banc.log 2>&1
