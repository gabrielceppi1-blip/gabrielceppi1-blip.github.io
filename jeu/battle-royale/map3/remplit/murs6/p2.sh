#!/bin/bash
# p2.sh : deuxieme passe sur ce que p1 traverse encore (modeles2.txt), retouches a la main, puis marche p2
cd $(dirname $0); PY=../../../blender/env/bin/python; export OPENBLAS_NUM_THREADS=1
{ ./essai.sh essai col; xargs -n 9 -a modeles2.txt sh -c "flock ../../calcul.lock timeout 110 $PY rep.py $PWD/tmp_p1 \"\$@\"" _
E=$(realpath ../../final/etat); PRET=$E/pret CARTE=$E/pret DATA=$E/data SORT=$PWD/tmp_plan flock ../../calcul.lock timeout 110 $PY plus.py; } > p2.rep.log 2>&1
./p1.sh p2
