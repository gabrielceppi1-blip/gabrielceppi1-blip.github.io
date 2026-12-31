#!/bin/bash
# refais.sh [pose|plus|''] : verification (abris, vues, etages, bots) sur la copie essai/pret
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/hopital29/donnees;ulimit -v 5000000
nice -n 6 $S/blender/env/bin/python verifie_sf.py ../essai/pret $* > ../verif.log 2>&1;tail -c 1500 ../verif.log | grep -a Error
