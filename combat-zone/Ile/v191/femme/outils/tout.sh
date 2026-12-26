#!/bin/bash
# bash tout.sh [forme] [relief] [couleurs…] : the whole chain, one step after the other
cd /tmp/claude-0/s/676820219990/scratchpad/v191/femme; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; export CORPS_OU=$PWD/
for a in "$@"; do case $a in
 meches) $PY -I outils/meches.py | tail -1;;
 forme) $PY -I outils/assemble.py femme | tail -1 | cut -c1-90;;
 relief) python3 -I outils/peint_f.py femme relief | tail -1;;
 carte) python3 -I outils/peint_f.py femme carte | tail -1;;
 match) $PY outils/match_f.py femme femme | tail -2; for e in json bin; do cp sortie/corps_femme.$e f/perso_femme.$e.x; mv f/perso_femme.$e.x f/perso_femme.$e; done;;
 images) python3 -I outils/images.py;;
 *) python3 -I outils/peint_f.py $a couleur | tail -1; python3 outils/finit_b.py $a;;
esac; echo "$a $(date -u +%H:%M:%S)"; done
