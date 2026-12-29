#!/bin/bash
# repart de la map propre, pose, montre le bilan
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes; cp base/m2_carte.json base/m2_reseau.json essai/pret/; cp base/m2_placements.json essai/data/
SEULS=routes flock ../../calcul.lock timeout 170 ../../../blender/env/bin/python ../pose.py essai/pret essai/data 2>&1 | tail -${1:-32} | cut -c1-900
