#!/bin/bash
# waits for the vehicles of C, then takes their picture
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v21/foule
until [ -f $S/v21/materiel/pret/plus_finale3.json ] && [ -f $S/v21/materiel/pret/plus_finale3.bin ]; do [ $(date -u +%H%M) -ge 1345 ] && { echo "pas venu"; exit; }; sleep 20; done
sleep 5; date -u +%T; ls -la $S/v21/materiel/pret/plus_finale3.*; tail -2 $S/v21/materiel/PRET.md | cut -c1-900
