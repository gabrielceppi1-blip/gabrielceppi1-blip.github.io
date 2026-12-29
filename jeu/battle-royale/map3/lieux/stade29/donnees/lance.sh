#!/bin/bash
# lance.sh <script> <args…> : un seul calcul du stade a la fois, memoire plafonnee (echoue tout seul au lieu de faire tomber les pages d'essai), memoire maximale notee a la fin
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/stade29/donnees; exec 9>../calcul.lock; flock 9; ulimit -v 6500000; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 NUMBA_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
nice -n 6 $S/blender/env/bin/python -u - "$@" <<'P'
import sys,runpy,resource
sys.argv=sys.argv[1:];sys.path.insert(0,'.')
try: runpy.run_path(sys.argv[0],run_name='__main__')
finally: print('MEMOIRE MAX %.2f Go'%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)
P
