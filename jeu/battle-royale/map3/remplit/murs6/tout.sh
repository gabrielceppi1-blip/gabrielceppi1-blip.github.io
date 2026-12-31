#!/bin/bash
# tout.sh : rep.py (chasse5) sur tous les modeles qu'on traverse, 8 a la fois -> col/retailles.json
cd $(dirname $0); export OPENBLAS_NUM_THREADS=1
xargs -n 8 -a modeles.txt sh -c 'flock ../../calcul.lock timeout 110 ../../../blender/env/bin/python rep.py '$PWD'/tmp_avant "$@" 2>&1 | tail -9 || echo RATE "$@"' _
echo FINI
