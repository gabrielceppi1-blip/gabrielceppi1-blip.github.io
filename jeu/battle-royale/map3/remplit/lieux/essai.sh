#!/bin/bash
# repart de la map propre, pose, bilan
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/lieux; cp base/m2_carte.json base/m2_reseau.json essai/pret/; cp base/m2_placements.json essai/data/
flock ../../calcul.lock timeout 58 ../../../blender/env/bin/python bilan.py 2>&1 | tail -40 | cut -c1-1500
