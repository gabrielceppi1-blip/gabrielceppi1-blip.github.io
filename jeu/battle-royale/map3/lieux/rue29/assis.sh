S=/tmp/claude-0/s/676820219990/scratchpad;F=$S/equipes/final;PY=$S/blender/env/bin/python
ASSEOIR=1 MAX=0 nice -n 6 $PY $F/flotte.py ../essai/pret2 VERTIGE > ../assis.log 2>&1;nice -n 6 $PY $F/flotte.py ../essai/pret2 VERTIGE > ../flotte.log 2>&1
