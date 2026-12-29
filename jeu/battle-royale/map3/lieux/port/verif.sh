S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/port/donnees;export PYTHONDONTWRITEBYTECODE=1 NUMBA_NUM_THREADS=2 NUMBA_CACHE_DIR=$S/equipes/port/essai/nb
timeout 1500 nice -n 6 $S/blender/env/bin/python verifie_pr.py ../essai/pret3 $* > ../verif.log 2>&1; echo "FINI $?" >> ../verif.log
