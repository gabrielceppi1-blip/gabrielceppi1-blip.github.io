#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/chasse; ulimit -v 2500000; export OPENBLAS_NUM_THREADS=1 PRET=$PWD/essai/pret CARTE=$PWD/essai/pret DATA=$PWD/essai/data
flock ../../calcul.lock timeout ${T:-110} ../../../blender/env/bin/python -c "import sys,runpy,resource,atexit;atexit.register(lambda:print('memoire',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo'));sys.argv=sys.argv[1:];sys.path[:0]=['.','../collisions'];runpy.run_path(sys.argv[0],run_name='__main__')" "$@"
