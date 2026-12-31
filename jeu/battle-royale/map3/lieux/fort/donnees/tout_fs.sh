#!/bin/bash
# tout_fs.sh <pret> [data] : refait tout (matieres, batiments, objets), verifie, pose. « pose » seul : bash tout_fs.sh <pret> <data> suite
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/fort; cd $D/donnees; set -e
if [ "$3" != suite ]; then python3 matieres_fs.py; ./py.sh bat_fs.py; ./py.sh kit_fs.py; fi
PYTHONDONTWRITEBYTECODE=1 $S/blender/env/bin/python verifie_fs.py $1 pose; python3 pose.py $1 $2
