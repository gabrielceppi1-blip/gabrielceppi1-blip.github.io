cd /tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees; S=/tmp/claude-0/s/676820219990/scratchpad
bash py.sh bat_vt.py > ../bat.log 2>&1
nice $S/blender/env/bin/python verifie_vt.py ../../terrain3/pret pose > ../verif.log 2>&1; echo FINI >> ../verif.log
