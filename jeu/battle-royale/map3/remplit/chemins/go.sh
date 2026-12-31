#!/bin/bash
# go.sh script.py args... : un calcul a la fois, 2,5 Go d'adresses au plus, dit la memoire et le temps
cd "$(dirname "$0")"; ulimit -v 2500000; export OPENBLAS_NUM_THREADS=1
flock ../../calcul.lock timeout ${T:-110} ../../../blender/env/bin/python -c "import sys,runpy,resource,atexit,time;t=time.time();atexit.register(lambda:print('memoire',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo',round(time.time()-t),'s'));sys.argv=sys.argv[1:];sys.path.insert(0,'.');runpy.run_path(sys.argv[0],run_name='__main__')" "$@"
