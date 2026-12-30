#!/bin/bash
# essai.sh : remet la map d'avant, pose lieux3, dit ce qui passe
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/lieux3; cp --remove-destination avant/pret/m2_carte.json essai/pret/; cp --remove-destination avant/data/m2_placements.json essai/data/
./r.sh dit.py
