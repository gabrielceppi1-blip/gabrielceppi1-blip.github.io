#!/bin/bash
# relance.sh : map de départ -> essai/ par la chaîne officielle (kit, puis pose.py), empreintes à la fin
E=/tmp/claude-0/s/676820219990/scratchpad/equipes; cd $E/remplit/rues3
cp avant/pret/m2_carte.json avant/pret/m2_paquets.json essai/pret/; cp avant/data/m2_placements.json avant/data/fichiers.json essai/data/; python3 kit/ajoute.py essai/pret essai/data
cd ..; SEULS=rues3 flock -w 300 $E/calcul.lock timeout 58 $E/../blender/env/bin/python pose.py rues3/essai/pret rues3/essai/data 2>&1 | tail -3 | cut -c1-160; md5sum rues3/essai/pret/m2_carte.json rues3/essai/data/m2_placements.json | cut -c1-12
